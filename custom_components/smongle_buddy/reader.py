"""One exclusive, reconnecting USB reader managed by Home Assistant."""
import asyncio
from datetime import datetime, UTC
import fcntl
import logging
import os
import termios
from .serial_settings import configure

from .protocol import Frames, decode_packet
from .ports import valid

LOG = logging.getLogger(__name__)


class Reader:
    def __init__(self, hass, path, interval=1):
        if type(interval) is not int or not 1 <= interval <= 15:
            raise ValueError("Invalid PUSH interval")
        self.interval = interval
        self.timeout = 120 * interval + 60
        self.opened = None
        self.measured = None
        self.last_age_update = None
        self.measurement_time = None
        self.hass, self.path = hass, path
        self.fd = None
        self.frames = Frames()
        self.stopped = False
        self.data = {}
        self.received = None
        self.last_fresh = None
        self.source_stamp = None
        self.state = "waiting"
        self.entities = []
        self.task = None
        self.accepted = 0
        self.rejected = 0
        self.duplicates = 0
        self.last_warning = -999999.0
        self.restart_lock = asyncio.Lock()

    def filtered(self, data):
        return {entity.key: data.get(entity.key) for entity in self.entities}

    def age(self):
        if self.measured is None:
            return None
        return int(self.hass.loop.time() - self.measured)

    def fresh(self):
        return (self.fd is not None and self.last_fresh is not None
                and self.hass.loop.time() - self.last_fresh <= self.timeout)

    def monitor(self):
        now = self.hass.loop.time()
        if self.measured is not None and now - self.last_age_update >= 60:
            self.last_age_update = now
            for entity in self.entities:
                if entity.key == "connection" and entity.hass is not None and entity.entity_id is not None:
                    entity.async_write_ha_state()
        if self.fd is None:
            return
        start = self.last_fresh if self.last_fresh is not None else self.opened
        if start is not None and self.hass.loop.time() - start > self.timeout:
            self.set_state("stale")

    def timing(self):
        return {
            "usb_connected": self.fd is not None,
            "push_interval_minutes": self.interval,
            "stale_after_seconds": self.timeout,
            "measurement_age_seconds": self.age(),
            "last_measurement_received": self.measurement_time,
        }

    def notify(self):
        for entity in self.entities:
            if entity.hass is not None and entity.entity_id is not None:
                entity.async_write_ha_state()

    def set_state(self, state):
        if state != self.state:
            self.state = state
            LOG.info("Smongle USB data state: %s", state)
            self.notify()

    def close(self):
        if self.fd is not None:
            fd, self.fd = self.fd, None
            self.last_fresh, self.data = None, {}
            self.hass.loop.remove_reader(fd)
            try:
                fcntl.ioctl(fd, termios.TIOCNXCL)
            except OSError:
                pass
            os.close(fd)
        self.frames.reset()
        self.opened = None

    def stop(self, event):
        self.stopped = True
        if self.task:
            self.task.cancel()
        self.close()

    def read_ready(self):
        try:
            chunk = os.read(self.fd, 8192)
            if not chunk:
                raise OSError("USB EOF")
        except BlockingIOError:
            return
        except OSError:
            self.close()
            self.set_state("disconnected")
            return
        now = self.hass.loop.time()
        for raw in self.frames.feed(chunk, now):
            try:
                data = decode_packet(raw)
            except (ValueError, UnicodeError, RecursionError):
                self.rejected += 1
                if now - self.last_warning > 60:
                    LOG.warning("Smongle invalid USB packet discarded (contents omitted)")
                    self.last_warning = now
                continue
            stamp = data["last_update"]
            if stamp == self.source_stamp:
                self.duplicates += 1
            elif (self.source_stamp is not None and stamp < self.source_stamp
                  and now - self.measured <= self.timeout):
                self.rejected += 1
                self.set_state("source_time_reversed")
                continue
            else:
                self.source_stamp = stamp
                self.last_age_update = self.measured = self.last_fresh = now
                self.measurement_time = datetime.now(UTC).isoformat()
                self.data = self.filtered(data)
            self.accepted += 1
            self.received = datetime.now(UTC)
            if self.last_fresh is not None:
                self.set_state("online" if self.fresh() else "stale")
            else:
                self.monitor()
            self.notify()

    async def run(self):
        try:
            while not self.stopped:
                if self.fd is None:
                    try:
                        if not valid(self.path):
                            raise OSError()
                        fd = os.open(self.path, os.O_RDONLY | os.O_NOCTTY | os.O_NONBLOCK)
                        try:
                            if not os.isatty(fd):
                                raise OSError()
                            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                            fcntl.ioctl(fd, termios.TIOCEXCL)
                            configure(fd)
                        except BaseException:
                            os.close(fd)
                            raise
                        self.fd = fd
                        self.opened = self.hass.loop.time()
                        self.frames.reset()
                        self.hass.loop.add_reader(fd, self.read_ready)
                        self.set_state("waiting")
                    except OSError:
                        self.close()
                        self.set_state("disconnected")
                        now = self.hass.loop.time()
                        if now - self.last_warning > 60:
                            LOG.warning("Smongle USB unavailable or busy; reconnecting (details omitted)")
                            self.last_warning = now
                now = self.hass.loop.time()
                self.frames.expire(now)
                self.monitor()
                await asyncio.sleep(5)
        finally:
            self.close()

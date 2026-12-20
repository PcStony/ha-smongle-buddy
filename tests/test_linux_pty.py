"""Standalone Linux kernel PTY check. Run separately from the mocked suite."""
import json
import os
from pathlib import Path
import runpy
import sys
import unittest


@unittest.skipUnless(sys.platform.startswith("linux"), "Linux PTY required")
class LinuxTTY(unittest.TestCase):
    def test_read_only_reopen(self):
        import termios
        import fcntl
        import select
        configure = runpy.run_path(str(Path(__file__).resolve().parents[1] /
            "custom_components/smongle_buddy/serial_settings.py"))["configure"]
        master, slave = os.openpty()
        self.addCleanup(os.close, master)
        self.addCleanup(os.close, slave)
        for _ in range(2):
            attrs = termios.tcgetattr(slave)
            attrs[4] = attrs[5] = termios.B9600
            attrs[2] |= termios.CSTOPB
            termios.tcsetattr(slave, termios.TCSANOW, attrs)
            fd = os.open(os.ttyname(slave), os.O_RDONLY | os.O_NONBLOCK | os.O_NOCTTY)
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                fcntl.ioctl(fd, termios.TIOCEXCL)
                configure(fd)
                result = termios.tcgetattr(fd)
                self.assertEqual(result[4:6], [termios.B115200] * 2)
                self.assertEqual(result[2] & (termios.CSIZE | termios.CSTOPB | termios.PARENB), termios.CS8)
                protocol = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                    "custom_components/smongle_buddy/protocol.py"))
                frames = protocol["Frames"]()
                for minute in (1, 2):
                    sample = {"status": "ok", "last_update": f"2026010100{minute:02}",
                              "home_live_w": 100 + minute}
                    payload = (json.dumps(sample) + "\n").encode()
                    self.assertEqual(os.write(master, payload), len(payload))
                    received = []
                    for _chunk in range(len(payload)):
                        self.assertTrue(select.select([fd], [], [], 1)[0])
                        received.extend(frames.feed(os.read(fd, 13), minute))
                        if received:
                            break
                    self.assertEqual(len(received), 1)
                    self.assertEqual(protocol["decode_packet"](received[0]), sample)
                    self.assertFalse(select.select([master], [], [], 0.05)[0])
            finally:
                fcntl.ioctl(fd, termios.TIOCNXCL)
                os.close(fd)


if __name__ == "__main__":
    unittest.main()

"""Bounded framing of the observed, pretty-printed JSON USB protocol."""
import json
import math
from datetime import datetime

HOME = ["home_live_w"] + [f"home_l{n}_{kind}_{unit}" for n in (1, 2, 3) for kind, unit in (("voltage", "v"), ("current", "a"))] + ["home_counter_import_wh", "home_counter_export_wh", "home_today_energy_import_wh", "home_today_energy_export_wh"]

def number(value):
    return type(value) in (int, float) and abs(value) < 1e100 and math.isfinite(value)

def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result

def decode_packet(raw):
    data = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object, parse_constant=lambda _: (_ for _ in ()).throw(ValueError("non-finite number")))
    if not isinstance(data, dict) or data.get("status") != "ok":
        raise ValueError("invalid status")
    if not any(number(data.get(key)) for key in HOME) or any(key in data and data[key] is not None and not number(data[key]) for key in HOME):
        raise ValueError("missing or invalid home measurement")
    stamp = data.get("last_update")
    if not isinstance(stamp, str) or len(stamp) != 12 or not stamp.isdigit():
        raise ValueError("invalid source timestamp")
    datetime.strptime(stamp, "%Y%m%d%H%M")
    return data


class Frames:
    """Incremental bounded JSON object scanner for a stream of objects."""
    def __init__(self):
        self.discarded = 0
        self.reset()

    def reset(self):
        self.buf = bytearray()
        self.started = None
        self.depth = 0
        self.prev = None
        self.string = self.escape = False

    def discard(self):
        self.discarded += 1
        self.reset()

    def expire(self, now):
        if self.started is not None and now - self.started > 20:
            self.discard()

    def feed(self, chunk, now):
        self.expire(now)
        result = []
        for b in chunk:
            if b == 123 and self.depth and not self.string and self.prev not in (58, 91, 44):
                self.discard()
            if not self.depth:
                if b != 123:
                    continue
                self.started = now
            self.buf.append(b)
            if b not in (9, 10, 13, 32):
                self.prev = b
            if len(self.buf) > 65536 or (self.string and b < 32):
                self.discard()
            elif self.string:
                if self.escape:
                    self.escape = False
                elif b == 92:
                    self.escape = True
                elif b == 34:
                    self.string = False
            elif b == 34:
                self.string = True
            elif b == 123:
                self.depth += 1
            elif b == 125:
                self.depth -= 1
                if not self.depth:
                    result.append(bytes(self.buf))
                    self.reset()
        return result

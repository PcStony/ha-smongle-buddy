import glob
import os
import re


def valid(path):
    return isinstance(path, str) and bool(re.fullmatch(
        r"/dev/(?:tty(?:USB|ACM|S|AMA)[0-9]+|serial/by-(?:id|path)/[a-zA-Z0-9_:+.,@=-]+)", path
    )) and os.path.basename(path) not in (".", "..")


def ports():
    found = {}
    for pattern in ("/dev/serial/by-id/*", "/dev/serial/by-path/*", "/dev/ttyACM*", "/dev/ttyUSB*"):
        for path in sorted(glob.glob(pattern)):
            if valid(path):
                found.setdefault(os.path.realpath(path), path)
    return list(found.values())

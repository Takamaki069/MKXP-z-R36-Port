#!/usr/bin/env python3
"""SELECT+START quit for dArkOSen R36S (codes 704/705)."""
import os, sys, struct, signal, time, glob, select

SELECT_CODE = 704
START_CODE  = 705

def parse(data):
    if len(data) >= 24:
        try:
            return struct.unpack("qqHHi", data[:24])
        except struct.error:
            pass
    if len(data) >= 16:
        try:
            return struct.unpack("llHHi", data[:16])
        except struct.error:
            pass
    return None

def main():
    if len(sys.argv) != 2:
        return 2
    target = int(sys.argv[1])
    fds = []
    for path in sorted(glob.glob("/dev/input/event*")):
        try:
            fds.append(os.open(path, os.O_RDONLY | os.O_NONBLOCK))
        except OSError:
            pass
    if not fds:
        return 0

    select_down = start_down = 0
    while True:
        try:
            os.kill(target, 0)
        except OSError:
            break
        r, _, _ = select.select(fds, [], [], 1.0)
        for fd in r:
            while True:
                try:
                    data = os.read(fd, 64)
                except BlockingIOError:
                    break
                if not data:
                    break
                off = 0
                while off + 16 <= len(data):
                    chunk = data[off:off+24] if off + 24 <= len(data) else data[off:off+16]
                    parsed = parse(chunk)
                    step = 24 if (len(chunk) >= 24 and parsed) else 16
                    if not parsed:
                        parsed = parse(data[off:off+16])
                        step = 16
                    off += max(step, 16)
                    if not parsed:
                        continue
                    _, _, typ, code, val = parsed
                    if typ != 1 or val == 2:
                        continue
                    if code == SELECT_CODE:
                        select_down = val
                    elif code == START_CODE:
                        start_down = val
        if select_down and start_down:
            try:
                os.kill(target, signal.SIGTERM)
            except OSError:
                return 0
            for _ in range(50):
                time.sleep(0.1)
                try:
                    os.kill(target, 0)
                except OSError:
                    return 0
            try:
                os.kill(target, signal.SIGKILL)
            except OSError:
                pass
            return 0
    return 0

if __name__ == "__main__":
    sys.exit(main() or 0)

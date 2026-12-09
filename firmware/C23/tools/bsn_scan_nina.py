#!/usr/bin/env python3
"""
bsn_scan_nina.py - bsn_scan.py, but receiving through a u-blox NINA-W15 (u-connectXpress) on a COM port.

    pip install pyserial bleak               # bleak only because the decoder is imported from bsn_scan.py
    python bsn_scan_nina.py                  # every BTHome device named BSN-*, NINA on COM9
    python bsn_scan_nina.py --port COM5 --mac AA:BB:CC:DD:EE:FF
    python bsn_scan_nina.py --all            # print every advertisement, not just new packet ids
    python bsn_scan_nina.py --csv log.csv    # also append decoded readings to a CSV file (same columns as bsn_scan.py)
    python bsn_scan_nina.py --live --csv walk.csv   # live table of all nodes, for the range walk
    python bsn_scan_nina.py --setup          # one time: enable Bluetooth LE (central) on the module, save, restart

The module cannot scan continuously. AT+UBTD runs one discovery window (at most 40 s), so the
script starts a new window as soon as the module reports the last one finished (the gap is a few
tens of ms). Prints one line per new reading (BTHome packet id), with RSSI. Stop with Ctrl+C, which
also prints the packets received and lost per node (from gaps in the 8-bit packet id).

--live replaces the scrolling lines with a table redrawn twice a second, one row per node: last RSSI,
mean RSSI and packet loss over the last --span seconds, loss since the start, seconds since the node was
last heard, the measured interval and the decoded values. The CSV gets every new reading as before.
While --live runs (Windows console), Space or Enter logs a landmark mark, a digit key logs a mark with
that digit as its label, and q stops. Marks go to <csv name>_marks.csv (time, mark number, key) and are
listed at the end.

Packet loss counts packet ids that were never received. A gap of 256 or more ids is recovered from the
time since the last reading and the node's measured interval. Part of the loss is the NINA's own (13 to
18 % seen at home on 2026-11-20), so take a reference at close range first.

Discovery type 4 is used. On NINA-W15 firmware 4.2.0 (checked 2026-11-20) type 1 reports a device
only once per window and type 4 reports every advert, the opposite of what the names suggest.
Before that fix the script logged one advert per node per window.
"""
import argparse
import collections
import csv
import datetime as dt
import os
import sys
import time
from pathlib import Path

import serial

from bsn_scan import decode_bthome

try:
    import msvcrt  # Windows console keys for the marks in --live
except ImportError:
    msvcrt = None

BTHOME_UUID16 = 0xFCD2
AD_NAME_SHORT = 0x08
AD_NAME_COMPLETE = 0x09
AD_SERVICE_DATA_16 = 0x16

MAX_WINDOW_S = 40.0  # u-connectXpress limit for AT+UBTD discovery_length (40000 ms)
DISCOVERY_TYPE = 4  # every advert on NINA-W15 4.2.0, type 1 gives one report per device per window
REDRAW_S = 0.5  # live table refresh


def parse_ad(data: bytes) -> tuple[str | None, bytes | None]:
    """Returns (local name, BTHome service data) from raw advertising data AD structures."""
    name, bthome = None, None
    i = 0
    while i < len(data):
        length = data[i]
        if length == 0 or i + 1 + length > len(data):
            break
        ad_type, value = data[i + 1], data[i + 2 : i + 1 + length]
        if ad_type in (AD_NAME_SHORT, AD_NAME_COMPLETE):
            name = value.decode("utf-8", errors="replace")
        elif ad_type == AD_SERVICE_DATA_16 and len(value) >= 2 and int.from_bytes(value[:2], "little") == BTHOME_UUID16:
            bthome = value[2:]
        i += 1 + length
    return name, bthome


def parse_ubtd(line: str):
    """+UBTD:<bd_addr>,<rssi>,"<name>",<data_type>,<hex data> -> (addr, rssi, name, data_type, bytes)."""
    body = line[len("+UBTD:"):]
    addr_raw, rssi, rest = body.split(",", 2)
    name_end = rest.rindex('"')  # the name is quoted and may itself contain commas
    name = rest[1:name_end]
    data_type, hexdata = rest[name_end + 2 :].split(",", 1)
    addr_raw = addr_raw.rstrip("prPR")  # trailing p = public, r = random address
    addr = ":".join(addr_raw[i : i + 2] for i in range(0, 12, 2)).upper()
    return addr, int(rssi), name, int(data_type), bytes.fromhex(hexdata) if hexdata else b""


class Nina:
    def __init__(self, port: str, baud: int):
        self.ser = serial.Serial(port, baud, timeout=0.1)
        self.buf = b""

    def readline(self) -> str | None:
        """One response line, or None if nothing arrived within the serial timeout."""
        while b"\r\n" not in self.buf:
            chunk = self.ser.read(4096)
            if not chunk:
                return None
            self.buf += chunk
        line, self.buf = self.buf.split(b"\r\n", 1)
        return line.decode("ascii", errors="replace").strip()

    def send(self, cmd: str) -> None:
        self.ser.write((cmd + "\r").encode())

    def command(self, cmd: str, timeout: float = 2.0) -> list[str]:
        """Sends a command and returns the lines up to OK. Raises on ERROR or timeout.
        Leftover +UBTD lines from a scan that was still running are dropped."""
        self.send(cmd)
        out, t_end = [], time.monotonic() + timeout
        while time.monotonic() < t_end:
            line = self.readline()
            if line is None or line == "" or line.startswith("+UBTD:") or line == cmd:
                continue
            if line == "OK":
                return out
            if line == "ERROR":
                raise RuntimeError(f"{cmd} -> ERROR")
            out.append(line)
        raise TimeoutError(f"{cmd}: no OK within {timeout:.0f} s")

    def sync(self) -> None:
        """Waits until the module is idle. A scan left running by an earlier run (Ctrl+C) holds
        commands until it ends (up to 40 s) and its own OK can arrive first, so drain and ask again."""
        self.command("AT", timeout=MAX_WINDOW_S + 5)
        time.sleep(0.3)
        self.ser.reset_input_buffer()
        self.buf = b""
        self.command("AT")

    def reopen(self) -> None:
        """Reopens the port after the USB serial device dropped out, retrying every second."""
        try:
            self.ser.close()
        except serial.SerialException:
            pass
        while True:
            time.sleep(1)
            try:
                self.ser.open()
                self.buf = b""
                self.sync()
                return
            except (serial.SerialException, TimeoutError, RuntimeError):
                try:
                    self.ser.close()
                except serial.SerialException:
                    pass

    def close(self) -> None:
        self.ser.close()


def setup(nina: Nina) -> None:
    """Enables Bluetooth LE central on the module, stores it and restarts the module."""
    nina.command("AT+UBTLE=1")
    nina.command("AT&W")
    nina.command("AT+CPWROFF")
    t_end = time.monotonic() + 10
    while time.monotonic() < t_end and nina.readline() != "+STARTUP":
        pass
    time.sleep(0.5)
    print("Module:", " ".join(nina.command("AT+UBTLE?")), "(1 = central, Bluetooth LE on)")


class Node:
    """Per-node counters. Loss is counted from gaps in the 8-bit packet id."""

    def __init__(self, addr: str):
        self.addr = addr
        self.name = ""
        self.rx = 0
        self.lost = 0
        self.last_pkt: int | None = None
        self.last_t: float | None = None  # monotonic time of the last new packet id
        self.period: float | None = None  # interval between packet ids, smoothed
        self.rssi: int | None = None
        self.values: dict = {}
        self.recent: collections.deque = collections.deque()  # (t, rssi, missing before this packet)

    def new_packet(self, pkt: int, rssi: int, t: float) -> int:
        """Counts one new packet id, returns how many ids were missed before it."""
        missing = 0
        if self.last_pkt is not None:
            gap = (pkt - self.last_pkt) % 256
            missing = gap - 1
            elapsed = t - self.last_t
            if self.period:
                wraps = round((elapsed / self.period - gap) / 256)  # dropouts of 256 ids or more
                if wraps > 0:
                    missing += 256 * wraps
            if gap == 1 and elapsed > 0:
                self.period = elapsed if self.period is None else 0.9 * self.period + 0.1 * elapsed
        self.rx += 1
        self.lost += missing
        self.last_pkt, self.last_t, self.rssi = pkt, t, rssi
        self.recent.append((t, rssi, missing))
        return missing

    def window(self, now: float, span: float) -> tuple[float | None, float | None]:
        """Mean RSSI and loss in % over the last span seconds."""
        while self.recent and self.recent[0][0] < now - span:
            self.recent.popleft()
        if not self.recent:
            return None, None
        rx = len(self.recent)
        lost = sum(m for _, _, m in self.recent)
        return sum(r for _, r, _ in self.recent) / rx, 100 * lost / (rx + lost)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", default="COM9", help="NINA-W15 serial port (default: COM9)")
    ap.add_argument("--baud", type=int, default=115200, help="module baud rate (default: 115200)")
    ap.add_argument("--window", type=float, default=MAX_WINDOW_S, help=f"discovery window in s, max {MAX_WINDOW_S:.0f} (default: {MAX_WINDOW_S:.0f})")
    ap.add_argument("--active", action="store_true", help="active scanning (default: passive, the BSN puts everything in the advert)")
    ap.add_argument("--mac", help="only this device address (case and separators don't matter)")
    ap.add_argument("--name", default="BSN-", help="name prefix filter when --mac is not given (default: BSN-)")
    ap.add_argument("--all", action="store_true", help="print every advertisement, including repeats")
    ap.add_argument("--csv", help="append decoded readings to this CSV file")
    ap.add_argument("--live", action="store_true", help="live table of all nodes instead of one line per reading, marks with Space/Enter/digits")
    ap.add_argument("--span", type=float, default=10.0, help="seconds for the live mean RSSI and loss (default: 10)")
    ap.add_argument("--time", type=float, default=0, help="stop after this many seconds (default: run until Ctrl+C)")
    ap.add_argument("--verbose", action="store_true", help="also print the start of every discovery window")
    ap.add_argument("--setup", action="store_true", help="enable Bluetooth LE on the module (stored in flash), then exit")
    args = ap.parse_args()

    if not 0.01 <= args.window <= MAX_WINDOW_S:
        ap.error(f"--window must be between 0.01 and {MAX_WINDOW_S:.0f} s")

    nina = Nina(args.port, args.baud)
    print(f"Connecting to the module on {args.port} ...", flush=True)
    nina.sync()
    if args.setup:
        setup(nina)
        nina.close()
        return
    if "+UBTLE:0" in nina.command("AT+UBTLE?"):
        sys.exit("Bluetooth LE is disabled on the module (+UBTLE:0). Run once with --setup.")

    want_mac = args.mac.replace("-", ":").upper() if args.mac else None
    nodes: dict[str, Node] = {}
    names: dict[str, str] = {}  # address -> name, the name can come from the advert or a scan response
    seen_any = False
    windows = 0
    csv_file = open(args.csv, "a", newline="") if args.csv else None
    writer = csv.writer(csv_file) if csv_file else None
    marks_path = Path(args.csv).with_name(Path(args.csv).stem + "_marks.csv") if args.csv else None
    marks: list[tuple[str, int, str]] = []
    mode = 1 if args.active else 2
    t_start = time.monotonic()
    status = ""  # last message, shown under the live table
    last_draw = 0.0

    if args.live:
        os.system("")  # turns on ANSI escape codes in the Windows console
        sys.stdout.write("\x1b[?25l\x1b[2J")  # hide the cursor, clear the screen

    def note(msg: str) -> None:
        nonlocal status
        msg = f"{dt.datetime.now():%H:%M:%S}  {msg}"
        if args.live:
            status = msg
        else:
            print(msg, file=sys.stderr, flush=True)

    def draw(force: bool = False) -> None:
        nonlocal last_draw
        now = time.monotonic()
        if not args.live or (not force and now - last_draw < REDRAW_S):
            return
        last_draw = now
        el = int(now - t_start)
        out = [f"BSN live scan  {dt.datetime.now():%H:%M:%S}  running {el // 60}:{el % 60:02d}  windows {windows}"
               f"  CSV {args.csv or '-'}",
               f"Marks {len(marks)}" + (f", last #{marks[-1][1]} '{marks[-1][2]}' at {marks[-1][0][11:19]}" if marks else "")
               + "   Space/Enter = mark, 0-9 = mark with label, q = stop",
               "",
               f"{'name':10s} {'addr':5s} {'RSSI':>5s} {f'mean{args.span:g}s':>8s} {f'loss{args.span:g}s':>8s}"
               f" {'loss all':>9s} {'rx':>6s} {'age s':>6s} {'int ms':>7s} {'pkt':>4s} {'T C':>6s} {'RH %':>6s} {'VDD':>6s}"]
        for n in sorted(nodes.values(), key=lambda n: (n.name, n.addr)):
            mean, loss = n.window(now, args.span)
            total = n.rx + n.lost
            age = now - n.last_t
            v = n.values
            row = (f"{n.name[:10]:10s} {n.addr[-5:]:5s} {n.rssi:5d} "
                   f"{'-' if mean is None else f'{mean:.1f}':>8s} {'-' if loss is None else f'{loss:.1f}%':>8s} "
                   f"{100 * n.lost / total:8.1f}% {n.rx:6d} {age:6.1f} "
                   f"{'-' if n.period is None else f'{1000 * n.period:.0f}':>7s} {n.last_pkt:4d} "
                   + "".join(f" {v[k]:6.2f}" if isinstance(v.get(k), float) else f" {'-':>6s}"
                             for k in ("temp_C", "rh_pct", "vdd_V")))
            if age > max(3.0, 5 * (n.period or 0)):
                row = f"\x1b[31m{row}\x1b[0m"  # red: not heard for a while
            out.append(row)
        if not nodes:
            out.append("(no node heard yet)")
        out += ["", status]
        sys.stdout.write("\x1b[H" + "".join(line + "\x1b[K\n" for line in out) + "\x1b[J")
        sys.stdout.flush()

    def keys() -> None:
        """Marks and quit from the keyboard (Windows console only)."""
        while msvcrt and args.live and msvcrt.kbhit():
            k = msvcrt.getwch()
            if k in ("\x00", "\xe0"):  # arrow and function keys come as two characters
                msvcrt.getwch()
                continue
            if k in ("q", "Q"):
                raise KeyboardInterrupt
            if k in (" ", "\r") or k.isdigit():
                label = "" if k in (" ", "\r") else k
                mark = (dt.datetime.now().isoformat(timespec="milliseconds"), len(marks) + 1, label)
                marks.append(mark)
                if marks_path:
                    with open(marks_path, "a", newline="") as f:
                        csv.writer(f).writerow(mark)
                note(f"mark #{mark[1]} '{label}'")
                draw(force=True)

    def on_adv(addr: str, rssi: int, name: str, data: bytes) -> None:
        nonlocal seen_any
        ad_name, payload = parse_ad(data)
        if ad_name or name:
            names[addr] = ad_name or name
        local_name = names.get(addr, "")
        if want_mac:
            if addr != want_mac:
                return
        elif not local_name.startswith(args.name) or payload is None:
            return

        values = decode_bthome(payload) if payload else {"error": "no BTHome service data"}
        pkt = values.get("packet")
        node = nodes.get(addr)
        if not args.all and pkt is not None and node is not None and node.last_pkt == pkt:
            return
        seen_any = True
        now_dt = dt.datetime.now()
        if pkt is not None and (node is None or node.last_pkt != pkt):
            node = nodes.setdefault(addr, Node(addr))
            node.name = local_name
            node.values = values
            node.new_packet(pkt, rssi, time.monotonic())

        if not args.live:
            fields = "  ".join(f"{k}={v:.2f}" if isinstance(v, float) else f"{k}={v}" for k, v in values.items())
            print(f"{now_dt:%H:%M:%S}  {addr}  {local_name or '?':10s} RSSI {rssi:4d} dBm  {fields}", flush=True)
        if writer and "error" not in values:
            writer.writerow([now_dt.isoformat(timespec="milliseconds"), addr, rssi,
                             values.get("packet"), values.get("temp_C"), values.get("rh_pct"),
                             values.get("vdd_V"), values.get("battery_pct")])
            csv_file.flush()

    def scan_window(cmd: str, window: float) -> None:
        """Runs one discovery window and returns when the module reports it finished."""
        nonlocal windows
        nina.send(cmd)
        windows += 1
        if args.verbose and not args.live:
            print(f"{dt.datetime.now():%H:%M:%S}  -- window {windows} ({window:.1f} s)", flush=True)
        t_end = time.monotonic() + window + 5
        while True:
            keys()
            draw()
            line = nina.readline()
            if line is None:
                if time.monotonic() > t_end:
                    note("No end of window from the module, restarting the scan.")
                    return
                continue
            if line.startswith("+UBTD:"):
                try:
                    addr, rssi, name, _, data = parse_ubtd(line)
                except ValueError:
                    continue  # truncated or garbled line
                on_adv(addr, rssi, name, data)
            elif line == "OK":
                return
            elif line == "ERROR":
                note(f"{cmd} -> ERROR, retrying in 1 s")
                time.sleep(1)
                return
            elif line == "+STARTUP":
                note("Module restarted, restarting the scan.")
                time.sleep(0.5)
                return

    target = want_mac or f"name starting with '{args.name}'"
    if not args.live:
        print(f"Scanning for {target} through the NINA, {args.window:g} s windows ... (Ctrl+C to stop)", flush=True)
    else:
        note(f"Scanning for {target}, {args.window:g} s windows")
    t_stop = time.monotonic() + args.time if args.time else None
    try:
        while True:
            window = args.window
            if t_stop is not None:
                left = t_stop - time.monotonic()
                if left < 0.01:
                    break
                window = min(window, left)
            cmd = f"AT+UBTD={DISCOVERY_TYPE},{mode},{round(window * 1000)}"
            try:
                scan_window(cmd, window)
            except serial.SerialException as e:
                note(f"Lost {args.port} ({e}), reopening ...")
                draw(force=True)
                nina.reopen()
                note(f"{args.port} back, scanning again.")
    except KeyboardInterrupt:
        pass
    finally:
        if args.live:
            draw(force=True)
            sys.stdout.write("\x1b[?25h\n")  # cursor back
        if csv_file:
            csv_file.close()
        nina.close()
        for n in sorted(nodes.values(), key=lambda n: (n.name, n.addr)):
            total = n.rx + n.lost
            print(f"{n.addr}  {n.name or '?':10s} received {n.rx}, lost {n.lost} "
                  f"({100 * n.lost / total:.1f} % of {total}, from packet id gaps)", flush=True)
        for t, i, label in marks:
            print(f"mark #{i} {label!r:4s} {t}")
        if marks_path and marks:
            print(f"Marks in {marks_path}")
    if not seen_any:
        print("No matching advertisements received.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass

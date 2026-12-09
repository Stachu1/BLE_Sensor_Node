#!/usr/bin/env python3
"""
plot_range_dt02.py - LOS walk test of 2026-12-09 (session 2, see RANGE.md): C23-A #3, C23-B #3 and N52-A #1 at once.

    python plot_range_dt02.py

Reads dt_02_C23AB_N52A_0s2_0dBm.csv (readings, one row per new packet id) and its _marks.csv (landmark marks
pressed in bsn_scan_nina.py --live). The user stood still at each landmark, so the stops are the measured points.
Writes:
    dt_02_..._time.png    RSSI against time, stops shaded and labelled with the distance
    dt_02_..._stops.png   mean RSSI and packet loss at each stop against distance
    dt_02_..._stops.csv   the numbers behind the stops figure

Packet loss at a stop = ids missing / ids sent, from the gaps in the 8-bit BTHome packet id between the first and
the last packet received in the stop (no id went backwards in this run, the longest gap is 148 ids). It includes
the NINA's own loss, which is the value at 1 m. A loss from the stop length and a fixed interval does not work on
the C23 boards: their ids sometimes come about 110 ms apart (mean interval 194 ms on B #3, 213 ms on A #3, median
223 ms), cause not investigated.
Mean RSSI is over the received packets only, so at the far stops it is biased high (weak packets are the
ones that get lost).
"""
import csv
import datetime as dt
import statistics as st
from pathlib import Path

import matplotlib.pyplot as plt

HERE = Path(__file__).parent
STEM = "dt_02_C23AB_N52A_0s2_0dBm"
BOARDS = {  # address -> (label, colour, marker). Colours chosen by the user 2026-12-09.
    "FC:DE:C5:73:2F:7B": ("C23-A #3 (chip antenna)", "#2e9e44", "o"),
    "FC:DE:C5:73:2F:60": ("C23-B #3 (printed IFA)", "#1f6fd1", "s"),
    "DF:55:EE:37:04:CD": ("N52-A #1 (printed MIFA)", "#b8860b", "^"),
}
# Marks (user, 2026-12-09): 1 at ~1 m, 2 at 16 m, 3 at ~48 m, 4 moving again, 5 at ~98 m, 6 moving again,
# 7 at ~163 m, 8 walking back steadily, 9 back at ~1 m.
SETTLE_S = 2.0  # skip after a stop mark (the key press, turning round)
STOP_AT_16M_S = 30.0  # no "moving again" mark after 16 m: the walk to 48 m (32 m at about 1.2 m/s) took about 27 s of
                      # the 64 s between marks 2 and 3, so the first 30 s after mark 2 are taken as standing


def main() -> None:
    rows = list(csv.reader(open(HERE / f"{STEM}.csv", newline="")))
    marks = [dt.datetime.fromisoformat(r[0]) for r in csv.reader(open(HERE / f"{STEM}_marks.csv", newline=""))]
    t0 = dt.datetime.fromisoformat(rows[0][0])
    m = [(x - t0).total_seconds() for x in marks]
    t_end = (dt.datetime.fromisoformat(rows[-1][0]) - t0).total_seconds()

    data = {a: {"t": [], "rssi": [], "pkt": []} for a in BOARDS}
    for r in rows:
        if r[1] in data:
            d = data[r[1]]
            d["t"].append((dt.datetime.fromisoformat(r[0]) - t0).total_seconds())
            d["rssi"].append(int(r[2]))
            d["pkt"].append(int(r[3]))
    t_all_on = max(d["t"][0] for d in data.values())  # C23-A #3 got its cell after the scan started

    stops = [  # (distance m, start s, end s)
        (1, t_all_on, m[0]),
        (16, m[1] + SETTLE_S, m[1] + STOP_AT_16M_S),
        (48, m[2] + SETTLE_S, m[3]),
        (98, m[4] + SETTLE_S, m[5]),
        (163, m[6] + SETTLE_S, m[7]),
        (1, m[8] + SETTLE_S, t_end),
    ]

    out_rows = []
    summary = {a: [] for a in BOARDS}
    for addr, d in data.items():
        span_all = sum((pb - pa) % 256 for pa, pb in zip(d["pkt"], d["pkt"][1:]))
        interval = (d["t"][-1] - d["t"][0]) / span_all  # mean time per packet id over the run
        for i, (dist, a, b) in enumerate(stops):
            r = [x for t, x in zip(d["t"], d["rssi"]) if a <= t < b]
            ids = [pk for t, pk in zip(d["t"], d["pkt"]) if a <= t < b]
            expected = 1 + sum((y - x) % 256 for x, y in zip(ids, ids[1:]))  # ids sent from first to last received
            loss = 100 * (1 - len(r) / expected)
            ts = [t for t in d["t"] if a <= t < b]
            gaps = [y - x for x, y in zip(ts, ts[1:])]
            mean = st.mean(r) if r else float("nan")
            summary[addr].append((dist, i, mean, loss))
            out_rows.append([BOARDS[addr][0], dist, "out" if i < 5 else "back", f"{b - a:.1f}", len(r),
                             f"{expected:.0f}", f"{loss:.1f}", f"{mean:.1f}", min(r), max(r),
                             f"{max(gaps):.1f}" if gaps else "", f"{1000 * interval:.1f}"])
    with open(HERE / f"{STEM}_stops.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["board", "distance_m", "leg", "stop_s", "received", "ids_sent", "loss_pct", "rssi_mean_dBm",
                    "rssi_min_dBm", "rssi_max_dBm", "longest_gap_s", "mean_interval_ms"])
        w.writerows(out_rows)
    for r in out_rows:
        print(*r, sep="\t")

    # Figure 1: RSSI against time
    fig, ax = plt.subplots(figsize=(9, 4.9))
    for dist, a, b in stops:
        ax.axvspan(a, b, color="0.92", zorder=0, lw=0)
        ax.text((a + b) / 2, -28.6, f"{dist} m", ha="center", va="top", fontsize=8, color="0.3")
    for addr, (label, colour, marker) in BOARDS.items():
        d = data[addr]
        ax.plot(d["t"], d["rssi"], "o", ms=2, color=colour, alpha=0.3, lw=0, mew=0)  # every packet
        # 5 s running median as the readable line
        tt, med = [], []
        j0 = 0
        for j, t in enumerate(d["t"]):
            while d["t"][j0] < t - 5:
                j0 += 1
            if j > 0 and t - d["t"][j - 1] > 5:  # nothing heard for over 5 s: break the line
                tt.append(float("nan"))
                med.append(float("nan"))
            if j - j0 >= 4:
                tt.append(t)
                med.append(st.median(d["rssi"][j0 : j + 1]))
        ax.plot(tt, med, color=colour, lw=1.2, label=label)
    ax.set_xlabel(f"Time after the scanner start, {t0:%H:%M:%S} (s)")
    ax.set_ylabel("RSSI at the NINA-W156 (dBm)")
    ax.set_ylim(-112, -28)
    ax.set_xlim(0, t_end)
    ax.set_title("LOS walk, 2026-12-09, 0 dBm, 0.2 s interval\n"
                 "Line: 5 s running median, dots: every packet, "
                 "grey: standing at a landmark", fontsize=9)
    ax.legend(fontsize=8, loc="lower left", frameon=False)
    ax.grid(True, color="0.88", lw=0.8)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(HERE / f"{STEM}_time.png", dpi=200)

    # Figure 2: per stop, RSSI and loss against distance (outbound stops only)
    fig, (ax_r, ax_l) = plt.subplots(1, 2, figsize=(9, 3.8))
    for addr, (label, colour, marker) in BOARDS.items():
        out = [s for s in summary[addr] if s[1] < 5]  # outbound stops only, the return stop at 1 m is in the CSV
        for ax, k in ((ax_r, 2), (ax_l, 3)):
            ax.plot([s[0] for s in out], [s[k] for s in out], "-", color=colour, marker=marker, ms=7, lw=2,
                    label=label)
    ax_r.set_ylabel("Mean RSSI of received packets (dBm)")
    ax_l.set_ylabel("Packet loss (%)")
    ax_l.set_ylim(0, 100)
    for ax in (ax_r, ax_l):
        ax.set_xlabel("Distance from the nodes (m)")
        ax.set_xticks([1, 16, 48, 98, 163])
        ax.grid(True, color="0.88", lw=0.8)
        ax.spines[["top", "right"]].set_visible(False)
    ax_l.legend(fontsize=8, loc="upper left", frameon=False)
    fig.tight_layout()
    fig.savefig(HERE / f"{STEM}_stops.png", dpi=200)
    print("Saved", f"{STEM}_time.png", f"{STEM}_stops.png", f"{STEM}_stops.csv")


if __name__ == "__main__":
    main()

# BSN-C23 line-of-sight range (walk test)

Rev A (chip antenna) and rev B (trace IFA) side by side, outdoors, received by a u-blox NINA-W15 while walking
away. First session on 2026-11-20. Second session on 2026-12-09 with three boards at once, including the
BSN-N52-A, and packet loss per stop ([Session 2](#session-2-2026-12-09-three-boards)).

**The thesis uses session 2 only (decision 2026-12-09).** The two sessions are not combined: in session 2 the
boards were mounted lower and the NINA was turned differently relative to the laptop and the walking direction.
Session 1 stays here as a record.

## Session 2 (2026-12-09): three boards

### Result

- **All three boards were received at 163 m**, the end of the field, and the whole way out and back.
- Packet loss and mean RSSI at each stop (outbound, standing still at the landmark):

| Stop | C23-A #3 loss | C23-B #3 loss | N52-A #1 loss | C23-A #3 RSSI | C23-B #3 RSSI | N52-A #1 RSSI |
|---|---|---|---|---|---|---|
| 1 m | 15.2 % | 8.9 % | 17.7 % | -50.8 dBm | -41.8 dBm | -45.4 dBm |
| 16 m | 24.0 % | 18.9 % | 18.8 % | -73.5 dBm | -64.2 dBm | -70.2 dBm |
| 48 m | 22.0 % | 12.8 % | 18.4 % | -84.1 dBm | -74.6 dBm | -81.6 dBm |
| 98 m | 50.2 % | 20.4 % | 66.3 % | -90.4 dBm | -82.0 dBm | -91.4 dBm |
| 163 m | 81.1 % | 58.7 % | 92.2 % | -91.2 dBm | -89.1 dBm | -93.9 dBm |
| 1 m (back) | 16.4 % | 17.2 % | 15.4 % | -55.8 dBm | -46.4 dBm | -52.5 dBm |

- **Up to 48 m the loss stays at the 1 m level** (about 9 to 24 %). That part is the NINA's own loss (see the
  office test below). From 98 m it rises, least on the C23-B.
- **C23-B reads the highest RSSI at every stop**, 8.4 to 9.5 dB over the C23-A out to 98 m. The C23-A and N52-A
  are within about 5 dB of each other. The order is the same as the chamber TRP (B #3 -0.62, A #1 -4.52,
  N52 A #1 -4.85 dBm), but the C23-B lead is about twice the 3.9 dB TRP difference. The walk is one direction
  only and the chamber C23-A board was A #1, not A #3. Not investigated.
- At 163 m the N52-A had a gap of 32 s with nothing received (148 packet ids), the longest in the run. The C23-A
  had 9.2 s, the C23-B 2.8 s.
- Mean RSSI is over the received packets only. At 98 and 163 m most packets are lost, and the lost ones are
  likely the weak ones, so the mean there is biased high. The loss is the better measure at those stops.
- Office test before the walk (same boards next to the NINA, indoors at OJ): about 60 % loss on all three, and
  the same with one board alone. Outdoors at 1 m it was 9 to 18 %. The indoor loss is likely the other BLE
  traffic at OJ reaching the NINA, not investigated.

![RSSI against time](dt_02_C23AB_N52A_0s2_0dBm_time.png)

![Mean RSSI and loss per stop](dt_02_C23AB_N52A_0s2_0dBm_stops.png)

### Setup

| | |
|---|---|
| C23-A | A #3, FC:DE:C5:73:2F:7B, chip antenna, `revA_prebuild/B14_drdy0s2_no_reload_LOG0`. Same board as session 1. RH reads 0 % (known) |
| C23-B | B #3, FC:DE:C5:73:2F:60, printed IFA, two 100 µF caps, J2 rotated 180°. Chamber TRP -0.62 dBm. Not the B #2 of session 1. Rev B app at 0.2 s |
| N52-A | A #1, DF:55:EE:37:04:CD, printed MIFA, `ble_beacon_min` at 0.2 s. Chamber TRP -4.85 dBm |
| TX power | 0 dBm on all three |
| Node placement | on a cardboard box on wooden pallets, about 1 m above the ground (read from the photo, box height known). Order from left to right seen from the receiver: C23-A, C23-B, N52-A. All three with the board normal from the top layer towards the receiver (+Z). The mount was re-staged and photographed afterwards, exactly as on the walk (user) |
| Receiver | NINA-W156 on a development fixture, taped by its USB cable to the laptop so it is not held or covered by the laptop. The laptop was carried by hand, so the NINA's angle changed while walking and its gain towards the nodes was not constant. `bsn_scan_nina.py --live --csv`, live table and landmark marks (9 Dec) |
| Body | walking out: the boards behind the user. At each stop: turned round to face the boards. Walking back: facing the boards |
| Other Bluetooth | the user's phone with Bluetooth on, in a pocket. The 1 m loss outdoors (9-18 %) was well below the office value (about 60 %) |
| Distances | Google Maps measuring tool between landmarks: the start, the end of the parking lot (about 16 m), the start of the grass (about 48 m), level with a building (about 98 m), the end of the field where a road begins (about 163 m) |
| Site | same field and the same path as session 1, more stops. Nothing in the line of sight. Parked cars and small buildings to the side and a few metres behind the boards |
| Weather | wet grass, no wind, very light drizzle |
| Supply | coin cells, the C23-A cell fresh, the other two almost fresh (about 3 V). VDD at the end: C23-A 3.16 V, C23-B 3.04 V, N52-A 2.98 V |
| Temperature | from the nodes, about 15-17 °C at the start (just brought outside) falling to about 9 °C |
| Differences to session 1 | boards at about 1 m instead of about 2 m, NINA turned differently relative to the laptop and the walking direction, the user turned round at each stop |

### Marks and stops

Marks pressed by the user ([`dt_02_..._marks.csv`](dt_02_C23AB_N52A_0s2_0dBm_marks.csv)): 1 at about 1 m, 2 at
16 m, 3 at about 48 m, 4 moving again, 5 at about 98 m, 6 moving again, 7 at about 163 m, 8 walking back steadily,
9 back at about 1 m. Stops used by [`plot_range_dt02.py`](plot_range_dt02.py):

- 1 m: from when the C23-A was first heard (it got its cell after the scanner started) to mark 1, 30.6 s.
- 16 m: 2 s after mark 2 to 30 s after it. No "moving again" mark here. The walk to 48 m (32 m at the measured
  1.2 m/s) took about 27 s of the 64 s between marks 2 and 3, so the first 30 s are taken as standing.
- 48, 98 and 163 m: 2 s after the arrival mark to the "moving again" mark (44, 54 and 101 s).
- 1 m back: 2 s after mark 9 to the end of the log, 35 s.

Walking speed from the marks: 1.18 m/s (48 to 98 m), 1.28 m/s (98 to 163 m), 1.19 m/s back.

**The user turned at the stops (user, 2026-12-09).** At each stop the user turned round from the walking
direction ("rotated so back facing the boards"), and the user gives that as the cause of the RSSI step up at the
start of each stop in the time plot. Back at 1 m the user turned as well, which shows as the sharp drop in RSSI
near the end of the log. Walking out, the boards were behind the user, so the body was between the boards and the NINA. At the stops and
walking back the user faced the boards. The stop values are for the facing orientation.

### Data and processing

- [`dt_02_C23AB_N52A_0s2_0dBm.csv`](dt_02_C23AB_N52A_0s2_0dBm.csv): 13:50:34 to 14:01:05, 5,317 rows, one per new
  packet id. Same columns as session 1, times in ms.
- [`dt_02_C23AB_N52A_0s2_0dBm_stops.csv`](dt_02_C23AB_N52A_0s2_0dBm_stops.csv): the numbers of the table above,
  with RSSI min and max and the longest gap per stop.
- Loss = missing ids over ids sent, from the gaps in the 8-bit packet id between the first and the last packet
  received in the stop. No id went backwards in the run.
- **The C23 boards do not send at a fixed interval.** Mean time per packet id over the run: C23-B #3 194 ms,
  C23-A #3 213 ms, N52-A #1 217 ms, while the median time between consecutive ids is 223-224 ms on all three.
  On the C23 boards some ids follow about 110 ms after the last one. Cause not investigated. It does not affect
  the loss above (counted from ids), but a loss from the stop length and a fixed interval would be wrong.

### Limits of this run

- One pass, one orientation, one board of each variant.
- The user's body was between the boards and the NINA while walking out and not at the stops (see Marks and
  stops), so walking readings and stop readings are not directly comparable. The NINA's angle also changed while
  walking (laptop carried by hand).
- The range limit was not reached for any board. 163 m was the end of the field.
- Part of the loss is the receiver's own (the 1 m value), and how much of it depends on the BLE traffic around
  it.
- Distances from landmarks, about 3 m (user's estimate for session 1).

## Result (2026-11-20)

- **Both boards were received the whole way out to 163 m and while standing there.** Every 10 s slot of the
  log has a reading from both boards, from the start to the end of the run. The lowest logged RSSI is -96 dBm on
  both boards.
- **Around 30 m** (the points at about 23 m and 34 m): rev A -79 and -82 dBm, rev B -69 and -71 dBm. That is
  15 to 25 dB above the weakest readings that were still received at 163 m.
- Standing at 163 m for about 2 min 10 s: rev A -82 to -96 dBm, rev B -81 to -96 dBm.
- Rev B reads higher than rev A on most points up to about 110 m, by up to about 15 dB, and the two are close
  beyond that. With one reading per board every 10 s and a spread of 5 to 10 dB between neighbouring points, this
  is not a measured antenna difference. Cause of the spread not investigated (multipath and the ground
  reflection are likely candidates).
- The log does not give a packet error rate, see [Limits](#limits-of-this-run).

![RSSI against distance and time](dt_01_C23-AvB_5s_0s2_0dBm.png)

## Setup

| | |
|---|---|
| Rev A | A #3, FC:DE:C5:73:2F:7B, chip antenna, L 4.3 nH and C 2.1 pF by the user's memory (2.0 pF if this is the board that had no matching parts at first). Firmware `B10`. RH reads 0 % on this board (see `hardware/C23/README.md`) |
| Rev B | B #2, FC:DE:C5:73:2F:5A, trace IFA, L2 1.6 nH, L3 6.8 nH, pi network refitted 2026-11-19 |
| TX power | 0 dBm on both |
| Advert rate | about 4.7 adverts per second on both (packet counter about +47 per 10 s), so the 0.2 s interval |
| Node placement | both about 2 m above ground, Z axis pointing at the receiver (the direction of highest measured gain) |
| Receiver | NINA-W15 module, carried by hand at about chest height, Z axis pointing at the nodes, `bsn_scan_nina.py --csv` on the laptop. Moved up and down while standing at the end point |
| Site | relatively flat field, wet grass, some trees along the sides |
| Distance | 163 m to a known landmark, from a compass app screen recording |
| Timing | scanner and screen recording started together. Walking from 1:30 to 4:00 into the recording (163 m in 2.5 min) |
| Weather | node temperature 10.1 °C falling to 5.8 °C during the run (from the nodes) |
| Supply | CR2032 on both boards. VDD reported 2.98 V (B #2) and 2.91 V (A #3), flat over the run. One B #2 reading at 15:31:05 shows 2.887 V |

## Data and processing

- [`dt_01_C23-AvB_5s_0s2_0dBm.csv`](dt_01_C23-AvB_5s_0s2_0dBm.csv): 15:29:57 to 15:36:11, 38 rows per board.
  Columns (no header): time, address, RSSI (dBm), packet id, temperature (°C), RH (%), VDD (V), battery (%).
- [`plot_range.py`](plot_range.py) makes the figure. Distance is not logged per point. It is computed as a
  constant walking speed (163 m / 150 s, about 1.09 m/s) between 90 s and 240 s after the first CSV row.
  Readings before the walk are drawn at 0 m and readings after it at 163 m, as hollow markers.
- The scanner start time is not in the log. The first CSV row (15:29:57) is used as time zero. The scanner
  started at most a few seconds earlier, so the distance axis can be off by a few metres. With the walking speed
  not being constant on top of that, the distances are good to roughly ±10 m, not better. The RSSI starts to fall
  in the first readings after the assumed walk start, which agrees with the timing.

## Limits of this run

- **No packet error rate.** The scanner logged one advert per board about every 10 s while the boards sent about
  47 in that time. So the log shows the link was there in every 10 s slot, not how many adverts were lost. Cause found
  on 2026-11-20: the scanner used discovery type 1 (`AT+UBTD=1`), which on NINA-W15 firmware 4.2.0 reports a
  device once per discovery window. Type 4 reports every advert and the scanner now uses it. With type 4, a node
  near the NINA at home (42 BLE devices in range) still showed 13 to 18 % of packet ids missing in 40 s runs, at
  both 115200 and 921600 baud. So the receiver itself misses adverts, and a rerun needs a close-range reference
  for this loss. Where it comes from (scan duty cycle of the module, busy channel, the node) is not
  investigated.
- One pass, one orientation, one board of each revision.
- The planned rev A board was A #1. A #3 was used, with the same match parts by the user's memory (see Setup).
- The range limit was not reached. 163 m was the end of the field, not the point where the link dropped.
- At 163 m the receiver was moved up and down, so the readings after the walk are not at one fixed height.

## Open with the user

- Photos of the setup and the screen recording exist, not added yet.
- A rerun with a scanner that logs every advert, to get a packet error rate against distance.

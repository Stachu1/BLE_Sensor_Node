# Long run: nodes left on in the flat until January

The nodes from the soak (`SOAK.md`, started 2026-11-20) were left running on their own cells, together with one
N52 board. Nobody touches them until the check on 2027-01-01 (on the return from the Christmas break).

**Pass criterion (T7, changed 2026-12-05):** every node still advertises after about a month of being left on, and
its supply voltage has not dropped much. A reset on the way is not a fail, the node only has to keep working.

## Reset check on the soak log (20 to 23 Nov)

`soak_2026-11-20.csv`, all eight nodes, about 61 h each (60.3 h for B #3, B #6 and B #8, cut at 22:00 on 20 Nov
after their reflash). A reset restarts the 8-bit packet id at 0, so a reading whose id step does not match the
time since the last reading (at the measured 5.00 s per id) is a reset candidate.

- **No reset candidate on any node.** No gap of 256 ids or more either, so no outage long enough to hide one.
- Not checked: a reset during a single lost advert that happens to land on the expected id. Unlikely, not ruled
  out.

## Readings on 2026-12-05, 22:40

Laptop Bluetooth with `firmware/C23/tools/bsn_scan.py`, 90 s, so only one to four readings per node. Six nodes
heard, as expected. VDD is the node's own reading of its supply in the BTHome payload.

| Board | Address | Started | Place (20 Nov) | VDD end of soak, 23 Nov 10:16 | VDD 5 Dec 22:40 | RSSI | Temperature |
|---|---|---|---|---|---|---|---|
| C23 A #1 | FC:DE:C5:73:2F:4E | 20 Nov | living room, right window | 3.020 V | 3.020 V | -71 dBm | 20.6 °C |
| C23 A #2 | FC:DE:C5:73:2F:77 | 20 Nov | bedroom, window next to the bed | 3.059 V | 3.035 V | -53 dBm | 23.3 °C |
| C23 B #6 | FC:DE:C5:73:2F:82 | 20 Nov (soak build from 21:58) | bedroom, window next to the desks | 3.035 V | 3.035 V | -49 dBm | 22.8 °C |
| C23 B #8 | FC:DE:C5:73:2F:5B | 20 Nov (soak build from 21:58) | kitchen shelves | 3.148 V | 3.059 V | -66 dBm | 21.6 °C |
| C23 B #9 | FC:DE:C5:73:2F:65 | 20 Nov | bathroom | 3.059 V | 3.012 V | -82 dBm | 17.1 °C |
| N52 A #5 | CD:7C:8D:C8:9F:C8 | after 27 Nov (assembled), before 1 Dec | not recorded | not in the soak | 3.006 to 3.015 V | -79 dBm | 19.8 °C |

- The "Started" dates are from the user: the C23 nodes since the soak day, all of them before 1 Dec. The 8-bit
  packet id cannot show whether a node ran without a break since then.
- Most C23 VDD readings sit about 23 mV apart (3.012, 3.035, 3.059, 3.082, 3.129 V), so the node's own VDD reading
  likely moves in steps of about 23 mV (not checked). This only matters when one board is compared with itself over
  time: a change of one step on the same board is not a real drop. The boards are not compared with each other,
  their cells were not new and they were not started at the same time. B #8 dropped 89 mV and
  B #9 47 mV since 23 Nov, at about the same temperature as then. A #1 and B #6 show no change, A #2 24 mV.
- Not heard on 5 Dec: B #1, B #2 and B #3 (B #3 ran on an AA pack, not part of the battery soak). Not in the flat
  or switched off, the user to confirm.
- N52 A #5 was flashed with `ble_beacon_min` at 5 s at bring-up (27 Nov), not checked since. At bring-up its VDD
  read 3009 mV.

## Check on 2027-01-01

Scan for the six nodes above (the same script, a few minutes for more readings per node), note VDD and
temperature in a new table here. Pass: all six still advertise. Compare VDD with the 5 Dec column, at a similar
room temperature if possible (cell voltage falls when cold).

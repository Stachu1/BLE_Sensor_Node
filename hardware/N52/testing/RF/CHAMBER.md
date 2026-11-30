# BSN-N52 in the antenna chamber (2026-11-30)

Second chamber session at SDU, the same setup as the C23 session of 19 Nov (`hardware/C23/testing/rev_B/RF/CHAMBER.md`).
Measurement distance 3 m (lab).

## Boards

| Board | FICR device ID | Firmware |
|---|---|---|
| A #1 | `82bf85646c20248b` | `hwtest CARRIER=1`, reflashed at SDU on 30 Nov with the HFXO fix below. After the session back on `ble_beacon_min DRDY=4` (30 Nov) |
| A #2 | `6023d594055cb484` | `hwtest CARRIER=1`, reflashed at SDU on 30 Nov with the HFXO fix below |

Tone at 2440.25 MHz (all-ones GFSK packet, carrier plus the +250 kHz deviation), 0 dBm, CR1632.

## Carrier frequency fault and fix

- Seen in the chamber: the tone started near 2440 MHz and within seconds dropped to about 2.11 GHz.
- Cause: the board has no 32 kHz crystal, so Zephyr calibrates the LFRC every few seconds. The calibration starts
  the HFXO and stops it again when done unless a driver user still holds it. The carrier code started the HFXO with
  a direct `TASKS_HFCLKSTART`, which is not a user, so the HFXO stopped after the first calibration and the radio
  PLL ran from HFINT.
- The 26 Nov bench check only looked at the supply current (4.8 mA), not the frequency, so it did not show.
- Fix: `hwtest_carrier()` in `firmware/N52/hwtest/src/tests.c` requests the HFXO with
  `z_nrf_clock_bt_ctlr_hf_request()` (a permanent hold) and waits for HFCLKSTAT to show the crystal running.
- Check on A #1 after the reflash: HFCLKSTAT read `0x00010001` (Xtal, running) twelve times over 30 s.
- Confirmed in the chamber on 30 Nov: with the fixed build A #1 holds its frequency. A #1 is the board measured.
- Results measured before the fix on either board are not valid.

## Runs

- A #1: carrier read by the lab before the run **2440.262 MHz**, about +12 kHz (+5 ppm) from the expected
  2440.25 MHz. Read by hand, the RBW of the reading is not noted. Inside the BLE +/-50 ppm limit.
- Cell voltage not logged (the user's call). The cell is checked at the end of the run to make sure it did not die
  mid run.
- Orientation: taped the same way as the 19 Nov boards. Assumed KiCad X towards the receiving antenna, Z up, KiCad
  Y flipped. **Not confirmed with the lab**, see the axes item in the C23 `CHAMBER.md`.
- A #2: reflashed with the fixed build at SDU on 30 Nov (ID read first). HFXO running on 5 reads over 12 s after the
  test sequence. VDD from the J-Link VTref: 2.79 V before the flash, 2.73 V during it, 2.81 V with the carrier on
  (CR1632).
- A #2: carrier read by the lab before the run **2440.255 MHz**, about +5 kHz (+2 ppm) from the expected
  2440.25 MHz. Read by hand, RBW not noted.

## Files

Copied from the lab stick (`D:/3D radiation patterns`) and renamed. The originals stay on the stick.

| File | Board | Run | Measured at | Use |
|---|---|---|---|---|
| `chamber_2026-11-30/ch_01_A1_2440-7320-12200MHz.pdf` | A #1 | 09:53-10:19 | 2440 / 7320 / 12200 MHz | Result |
| `chamber_2026-11-30/ch_02_A1_4880MHz.pdf`, `ch_03_A1_9760MHz.pdf` | A #1 | same run | 4880 / 9760 MHz | Harmonics |
| `chamber_2026-11-30/ch_04_A2_2440-7320-12200MHz.pdf` | A #2 | 10:31-10:56 | 2440 / 7320 / 12200 MHz | Result |
| `chamber_2026-11-30/ch_05_A2_4880MHz.pdf`, `ch_06_A2_9760MHz.pdf` | A #2 | same run | 4880 / 9760 MHz | Harmonics |
| `chamber_2026-11-30/sweep_01_A1_cw2440_0dBm_2-18GHz_rbw10k` (`.DAT`, `.csv`) | A #1 | 10:51 (receiver clock) | 2-18 GHz, RBW 10 kHz | Harmonic search |
| `chamber_2026-11-30/sweep_02_A1_cw2440_0dBm_2-18GHz_rbw1k` (`.DAT`, `.csv`) | A #1 | 10:55 (receiver clock) | 2-18 GHz, RBW 1 kHz | Harmonic search |

- The lab software named the reports `BSN-N52_1_A` and `BSN-N52_2_A`, taken as A #1 and A #2 in the order measured.
- The two sweeps are on A #1. The boards were mixed up during the session. The user told it was the board still on
  the J-Link afterwards, and its FICR ID read `82bf85646c20248b` (A #1). The sweep times overlap the A #2 3D run,
  as the 19 Nov sweeps overlapped the B #9 run, so the receiver clock and the report times do not agree. Carrier peak 87.7 dBuV/m in both sweeps.
- Harmonic search: the carrier (87.7 dBuV/m) is the only peak in both sweeps. Highest point within 30 MHz of H2 to
  H5 in the 1 kHz sweep: 45.9 / 45.4 / 49.3 / 50.0 dBuV/m, the same as the floor around them (median 48.7 dBuV/m,
  rising towards 18 GHz with the antenna factor). No harmonic detected, each at least about 38 dB below the carrier
  in the direction of the sweep.
- The 19 Nov sweeps had 5001 points over 11 GHz (2.2 MHz per point). These have 691 points over 16 GHz.

## Results at 2440 MHz (from the reports)

| Board | TRP | Peak EIRP | Directivity |
|---|---|---|---|
| A #1 | -4.85 dBm | -2.00 dBm | 2.85 dBi |
| A #2 | -4.04 dBm | -1.50 dBm | 2.54 dBi |

Extracted with `hardware/C23/testing/rev_B/RF/chamber_extract.py` (`python chamber_extract.py 2026-11-30`):
`chamber_2026-11-30_pattern.csv` (one row per board, frequency, azimuth and elevation, total EIRP in dBm, 19 × 10
points in 20° steps), `chamber_2026-11-30_summary.csv` (the report summary of each run, plus the grid check) and
`chamber_2026-11-30.json` (the same, with the pattern as a 2D array per measurement), all next to this file.
Grid TRP -4.82 / -4.07 dBm against the report -4.85 / -4.04 dBm (A #1 / A #2), peak EIRP the same in both.
Axes as assumed for the C23, not confirmed with the lab.

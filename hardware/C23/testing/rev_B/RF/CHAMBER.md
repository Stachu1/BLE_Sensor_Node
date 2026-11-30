# Radiated measurements in the antenna chamber (2026-11-19)

3D radiation pattern, total radiated power (TRP) and peak EIRP of BSN-C23-B and BSN-C23-A, plus the 2nd to 5th
harmonic, measured in the antenna chamber at SDU with the lab's automated antenna measurement software. The
results are calibrated by the lab for the chamber (receive antenna, cables and receiver), so the levels in the
reports are EIRP and TRP directly.

## Setup

- Each board ran `cwtest` (unmodulated carrier, 2440 MHz, 0 dBm setting) on its own CR2032 in the on-board
  holder. No cable to the board.
- Board taped to the positioner. One point every 20° in azimuth and elevation, both polarisations, combined by
  the software. RBW 1 MHz.
- Receiver R&S ESR-26, receive antenna R&S HF907 (transducer `HF907.tdf`). Measurement distance 3 m (lab, 30 Nov).
- Rev B was flashed from `main`, rev A from the tag `fw/BSN-C23-A` (rev A pin set).

## Files

Renamed from the names the lab software gave them. The software labelled every rev B report "BSN-C23-B_2",
including the B #9 run, so the board is taken from the run times. Numbered in the order they were taken.

| File | Board | Run | Measured at | Use |
|---|---|---|---|---|
| `chamber_2026-11-19/ch_01_B2_2400-7200-12000MHz_wrong-freq.pdf` | B #2, pi network fitted | 11:57-12:25 | 2400 / 7200 / 12000 MHz | None, 40 MHz off the carrier |
| `chamber_2026-11-19/ch_02_B2_4800MHz_wrong-freq.pdf`, `ch_03_B2_9600MHz_wrong-freq.pdf` | B #2 | same run | 4800 / 9600 MHz | None |
| [`../../rev_A/RF/chamber_2026-11-19/ch_01_A1_2440-7320-12200MHz.pdf`](../../rev_A/RF/chamber_2026-11-19/) | A #1 | 13:00-13:24 | 2440 / 7320 / 12200 MHz | Rev A result |
| `../../rev_A/RF/chamber_2026-11-19/ch_02_A1_4880MHz.pdf`, `ch_03_A1_9760MHz.pdf` | A #1 | same run | 4880 / 9760 MHz | Rev A harmonics |
| `chamber_2026-11-19/ch_04_B2_no-pi_2400-7200-12000MHz_wrong-freq.pdf` | B #2, pi network removed | 13:39-14:03 | 2400 / 7200 / 12000 MHz | None, 40 MHz off the carrier |
| `chamber_2026-11-19/sweep_01_B9_cw2440_0dBm_2-13GHz_rbw10k` (`.DAT`, `.csv`) | B #9 | 14:23 | 2-13 GHz, RBW 10 kHz | Harmonic search |
| `chamber_2026-11-19/sweep_02_B9_cw2440_0dBm_2-13GHz_rbw1k` (`.DAT`, `.csv`) | B #9 | 14:25 | 2-13 GHz, RBW 1 kHz | Harmonic search |
| `chamber_2026-11-19/ch_05_B9_2440-7320-12200MHz.pdf` | B #9, pi network fitted | 14:13-14:37 | 2440 / 7320 / 12200 MHz | Rev B result |
| `chamber_2026-11-19/ch_06_B9_4880MHz.pdf`, `ch_07_B9_9760MHz.pdf` | B #9 | same run | 4880 / 9760 MHz | Rev B harmonics |

The `.DAT` files are the receiver's own export. The `.csv` files hold the same points in the layout of the VNA
files (`!` header lines with the settings, then `Freq(Hz),Level(dBuV/m)`).

### Extracted data

`chamber_extract.py` reads all ten reports (rev A and rev B) by word position and writes:

- `chamber_2026-11-19_pattern.csv`: one row per report, frequency, azimuth and elevation (19 × 10 points, 20° steps,
  azimuth 360 repeats 0), total EIRP in dBm (both polarisations combined), with board, run and a `valid` flag (False
  for the B #2 runs at the wrong frequency).
- `chamber_2026-11-19_summary.csv`: the "OTA Evaluation Results" of each report (TRP, directivity, peak/min/average
  EIRP, beamwidths, boresight, cal data, run times). The 4880 / 9760 MHz files have no summary page, only the table.
- `chamber_2026-11-19.json`: the same, nested, with the pattern as a 2D array per measurement.

Check columns: `grid_avg_dBm` (linear mean of the 190 points) equals the report's "Average Power". `grid_trp_sin_dBm`
(sin θ solid-angle sum of the 20° table) equals the report TRP for the flat noise-floor patterns, but reads 0.12 dB
low for B #9 and 0.55 dB low for A #1 at 2440 MHz. The lab software integrates differently (probably per polarisation
on its own data), so the report TRP stays the reference.

The first B #2 run was set up at 2400 MHz while the board transmitted at 2440 MHz. Its harmonic results led to
removing the pi network from B #2, and it was measured again, still at 2400 MHz. The error was then found and B #9 (as
built, with the pi network) was measured at 2440 MHz. The two B #2 runs show only the noise floor (TRP about
-31.8 dBm at 2400 MHz, flat over all directions) and give no result for the pi network.

## Results at 2440 MHz

| Board | TRP | Peak EIRP | Directivity | Min. EIRP |
|---|---|---|---|---|
| B #9 (printed IFA) | **-0.74 dBm** | **+1.54 dBm** | 2.27 dBi | -5.04 dBm |
| A #1 (chip antenna) | **-4.52 dBm** | **-0.23 dBm** | 4.28 dBi | -12.08 dBm |

- Rev B radiates 3.8 dB more in total than rev A at the same 0 dBm setting, and its pattern is more even (6.6 dB
  between the strongest and the weakest direction, against 11.9 dB for rev A).
- The "Total Efficiency" in the reports is the TRP relative to an assumed 0 dBm input (84 % for B #9, 35 % for
  A #1). It is not the antenna efficiency, because the power delivered to the antenna was not 0 dBm.
- The TRP of B #9 (-0.74 dBm) is higher than the conducted power measured at J2 on B #3 on 2026-11-17 (-3.9 dBm
  at the 0 dBm setting, corrected for the probe loss, see [`SPECTRUM.md`](SPECTRUM.md)). A TRP above the
  conducted power is not physically possible for the same board and supply, so at least one of the two values is
  off, or the boards differ. Not investigated. Different boards (B #3 and B #9), the switch in J2 and the probe,
  and the chamber calibration are the candidates.

## Harmonics

- In the 3D runs every harmonic reads the same in all directions (within about 0.3 dB, directivity about
  0.15 dBi). That is the noise floor of the setup, not a signal. The floor in TRP terms is about -21 dBm at
  4880 MHz, -19.4 dBm at 7320 MHz, -13.7 dBm at 9760 MHz and -12.2 dBm at 12200 MHz, the same for A #1 and B #9.
  This floor is above the emission limits, so the 3D runs alone cannot show a margin to them.
- The two 2-13 GHz sweeps on B #9 (max hold, max-peak detector) have a lower floor. The carrier reads
  91.7 dBuV/m (1 kHz RBW). At 4880 / 7320 / 9760 / 12200 MHz no point rises more than 1.5 dB above the local
  noise (44.3 / 44.4 / 46.9 / 48.3 dBuV/m). No harmonic is detected, and each is at least about 42 dB below the
  carrier in the direction of the sweep.
- Converting the sweeps to EIRP needs the measurement distance, which is not in the files. Which direction the
  board faced during the sweeps is not recorded.

## Second session, 2026-11-30: B #3

Same chamber, same software, measurement distance 3 m. B #3 on `cwtest` 2440 MHz 0 dBm, on its own CR2032 through
the J1 jumper, two 100 µF caps fitted, J2 rotated to the PA side, no probe. The N52 runs of the same session are in
`hardware/N52/testing/RF/CHAMBER.md`.

| File | Board | Run | Measured at | Use |
|---|---|---|---|---|
| `chamber_2026-11-30/ch_01_B3_2440-7320-12200MHz.pdf` | B #3 | 09:21-09:44 | 2440 / 7320 / 12200 MHz | Result |
| `chamber_2026-11-30/ch_02_B3_4880MHz.pdf` | B #3 | same run | 4880 MHz | Harmonics. Lab name `BSN-C23_3_A` is a typo (user, 30 Nov), it was saved between the two other B #3 files |
| `chamber_2026-11-30/ch_03_B3_9760MHz.pdf` | B #3 | same run | 9760 MHz | Harmonics |

At 2440 MHz: **TRP -0.62 dBm**, peak EIRP +2.36 dBm, directivity 2.98 dBi. B #9 on 19 Nov: TRP -0.74 dBm, peak EIRP
+1.54 dBm, directivity 2.27 dBi. The two boards agree on TRP within 0.12 dB. By the test set up on 24 Nov this
points to the conducted measurement at J2 (-3.9 dBm on B #3), not to board spread, as the cause of the gap.
Extracted with `chamber_extract.py` (now handles both sessions, `python chamber_extract.py 2026-11-30` for this one):
`chamber_2026-11-30_pattern.csv`, `chamber_2026-11-30_summary.csv` and `chamber_2026-11-30.json` next to this file,
same layout as the 19 Nov files (19 × 10 points, 20° steps, total EIRP in dBm). Grid TRP -0.52 dBm against the
report -0.62 dBm, peak EIRP the same in both.

## Open

- Chamber axes (user, 2026-11-24): X towards the receiving antenna (board X as in KiCad), Y to the left seen from
  the board, Z up. Right-handed, the usual convention for antenna measurements. Chamber Y is the opposite sign of
  KiCad Y (KiCad's Y points down on screen). Keep this in mind when comparing with the simulated pattern.
  **Assumption, not confirmed (30 Nov):** neither the user nor the lab could say for sure that phi = 0 points
  KiCad +X at the receiving antenna, or which way phi turns. TRP and peak EIRP do not depend on it, only the
  comparison of the pattern with the simulation does.
- [ ] Measurement distance and board direction for the two sweeps (ask the lab on the second session), to turn the sweep floor into an
      EIRP limit for H2 to H5. **Distance 3 m** (lab, 30 Nov, chamber measurement distance). Board direction for the
      sweeps still open.
- [x] Why the B #9 TRP is above the conducted power at J2 on B #3. Settled with the supervisor 2026-11-24: the
      chamber is the reference (calibrated). Possible causes of the gap, the author's and agreed as likely by the
      supervisor, not investigated: different boards
      (assembly, part tolerances), and J2 not being a true 50 Ω point, so the PA output may be better matched to the
      antenna than to the analyser input.
- [x] Harmonics in the 3D runs: the 2400 MHz runs on B #2 read about the same at the harmonic frequencies as the
      2440 MHz run, which supports that the readings are the chamber floor (2026-11-24).
- [ ] Compare the B #9 pattern with the simulated pattern (`../../RF/antenna_C23-B/data/pattern_2440MHz_matched.csv`).
- [ ] Pi network effect on the radiated harmonics: not measured (both B #2 runs at the wrong frequency).

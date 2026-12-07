# BSN-N52-A current measurements

Average current at the 5 s DRDY interval (T1) on `BSN-N52-A`. Moved here from the AirTag bring-up notes
(2026-11-23). Firmware: [`firmware/N52`](../../../../firmware/N52).

## Session 2026-11-23, A #3

A #3 (BLE address `DB:1C:AA:DB:F2:9D`), 0 dBm, HDC2010 in auto mode at 0.2 Hz (one advert per DRDY, nominal 5 s).

- **Meter:** bench DMM, 100 PLC, autozero on, **10 mA range**.
- **Supply:** board powered from the bench supply (voltage not recorded), J-Link unplugged, board power-cycled
  after flashing. After any SWD access the nRF52 only emulates System OFF and draws more, so the power cycle is
  needed.
- At the time the firmware advertised the name `BSN-52`. It is now `BSN-N52`, one byte longer, which adds about
  8 µs of air time per channel. That is negligible here.

| # | Firmware | Mean | σ | n | SEM |
|---|---|---|---|---|---|
| N1 | `ble_sensor` (Zephyr + BLE controller, System ON idle between adverts) | 12.765 µA | 3.3 µA | 150 | 0.27 µA |
| N2 | `ble_beacon_min` (bare metal, System OFF between adverts) | **1.706 µA** | 1.985 µA | 685 | 0.076 µA |

- **`ble_beacon_min` is 7.5 times lower than `ble_sensor`.** With Zephyr the SoC stays in System ON idle: the
  BLE controller keeps the LFRC and RTC running and wakes the HFXO every 4 s for the RC calibration. The bare-metal
  build has no timebase at all. The HDC2010's DRDY interrupt is the only wake source, and each wake is a reset out
  of System OFF.
- **Against `BSN-C23-B` at the same 5 s interval:** 4.357 ± 0.141 µA (B #1) and 4.391 ± 0.149 µA (B #2), see
  [`../../../C23/testing/rev_B/Power/POWER_MEASUREMENTS.md`](../../../C23/testing/rev_B/Power/POWER_MEASUREMENTS.md).
  N2 is about **2.5 times lower**.
- The large σ is the 5 s burst pattern seen through 100 PLC windows (a window either holds an advert or not), the
  same effect as on the C23.

### Caveats

- **Single reading on the 10 mA range.** The DMM's offset error on that range is of the order of the result, so
  the absolute value needs a check on a lower range (the C23 floor was read on 1 mA) or with a PPK2.
- The DRDY period of A #3 was not measured. On the C23 soak nodes the HDC2010 timer gave 4.81 to 5.34 s (about
  ±5 %), so the average current at exactly 5 s can differ by the same amount.
- One board only. No floor reading (System OFF without wakes) and no charge per event yet, so there is no model
  to compare against as on the C23.
- The two variants are not the same comparison as N54 against C23 on rev A. The N52 build has no BLE stack, no
  connections and no advertising delay (the timing comes only from the HDC2010). The C23 runs the full TI stack.

### Rough battery life, before derating

Nominal capacities, no self-discharge, no pulse or temperature derating:

| | Average | Cell | Life |
|---|---|---|---|
| `BSN-N52-A`, `ble_beacon_min` | 1.706 µA | CR1632, about 130 mAh | about 8.7 years |
| `BSN-C23-B` | 4.37 µA | CR2032, about 225 mAh | about 5.9 years |

At these currents self-discharge (about 1 % a year) and the cell's shelf life matter as much as the load, so
these numbers are an upper bound, not a projection.

## Session 2026-11-25, A #3: floor, charge per event, 5 s repeat

Same board (device ID `47a70671fbe71ff6`), `ble_beacon_min`, 0 dBm, bench supply at 3.005 V, J-Link unplugged
and the board power-cycled after every flash. Meter: same DMM, 100 PLC, autozero on. Board identity read over SWD
before each flash.

| # | Build | Range | Mean | σ | n | SEM | Event period |
|---|---|---|---|---|---|---|---|
| N3 (N-T1b) | `make DRDY=0` (one advert at power-up, then System OFF for good) | 100 µA | **0.323 µA** | 0.026 µA | 352 | 0.001 µA | – |
| N4 (N-T1d) | `make DRDY=7` (0.2 s) | 10 mA | **40.95 µA** | 3.64 µA | 270 | 0.22 µA | 210.9 ± 0.6 ms |
| N5 (N2 repeat) | `make DRDY=4` (5 s) | 10 mA | **1.771 µA** | 2.027 µA | 1525 | 0.052 µA | 5.268 ± 0.006 s |

- **Periods** from the packet id against time on the NINA (`bsn_scan_nina.py --mac DB:1C:AA:DB:F2:9D`), id
  unwrapped (8 bits), least-squares fit, error from the 1 s timestamps over the span:
  [`a3_drdy7.csv`](a3_drdy7.csv) (360 s, 1705 ids, 556 received) and [`a3_drdy4.csv`](a3_drdy4.csv) (880 s, 168
  ids, 62 received). Both periods are about 5.4 % longer than nominal, so the HDC2010 timer on this board runs
  slow by about the same factor at both rates.
- **Charge per event:** Q = (N4 − N3) × 0.2109 s = **8.57 ± 0.05 µC**. C23-B: 21.3 µC (B #1), so about 2.5 times
  less per event.
- **Model at the measured 5.268 s:** 0.323 + 8.57 / 5.268 = **1.950 µA**. At exactly 5 s: 2.037 µA.
- **N5 is 9 % below the model** (1.771 against 1.950 µA, about 3.4 SEM). The C23-B also measured 5 to 11 % below
  its model with the same method. Cause not investigated. Candidates: the charge per event is not the same at
  0.2 s and at 5 s, or the 10 mA range offset (N4 and N5 are both on it, the floor is not).
- **N5 agrees with N2** (1.771 ± 0.052 against 1.706 ± 0.076 µA, within 1σ of the combined error). The 23 Nov
  reading stands, now with the period known.
- The NINA received only 33 % (0.2 s) and 37 % (5 s) of the ids. That does not affect the period fit. The C23
  nodes near the module lost 13 to 18 %. Cause not investigated.

## Session 2026-11-26, A #3: supply current and VDD sag with a series resistor

Raw captures in [`vdd_sag_2026-11-26/`](vdd_sag_2026-11-26/). Measured together with the C23 rev B boards, script
and plots in
[`hardware/C23/testing/rev_B/Power/VDD_SAG.md`](../../../C23/testing/rev_B/Power/VDD_SAG.md). Bench supply through
22.41 Ω, `ble_beacon_min DRDY=4`, 5 captures per point:

| Supply | Peak current | Charge per event | Energy | Event length |
|---|---|---|---|---|
| 3.004 V | 4.91 mA | 8.43 µC | 24.7 µJ | 2.49 ms |
| 2.404 V | 5.82 mA | 9.92 µC | 23.0 µJ | 2.68 ms |
| 2.004 V | 6.71 mA | 11.62 µC | 22.2 µJ | 2.88 ms |

8.43 µC at 3.0 V agrees with the 8.57 µC from the 2026-11-25 meter run. VDD dip at 2.0 V supply 152 mV, lowest
VDD 1.847 V.

## Session 2026-12-07, A #3: floor at low supply voltage (T2)

Same board (device ID `47a70671fbe71ff6`, read over SWD before the flash), `ble_beacon_min DRDY=0`, J-Link
unplugged and the board power-cycled before the reading. Supply wired to the C2 pads.

- **Meter:** Keysight 34465A, 100 PLC, **autozero off** (not noticed until the end of the session), 100 µA range
  for the floor, 10 mA range for the 5 s runs. Supply voltage read with the same meter.
- **Supply:** GW Instek GPD-3303S.

| # | Build | Supply (mean / σ / n) | Range | Mean | σ | n | SEM |
|---|---|---|---|---|---|---|---|
| N6 | `make DRDY=0` | 2.400821 V / 33 µV / 58 | 100 µA | **0.308 µA** (308.443 nA) | 3.949 nA | 630 | 0.16 nA |
| N7 | `make DRDY=0` | 2.000793 V / 14 µV / 47 | 100 µA | **0.302 µA** (302.158 nA) | 7.226 nA | 715 | 0.27 nA |
| N8 | `make DRDY=0` | 3.000967 V / 14 µV / 51 | 100 µA | **0.320 µA** (319.535 nA) | 6.108 nA | 405 | 0.30 nA |

Order of the runs: 2.4 V, 2.0 V, then 3.0 V, all after one power cycle.

- **The floor falls with the supply voltage**, all three on the same meter: 0.320 µA at 3.0 V, 0.308 µA at 2.4 V
  (-3.5 %), 0.302 µA at 2.0 V (-5.4 %). The rev A trend (+11 % at 2.4 V, +20 % at 2.0 V) does not hold on this
  board. Cause not investigated.
- **N8 agrees with N3** (0.320 against 0.323 µA on 2026-11-25, -1.1 %), so the 25 Nov reading stands.

5 s average, `make DRDY=4`, J-Link unplugged and the board power-cycled after the flash, 10 mA range with
autozero off:

| # | Build | Supply (mean / σ / n) | Range | Mean | σ | n | SEM |
|---|---|---|---|---|---|---|---|
| N9 | `make DRDY=4` | 3.001522 V / 20 µV / 60 | 10 mA | **1.655 µA** | 2.099 µA | 406 | 0.104 µA |
| N10 | `make DRDY=4` | 2.40067 V / 28 µV / 67 | 10 mA | **2.176 µA** | 2.409 µA | 425 | 0.117 µA |
| N11 | `make DRDY=4` | 2.000643 V / 27 µV / 57 | 10 mA | **2.131 µA** | 2.742 µA | 976 | 0.088 µA |
| N12 | `make DRDY=4` | 2.80472 V / 62 µV / 54 | 10 mA | **2.286 µA** | 2.182 µA | 430 | 0.105 µA |
| N13 | `make DRDY=4` (repeat of N9) | 3.00052 V / – / – | 10 mA | **2.439 µA** | 2.097 µA | 543 | 0.090 µA |

- **N13 does not agree with N9:** 2.439 against 1.655 µA at 3.0 V, same board, build, meter and range, the same
  afternoon. That is 47 % and 5.7 combined SEM. The SEM does not cover the run-to-run spread of the 5 s readings.
  Cause not investigated (see the note after the model table).

- **N9 agrees with N5** (1.655 against 1.771 µA on 2026-11-25, -6.5 %, 1.0 combined SEM).
- **N10 is 31 % above N9** (2.176 against 1.655 µA, 3.3 combined SEM). **N11 agrees with N10** (2.131 against
  2.176 µA, 0.3 combined SEM), 29 % above N9.
- **Against the model** (today's floor plus the T3 scope charge of 2026-11-26 over the 5.268 s period, measured at
  3.0 V and 2.0 V, below):

  | Supply | Measured | Model | Measured / model | Charge per event from the meter | Scope (T3) |
  |---|---|---|---|---|---|
  | 3.0 V | 1.655 µA | 1.920 µA | -14 % | 7.03 µC (21.1 µJ) | 8.43 µC |
  | 2.4 V | 2.176 µA | 2.191 µA | -0.7 % | 9.84 µC (23.6 µJ) | 9.92 µC |
  | 2.0 V | 2.131 µA | 2.508 µA | -15 % | 9.64 µC (19.3 µJ) | 11.62 µC |

  The meter charge is (mean - floor) × 5.268 s. The 3.0 V reading of 25 Nov was also below the model (N5, -9 %).
  The meter and the scope agree at 2.4 V only. Cause not investigated.
- **Likely cause of the spread, not tested:** the 5 s runs (N9 to N13) were on the 10 mA range with autozero
  off. The offset of that range is then not corrected between readings, and an offset change of a few tenths
  of a µA between runs is the size of the spread. The floor runs (N6 to N8) were on the 100 µA range, also with
  autozero off, and N8 repeats N3 (autozero on, 25 Nov) within 1 %. **N9 to N13 are not used for T2.**
- **Offset of the 10 mA range** on this meter, inputs open, autozero on: -0.392 µA (measured with the C23 runs,
  [`hardware/C23/testing/rev_B/Power/POWER_MEASUREMENTS.md`](../../../C23/testing/rev_B/Power/POWER_MEASUREMENTS.md)).

Charge per event at 2.0 V, `make DRDY=7` (0.2 s), 10 mA range with **autozero on**:

| # | Build | Supply | Range | Mean | σ | n | SEM |
|---|---|---|---|---|---|---|---|
| N14 | `make DRDY=7` (0.2 s) | 2.0005 V | 10 mA, autozero on | **53.32 µA** | 6.143 µA | 102 | 0.61 µA |

- **Charge per event at 2.0 V from the meter:** (53.32 + 0.39 offset − 0.302 floor) µA × 0.2109 s =
  **11.26 ± 0.13 µC** (22.5 µJ). The T3 scope run gave 11.62 µC, 3 % more. The period is the 3.0 V value of
  2026-11-25, the 5 s period above did not change with the supply.
- On the C23 B #1 the same comparison at 2.0 V gave the meter 16 % below the scope. B #1 has no bulk capacitor,
  the N52 has 47 µF (smaller VDD dip in T3, 152 against 276 mV). Whether that is the reason is not investigated.

After the session A #3 was flashed back to `make DRDY=4` (5 s).

### T2 inputs for A #3 (2026-12-07)

All on one meter with the settings above, except the scope charge (T3, 2026-11-26) and the 3.0 V meter charge
(2026-11-25, other meter). Model = floor + charge / 5.268 s.

| Supply | Floor | Charge per event | Model at 5 s |
|---|---|---|---|
| 3.0 V | 0.320 µA | 8.43 µC (scope), 8.57 µC (meter) | 1.92-1.95 µA |
| 2.4 V | 0.308 µA | 9.92 µC (scope) | 2.19 µA |
| 2.0 V | 0.302 µA | 11.26 µC (meter) to 11.62 µC (scope) | 2.44-2.51 µA |

The direct 5 s readings (N5, N9-N13) are not used. They sit on the 10 mA range, where the offset is the size of
the differences between them.

## Open (if there is time)

- A second board.
- The model gap (above), shared with the C23.

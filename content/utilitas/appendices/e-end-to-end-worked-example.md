---
title: "Appendix E: End-to-End Worked Example"
---

# Appendix E: End-to-End Worked Example

Chapter 1 showed how FreightSense-M4 hit its schedule and signed specification cleanly yet lost millions because operational reality was mediated, specification gaps went unpriced, legacy code was shoehorned, and eight-bucket Total Cost of Ownership (`TCO`) was never run.

This appendix walks step by step through a real-world industrial infrastructure programme governed deliberately under Utilitas from day one (**Commercial Fleet Profile** paired with a **Two-Stage Target-Cost Contract**).

---

## Programme context: PumpGuard-X3 clean-water pumping telemetry

- **Customer:** Regional water utility operating `1,850` remote clean-water booster and borehole pumping stations (`~28,000` critical motor-pump sets), suffering unplanned impeller cavitation failures, mechanical seal leaks, and `£4.2m/year` in emergency tanker call-outs and regulatory supply-interruption penalties.
- **Engineering supplier:** 35-person industrial connected-systems division (electronics, mechanical, RTOS firmware, edge signal processing, and cloud integration).

---

## Step 1: Direct field line of sight and quantified intent (Weeks 1 to 2)

Instead of starting from the utility procurement team's initial wish list (*"continuous cloud streaming of 4-channel 20 kHz vibration + local 7-inch HMI touchscreen on every pump starter panel"*), two principal engineers (embedded DSP and mechanical/electrical) shadowed utility maintenance technicians across four underground wet-well and hilltop booster stations (`Chapter 6`).

Three field facts emerged on the first afternoon:

1. **Zero cellular signal inside buried concrete chambers:** Sixty percent of pump sets sat three metres underground behind reinforced concrete roofs where direct cellular modems had `-122 dBm` dead spots, whereas every starter kiosk at ground level (`12` to `30` metres away by cable tray) already had `24 V DC` auxiliary rails and rooftop antenna knockouts.
2. **Chlorine-damp atmosphere and wet gauntlets:** Nobody inside a damp pump chamber wanted to crouch beside a 7-inch local screen; technicians wanted an unmistakable green/amber/red status strobe visible from the ladder hatch plus acoustic/bearing trends inside their existing tablet maintenance app.
3. **Maintenance overhaul rhythm:** Pump mechanical seals were serviced on `36-month` planned cycles; catching cavitation or bearing cage wear **14 to 30 days ahead of seizure** converted a `£6,400` emergency night-shift failure into a `£680` planned daytime seal swap. Sub-second cloud latency bought **zero** extra operational value.

### Agreed four-point quantified outcome bands (`VAL-2026-004`)

| Value Attribute | Utility Baseline | Minimum Floor | Target Goal | "Good Enough" Ceiling |
| :--- | :--- | :--- | :--- | :--- |
| **Advance warning before bearing/seal seizure** | `0 days` (run-to-fail) | `>= 10 days` (`80%` recall) | `21 days` (`92%` recall) | `> 45 days` (parts sit in depot stock anyway) |
| **False call-out alarm rate** per `1,000` pump-days | `N/A` (manual rounds) | `<= 0.4` | `<= 0.1` | `< 0.03` (below routine patrol frequency) |
| **Per-pump installation time** (no welded bracketry) | `3.5 hrs` legacy wired | `<= 35 mins` | `20 mins` (stud/epoxy + quick-lock `M12`) | `< 12 mins` (electrical isolation permit takes 25m regardless) |
| **Alert delivery latency** to maintenance planner | `Weekly` manual log | `<= 4 hours` | `15 minutes` | `< 60 seconds` (dispatch schedules next-day crew, never instant) |

[[CAPTION:Table]] PumpGuard-X3 quantified operational outcome bands replacing the initial touchscreen/streaming wish list.

Dropping the `7-inch` chamber touchscreen (`-£68` BOM per pump = **`£1.90m` saved across `28,000` pumps**) and splitting the hardware into a sealed `IP68` stainless `M12` sensor puck wired over `RS-485` to a ground-level kiosk gateway solved the underground RF dead-spot problem cleanly on day three.

```archt
title "PumpGuard-X3"
option direction right

boundary Underground pump chamber
  component "Sensor puck\nIP68, MEMS or piezo" @puck
  component "Status strobe\ngreen, amber, red" @strobe

boundary Ground-level starter kiosk
  system Kiosk gateway, 4 channels @gw
    component "Spectral envelope\nfirmware" @dsp
    component "Zephyr RTOS and\nsecure transport" @rtos
    @dsp -> @rtos

system "OPC-UA / REST\nbridge" @bridge
datastore "Utility\nhistorian" @hist
actor Maintenance planner @planner

@puck -> @dsp: "RS-485\n12 to 30 m"
@gw -> @strobe
@rtos -> @bridge: "LTE-M / NB-IoT"
@bridge -> @hist
@hist -> @planner: "Seizure warning"
```
[[CAPTION:Figure]] PumpGuard-X3 after the site visits. Sensing stays in the chamber, and the radio moves to ground level where there is power and signal.

---

## Step 2: Value-of-Information spike and two-stage contract (Weeks 3 to 6)

Rather than gambling on a single-stage fixed-price guess, commercial and engineering proposed a **paid £48,000 Stage 1 Discovery & Falsifier Contract (`4 weeks`)** (`Chapters 12 and 13`).

### Pricing the highest-uncertainty technical question (`EVI`)

- **Core uncertainty:** Could a `£9.50` industrial MEMS triaxial accelerometer (`bandwidth 10 kHz`) detect high-frequency incipient cavitation reliably enough to clear the `92%` recall Target Goal, or did every pump require a `£46.00` wideband piezoelectric sensor (`+£36.50 x 28,000 = +£1,022,000` fleet BOM delta)?
- **Two-week falsifier spike (`£16,500` cost):** Instrumented six live utility pumps (three healthy, three with known throttling cavitation and worn bearings) with both MEMS and reference piezo sensors side by side.
- **Empirical result:** Above `8.5 kHz`, cavitation impeller bubble collapse was `14 dB` clearer on the piezo element on variable-speed drives, whereas low-speed borehole pumps worked cleanly on MEMS. Even better, a **dual-input conditioned front-end (`+£1.40` PCB BOM)** allowed standard pumps (`75%` of fleet) to use the `£9.50` MEMS puck and high-head variable-speed pumps (`25%` of fleet) to plug in the `£46.00` piezo puck on the exact same gateway. **Fleet BOM saved versus all-piezo assumption: `£725,000`.**

### Closing asymmetric ambiguity gaps (`5-Point Audit`)

Stage 1 also closed integration and day-two boundaries in writing:

- **In-scope Stage 2 Target-Cost Baseline (`£1.18m` NRE + `£89` blended per-pump hardware):** Sensor pucks, 4-channel kiosk gateway, automated factory test rig, edge spectral firmware, and `OPC-UA / REST` bridge into the utility's central historian.
- **Pain/Gain Share (`50/50`):** Underruns or overruns between `£1.00m` and `£1.36m` Stage 2 NRE shared `50/50`, giving the utility's SCADA team direct financial incentive to deliver test endpoints by Week 8 (`Customer Dependency Trigger Date`).

---

## Step 3: Reuse -> Rework -> Buy -> Build and 8-bucket TCO (Gate 1)

At Gate 1, the team ran the **Subsystem Acquisition Canvas (`Chapter 11`)** across three major components:

1. **Legacy SCADA PSTN/2G telemetry board (`Step 1 Reuse check`):** **REJECTED** immediately at the fitness gate - obsolete `2G` radio facing UK network sunset within 36 months and zero hardware cryptographic root of trust (`IEC 62443-4-2` violation). Shoehorning it would have forced `1,850` site visits in Year 3 (`£330k` truck-roll waste).
2. **Gateway RTOS & TLS/MQTT transport (`Step 3 Buy/OSS`):** Selected upstream `Zephyr RTOS` + hardware-crypto `ATECC608` element + pre-certified `LTE-M / NB-IoT` dual-mode module behind a `180-line` transport interface (`saving £160k` bespoke stack NRE while preserving silicon swap option value).
3. **Cavitation & bearing spectral envelope algorithm (`Step 4 Build`):** Built in-house in `MISRA`-clean C (`core differentiating IP`), verified with deterministic host unit tests and automated Hardware-in-the-Loop (`HIL`) pump-waveform replay rigs.

### Cross-discipline TCO allocation (`Chapters 9 and 14`)

- Approved **`£36,000` NRE** for a 4-up automated pogo-pin sensor calibration shaker & gateway provisioning fixture, cutting contract-manufacturer test time from `195s` to `19s` per unit (`£2.93/unit` at `£60/hr` CM rate — `£41,000` gross test saving on Batch 1's `14,000` pumps, paying back the fixture inside Batch 1 around unit `12,300`, and delivering `£46,000` net / `£82,000` gross saving across the full `28,000`-pump rollout).
- Approved **`+£2.10` per puck** for laser-etched QR/NFC asset tags and keyed stainless `M12` connectors, holding field installation time to `19 minutes` (`beating the 20-minute Target Goal`) and keeping moisture/wiring RMA rates below `0.15%`.
- Agreed programme **Weekly Cost of Delay = `£38,000/week`** (`utility winter burst/cavitation season window`). When lead times on stainless `M12` shells stretched in Week 14, spending `£4,800` on air-freighted machined pre-series shells to protect Phase 2 environmental chamber testing was approved in twenty minutes (`saving 3 weeks = £114,000` delay value).

### Gate 1 supplier 18-month cumulative cash-flow range (`Batch 1: 14,000 pumps`)

To eliminate single-point margin illusions before Stage 2 contract execution, supplier finance and engineering signed off one concise Gate 1 cash-flow range table for the initial 18-month Batch 1 horizon:

| Supplier Cash-Flow Bucket (`Month 0–18`) | Downside Scenario | Base Case | Upside Scenario | Primary Variance Driver |
| :--- | :---: | :---: | :---: | :--- |
| **Stage 1 + Stage 2 Target-Cost Revenue & Bonus** | `+£1,180k` | `+£1,245k` | `+£1,310k` | Pain/gain share around `£1.18m` target |
| **Batch 1 Hardware Revenue (`14,000` pumps)** | `+£1,890k` | `+£2,030k` | `+£2,170k` | Mix of MEMS (`75%`) vs. piezo (`25%`) pucks |
| **Engineering NRE, Tooling & Test Fixture** | `-£1,340k` | `-£1,180k` | `-£1,060k` | Certification lab re-test / firmware slip |
| **Hardware BOM, CM Test & Freight (`14,000` units)** | `-£1,210k` | `-£1,165k` | `-£1,110k` | Component spot-buy vs. bonded stock |
| **18-Month Cloud, Sustaining & RMA Warranty** | `-£210k` | `-£190k` | `-£160k` | `1.2%` vs. `0.5%` vs. `0.2%` RMA/NFF rate |
| **Cumulative Supplier Net Cash Flow (Month 18)** | **`+£310k`** | **`+£740k`** | **`+£1,150k`** | **Verified at Month 18 Retro: `+£865k`** |

[[CAPTION:Table]] Gate 1 three-scenario supplier cash-flow model anchoring the Month 18 Business-Case Retro below.

---

## Step 4: Delivery, field telemetry, and 18-month cash-flow audit

Stage 2 delivered in **Week 39** at **`£1.11m` actual NRE** (`£70,000` under target cost, earning a `£35k` pain/gain bonus for the supplier and `£35k` saving for the utility).

Eighteen months into fleet operation across the first `14,000` instrumented pumps, leadership ran the **Utilitas Business-Case Retro (`Chapter 16`)** against Gate 1's scenario ranges:

| Lifecycle Metric (At Month 18) | Gate 1 Downside–Upside Range (Base Case) | Realised Field Actual | Learning & Calibration Action |
| :--- | :--- | :--- | :--- |
| **Verified Active Reporting Ratio** | `94.0% – 99.2%` (`97.5%`) | **`99.1%`** | Kiosk gateway + `RS-485` topology eliminated underground blackspots completely. |
| **Mean Per-Pump Install Duration** | `16 – 30 mins` (`20 mins`) | **`19 mins`** | Keyed `M12` + NFC tap workflow adopted as standard across future product lines. |
| **Annualised Field RMA / NFF Rate** | `0.2% – 1.2%` (`0.5%`) | **`0.22%`** | Remote cable-open vs sensor-fault self-test counter prevented ~110 NFF van visits (`£19.8k` saved). |
| **Confirmed Cavitation/Seal Saves (Utility)** | `£1.4m – £3.1m/yr` (`£2.2m/yr`) | **`£2.45m/yr`** | Highest-risk half of fleet instrumented first; `94%` advance warning precision verified, unlocking Stage 3 expansion (`+14,000` pumps). |
| **Supplier Cumulative Net Cash Flow** | `+£310k – +£1.15m` (`+£740k`) | **`+£865k`** | Ahead of base case; cellular data tariff `18%` lower than base case thanks to edge summary framing. |

[[CAPTION:Table]] Eighteen-month realised field and cash-flow audit for PumpGuard-X3 against Gate 1 range forecasts.

Every pound of customer worth and supplier margin traced directly to four early choices: sending engineers underground in Week 1, testing the MEMS-versus-piezo physics in Week 3 before pricing Stage 2, refusing to shoehorn a dying `2G` board, and designing across hardware, factory test, firmware, and field maintenance as one economic system.

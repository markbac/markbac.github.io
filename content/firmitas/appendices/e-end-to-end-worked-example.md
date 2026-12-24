---
title: "Appendix E: End-to-End Worked Example"
---

# Appendix E: End-to-End Worked Example

Chapter 1 opened with an engineering programme that failed predictably because leadership signed a commercial target before the work was understood, compressed estimates to fit that date, noted risks without acting on them, and treated late integration failure as an execution surprise.

This appendix traces a comparable multi-disciplinary programme run deliberately under Firmitas (**Balanced-to-Regulated operating profile**). Every phase shows the exact governance instruments in use and how leadership handles real hardware, firmware, electromagnetic compatibility (EMC), and commercial friction without theatrics.

---

## Programme context: TrackWatch-R2 wayside rail telemetry unit

- **Product system:** Ruggedised trackside acoustic and triaxial vibration monitoring unit mounted adjacent to freight and passenger rail corridors to detect early wheelset bearing degradation and track-bed impact anomalies.
- **Disciplines:** Ruggedised electronics and solar/battery power hardware (wayside `BS EN 50121-4` EMC and `BS EN 50125-3` environmental envelope, with thermal and vibration clauses borrowed from `BS EN 50155` at the client's request), `SIL 2` partitioned safety-threshold watchdog firmware (`BS EN 50716`), edge digital signal processing (DSP) Linux/RTOS analytics, and cloud fleet ingestion software (`BS EN 50129` safety case).
- **Team size:** 24 engineers across two sites (hardware, mechanical, and safety firmware in Manchester; edge analytics and cloud ingestion in Krakow, structured with full domain ownership per Chapter 17).

---

## Stage 0: Commercial enquiry and pre-bid spike (Weeks -3 to 0)

### The commercial trap presented

The rail infrastructure customer issued a fixed-price tender requesting pilot corridor deployment in **36 weeks**, containing two clauses that created a severe **asymmetric ambiguity gap** (Chapters 9 and 11):

1. *"Unit shall stream continuous high-resolution acoustic and vibration telemetry in real time over cellular backhaul."*
2. *"Unit shall operate autonomously year-round from a standard trackside 15 W solar pole kit across northern UK winter insolation."*

Under Chapter 1's governance habits, sales would have signed the 36-week contract and handed the contradiction to engineering on day one.

### The Firmitas response

Applying Chapter 9's fixed-price tender playbook, leadership refused to sign an unvalidated single-point date and funded a **two-week pre-bid technical spike** (£18k internal cost) staffed by one principal hardware engineer, one embedded DSP lead, and the systems architect.

Bench calculations proved immediately that streaming raw `25.6 kHz` triaxial vibration data continuously over `LTE-M` required `3.8 W` average radio power, whereas northern UK December solar yield on a `15 W` panel sustained an average continuous load budget of **under `420 mW`** after battery heater losses at `-25 degC`. Raw continuous streaming violated physics by nearly an order of magnitude.

Armed with empirical data before contract signature, commercial and engineering leads returned to the customer with two priced options:

- **Option A (36-week non-compliant physics):** Declined under explicit **no-bid** red lines.
- **Option B (Edge-feature architecture, 44–48 week conditional commitment):** Compute Fast Fourier Transform (FFT) bearing fault envelopes locally on the edge DSP, transmit compact signed health summaries every 15 minutes plus raw burst captures only on threshold breach (`average budget: 290 mW`), and deliver safety-assured pilot units in **44 to 48 weeks** subject to an explicit **Priced Assumption Schedule**.

The customer accepted Option B because nobody else in the tender had done the power arithmetic honestly.

---

## Phase 1: Structured Foundations and Gate 1 (Weeks 1 to 6)

During Phase 1, the cross-disciplinary leads established testable specifications, froze primary boundaries, sized conditional estimates, and populated the six-field risk register before committing full build spend.

### Artefact 1: Requirement Breakdown Structure (RBS) extract

| Req ID | Requirement Statement (Testable Operational Intent) | Verification Method |
| :--- | :--- | :--- |
| **SYS-PWR-04** | Operating from the specified `15 W` solar assembly and `48 Wh` `LiFePO4` pack, the unit shall maintain uninterrupted bearing-fault monitoring for `14` consecutive days of `<= 0.35 kWh/m2/day` solar irradiance at `-25 degC` ambient (`mean total load <= 310 mW`). | Climate-chamber cold-soak current profiling + battery discharge rig. |
| **SYS-SAF-02** | Upon detecting an axle-box acoustic/vibration signature exceeding the configured critical alarm envelope, the `SIL 2` watchdog partition shall assert a signed alarm frame to wayside signalling ingestion within `<= 2.5 s` (`99.99%` reliability, independent of Linux analytics state). | Automated Hardware-in-the-Loop (HIL) fault injection including Linux kernel hang test. |

[[CAPTION:Table]] Sample testable requirements from the TrackWatch-R2 Phase 1 RBS baseline.

### Artefact 2: Key Architecture Decision Record (`ADR-004`)

- **Context:** Running `BS EN 50716 SIL 2` certification across the entire edge Linux analytics stack and cellular TLS stack would triple verification cost and freeze diagnostic algorithm updates.
- **Decision (`ADR-004`):** Partition hardware into two physically isolated compute domains connected via a galvanic-isolated, CRC-protected serial contract (`ICD-002`):
  1. **Safety Watchdog MCU (`STM32` bare-metal, `MISRA C:2025`, `SIL 2`):** Samples primary accelerometer threshold comparators, enforces power-rail watchdogs, and owns hardware alarm relay/authenticated alarm frame signing.
  2. **Edge Analytics Processor (`SIL 0` / Balanced profile):** Computes spectral trend diagnostics, manages bulk ring-buffer storage, and handles non-safety fleet telemetry.
- **Consequence:** `SIL 2` audit scope shrinks to `9,400` lines of deterministic C firmware with zero dynamic allocation, cutting certification schedule tail by 10 weeks while allowing Krakow's analytics team to iterate freely behind `ICD-002`.

```archt
title "TrackWatch-R2 partition (ADR-004)"
option direction right

boundary TrackWatch-R2 wayside unit
  component "Accelerometer and\nthreshold comparators" @sensor
  system Safety Watchdog MCU, SIL 2 @safe [fill: green-1]
    component "Threshold and\nwatchdog logic" @logic
    component "Alarm relay and\nframe signing" @alarm
    @logic -> @alarm
  system Edge Analytics Processor, SIL 0 @edge [fill: blue-1]
    component "Spectral\ndiagnostics" @dsp
    datastore "Ring buffer" @buf
    @dsp -> @buf
  @sensor -> @logic
  @sensor -> @dsp
  @safe <-> @edge: "ICD-002\nisolated serial, CRC"

system "Wayside signalling\ningestion" @sig
system "Cloud fleet\ningestion" @cloud
@alarm -> @sig: "Signed alarm\nwithin 2.5 s"
@edge -> @cloud: "Health summary\nevery 15 min"
```
[[CAPTION:Figure]] TrackWatch-R2 after `ADR-004`. The critical alarm path stays inside the `SIL 2` partition and does not depend on the analytics processor.

The same partition gives the safety argument its shape. This extract covers `SYS-SAF-02` only:

```gsn
goal G1: SYS-SAF-02: alarm reaches signalling within 2.5 s
  context C1: Configured critical alarm envelope
  strategy S1: Argue over independence and correct behaviour
    goal G2: Analytics faults cannot block the alarm path
      solution Sn1: ADR-004 review
      solution Sn2: HIL fault injection
    goal G3: Watchdog firmware meets its requirements
      solution Sn3: Unit test coverage
      solution Sn4: MISRA record
```
[[CAPTION:Figure]] Goal Structuring Notation (GSN) extract for the TrackWatch-R2 alarm requirement: each claim ends in evidence the programme already produces.

### Artefact 3: Conditional three-point estimate (`EST-2026-001`)

| Workstream | Optimistic (`O`) | Most Likely (`M`) | Pessimistic (`P`) | Primary Pessimistic Tail Driver |
| :--- | :--- | :--- | :--- | :--- |
| Ruggedised PCB & Enclosure (`BS EN 50125-3`) | 18 wks | 22 wks | 30 wks | Radiated EMC / surge re-spin on Rev B |
| `SIL 2` Watchdog Firmware & Unit V&V | 16 wks | 20 wks | 26 wks | Independent safety assessor finding turnaround |
| Edge DSP & Krakow Cloud Ingestion | 14 wks | 18 wks | 23 wks | Customer legacy signalling gateway simulator delay |
| Accredited Lab Validation & Safety Case | 8 wks | 10 wks | 14 wks | External test house chamber booking contention |
| **Integrated Critical-Path Forecast** | **38 wks** | **44 wks** | **54 wks** | **Committed Delivery Band: Weeks 44 to 48** |

[[CAPTION:Table]] TrackWatch-R2 Gate 1 conditional three-point schedule forecast (`44w` Most Likely critical path = `6w` Phase 1 Foundations + `28w` overlapped Phase 2 hardware/integration + `10w` Phase 3 validation).

Team loading was capped at **80% scheduled task allocation**, protecting **20% operational and improvement slack** (Chapter 12) and holding four weeks of explicit programme schedule contingency at governance level.

### Artefact 4: Gate 1 Risk Register extract (six mandatory fields)

| Risk ID | Risk Event & Consequence | Likelihood / Impact | Owner | Concrete Mitigation | Trigger Date | Contingency Action |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **RSK-01** | Piezoelectric rail sensor lead time extends beyond 14 weeks, stalling Rev B HIL calibration. | Med / +5 wks, £22k | H. Patel (HW Lead) | Place bonded stock order for 60 sensors immediately upon Gate 1; qualify secondary MEMS footprint on Rev A PCB. | **Week 10** | Switch pilot batch to pre-qualified secondary sensor footprint (`ADR-006`). |
| **RSK-02** | Switching buck-boost solar charger fails `BS EN 50121-4` radiated emissions near `160 MHz` rail VHF band at formal Phase 3 lab test. | Med / +6 wks, £35k | M. Nowak (EMC Lead) | Book 2-day pre-compliance near-field & chamber scan on Rev A boards during Phase 2. | **Week 16** | Execute immediate Rev B filter/layout spin inside Phase 2 slack before tooling lock. |
| **RSK-03** | Customer fails to deliver wayside ingestion test endpoint by Week 8, blocking Krakow integration tests. | High / +4 wks | K. Zielinski (SW Lead) | Build internal contract emulator from `ICD-005` during Weeks 3–5; price assumption `ASM-03` in contract. | **Week 8** | Verify against signed `ICD-005` emulator and invoke contractual milestone relief if customer endpoint absent at Week 24. |

[[CAPTION:Table]] TrackWatch-R2 Phase 1 actionable risk register extract.

### Gate 1 outcome (End of Week 6)

All Gate 1 evidence criteria passed. The sponsor signed `GATE-1-REC`, funding bonded sensor stock (£14k) and pre-booking the Week 16 pre-compliance EMC chamber slot (£4.5k).

---

## Phase 2: Iterative Development Core and Gate 2 (Weeks 7 to 34)

Across Phase 2, the disciplines ran on distinct cadences synchronised through frozen ICDs (Chapter 14):

- **Hardware** executed two planned PCB iterations (Rev A bench/pre-compliance prototypes at Week 13; Rev B production-intent boards at Week 25).
- **Manchester `SIL 2` firmware** and **Krakow edge/cloud software** integrated continuously from Week 7 using a shared Python/QEMU hardware emulator implementing `ICD-002` before physical Rev A boards arrived.

### How the system handled three real surprises without crisis

1. **Week 8 (`RSK-03` triggered):** As feared, the customer's wayside gateway team slipped their test server delivery. Because `ASM-03` had been priced in the Assumption Schedule and Krakow had already built the `ICD-005` contract emulator, zero engineers sat idle. Commercial notified the customer in writing on Week 8 - calmly, with zero hostility - preserving contractual schedule protection while engineering maintained full flow.
2. **Week 16 (`RSK-02` triggered and promoted to Active Issue `ISS-04`):** During the booked Week 16 pre-compliance EMC scan on Rev A hardware, the solar charger's switching harmonic exceeded the radiated limit by `7 dB` at `161.4 MHz`.
   - Under Chapter 1's dysfunctions, this defect would not have been discovered until Week 38 formal certification, wrecking the programme.
   - Under Firmitas, `RSK-02` hit its **Week 16 Trigger Date**, left the Risk Register, and moved immediately onto the **Active Issues Register (`ISS-04`)** owned by M. Nowak.
   - Within 72 hours, the **in-team ARB** approved `ADR-009` (adding a common-mode choke, shield can, and spread-spectrum clocking into the already-scheduled Week 25 Rev B PCB layout). Critical-path slip from EMC: **zero weeks**; contingency consumed: **£6.2k** of chamber re-test budget.
3. **Week 27 (unforecast sub-tier enclosure connector tooling slip — Active Issue `ISS-07`):** Real programmes rarely escape every external shock unscathed. When the custom IP68 bayonet connector sub-supplier missed its die-casting delivery by three weeks, Rev B environmental-chamber entry slipped. Rather than forcing weekend overtime or skipping cold-soak cycles, the programme board exercised two weeks of its four-week held governance contingency and agreed transparently with the customer to move the non-safety acoustic waveform replay viewer into Release 1.1 (`4 weeks post-pilot`) so accredited safety qualification held its slot intact. Firmitas did not make external suppliers infallible; it gave leadership the contingency, visibility, and honest scope options to absorb a real bruise without breaking the committed `44–48` week window.

### Bounded deliberate technical debt (`DEBT-02`)

At Week 22, to unblock outdoor trackside vibration trials in northern England, Krakow took a deliberate tactical shortcut in the local maintenance technician CLI tool (hardcoding static diagnostic capture profiles rather than dynamic schema negotiation). It was logged as `DEBT-02` under Chapter 13's four rules: isolated strictly outside the `SIL 2` boundary, quantified carrying cost (`2 hours` manual config per trial site), scheduled for repayment in Iteration 12 prior to Gate 2, and co-signed by the software lead and programme manager. It was repaid and closed in Week 29.

### Gate 2 outcome (End of Week 34)

Rev B hardware passed pre-compliance thermal (`-40 degC` to `+70 degC`), solar cold-soak (`284 mW` measured vs `310 mW` budget), and radiated EMC scans. `SIL 2` firmware stood at `100%` requirement test pass and `100%` statement/branch coverage in CI with zero MISRA deviations unapproved. Gate 2 approved entry into formal accredited validation.

---

## Phase 3: Rigorous Validation, Gate 3, and outcome (Weeks 35 to 46)

Because requirements, ADRs, ICDs, hazard mitigations, and automated HIL verification runs had been maintained in Git throughout Phases 1 and 2, generating the `BS EN 50716 / 50129` Safety Case submission package took four days of script-assisted assembly rather than four months of forensic archaeology.

- **Accredited `BS EN 50121-4` EMC and `BS EN 50125-3` environmental type testing:** Passed first time in Week 41.
- **Independent Safety Assessor (`ISA`) audit:** Raised two minor clarification observations on watchdog brown-out timing documentation, resolved in three days using recorded HIL oscilloscope captures.
- **Gate 3 & Pilot Deployment:** Signed off at **Week 46** - squarely inside the **44 to 48 week** conditional commitment established before contract signature, within budget, with zero weekend death marches and zero attrition across Manchester or Krakow.

### Systemic post-programme review (Week 48)

Even successful programmes hold honest learning reviews (Chapters 5 and 19). Comparing original conditional estimates to actuals revealed that ruggedised enclosure connector sealing took three weeks longer than `M` (`P` tail was accurate), prompting an update to the organisation's hardware reference checklists for future trackside units. Success was attributed accurately to early physics spikes, honest boundaries, and protected slack - strengthening institutional memory for the next programme.

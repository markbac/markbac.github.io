---
title: "Appendix E: End-to-End Worked Example"
---

# Appendix E: End-to-End Worked Example

This worked example returns to **SignalCore-V3** - the profitable wayside rail point-machine monitoring product line from Chapter 1 whose routine customer adaptation had ballooned from five weeks to thirty weeks - and traces how the engineering division rehabilitated it into **SignalCore-V4** over eighteen months on active mainline trunk **without a feature freeze**.

---

## 1. Starting reality (Month 0)

- **Fleet & commercial context:** `45,000` deployed wayside units across five rail infrastructure operators; three new European operator tenders pending, led by a request for a dual-channel DC clamp sensor plus authenticated syslog forwarding.
- **Baseline Venustas Diagnostic score (Chapter 18):** **`11 / 50` (Freezing / High Friction)**:
  - `29` conditional-compilation `#ifdef` flags across `22` shipped firmware binaries.
  - Revision C `I2C` port-expander polling inside a `1 ms` motor-current interrupt timer causing `-20 degC` sample drops, masked by a brittle version-string heuristic in the Python cloud ingestion service.
  - `0%` of motor-diagnostic or telemetry C code compilable on a developer laptop; `4-hour` queue on two shared lab rigs.
  - Ninety-page stale Word coding standard; `26 hours/week` of sync meetings on Principal Engineer Claire's and Architect Tomas's calendars (`Bus Factor = 2`, with Tomas handing in notice).

A tempting proposal surfaced immediately at the executive steering group: freeze customer deliveries for twelve months and fund a "clean-sheet SignalCore-NG rewrite in a modern stack". Applying **Principles 5 and 6**, the newly appointed Engineering Director and Claire rejected the Big Rewrite. Twelve months off the market would forfeit all three European rail tenders (`Utilitas` Cost of Delay) and guarantee second-system syndrome while half the team maintained twenty-two frozen V3 branches.

Instead, they committed to **progressive mainline rehabilitation** backed by four immediate organisational and forensic moves.

---

## 2. Phase 1: Breathing room, forensics, and the first host seam (Months 1–3)

### Organisational barrier removal (Week 1)
- Management cancelled fourteen recurring thirty-minute status syncs, replacing them with asynchronous Markdown pull-request updates and establishing protected **09:00–12:30 no-meeting maker blocks** Monday to Thursday across hardware, firmware, and cloud (`Principle 12`).
- During Tomas's four-week notice period, rather than assigning him emergency bug fixes, Claire and three mid-level engineers ran recorded whiteboard boundary walkthroughs capturing the unwritten `I2C`, ADC, and cloud coupling invariants directly into five concise Architecture Decision Records (`ADRs`) and a 40-line Structurizr C4 model in Git (`Principle 9`).

### Empirical Git hotspot forensics (Week 2)
Running a twelve-month Git churn, complexity, and temporal-coupling scan across the firmware and cloud repositories revealed a striking Pareto distribution:
- Out of `184` source files, **four files** (`motor_sampler.c`, `telemetry_pack.c`, `heater_ctrl.c`, and cloud `frame_ingest.py`) accounted for **`71%` of all commits** and **`83%` of escaped field defects**.
- `140` other files (bootloader cryptography, CRC tables, flash ring-buffer primitives) were ugly 2019 C code - *and had been touched zero times in eighteen months*. Under **Principle 6**, those 140 stable files were left completely alone.

### Introducing the first seam and `< 2 s` host characterisation suite (Weeks 3–10)
Targeting Hotspot #1 (`telemetry_pack.c` and `heater_ctrl.c`), two mid-level engineers paired with Claire to introduce clean C header seams (`heater_policy.h` and `telemetry_codec.h`) free of vendor register headers:
1. Before changing a single conditional branch, they compiled both modules on `x86_64` Linux/macOS laptops against recorded production byte captures from all twenty-two active customer configurations, pinning current behaviour in **`164` off-target characterisation tests running in `1.4 seconds`**.
2. With that safety net running on every save, they replaced `19` of the `29` customer `#ifdef` flags (`#ifdef CUST_OP2_HEATER`, `#ifdef CUST_NORDIC_LP`, etc.) with a single 48-byte **CBOR Operational Policy Profile**, authenticated by a detached 64-byte ECDSA P-256 signature (`Principle 4`).
3. Factory and OTA tooling could now load French, British, or Nordic heater thresholds as validated data onto **one identical compiled firmware binary**.

---

## 3. Phase 2: Healing the hardware-firmware-cloud seam and shipping the new tender (Months 4–9)

To support the new European rail operator's dual-channel DC clamp sensor *and* cure Revision C's `-20 degC` `I2C` sample-drop pathology permanently, Electronics, Mechanical, Firmware, and Cloud executed their first joint **Co-Design Freeze** (Appendix C.2) on the minor carrier spin (**Revision D**):

1. **Hardware hooks (`Ch 7 & 8`):**
   - Electronics routed the over-current fault signal back to a true hardware external-interrupt pin (`EXTI`), moved `1 kHz` dual-channel motor current sampling onto timer-triggered **Direct Memory Access (`DMA`)** double-buffering (`zero CPU polling jitter`), added a **4-bit resistor revision strap (`HW_REV[3:0]`)**, fitted a MOSFET power-reset switch on the cellular modem rail, and placed single-sided pogo test pads for a `32-second` factory calibration pass.
   - Mechanical keyed the new dual-clamp sensor M12 plug asymmetrically (*poka-yoke*) so trackside technicians working at night in wet gloves could not cross-plug AC heater sense and DC motor clamp cables.
2. **Deep `HAL` module (`Ch 6`):**
   - Behind `motor_current_hal.h` (`motor_hal_get_window_ma()`), boot code probed board identity safely across the entire deployed fleet: Revision D boards read the new `HW_REV[3:0]` resistor strap and bound to the dual-channel DMA and hardware `EXTI` driver, while already-deployed Revision A/B/C field boards (which physically lacked the strap and Revision C's `EXTI` trace) fell back to their factory OTP/NVM board-ID record and bound to a decoupled legacy driver that moved Revision C's `I2C` fault read out of the `1 ms` sampling ISR onto a bounded lower-priority asynchronous task with explicit `sample_quality_flags` - retiring the remaining `10` hardware `#ifdef` flags. **All twenty-two firmware binaries collapsed into one unified mainline image.**
3. **Self-explaining wire contract & Crash Tombstones (`Ch 12`):**
   - Firmware and cloud replaced the brittle version-string spike heuristic in `frame_ingest.py` with an explicit versioned CBOR capability header carrying `sample_quality_flags` (`bit 0: i2c_clock_stretch_detected`) and deployed a 64-byte retained-SRAM **Crash Tombstone** (`reset reason, PC, LR, Git SHA, rail_mv, last 16 FSM states`).
4. **Two realistic mid-rehabilitation bruises handled without panic:**
   - **Month 5 flash-headroom crunch on Rev B units:** Compiling both the legacy Rev A/B/C driver and the new Rev D DMA driver plus CBOR validator into one unified image exceeded the deployed Revision B bootloader's `14 KB` spare flash ceiling by `3.1 KB`. Rather than abandoning the unified binary and reintroducing `#ifdef` splits, the team ran `-fstack-usage` and symbol-map size analysis, retired `4.8 KB` of legacy ASCII `printf` debug strings replaced by structured Tombstones and health counters, and cleared the flash budget with `1.7 KB` to spare.
   - **Month 6 undocumented legacy quirk:** The off-target characterisation suite caught an undocumented `180 ms` inrush blanking window relied on by French point-machine heaters that a pure spec-driven rewrite would have broken in live service; encoding that blanking duration as an explicit field inside `heater_policy_t` turned a hidden landmine into validated operator data.
5. **Delivering the commercial win:**
   - The new authenticated syslog forwarder was built as an orthogonal `audit_sink` capability module tested entirely on host simulation and virtual-target Docker containers before touching the lab rig.
   - Total delivery time for the new European operator adaptation: **9.5 weeks** (down from the 30-week frozen baseline), winning a five-year, `18,000-unit` framework contract.

---

## 4. Phase 3: Living standards, automated HIL fault injection, and growing stewards (Months 10–18)

Rather than stopping after one heroic cleanup, the team locked in socio-technical guardrails so SignalCore-V4 would not refreeze in Year 8:

- **Deleting shelfware (`Ch 13`):** The ignored ninety-page Word coding manual was archived. In its place, `.clang-format`, `clang-tidy`, and an automated **MISRA C:2025** static-analysis gate ran in `< 25 seconds` in CI, paired with a six-page Markdown *Embedded C Invariants Guide* in Git explaining concurrency, unit-suffix, and static-allocation rules.
- **Automated HIL fault injection (`Ch 11`):** One of the two previously gridlocked manual lab benches was converted into a scripted nightly **Hardware-in-the-Loop (`HIL`) fault-injection rig** using a programmable power supply and relay matrix to inject `-25 degC` cold-chamber sensor opens, `I2C` bus stalls, and `9 V` supply brown-outs automatically every night.
- **Dual systems mentoring (`Ch 15 & 16`):** Claire withdrew her transfer request, promoted two mid-level engineers into co-stewards of the **in-team ARB**, and rotated `ADR` authorship across six engineers.

```mermaid
flowchart LR
    M0["Month 0: SignalCore-V3 Frozen<br/>Score: 11/50 | 29 #ifdefs<br/>22 Binaries | 30-Wk Estimate"] --> P1["Months 1-3: Maker Blocks & Seams<br/>Git Forensics | 1.4s Host Suite<br/>Signed CBOR Policy Data"]
    P1 --> P2["Months 4-9: Rev D Co-Design<br/>HW_REV Straps & DMA HAL<br/>1 Unified Binary | 9.5-Wk Win"]
    P2 --> P3["Months 10-18: Living Guardrails<br/>Automated MISRA & HIL Faults<br/>Score: 42/50 | Bus Factor: 6"]
```
[[CAPTION:Figure]] Eighteen-month progressive mainline rehabilitation from frozen SignalCore-V3 to coherent SignalCore-V4.

The change is easiest to see in the architecture, before and after.

```archt
title "SignalCore before and after"
option direction right

boundary "V3: 22 firmware binaries" @v3
  component "Customer rules\nin 29 ifdef flags" @flags [fill: red-1]
  component "motor_sampler.c\npolls I2C in a 1 ms ISR" @poll [fill: red-1]
  component "telemetry_pack.c\nno quality flag" @pack3 [fill: red-1]
  component "frame_ingest.py\nversion-string filter" @ing3 [fill: red-1]
  @flags -> @poll
  @poll -> @pack3
  @pack3 -> @ing3: "Unmarked samples"

boundary "V4: 1 firmware binary" @v4
  datastore "Signed policy\ndata" @policy [fill: green-1]
  component "motor_current_hal.h\nbinds driver per board" @hal [fill: green-1]
  component "telemetry_codec.h\nversioned CBOR" @pack4 [fill: green-1]
  component "frame_ingest.py\nreads quality flags" @ing4 [fill: green-1]
  @policy -> @hal
  @hal -> @pack4
  @pack4 -> @ing4: "Flagged samples"
```
[[CAPTION:Figure]] What the rehabilitation changed. Customer differences moved from compile-time flags into signed data, and the cloud stopped guessing which samples to trust.

---

## 5. Eighteen-month audit: before and after

| Observable Engineering & Commercial Metric | Month 0 (`SignalCore-V3`) | Month 18 (`SignalCore-V4`) |
| :--- | :--- | :--- |
| **Venustas Diagnostic score (`Ch 18`)** | `11 / 50` (Freezing) | `42 / 50` (Enduring Venustas) |
| **Conditional `#ifdef` flags in domain code** | `29` flags (`22` active binaries) | `0` flags (**`1` unified mainline binary**) |
| **Off-target host verification speed** | Impossible (`4 h` lab rig queue) | `84%` of codebase in **`1.9 seconds`** on laptop |
| **Lead time for major operator adaptation** | `30` weeks (`Most Likely`) | **`5.5` weeks** (`Most Likely`) |
| **"No Fault Found" (`NFF`) field RMA rate** | `38%` of returned units | **`6%`** (resolved via Crash Tombstone telemetry) |
| **Subsystem Bus Factor** | `2` exhausted veterans | **`6` active cross-trained stewards** |
| **Uninterrupted maker time per engineer** | `< 4 hours / week` | **`15+ hours / week`** protected on calendars |

[[CAPTION:Table]] Measured engineering and business outcomes after eighteen months of progressive mainline rehabilitation.

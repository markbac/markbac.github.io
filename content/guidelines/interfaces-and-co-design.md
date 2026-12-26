---
id: EG-009
title: "Interfaces and hardware and software co-design"
status: draft
owner: "Architecture group"
version: 0.1.0
part: "Requirements, architecture and design"
related: [EG-007, EG-011, EG-017, EG-021, EG-010]
review-by: 2027-09-30
supersedes:
---

# Interfaces and hardware and software co-design

- **Owner:** Architecture group
- **Applies to:** All software, protocol, hardware and cross-site interfaces
- **Enforcement:** CI (contract tests, generation checks), review
- **Related:** [EG-007](architecture-principles.md), [EG-011](technology-and-third-party.md), [EG-017](testing-principles-and-strategy.md), [EG-021](release-update-and-production.md), [EG-010](components-reuse-and-variants.md)

> **Note:** Rules marked *(core)* apply to every product and cannot be tailored. Other rules, and all numeric values, are proposed defaults that a product may tailor in its conformance profile ([EG-001](guidelines-governance.md)).

## Purpose

Make every boundary an owned, versioned, verified contract, and keep hardware and firmware teams working from one shared, controlled description of the platform.

## Rules

1. **INT-01** Every interface (software API, inter-processor link, protocol, hardware and software boundary, external system) MUST have an owner and a specification in the repository.
1. **INT-02** An interface specification MUST state its purpose, roles, data formats, timing, error handling, versioning and compatibility rules, security properties and verification method.
1. **INT-03** Interfaces SHOULD be defined in machine-readable form (headers, IDL, schemas, register descriptions such as SVD) and used to generate code and documentation. Hand-maintained copies MUST NOT exist.
1. **INT-04** Interfaces MUST be versioned with semantic versioning. A compatibility matrix MUST be maintained, and a breaking change needs an RFC and a coordinated release.
1. **INT-05** Provider and consumer MUST both run interface contract tests in CI.
1. **INT-06** A hardware interface agreement (pin map, memory map, clocks, power, boot configuration, peripherals) MUST be kept as a versioned document. Firmware headers SHOULD be generated from it where possible.
1. **INT-07** Every hardware revision or component change MUST be reviewed for firmware impact, and the firmware team notified before release of the change. The hardware revision MUST be recorded in the bill of materials ([EG-021](release-update-and-production.md)).
1. **INT-08** A silicon errata register MUST be kept. Each erratum is reviewed when a silicon revision is adopted, and tracked with affected components, workaround and references to code or ADRs.
1. **INT-09** A bring-up plan MUST exist for new hardware: board-level test firmware, checklists, and emulation or simulation so that firmware work starts before hardware arrives.
1. **INT-10** Cross-site interfaces are the highest-risk contracts. Changes MUST be announced by change notice or RFC with agreed lead time.
1. **INT-11** Datasheets, reference manuals and vendor documents MUST be version-controlled or referenced by exact version, and cited by ID in the design.

## Interface specification skeleton

```markdown
# Interface: <name>

- Owner:
- Version:
- Providers and consumers:

## Purpose
## Data and encoding
## Timing and ordering
## Errors and recovery
## Versioning and compatibility
## Security properties
## Verification
```

## Worked example: hardware that helps the firmware

*Venustas*, [Chapter 7](../venustas/part-2-the-framework/07-hardware-firmware-and-software-co-design-as-one-craft.md), explains the idea behind co-design for a general reader. On a connected product, agree these six provisions before board layout starts:

1. **Interrupt and DMA pins.** Do not route a fast pulse, fault line or serial bus to a pin that cannot interrupt, or through a shared expander, without checking the firmware's timing budget. Freeze the pin table together, in version control (INT-06).
2. **Trace and diagnostic pins.** Bring out Serial Wire Output (SWO), a dedicated diagnostic UART, and three or four spare timing pads on standard footprints.
3. **Board revision straps.** Fit resistor or GPIO straps, so that firmware can read the hardware revision at boot and does not need a separate build for each board.
4. **Early power-fail warning.** Give firmware an interrupt 10 to 20 ms before the supply collapses, so that it can save its last counters without corrupting flash.
5. **An independent watchdog.** Use a window that a runaway interrupt cannot satisfy by accident, and test the reset path in the factory and on the rig (DBG-09).
6. **Switchable peripherals.** Let firmware reset or power-cycle each modem, network chip and smart sensor. A stuck part then does not need a site visit.

## Worked example: a narrow software interface

*Venustas*, [Chapter 6](../venustas/part-2-the-framework/06-conceptual-integrity-and-deep-modules.md), explains the idea for a general reader. Here are two C interfaces for reading a motor current:

```c
/* SHALLOW, LEAKY INTERFACE (Forces every caller to know hardware secrets) */
void spi1_select_adc_cs(bool active);
uint16_t ads8688_transfer_frame(uint16_t cmd_reg);
float convert_adc_counts_rev_c(uint16_t raw, uint8_t gain_jumper, int16_t board_temp_raw);
```

```c
/* DEEP, TIMELESS INTERFACE (Hides SPI, chip part, calibration & retries) */
typedef enum {
    CURRENT_OK = 0,
    CURRENT_ERR_SENSOR_OPEN,
    CURRENT_ERR_SATURATED,
    CURRENT_ERR_HW_FAULT
} current_status_t;

current_status_t motor_current_read_ma(uint8_t channel, int32_t *out_milliamps);
```

The second interface gives you three things:

- **Zero hardware leakage:** Swap the `SPI` `ADS8688` converter for an internal `DMA`-driven microcontroller `ADC` or isolated sigma-delta modulator on Hardware Revision D, and **zero lines of caller code change.**
- **Unambiguous integer SI units (`milliamps`):** No floating-point rounding surprises, no raw `16-bit` counts escaping into cloud payloads, and no confusion over scaling factors.
- **Deterministic fault states:** Callers handle four meaningful physical conditions (`OK`, `OPEN`, `SATURATED`, `HW_FAULT`) rather than guessing what `0xFFFF` or a hung bus means.

## Worked example: a message contract from device to cloud

Do not send raw C structures over a network. Generate both sides from one schema, with a version field and the units in each name (INT-03, INT-04):

```cddl
; Shared wire contract: schema/telemetry_v2.cddl
; generates C & Python codecs
telemetry_frame_v2 = {
    0: uint,            ; schema_ver = 2 (immutable key)
    1: uint,            ; seq_num (monotonic per device)
    2: int,             ; peak_motor_current_ma
    3: uint,            ; rail_voltage_mv
    4: int,             ; board_temp_degc_x10
    5: uint,            ; sample_quality_flags (bit 0 = bus_stretch)
    ? 6: bstr .size 64  ; optional crash_tombstone_v1
}
```

Give every frame a sequence number that only goes up. The cloud can then ignore duplicates and see gaps.

## Worked example: the physical and factory interfaces

*Venustas*, [Chapter 8](../venustas/part-2-the-framework/08-mechanical-manufacturing-and-physical-world-interfaces.md), covers designing for the people who make, fit and repair a product. Mechanical, electronic, firmware and manufacturing leads should agree these points before the enclosure and Revision B layout are fixed.

### The place it will live

- **Heat and sealing.** A sealed `IP67` or `IP68` case traps heat. Work out the worst case from sun, regulators, processor and radio. Couple hot parts to the case, and let firmware reduce its transmissions when the board is hot.
- **Radio.** An antenna tuned on a bench detunes against wet metal. Measure return loss and pattern on a representative metal or concrete mounting in Phase 1. Keep labels, battery foil and wiring out of the clear zone.
- **Electrical noise.** Keep switching regulators, relays and surge protection at the connector edge. Do not route unprotected field cables across analogue or clock areas.
- **Vibration and pressure.** Use latching connectors and strain relief outside the solder joints. Fit a hydrophobic `ePTFE` vent, so that a hot case cooled by rain does not draw water past its seals.

### The factory and the field

- **Keyed assembly.** Use keyed, colour-coded connectors and asymmetric mountings, so that a part cannot be fitted the wrong way round.
- **Test access on one side.** Put power, programming (`SWD` or `JTAG`), serial and calibration pads on one side of the board, at least 1.0 mm across on 2.54 mm centres, with fiducials. A fixture can then power, flash, test and calibrate the board without cables. Under 45 seconds is a reasonable target.
- **A factory test mode.** Exercise every bus, the flash, the radio, the watchdog and the security element. Bind the device's identity to the code on its case. Lock the mode permanently after the end-of-line pass.
- **Service in gloves.** Use captive fasteners, status lights visible from outside and replaceable wear parts. Do not rely on loose washers or sealant.

## Worked example: five trades between disciplines

*Utilitas*, [Chapter 14](../utilitas/part-2-the-framework/14-cross-discipline-cost-and-capability-allocation.md), explains why teams miss savings that cross a boundary. Review these five trades before you freeze the split between hardware, firmware and cloud. The figures are illustrative, so replace them with your own.

| Trade | Spend | Save |
| :--- | :--- | :--- |
| **1. Room in the processor.** Above about 85% flash, engineers hand-pack tables, give up dual-bank rollback or split regional builds | £0.80 a unit for twice the memory: £24k over 30,000 units | About £120k of engineering over four years |
| **2. Work in the device, not over the radio.** Send a 240-byte summary four times a day in place of raw bursts | £1.15 a unit for flash and DSP | £3.40 of battery, and £4.50 a year of airtime and cloud (about £16.20 over five years at 12%) |
| **3. Connectors that are quick to fit.** Use a keyed `IP68` connector in place of a gland and terminal block | £1.70 a unit | 11 minutes of installation (£11.90) and £5.04 of expected water-ingress claims |
| **4. Boards that are quick to test.** Add test pads, loopback and fast provisioning | £0.35 a unit and £28k one-off | £2.80 a unit, as test time falls from 210 to 22 seconds. Pays back at about 11,400 units |
| **5. A second source for risky parts.** Use a dual-footprint layout or a clean driver boundary | About £12k one-off | £35k for each week that the line would otherwise stand still |

[[CAPTION:Table]] Five trades in which one discipline spends and another saves.

Below very high volumes (over a million units), saving pennies on the processor seldom pays. Record each agreed trade in an ADR, signed by product, finance and engineering, so that a later cost review does not undo it.

## Compliance

| Rule | Checked by |
|------|------------|
| INT-03 | CI: generation check fails if generated files differ from committed sources |
| INT-04, INT-05 | CI: contract tests on both sides, compatibility matrix check |
| INT-07, INT-08 | Hardware change review, errata register audit |

## Checklist

Tick an item when it is true for your project. Rule IDs point to the detail above.

- [ ] Every interface has an owner and a specification in the repository (INT-01, INT-02)
- [ ] Machine-readable definitions generate code and docs, with no hand-maintained copies (INT-03)
- [ ] Interfaces are versioned, a compatibility matrix is kept, and breaking changes go through RFC (INT-04)
- [ ] Contract tests run on both sides in CI (INT-05)
- [ ] The hardware interface agreement is versioned and firmware headers are generated where possible (INT-06)
- [ ] Hardware changes are reviewed for firmware impact and recorded in the bill of materials (INT-07)
- [ ] An errata register is maintained (INT-08)
- [ ] A bring-up plan and emulation exist for new hardware (INT-09)
- [ ] Cross-site interface changes are announced with lead time (INT-10)
- [ ] Vendor documents are version-controlled or cited by exact version (INT-11)

**As Markdown.** To copy it into an issue, a pull request or a review record:

```markdown
- [ ] Every interface has an owner and a specification in the repository (INT-01, INT-02)
- [ ] Machine-readable definitions generate code and docs, with no hand-maintained copies (INT-03)
- [ ] Interfaces are versioned, a compatibility matrix is kept, and breaking changes go through RFC (INT-04)
- [ ] Contract tests run on both sides in CI (INT-05)
- [ ] The hardware interface agreement is versioned and firmware headers are generated where possible (INT-06)
- [ ] Hardware changes are reviewed for firmware impact and recorded in the bill of materials (INT-07)
- [ ] An errata register is maintained (INT-08)
- [ ] A bring-up plan and emulation exist for new hardware (INT-09)
- [ ] Cross-site interface changes are announced with lead time (INT-10)
- [ ] Vendor documents are version-controlled or cited by exact version (INT-11)
```


## Applying to personal projects and AI agents

### Personal projects

Starts at the **Standard** profile (see [personal-projects.md](personal-projects.md)). Write down any boundary that another module, script, agent or device relies on (an API, a file format, a register map). Keep datasheet versions in `docs/reference/` or link them by version.

### AI agents

- Do not change a documented interface without an ADR or RFC and a version bump (INT-04).
- Regenerate generated interface files instead of editing them (INT-03).
- Add or update contract tests on both sides when touching an interface (INT-05).
- Cite datasheets and errata by ID and version (INT-11).

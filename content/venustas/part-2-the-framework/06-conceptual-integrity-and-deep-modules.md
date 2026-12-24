---
title: "Chapter 6: Conceptual Integrity and Deep Modules"
---

# Chapter 6: Conceptual Integrity and Deep Modules

Every boundary you draw inside a system creates an interface. Draw boundaries along the wrong seams, and every change forces engineers to read five files at once. Draw them cleanly around changeable secrets, and a twenty-person multi-disciplinary system remains as calm to reason about in Year 6 as it was in Month 3.

---

## Designing deep modules around hidden secrets

Combine David Parnas's rule of **information hiding** with John Ousterhout's rule of **deep modules**, and a practical design method emerges immediately:

1. **List the design secrets most likely to change or cause error:** Specific silicon registers, bus timing quirks, retry back-off timers, flash erase-block sizes, cryptographic key storage mechanics, wire serialisation formats, or cloud database engines.
2. **Assign each secret to exactly one module** whose internal implementation owns that secret completely.
3. **Give that module the narrowest, clearest interface possible** expressed strictly in timeless domain concepts rather than implementation mechanics.

Compare two real C interfaces for reading calibrated wayside point-machine motor current:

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

Look at what the second interface achieves in ten lines:

- **Zero hardware leakage:** Swap the `SPI` `ADS8688` converter for an internal `DMA`-driven microcontroller `ADC` or isolated sigma-delta modulator on Hardware Revision D, and **zero lines of caller code change.**
- **Unambiguous integer SI units (`milliamps`):** No floating-point rounding surprises, no raw `16-bit` counts escaping into cloud payloads, and no confusion over scaling factors.
- **Deterministic fault states:** Callers handle four meaningful physical conditions (`OK`, `OPEN`, `SATURATED`, `HW_FAULT`) rather than guessing what `0xFFFF` or a hung bus means.

```iceberg waterline="motor_current_read_ma()"
above: Channel in
above: Milliamps out
above: Four clear results
below: SPI or DMA transfers
below: Which ADC is fitted
below: Calibration and gain
below: Board revision
below: Bus retries
```
[[CAPTION:Figure]] The deep version of the module. Everything below the line can change without touching a caller.

---

## Pull complexity downward, never push it onto callers

When designing a module boundary, engineers often face a temptation: when an edge case gets tricky (such as partial buffer writes, bus contention, or counter wrap-around), expose an extra configuration parameter or error code and make the caller deal with it.

Resist that urge. Most modules have **one author and many callers** over a ten-year life. Pushing complexity upward multiplies cognitive load across every caller site and guarantees that at least one caller will forget to handle the edge case properly. Pulling complexity downward - handling alignment, retries, bounds checking, and safe defaults cleanly inside the module once - shrinks system-wide mental effort dramatically.

Apply three checks at every interface review:

- **Can we remove a parameter or setup step** by choosing a safe invariant inside the module?
- **If an internal dependency changes tomorrow,** do any types, error codes, or header includes in our public interface give the secret away?
- **Can a caller misuse this interface accidentally** (for example, calling functions in the wrong order or passing raw uncalibrated units), and can the type system or state machine make that misuse impossible to compile?

---

## Stewarding conceptual integrity through bought-in, in-team ARBs

Deep modules keep individual components clean; **conceptual integrity** keeps the whole system speaking one coherent dialect across error handling, concurrency, units, logging, and security boundaries.

Organisations routinely wreck conceptual integrity in one of two opposite ways:

1. **Laissez-faire local anarchy:** Every squad invents its own conventions, leaving maintainers to translate across six incompatible styles.
2. **Ivory-tower architecture committees:** Detached enterprise architects who have not debugged a target board or merged production code in four years summon teams to monthly tribunal presentations, handing down abstract mandates without sharing delivery accountability.

As *Firmitas* (Chapter 16) established for governance authority, **an Architecture Review Board (`ARB`) works only when it lives inside the delivery team, never outside it.**

In *Venustas*, architectural coherence is stewarded by active principal and lead engineers across hardware, firmware, and software who:

- **Carry direct skin in the game** for the product's operational health and maintainability.
- **Keep shared system-wide conventions tiny and sharp** (`5` to `8` pages of non-negotiable invariants on units, timebases, error propagation, concurrency model, and security boundaries - automated in CI wherever possible).
- **Review boundary changes peer-to-peer in working design sessions** around actual interface headers, schematics, and concise Architecture Decision Records (`ADRs`), never slideware theatre.
- **Pair directly with engineers** when a gnarly boundary problem arises, helping cut complexity down rather than issuing unfunded edicts from the touchline.

Chapter 7 brings this deep-module and stewardship discipline straight to the seam where digital logic meets physical silicon: hardware, firmware, and software co-design.

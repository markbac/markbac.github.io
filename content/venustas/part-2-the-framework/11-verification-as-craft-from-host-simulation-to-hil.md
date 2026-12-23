---
title: "Chapter 11: Verification as Craft: From Host Simulation to Hardware-in-the-Loop"
---

# Chapter 11: Verification as Craft: From Host Simulation to Hardware-in-the-Loop

Ask an embedded or systems team why nobody cleaned up a tangled 800-line state machine last month, and you will rarely hear *"we like messy code."* You will hear: *"Touching that file means flashing four board variants on the lab bench and running manual signal-generator checks all afternoon - it is safer not to touch it."*

Fear of breaking subtle behaviour is the number-one preservative of legacy rot. When verification takes four hours of manual hardware queuing, engineers minimise risk by making tiny, defensive `#ifdef` edits (`Chapter 1`). When deterministic verification runs on a laptop in **two seconds**, engineers refactor fearlessly every day.

In *Venustas*, testability is not a quality-assurance phase bolted on at the end; it is an **architectural property of deep, decoupled modules.**

---

## The three-tier physical-digital verification pyramid

Fast, trustworthy feedback across hardware, firmware, and cloud software relies on putting each class of defect into the fastest tier capable of catching it deterministically:

```mermaid
flowchart TD
    T3["Tier 3: Automated Hardware-in-the-Loop (HIL) & Fault Injection (5%)<br>Real PCBs + programmable PSU brown-out, bus noise & RF attenuation<br>(Nightly / Gate merges: minutes)"]
    T2["Tier 2: Virtualised Target & Contract Emulators (15%)<br>QEMU / Renode + executable ICD sensor/cloud simulators<br>(Every PR: < 60 seconds)"]
    T1["Tier 1: Native Off-Target Host Simulation & Fuzzing (80%)<br>Portable C/Rust domain, FSM, DSP & framing compiled natively w/ ASan/UBSan<br>(Every save on laptop: < 3 seconds)"]

    T1 --> T2 --> T3

    style T1 fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style T2 fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style T3 fill:#EEEDFE,stroke:#534AB7,color:#3C3489
```

### Tier 1: Sub-second off-target host execution (`~80%` of checks)

Because Chapter 7 isolated silicon registers behind narrow, domain-named Hardware Abstraction Layer (`HAL`) headers, `85%` to `90%` of embedded firmware - state machines, spectral DSP algorithms, protocol framing, alarm hysteresis, configuration validation, and wear-levelling journals - is **pure, portable C or Rust** with zero hardware headers.

Compile that portable core natively on every engineer's workstation and CI runner (`gcc / clang -fsanitize=address,undefined` or `cargo test`) alongside deterministic fake time (`virtual_clock_advance_ms(5000)`):

- Three hundred state-machine, boundary, and corrupted-packet fuzz tests execute in **1.4 seconds** before the engineer even switches windows.
- Thirty-day counter wrap-arounds, leap-second edge cases, and out-of-order retry bursts run in milliseconds without waiting thirty days on a bench.

### Tier 2: Virtual targets and executable ICD contract emulators (`~15%`)

Where cross-task RTOS scheduling, flash sector layout, or firmware-to-cloud wire contracts matter, run target binaries inside deterministic instruction/bus emulators (`Renode` or `QEMU`) wired directly to the **shared executable ICD contract test suite** (`Chapter 7`).

If a firmware pull request alters a `CBOR` telemetry field or retry handshake in a way that breaks cloud ingestion, Tier 2 fails inside forty-five seconds on the pull request - years before a customer sees it.

### Tier 3: Automated Hardware-in-the-Loop (`HIL`) and physical fault injection (`~5%`)

Host simulation never replaces physical electrons. Real silicon errata, DMA bus contention, crystal startup drift at `-30 degC`, and power-rail droop require real copper.

Reserve your automated HIL racks for verifying what **only real hardware can prove**, and wire them for **active physical fault injection** rather than sunny-day smoke tests alone:

- Programmable DC power supplies ramping slowly through brown-out thresholds (`e.g. 3.3 V -> 2.1 V -> 1.8 V -> 3.3 V`) mid-flash-write to prove atomic dual-bank recovery (`Chapter 9`).
- Relay matrices injecting open-circuit sensors, shorted `RS-485` lines, and programmable RF attenuators simulating tunnel entry/exit without a human unplugging cables.

---

## Testing behaviour at deep boundaries, never fragile internal mocks

Many teams invest heavily in unit tests and *still* hate refactoring because every internal cleanup breaks fifty brittle mock assertions (`expect_call(spi_write_byte, 0x42)`).

Mocking internal helper functions couples your test suite directly to today's private implementation details - turning tests from a safety net into concrete poured around your ankles.

Follow one crisp rule: **test exclusively across public deep-module interfaces using lightweight stateful fakes rather than call-sequence mocks.** Feed calibrated input waveforms or simulated bus frames in at the top of the module, advance virtual time, and assert observable output states and invariants at the boundary:

```c
/* BRITTLE MOCK: breaks whenever internal SPI framing or retry helper is refactored */
expect_call(spi_select_cs, 0);
expect_call(spi_tx_byte, 0x42);
expect_call(spi_rx_u16, 0x08F0);

/* STATEFUL BOUNDARY FAKE: survives any internal rewrite, executes in < 1 ms */
fake_sensor_set_current_ma(1850);
fake_clock_advance_ms(250);
motor_monitor_step();
ASSERT_EQ(alarm_sink_last_code(), ALARM_OVERCURRENT_WARN);
```

When you rewrite the internal filtering algorithm tomorrow to make it twice as simple, **100% of your behavioural tests stay green without editing a single test line.**

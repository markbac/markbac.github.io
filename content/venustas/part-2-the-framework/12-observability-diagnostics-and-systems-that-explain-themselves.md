---
title: "Chapter 12: Observability, Diagnostics, and Systems That Explain Themselves"
---

# Chapter 12: Observability, Diagnostics, and Systems That Explain Themselves

Nothing betrays poor engineering craft faster than a deployed device going silent on a customer's asset, getting unbolted and shipped back to the factory, sitting on a senior engineer's desk, powering up cleanly on bench power, and getting stamped **"No Fault Found" (`NFF`)**.

As *Utilitas* (Chapter 9) calculated, NFF van visits drain hundreds of thousands of pounds from lifecycle margins. In *Venustas*, a silent mystery failure is an **architectural defect in self-explanation.**

Systems built for maintaining **explain themselves under stress** - both locally to a technician in the rain and remotely over constrained telemetry links - without needing a debugger cable or six veterans in a war room.

---

## Four architectural building blocks of self-explaining systems

Even on a microcontroller with `64 KB` of RAM and `2 KB/day` of radio budget, four compact mechanisms eliminate ninety percent of field diagnostic guesswork.

### 1. Persistent post-mortem crash and reset tombstones

Every unexpected reset - hard fault, stack overflow guard hit, watchdog timeout, brown-out comparator trip, or failed assertion - must record a compact, CRC-protected **Crash Tombstone (`64` bytes in the layout below)** in retained `.noinit` SRAM, persisted safely to a dedicated non-volatile flash ring on the **next clean early boot**:

```c
typedef struct {
    uint32_t magic;            /* 0xDEADBEEF: valid tombstone present */
    uint32_t reset_cause;      /* MCU RCC/CSR bits (BOR, IWDG, HARDFAULT) */
    uint32_t pc;               /* Faulting program counter */
    uint32_t lr;               /* Link register */
    uint8_t  git_sha[8];       /* Truncated build commit ID for symbol lookup */
    uint16_t rail_mv;          /* Last ADC supply rail sample before fault */
    int16_t  board_degc_x10;   /* Board temperature in 0.1 degC */
    uint8_t  fsm_ring[16][2];  /* Last 16 (state_id, event_id) transitions */
    uint32_t crc32;            /* Integrity check across fields above */
} crash_tombstone_t;

_Static_assert(sizeof(crash_tombstone_t) == 64, "tombstone layout changed");

__attribute__((section(".noinit"))) static crash_tombstone_t g_tombstone;
```

```mermaid
---
config:
  packet:
    bitsPerRow: 16
    bitWidth: 48
---
packet
0-3: "magic"
4-7: "reset_cause"
8-11: "pc"
12-15: "lr"
16-23: "git_sha[8]"
24-25: "mV"
26-27: "degC"
28-59: "fsm_ring[16][2]"
60-63: "crc32"
```
[[CAPTION:Figure]] The 64-byte tombstone, 16 bytes to a row. The numbers are byte offsets, `mV` is `rail_mv`, and `degC` is `board_degc_x10`.

Two hard-won embedded safety rules govern HardFault capture: **never attempt flash erase/write inside a HardFault handler** (flash may be locked, interrupts are masked, and supply voltage may be drooping toward brown-out), and **validate stack-pointer bounds before dereferencing the stacked exception frame** so a stack overflow does not trigger an infinite double-fault lockup. Write the struct cleanly to `.noinit` RAM, reset via watchdog or `NVIC_SystemReset()`, and commit the verified tombstone from `.noinit` RAM to flash once rails and clocks stabilise on the next boot.

On next healthy connection, firmware includes that compact tombstone automatically in its priority diagnostic frame. Instead of *"Unit #4182 rebooted twice on Tuesday, no idea why"*, engineers read: *"Build `a91f4c2` tripped window watchdog inside `modem_tls_poll` after 4,100 ms stall at `2,710 mV` supply droop and `-18 degC`."* Root cause takes twenty minutes instead of three weeks.

### 2. Monotonic boundary health counters (not text-log spam)

Shipping megabytes of unstructured ASCII `printf("Error in read\n")` logs over constrained cellular or industrial buses wastes battery and tells you almost nothing statistically.

Define a compact, versioned array of **32-bit saturating or wrapping monotonic health counters** across every hardware and protocol seam, transmitted once per heartbeat:

- Bus integrity: `spi_crc_err_cnt`, `i2c_bus_recovery_cnt`, `rs485_framing_err_cnt`.
- Power & thermal: `solar_charge_mah_today`, `battery_internal_r_mohm` (estimated from voltage sag during known radio TX pulses), `min_vcc_mv_24h`.
- Connectivity: `cell_attach_attempts`, `cell_attach_failures`, `tls_session_resumptions`, `ota_chunk_retries`.

Watching `battery_internal_r_mohm` rise steadily six weeks before cold-weather voltage collapse - or seeing `rs485_framing_err_cnt` climb on one specific pump kiosk after heavy rain - lets maintenance crews fix degraded cabling on a routine daytime round before a single alarm drops.

### 3. Fault-containment bulkheads

In fragile architectures, a fault in a non-critical subsystem brings down the entire node: a full non-volatile log partition blocks sensor sampling, or a hung cellular base station starves the local safety relay loop.

Enforce strict **fault-containment bulkheads** across priorities and storage:

- Isolate safety-critical or primary sensing state machines in independent hardware watchdogs/partitions (`or dedicated MCUs`) with zero blocking calls into network or filesystem tasks.
- Use fixed-size circular ring buffers that overwrite oldest diagnostic trace entries deterministically rather than failing when full.
- Implement exponential back-off with jitter (`plus Chapter 7's hardware peripheral power-cycle switch`) on external radios so network outages never induce battery-draining retry storms.

### 4. Unambiguous human-facing field states

For the technician standing in front of the unit without a laptop, map internal health onto a tiny, unmistakable physical grammar (`for example: solid green = healthy & reporting; slow amber blink = local sensing healthy, backhaul queued/offline; double red blink = sensor cable open/short; dark/fast red = power rail below floor`) plus a read-only local diagnostic summary (`NFC` or isolated service port) showing live sensor engineering units and last fault code.

When a technician can see in ten seconds *"unit is healthy; sensor cable Channel 2 is open-circuit three metres down the conduit"*, healthy hardware stays bolted on the asset and only real faults come back to the bench.

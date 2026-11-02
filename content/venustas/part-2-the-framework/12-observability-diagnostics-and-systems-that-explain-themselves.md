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

Every unexpected reset - hard fault, stack overflow guard hit, watchdog timeout, brown-out comparator trip, or failed assertion - must write a compact, CRC-protected **Crash Tombstone (`128` to `256` bytes)** into retained no-init RAM and a dedicated non-volatile flash ring *before* rebooting:

- Exact hardware reset-cause register (`BOR`, `IWDG`, `PINRST`, `SFTRST`).
- Faulting program counter (`PC`), link register (`LR`), and build Git commit SHA (`8-byte` binary ID) so automated symbol servers map the exact source line instantly.
- Active RTOS task ID, stack high-water marks across all tasks, supply rail millivolts, and board temperature at the instant of fault.
- The last sixteen `(state_id, event_id, timestamp_delta)` transitions from the deterministic state machine (`Chapter 7`).

On next healthy boot, firmware includes that `200-byte` tombstone automatically in its priority diagnostic frame. Instead of *"Unit #4182 rebooted twice on Tuesday, no idea why"*, engineers read: *"Build `a91f4c2` tripped window watchdog inside `modem_tls_poll` after 4,100 ms stall at `2,710 mV` supply droop and `-18 degC`."* Root cause takes twenty minutes instead of three weeks.

### 2. Monotonic boundary health counters (not text-log spam)

Shipping megabytes of unstructured ASCII `printf("Error in read\n")` logs over constrained cellular or industrial buses wastes battery and tells you almost nothing statistically.

Define a compact, versioned array of **32-bit saturating or wrapping monotonic health counters** across every hardware and protocol seam, transmitted once per heartbeat:

- Bus integrity: `spi_crc_err_cnt`, `i2c_bus_recovery_cnt`, `rs485_framing_err_cnt`.
- Power & thermal: `solar_charge_mah_today`, `battery_internal_r_mohm` (estimated from voltage sag during known radio TX pulses!), `min_vcc_mv_24h`.
- Connectivity: `cell_attach_attempts`, `cell_attach_failures`, `tls_session_resumptions`, `ota_chunk_retries`.

Watching `battery_internal_r_mohm` rise steadily six weeks before cold-weather voltage collapse - or seeing `rs485_framing_err_cnt` climb on one specific pump kiosk after heavy rain - lets maintenance crews fix degraded cabling on a routine daytime round before a single alarm drops!

### 3. Fault-containment bulkheads

In fragile architectures, a fault in a non-critical subsystem brings down the entire node: a full non-volatile log partition blocks sensor sampling, or a hung cellular base station starves the local safety relay loop.

Enforce strict **fault-containment bulkheads** across priorities and storage:

- Isolate safety-critical or primary sensing state machines in independent hardware watchdogs/partitions (`or dedicated MCUs`) with zero blocking calls into network or filesystem tasks.
- Use fixed-size circular ring buffers that overwrite oldest diagnostic trace entries deterministically rather than failing when full.
- Implement exponential back-off with jitter (`plus Chapter 7's hardware peripheral power-cycle switch`) on external radios so network outages never induce battery-draining retry storms.

### 4. Unambiguous human-facing field states

For the technician standing in front of the unit without a laptop, map internal health onto a tiny, unmistakable physical grammar (`for example: solid green = healthy & reporting; slow amber blink = local sensing healthy, backhaul queued/offline; double red blink = sensor cable open/short; dark/fast red = power rail below floor`) plus a read-only local diagnostic summary (`NFC` or isolated service port) showing live sensor engineering units and last fault code.

When a technician can see in ten seconds *"unit is healthy; sensor cable Channel 2 is open-circuit three metres down the conduit"*, healthy hardware stays bolted on the asset and only real faults come back to the bench.

Chapter 13 turns from self-explaining runtime systems to keeping human-written models, documentation, and coding standards equally alive, clear, and friction-free.

---
title: "Chapter 7: Hardware, Firmware, and Software Co-Design as One Craft"
---

# Chapter 7: Hardware, Firmware, and Software Co-Design as One Craft

In too many companies, electronics engineers finish a schematic, route the printed circuit board (`PCB`), order prototypes, and toss a forty-page datasheet PDF over the partition with a cheerful *"firmware can handle the rest in software."* Six months later, firmware tosses a cryptic binary packet format over the next partition with *"cloud can parse those flags in Python."*

Every throw over a wall turns a five-minute co-design conversation into years of ugly software workarounds (`Chapter 1`). Enduring physical-digital products treat **electronics, embedded firmware, and application/cloud software as one unified design surface**, partitioned deliberately before copper or schemas freeze.

---

## Designing hardware for software clarity and debuggability

Good electronics engineers design circuits not merely to function when everything goes right, but to remain **observable, deterministic, and debuggable** when subtle faults strike three years later. Six inexpensive hardware provisions transform firmware clarity across a product's life:

1. **Interrupt and DMA-friendly pin allocation co-signed with firmware:** Never route a high-rate pulse, fault line, or serial bus onto a non-interrupt pin or shared blocking expander (`Chapter 1`'s `I2C` trap) without checking the firmware concurrency budget first. Freeze pin mux tables jointly in version control before layout starts.
2. **Dedicated trace and diagnostic pins accessible on assembled boards:** Expose Serial Wire Viewer (`SWO`), a dedicated non-multiplexed diagnostic `UART`, and three or four spare GPIO timing-probe pads on standard pogo/header footprints so engineers can measure exact interrupt latency and state transitions on an oscilloscope in seconds.
3. **Hardware-readable board revision and variant straps:** Place three cheap resistor-divider or GPIO strap pins on every PCB spin so firmware reads exact hardware revision (`Rev A`, `Rev B`, `Rev C`) deterministically at boot rather than requiring separate per-board firmware binaries.
4. **Clean power-domain isolation and brown-out signalling:** Provide an early power-fail comparator interrupt (`10–20 ms` ahead of rail collapse from hold-up capacitance) so firmware can flush last-gasp fault counters cleanly without corrupting non-volatile flash.
5. **Independent hardware watchdog with testable windowing:** Ensure runaway interrupt storms cannot pat the watchdog accidentally, and let factory/HIL self-tests verify watchdog reset paths deterministically.
6. **Software-controllable peripheral reset lines:** Never hardwire an external cellular modem, Ethernet PHY, or smart sensor's `RESET` or power-enable pin straight to `VCC`. Give firmware a clean GPIO/load-switch transistor to hard-power-cycle wedged external silicon in the field without needing a human van visit.

---

## Firmware architecture: clean seams and explicit state machines

Embedded firmware sits in the hardest seat in engineering: constrained by microamps, kilobytes, and hard real-time deadlines on one side, yet expected to evolve cleanly via Over-the-Air (`OTA`) updates for a decade on the other. Four structural practices keep firmware comprehensible by all:

### 1. Split the Hardware Abstraction Layer (`HAL`) by domain role, not silicon vendor

Vendor-supplied SDKs (`STM32Cube`, `nRFx`, `ESP-IDF`) are chip drivers, **not** your architectural boundary. Letting vendor types (`UART_HandleTypeDef`, `nrfx_spim_t`) leak into application files locks your domain logic to one silicon family and prevents desktop unit testing (`Chapter 11`). Wrap hardware behind thin, domain-named interfaces (`radio_link.h`, `nonvolatile_journal.h`, `heater_relay.h`) that compile identically against target silicon drivers *and* host POSIX/mock implementations.

### 2. Replace boolean flag soup with explicit, table-driven state machines

Nothing rots embedded or distributed code faster than implicit state scattered across eight boolean variables (`if (modem_ready && !ota_pending && retry_cnt < 3 && !low_batt_lockout)`). Express every protocol lifecycle, power mode, and safety sequence as an **explicit finite state machine** with named states, named events, deterministic transition tables, and logged illegal-event handlers. Any engineer can draw the state table on a whiteboard in five minutes and test every transition exhaustively on a laptop:

```c
/* Explicit transition table replacing scattered boolean flags */
typedef enum { ST_SLEEP, ST_ATTACH, ST_TX_WAIT, ST_BACKOFF } link_state_t;
typedef enum { EV_WAKE, EV_MODEM_UP, EV_TX_OK, EV_TX_FAIL, EV_TIMEOUT,
               EV_RETRY_DUE, EV_LOW_BATT } link_evt_t;

typedef struct {
    link_state_t from;
    link_evt_t   evt;
    link_state_t to;
    void       (*action)(void);
} link_rule_t;

static const link_rule_t k_link_table[] = {
    { ST_SLEEP,   EV_WAKE,      ST_ATTACH,  modem_power_on        },
    { ST_SLEEP,   EV_LOW_BATT,  ST_SLEEP,   defer_next_wake       },
    { ST_ATTACH,  EV_MODEM_UP,  ST_TX_WAIT, tx_queued_frame       },
    { ST_ATTACH,  EV_TIMEOUT,   ST_BACKOFF, modem_off_and_backoff },
    { ST_ATTACH,  EV_LOW_BATT,  ST_SLEEP,   abort_and_sleep       },
    { ST_TX_WAIT, EV_TX_OK,     ST_SLEEP,   modem_power_off       },
    { ST_TX_WAIT, EV_TX_FAIL,   ST_BACKOFF, modem_off_and_backoff },
    { ST_TX_WAIT, EV_TIMEOUT,   ST_BACKOFF, modem_off_and_backoff },
    { ST_TX_WAIT, EV_LOW_BATT,  ST_SLEEP,   abort_and_sleep       },
    { ST_BACKOFF, EV_RETRY_DUE, ST_ATTACH,  modem_power_on        },
    { ST_BACKOFF, EV_LOW_BATT,  ST_SLEEP,   abort_and_sleep       },
};
```

```mermaid
stateDiagram-v2
    direction LR
    state "SLEEP (modem off)" as Sleep
    state "ATTACH (modem on)" as Attach
    state "TX_WAIT (modem on)" as TxWait
    state "BACKOFF (modem off)" as Backoff
    [*] --> Sleep
    Sleep --> Attach: WAKE
    Attach --> TxWait: MODEM_UP
    TxWait --> Sleep: TX_OK
    Attach --> Backoff: TIMEOUT
    TxWait --> Backoff: TX_FAIL or TIMEOUT
    Backoff --> Attach: RETRY_DUE
    Attach --> Sleep: LOW_BATT
    TxWait --> Sleep: LOW_BATT
    Backoff --> Sleep: LOW_BATT
```
[[CAPTION:Figure]] The same transition table as a state diagram. `LOW_BATT` in `SLEEP` only defers the next wake, so it is not drawn.

Every state has a way out, and both powered states (`ST_ATTACH` and `ST_TX_WAIT`) also exit on timeout and low battery, so a lost event cannot leave the modem powered overnight. Any unexpected `(state, event)` pair falls through to a single logged fault counter. Check both properties in the host test: no state without an exit, and no powered state without a timeout.

### 3. Enforce deterministic memory and concurrency rules

Dynamic heap fragmentation (`malloc`/`free` churn over months of uptime) and unconstrained shared mutable globals across interrupt service routines (`ISRs`) breed Heisenbugs that trigger once every forty days in the field.

- Allocate buffers statically or from fixed-block pools sized at boot.
- Keep `ISRs` tiny (`read register -> push immutable event into lock-free ring buffer -> wake task`), ban blocking calls inside interrupts, and pass data between RTOS tasks via typed message queues rather than shared globals guarded by hopeful mutex discipline.

### 4. Track resource budgets continuously in CI

Treat flash usage, static RAM, worst-case stack depth (`-fstack-usage`), and sleep-current profiles as **automated build budgets** checked on every pull request - catching a `14 KB` library bloat on the afternoon it is proposed rather than two weeks before release when flash hits `99.8%`.

---

## One coherent contract from edge sensor to cloud service

Extend the exact same boundary discipline across the air gap between embedded firmware and cloud/enterprise software:

- **Self-describing, versioned, unit-explicit wire schemas:** Never ship unversioned raw C structs (`#pragma pack`) over networks. Use compact, schema-governed binary framing (`CBOR` or `Protobuf`) generated from a single shared repository definition, carrying explicit schema version tags and SI engineering units so firmware and cloud deploy independently without version-string hacks (`Chapter 1`):

```cddl
; Shared wire contract (schema/telemetry_v2.cddl) -> generates C & Python codecs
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

- **Idempotent ingestion and explicit edge sequence numbers:** Wireless networks drop, duplicate, and reorder packets routinely. Designing telemetry frames with monotonic sequence IDs and timestamps makes cloud ingestion naturally idempotent and gap-aware.

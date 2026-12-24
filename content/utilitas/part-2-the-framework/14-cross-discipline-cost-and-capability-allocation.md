---
title: "Chapter 14: Cross-Discipline Cost and Capability Allocation"
---

# Chapter 14: Cross-Discipline Cost and Capability Allocation

In compartmentalised organisations, hardware engineers try to minimise bill of materials (`BOM`), firmware engineers try to fit inside whatever flash and milliamp budget hardware froze, mechanical engineers optimise enclosure tooling cost, manufacturing engineers fight test-time bottlenecks after boards arrive, and cloud engineers autoscale servers without checking cellular SIM bills.

Every discipline hits its local target, and the combined product costs forty percent more over its life than it needed to.

Systems thinking in *Utilitas* treats **hardware, mechanics, factory test, firmware, radio backhaul, and cloud** as a single coupled economic equation. Moving fifty pence of spending across a discipline boundary routinely saves ten pounds on the other side.

---

## Five high-leverage cross-discipline trade-offs

Before freezing system partitioning at Gate 1, bring leads from hardware, firmware, mechanical, manufacturing, and cloud/operations around one table to run five explicit cross-boundary trade-offs.

### 1. Silicon headroom versus firmware NRE and lifecycle agility

Shaving `£0.80` off a microcontroller by picking a part that runs at `88%` flash and `91%` RAM utilisation on launch day is classic false economy below ultra-high consumer volumes (`> 1m` units).

Once flash crosses `85%`, firmware velocity collapses: engineers spend weeks hand-packing lookup tables, disabling compiler debug symbols, sacrificing dual-bank atomic over-the-air (`OTA`) rollback safety, or maintaining three fragmented regional firmware builds (`+£120,000` sustaining NRE over four years). Across `30,000` industrial units, spending `£0.80` (`£24,000` total fleet BOM) for `2x` flash/RAM headroom saves five times its cost in engineering speed and preserves mid-life feature revenue.

### 2. Edge compute and storage versus radio energy and cloud op-ex

Every byte transmitted over cellular, satellite, or LPWAN carries three recurring prices: **joules from the battery**, **pence on the airtime tariff**, and **ingestion/storage cycles in the cloud**.

Adding `£1.15` of external `NOR` flash and DSP headroom on the PCB so firmware computes compact spectral health features locally - transmitting `240-byte` CBOR summaries four times a day instead of raw waveform bursts every five minutes - routinely:

- Cuts cellular data and cloud ingestion bills by `£4.50` per unit per year (`£22.50` undiscounted / `~£16.20` PV over five years).
- Shrinks primary battery capacity needed by `60%` (saving `£3.40` immediately on lithium cells and enclosure volume).

Spending `£1.15` on silicon saves `£3.40` on day-one battery BOM **and** `£16.20` in lifecycle op-ex - a net gain of **`+£18.45` per unit** invisible to any siloed BOM review.

```chart type=waterfall title="Edge computing: net gain per unit, £" unit="£" height=300
Flash and DSP | -1.15
Smaller battery | +3.40
Airtime and cloud | +16.20
Net gain | =18.45
```
[[CAPTION:Figure]] A hardware review sees only the first bar.

### 3. Enclosure and connector mechanics versus depot installation and ingress RMA

Mechanical cost reductions that complicate installation or environmental sealing fail field economics almost immediately.

Suppose replacing a fiddly cable-gland terminal block (`£1.40` BOM, `14 minutes` trackside wiring in cold rain, `3%` human torque/seal error rate) with a keyed bayonet `IP68` quick-connect receptacle costs `£3.10` (`+£1.70` unit BOM delta).

Check the customer and warranty side of the ledger:

- Cutting installation labour by `11 minutes` at `£65/hour` burdened technician cost saves the operator **`£11.90` per unit on day one** (sharpening customer value immediately).
- Dropping moisture-ingress warranty claims from `3.0%` to `0.2%` at `£180` per field call-out saves **`£5.04` per unit in expected warranty cost**.

Net economic gain from the `£1.70` connector upgrade: **`+£15.24` per unit** across operator installation and supplier warranty combined.

### 4. Design for Testability (`DFT`) on PCB/firmware versus factory floor cost

Contract manufacturers bill assembly lines by machine-seconds and bench-operator minutes. Designing `£0.35` of pogo-pin test pads, hardware self-test loopback muxes, and fast parallel JTAG/SWD factory provisioning firmware (`£28,000` NRE) cuts per-unit end-of-line calibration and cryptographic identity injection from `210 seconds` to `22 seconds` (`£2.80` gross factory test saving, or `£2.45` net per unit after the `£0.35` pads).

Above `11,400` units, that collaboration between PCB layout, factory firmware, and production engineering pays back completely in Year 1 and yields `£217,000` net across a `100,000`-unit run while eliminating manual calibration escapes.

### 5. Supply-chain dual-sourcing NRE versus component shortage Cost of Delay

Relying on a single-sourced voltage regulator, MEMS sensor, or RF transceiver saves `£12,000` of upfront layout and driver abstraction effort. When semiconductor allocation pushes lead times to forty-two weeks mid-production, a stalled factory line burning `£35,000/week` in lost shipments loses `£420,000` in twelve weeks while engineers scramble through emergency re-certification.

Spending three days in Phase 1 designing a dual-footprint PCB land pattern or clean Hardware Abstraction Layer (`HAL`) seam for high-risk silicon is cheap structural insurance against catastrophic supply-chain delay.

---

## Running a Gate 1 System Cost & Value Allocation Workshop

Make cross-discipline economic co-design routine by holding a focused **half-day System Allocation Workshop** during Phase 1 (before freezing hardware schematics and ICDs):

1. Put the **Target Unit Cost**, **5-Year Volume Range (`P10 / P50 / P90`)**, **Weekly Cost of Delay**, and **Field Visit Cost (`£/visit`)** visibly on the whiteboard.
2. Walk every cross-boundary interface (`Sensor <-> PCB <-> Firmware <-> Enclosure <-> Factory Rig <-> Radio <-> Cloud <-> Field Technician`) asking one question: *"Where are we spending £1 inside one silo to cause £5 of cost in another - or starving £1 in one silo that would save £5 downstream?"*
3. Record agreed cross-silo budget transfers explicitly (e.g. raising PCB BOM ceiling by `£1.90` to cut battery size by `£3.10` and warranty exposure by `£4.50`) in an **Architecture Decision Record (`ADR`)** co-signed by product, finance, and engineering leads so procurement does not accidentally "value-engineer" the critical connector out six months later.

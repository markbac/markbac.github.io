---
title: "Chapter 1: The Product That Delivered On Spec and Failed Anyway"
---

# Chapter 1: The Product That Delivered On Spec and Failed Anyway

Nobody on the FreightSense-M4 programme missed a milestone.

That was what made the post-launch inquest twelve months later so unsettling for the executive board. There had been no heroic death marches, no suppressed red risks, and no surprise integration collapse in the final month. Having learned hard lessons from earlier delivery overruns, the engineering organisation had run the forty-four-week programme with genuine discipline.

The team had estimated in conditional three-point ranges (`40`, `44`, and `52` weeks). Leadership had respected those ranges, held twenty-percent operational slack, reviewed trigger-dated risks every fortnight, and frozen hardware-firmware Interface Control Documents (ICDs) before spinning printed circuit boards (PCBs). FreightSense-M4 - a ruggedised bogie-mounted vibration and brake-temperature telemetry unit for heavy rail freight wagons - shipped in week forty-five, within two percent of its approved non-recurring engineering (NRE) budget, passing every clause of its signed customer acceptance test specification.

At the launch dinner, the programme was held up as proof that engineering governance worked.

Eleven months later, only a third of the first twelve thousand shipped units were reporting usable diagnostic data. Field warranty and support costs had already wiped out projected three-year gross margin. The freight operator had frozen follow-on orders for forty thousand additional wagons, and two senior engineers had been pulled off next year's flagship product indefinitely to fight field fires.

The delivery system had held its load cleanly. Everything upstream and downstream of delivery had failed.

---

## What went into the business case

Eighteen months earlier, the product director and commercial lead had presented a crisp twelve-slide investment case to the board.

The spreadsheet projected a net present value (NPV) of `£0.72m` at a `12%` discount rate, and an internal rate of return (IRR) of `55%`. It assumed `52,000` units over five years: twelve thousand in the first year and ten thousand in each of the next four. To hit the target unit gross margin of `48%` at the `£74` price that sales believed would beat competitors, finance had set two hard constraints before engineering saw the brief:

1. **Cap upfront NRE at `£620,000`** by reusing the cellular modem daemon and cloud ingestion pipeline from an older stationary depot-monitoring product.
2. **Hold unit bill of materials (BOM) below `£38.50`** at ten-thousand-unit volume.

Neither number came from malicious intent. Both looked prudent on a single-year departmental budget. And neither had been stress-tested against ten-year physical and operational reality.

---

## Four quiet decisions that sealed the outcome

During requirements sign-off and Phase 1 design, four choices were made - each completely rational inside the incentives of the room where it occurred, and each lethal to lifecycle value.

### 1. Customer reality was mediated entirely through commercial proxies

No hardware, firmware, or user-workflow engineer ever visited a freight marshalling yard during a night shift. Commercial management worried that letting engineers speak directly with the operator's maintenance supervisors would "invite scope creep".

Instead, engineering received a forty-page commercial requirements specification distilled from procurement workshops. Clause 4.12 stated simply: *"Each sensor node shall pair with a wagon axle identifier via handheld tablet over Bluetooth Low Energy during depot installation."*

In a warm office lab, the six-step pairing screen worked every time in forty seconds. In a sleet-swept marshalling yard at 02:00 - where technicians wore thick oil-resistant gauntlets, worked under sodium floodlights beside thirty identical steel bogies simultaneously advertising Bluetooth beacons, and had ninety seconds per wagon before shunting - the workflow was unusable. Technicians accidentally paired sensors to adjacent wagons, gave up when wet touchscreens rejected gloved input, or left units uncommissioned altogether.

### 2. Both sides filled an ambiguous specification gap in opposite directions

Clause 6.3 of the contract stated: *"Platform shall deliver automated maintenance alerts into the operator's fleet management environment."*

When signing the contract, the customer's fleet engineering head read those twelve words and assumed FreightSense-M4 would map bearing and brake anomalies directly onto their existing SAP Plant Maintenance asset hierarchy, suppressing duplicate alarms during shunting and generating prioritised depot work orders.

When pricing the bid, the supplier's commercial team read the exact same twelve words and priced a basic outbound JSON webhook firing raw threshold events whenever vibration crossed a static limit.

Both interpretations satisfied the literal English on the page. When the first two thousand wagons went live, a single rough track joint triggered four hundred raw webhook alerts in six minutes, flooding the operator's control room. Operations staff muted the feed on day four. Four months of unbudgeted engineering and commercial dispute followed over who owned the translation layer.

### 3. Saving £2.30 on the BOM and £90,000 on NRE multiplied ten-year operating cost

To squeeze unit hardware cost under the `£38.50` ceiling, leadership approved two economies: potting a lower-capacity non-replaceable primary lithium cell inside the enclosure (`saving £1.75` per unit) and removing pogo-pin boundary-scan test pads and automated calibration hooks (`saving £0.55` on board area and connector cost). Simultaneously, to stay inside the `£620,000` NRE cap, the team was instructed to reuse the stationary depot product's cellular daemon unchanged.

On a moving freight wagon spending eighteen hours a day inside zero-coverage tunnels, cuttings, and steel-roofed sidings, that stationary daemon executed aggressive synchronous connection retries every ninety seconds whenever signal dropped. Nobody had modelled radio energy per retry across realistic route coverage profiles, because the reused component was treated as "free and already proven".

Meanwhile, stripping the factory test pads meant contract-manufacturing operators had to flash and calibrate each unit manually over a slow serial harness, adding three minutes and forty seconds of bench time per unit - costing `£3.90` in assembly factory charges for every `£0.55` saved on silicon and copper.

Worse followed in the field. Under real tunnel/siding retry behaviour, potted batteries began dying at month ten rather than year seven. Replacing a dead potted sensor on an operational freight wagon required taking the wagon out of revenue service onto a maintenance road at a contractual field-service cost of `£185` per visit. Saving `£1.75` on the cell and `£90,000` on firmware NRE created an unbudgeted `£2.2m` warranty liability on the first batch alone.

### 4. Meanwhile, engineering perfected the one subsystem that was already good enough

Ironically, while battery economics and depot commissioning went unexamined, the cloud analytics team spent fourteen engineer-months building a custom multi-tenant time-series storage engine capable of sub-millisecond query latency across ten million concurrent sensors.

Total fleet size across the entire addressable UK and European rail freight niche would never exceed `150,000` sensors reporting four times an hour. An off-the-shelf managed PostgreSQL instance with TimescaleDB at `£400` a month met every requirement with two orders of magnitude to spare. Capable engineers, insulated from unit economics and acting as if they had unlimited runway, poured scarce talent into technical elegance where "good enough" had been passed months earlier.

```chart type=bar title="FreightSense-M4: one saving and its consequence, £k" unit="k" colours=blue
Saved on firmware NRE | 90
Unbudgeted battery replacement | 2200
```
[[CAPTION:Figure]] The R&D budget kept the saving. The warranty budget paid for it two financial years later.

---

## Why delivery governance alone did not catch it

Look closely at why standard delivery governance missed all four failures:

- **Every requirement in the specification was testable and verified** - the specification itself described the wrong operational workflow and hid an unpriced integration gap.
- **Every schedule estimate was honest and met** - the team estimated accurately how long it would take to shoehorn the wrong daemon and build an unnecessary storage engine.
- **Capital expenditure hit its target** - because accounting silos rewarded the R&D budget for saving `£90,000` upfront while charging the resulting `£2.2m` battery replacement disaster to a separate post-sales warranty cost centre two financial years later.

FreightSense-M4 had half of *Firmitas*. Its commitments were honest, its people had slack, and its risks were reviewed on time. That half held firm.

The other half was missing. *Firmitas* also asks engineers to see the work at first hand and to close every gap in the specification before anyone commits (Book I, Chapter 11). Done properly, that would have caught the pairing screen and the disputed alerts.

It would not have caught everything. Nothing in good delivery tells you that a cheaper battery will cost far more later, or that a data store is already good enough. A team can plan well, specify well, and still build something that does not pay.

That is the gap *Utilitas* fills. FreightSense-M4 lacked direct sight of the operational user, a price on every gap in the contract, honest arithmetic for the cost of the whole life, and shared clarity on where "good enough" ended and value destruction began.

The remaining four chapters of Part One unpack the systemic mechanics behind that failure.

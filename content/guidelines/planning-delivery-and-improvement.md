---
id: EG-024
title: "Planning, delivery and improvement"
status: draft
owner: "Engineering manager"
version: 0.1.0
part: "Delivery, research and people"
related: [EG-002, EG-003, EG-018, EG-020, EG-021]
review-by: 2027-09-30
supersedes:
---

# Planning, delivery and improvement

- **Owner:** Engineering manager
- **Applies to:** All planning, delivery management and improvement activity
- **Enforcement:** Tracker configuration, review, retrospectives
- **Related:** [EG-002](values-and-ways-of-working.md), [EG-003](quality-policy-and-attributes.md), [EG-018](defects-and-technical-debt.md), [EG-020](observability-and-telemetry.md), [EG-021](release-update-and-production.md)

> **Note:** Rules marked *(core)* apply to every product and cannot be tailored. Other rules, and all numeric values, are proposed defaults that a product may tailor in its conformance profile ([EG-001](guidelines-governance.md)).

## Purpose

Plan honestly, deliver visibly and learn continuously: shared definitions of ready and done, forecasts that admit uncertainty, managed risks and dependencies, and a small set of metrics used for improvement.

## Rules

1. **PLN-01** Work MUST be planned in time-boxed iterations or flow with a visible backlog. Every item traces to a requirement, a defect or an approved improvement (REQ-13).
1. **PLN-02** Each work item type MUST have a Definition of Ready (below).
1. **PLN-03** Each work item type MUST have a Definition of Done (below), and the PR template checklist reflects it.
1. **PLN-04** Estimates SHOULD be relative or ranges, calibrated from history. Forecasts MUST be given as ranges with stated confidence and be updated regularly. Single-point commitments MUST NOT be made for uncertain work.
1. **PLN-05** A risk register MUST be kept (ID, description, cause, impact, probability, exposure, mitigation, owner, trigger, review date), reviewed at least fortnightly, with top risks visible to the sponsor.
1. **PLN-06** Dependencies across teams, sites, hardware and vendors MUST be recorded with an owner and a need-by date.
1. **PLN-07** Escalation thresholds MUST be defined for risk exposure, schedule slip and blocked time (proposed: blocked for more than two working days) and follow VAL-04.
1. **PLN-08** Capacity MUST be reserved for support, technical debt (DEF-10) and improvement.
1. **PLN-09** A small set of metrics MUST be agreed and tracked: lead time, release frequency, change failure rate, time to restore, escaped defects, review latency, build stability and flaky test rate. Metrics are used at team level for improvement and MUST NOT be used to rank individuals.
1. **PLN-10** Retrospectives MUST be held at a fixed cadence. Actions have an owner and date in the tracker and are reviewed at the next retrospective.
1. **PLN-11** Blameless postmortems MUST be held for severity 1 and 2 escapes, failed releases, pipeline outages and security incidents. They follow the template below and are published within five working days.
1. **PLN-12** Process and tooling improvements MUST be treated as first-class work in the backlog, tied to the metrics.
1. **PLN-13** Friction with a guideline MUST be raised as an issue or RFC, so that guidelines are kept useful (GOV-06).
1. **PLN-14** Status reporting SHOULD be derived from tracker and pipeline data, not compiled manually.

## Definition of Ready

| Work item type | Ready when |
|----------------|------------|
| Feature | Requirement linked and approved, acceptance criteria stated, dependencies identified, estimate given, need for an ADR or RFC decided |
| Defect | Reproducible or diagnostics attached, severity assigned, component identified |
| Technical debt or improvement | Impact described, scope bounded, owner named |
| Spike | Question stated, time-box set, exit criteria defined ([EG-025](research-and-prototyping.md)) |

## Definition of Done

| Work item type | Done when |
|----------------|-----------|
| Feature | Reviewed and merged, tests added and passing, requirement trace updated, documentation updated, ADR written if needed, logging and diagnostics added, budgets checked |
| Defect | Root cause recorded, regression test added, fix verified by someone else |
| Technical debt or improvement | Change merged, debt register and documentation updated |
| Spike | Findings recorded in an experiment record and a decision made |

## Postmortem template

```markdown
## Summary
## Impact
## Timeline
## Contributing factors
## What went well
## Actions (owner and date)
```

## Worked example: the whole-life cost of a connected product

*Utilitas*, [Chapter 9](../utilitas/part-2-the-framework/09-physical-digital-lifecycle-total-cost-of-ownership.md), explains the idea for a general reader. For a connected product, put these eight costs on one page:

1. **Engineering up to release (NRE):** requirements, hardware, mechanical, firmware, cloud and verification.
2. **Tooling and first certification:** moulds, factory test rigs, and laboratory fees for EMC, environmental, radio and functional safety tests.
3. **Bill of materials (BOM) and assembly, for each unit:** parts, circuit board, battery, enclosure, assembly, and spare stock against obsolescence.
4. **Factory set-up and test, for each unit:** minutes spent on flashing, key injection, calibration, radio check and final test.
5. **Connectivity and cloud, for each unit and year:** SIM fees, data (including handshakes, retries and update campaigns), computing and storage.
6. **Installation, support and returns, for each fault or visit:** commissioning, help desk, site visits, "no fault found" swaps and repairs.
7. **Upkeep, for each year in service:** security patches, network and modem changes, redesigns for obsolete parts, and care of the test rigs.
8. **End of life:** removal, revoking credentials, archiving data and recycling.

### Finding the crossover

Divide the difference in one-off cost by the difference in unit cost. The figures below are illustrative and undiscounted. That is good enough for a quick screen. Discount the yearly costs when they run for several years.

| Choice | 2,000 units | 200,000 units | Equal at about |
| :--- | :--- | :--- | :--- |
| **Radio.** Certified module: £14.50 each and £25k one-off. Discrete design: £7.20 each and £190k one-off | Module £54k, discrete £204k. **Module wins** | Module £2.93m, discrete £1.63m. **Discrete wins**, if you have the radio skills | 22,600 units |
| **Factory test.** Automated jig: £0.45 each and £38k one-off. Manual bench: £4.10 each and £4k one-off | Jig £39k, manual £12k. **Manual wins** | Jig £128k, manual £824k. **Jig wins** | 9,300 units |

[[CAPTION:Table]] The number of units reverses both choices.

Plotting the radio choice shows where the lines cross:

```chart type=line title="Cumulative cost of the two radio choices, £k" axis="£k" colours=blue,green values=last
series: Certified module, Discrete design
0 units | 25 | 190
10,000 | 170 | 262
20,000 | 315 | 334
30,000 | 460 | 406
40,000 | 605 | 478
50,000 | 750 | 550
```
[[CAPTION:Figure]] They cost the same at about 22,600 units.

## Worked example: three disciplines at three speeds

*Firmitas*, [Chapter 14](../firmitas/part-2-the-framework/14-the-delivery-model.md), says that each part of the work should move at its own speed, and that the parts should meet at agreed points. For a connected product, that looks like this:

```mermaid
flowchart TD
    subgraph hw["Hardware stream - 8-12 week cycles"]
        H1["Design spike &<br>dev kit selection"] --> H2["PCB v0.1<br>Prototype"]
        H2 --> H3["PCB v1.0<br>Engineering sample"]
        H3 --> H4["PCB v2.0<br>Validation build"]
    end

    subgraph fw["Firmware stream - 2-4 week cycles"]
        F1["Spike on simulator"] --> F2["Core drivers<br>on dev kit"]
        F2 --> F3["Feature development<br>on v0.1 HW"]
        F3 --> F4["Full feature set<br>on v1.0 HW"]
    end

    subgraph sw["Software stream - 1-2 week cycles"]
        S1["API design<br>and stubs"] --> S2["Core services"]
        S2 --> S3["Integration with<br>firmware interface"]
        S3 --> S4["Full integration"]
    end

    H1 -.->|"Interface constraints"| F1
    H1 -->|"Dev kit"| F2
    F2 -.->|"Stable firmware API"| S2
    H2 -->|"v0.1 prototype HW"| F3
    F3 -->|"Integrated firmware"| S3
    H3 -->|"v1.0 engineering sample"| F4
    F4 -->|"System-ready firmware"| S4
    H4 -->|"v2.0 validation HW"| INT

    F2 --> INT1["Early integration<br>Dev kit + services"]
    F3 --> INT2["Mid integration<br>v0.1 system slice"]
    F4 --> INT3["Late integration<br>v1.0 full system"]

    S2 --> INT1
    S3 --> INT2
    S4 --> INT3

    INT1 --> INT2 --> INT3 --> INT["System validation<br>and acceptance"]

    style hw fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style fw fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style sw fill:#EEEDFE,stroke:#534AB7,color:#3C3489

    style INT1 fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    style INT2 fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    style INT3 fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    style INT fill:#FAEEDA,stroke:#BA7517,color:#412402
```
[[CAPTION:Figure]] Each discipline works at its own pace, and they meet at planned integration points.

- **Electronics** moves through layout, prototype and engineering sample builds. Firmware moves from simulators and development kits to prototype boards. Software works against versioned interfaces and stand-ins.
- **Join up on events, not on dates.** Integrate in the week that a development kit or a first board arrives. Test real registers, real power rails and real messages while the layout can still change.
- **"Done" crosses the join.** A driver or a cloud service is done when it works with its neighbour, and the interface document and trace links are up to date.

## Compliance

| Rule | Checked by |
|------|------------|
| PLN-02, PLN-03 | Tracker workflow and PR template |
| PLN-05, PLN-06 | Risk register and dependency register reviews |
| PLN-09 | Metrics dashboard generated from tracker and pipeline data |
| PLN-10, PLN-11 | Action tracking in the tracker |

## Checklist

Tick an item when it is true for your project. Rule IDs point to the detail above.

- [ ] Work is planned in time-boxed iterations or flow with a visible backlog, and every item is traceable (PLN-01)
- [ ] A Definition of Ready exists per work item type (PLN-02)
- [ ] A Definition of Done exists per type and the PR template reflects it (PLN-03)
- [ ] Estimates are ranges and forecasts state confidence (PLN-04)
- [ ] A risk register is maintained and reviewed fortnightly (PLN-05)
- [ ] Dependencies are recorded with an owner and need-by date (PLN-06)
- [ ] Escalation thresholds are defined (PLN-07)
- [ ] Capacity is reserved for support, debt and improvement (PLN-08)
- [ ] A small metric set is tracked and not used to rank individuals (PLN-09)
- [ ] Retrospectives are held and actions are tracked (PLN-10)
- [ ] Blameless postmortems follow severity 1 and 2 escapes, failed releases, outages and security incidents (PLN-11)
- [ ] Improvements are first-class backlog items (PLN-12)
- [ ] Friction with a guideline is raised as an issue or RFC (PLN-13)
- [ ] Status is derived from tracker and pipeline data (PLN-14)

**As Markdown.** To copy it into an issue, a pull request or a review record:

```markdown
- [ ] Work is planned in time-boxed iterations or flow with a visible backlog, and every item is traceable (PLN-01)
- [ ] A Definition of Ready exists per work item type (PLN-02)
- [ ] A Definition of Done exists per type and the PR template reflects it (PLN-03)
- [ ] Estimates are ranges and forecasts state confidence (PLN-04)
- [ ] A risk register is maintained and reviewed fortnightly (PLN-05)
- [ ] Dependencies are recorded with an owner and need-by date (PLN-06)
- [ ] Escalation thresholds are defined (PLN-07)
- [ ] Capacity is reserved for support, debt and improvement (PLN-08)
- [ ] A small metric set is tracked and not used to rank individuals (PLN-09)
- [ ] Retrospectives are held and actions are tracked (PLN-10)
- [ ] Blameless postmortems follow severity 1 and 2 escapes, failed releases, outages and security incidents (PLN-11)
- [ ] Improvements are first-class backlog items (PLN-12)
- [ ] Friction with a guideline is raised as an issue or RFC (PLN-13)
- [ ] Status is derived from tracker and pipeline data (PLN-14)
```


## Applying to personal projects and AI agents

### Personal projects

Starts at the **Full** profile (see [personal-projects.md](personal-projects.md)). A backlog, a short Definition of Done and a five-line risk list are enough. Hold a short retrospective after each release or milestone. Skip formal metrics unless they help you.

### AI agents

- Treat the Definition of Done for the work item type as the finish line: reviewed, tested, documented, traced, with diagnostics and budgets checked (PLN-03).
- State uncertainty as a range and not a single date (PLN-04).
- Report blockers and risks in the PR or task summary and do not work around them silently (PLN-05, PLN-06).
- Draft postmortems from the template when asked (PLN-11).

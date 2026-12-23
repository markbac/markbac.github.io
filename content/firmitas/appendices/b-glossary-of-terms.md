---
title: "Appendix B: Glossary of Terms"
---

# Appendix B: Glossary of Terms

This glossary defines how core terms are used across Firmitas. Many of these words carry loose or conflicting meanings in general management writing. Here they carry precise operational definitions. This appendix is normative: wherever a defined term appears in the main text, it holds the meaning given below.

---

## Architecture

The fundamental structural design of a technical system, encompassing hardware partitioning, firmware boundaries, software modules, external protocols, and physical interfaces. In Firmitas, architecture is delivery infrastructure: it determines which changes remain local and cheap, and which changes force cross-team coordination and rework (Chapter 13).

## Architectural guardrails

Explicit, testable constraints and boundary rules within which teams make autonomous design choices without seeking committee permission. Guardrails replace slow central approval bottlenecks with clear operating envelopes (Chapter 16).

## Architecture Decision Record (ADR)

A concise, version-controlled document capturing a significant technical or structural choice, the context and constraints in force, the options evaluated, the chosen option, and its trade-offs and re-evaluation triggers (Chapters 13 and 16).

## Asymmetric ambiguity gap

The structural disparity whereby vague, high-level requirements are interpreted silently upward toward richer capability by customers, downward toward whatever is cheapest and fastest by the business, and omit day-two operational reality until deployment. Closed prior to commitment through a priced assumption schedule and testable specification boundaries (Chapters 9 and 11).

## Blame

The attribution of systemic failure to individual performers rather than to the authority structures, schedule constraints, or incentives that shaped their actions. Treated in Firmitas as poison to institutional learning because it trains staff to conceal early risk signals (Chapters 5 and 6).

## Calibrated trust

The delegation of operational authority in proportion to three observable conditions: demonstrated **competence**, shared **context**, and **clarity** of boundaries and escalation triggers. Distinct from both blind trust (abdication) and micromanagement (Chapters 8 and 16).

## Cognitive load

The total working memory and mental effort required for a team to understand, modify, verify, and operate its assigned scope. Treated as a hard engineering design limit governed through modular boundaries, toolchains, and team sizing (Chapter 17).

## Commercial target

A date, price, or capability goal desired by executive leadership, sales, or an external customer. Legitimate as an input constraint for trade-off analysis, but distinct from a **delivery commitment** until validated against scope, assumptions, and risk by those doing the work (Chapters 3 and 9).

## Conditional three-point estimate

An engineering forecast expressed as a range - Optimistic (`O`), Most Likely (`M`), and Pessimistic (`P`) - tied explicitly to documented scope boundaries, environmental assumptions, and named risks. If the underlying conditions change, the estimate is automatically invalidated and re-baselined (Chapters 2 and 9).

## Context

The shared understanding of customer purpose, commercial economics, regulatory obligations, architectural boundaries, and programme risks needed for practitioners close to the work to make sound trade-offs without constant escalation (Chapters 8 and 17).

## Decision latency

The elapsed time between the moment a programme risk, issue, or architectural trade-off requires a governance decision and the moment an authorised decision-maker commits to a clear course of action. Chronic decision latency silently consumes schedule contingency while teams wait or guess (Chapters 4, 16, and 21).

## Delivery commitment

A mutual agreement between delivery teams and governance leadership to achieve a defined outcome within an honest probability band, backed by accepted assumptions, funded risk mitigations, and explicit slack (Chapters 3 and 9).

## Delivery shell

The three-phase macro-governance structure of Firmitas - **Structured Foundations** (Gate 1), **Iterative Development Core** (Gate 2), and **Rigorous Validation** (Gate 3) - that synchronises multi-disciplinary hardware, firmware, and software cadences without imposing uniform daily ceremony (Chapter 14).

## Delivery system

The socio-technical organisation - teams, leadership behaviours, incentives, toolchains, review forums, and commercial practices - that conceives, builds, verifies, and sustains the **product system** (Chapters 4, 6, and 7).

## Flow

The steady, predictable movement of verified engineering work from initial requirement to operational readiness without stalls, rework loops, or hidden queues (Chapters 12 and 14).

## Flow efficiency

The ratio of active value-adding engineering time to total elapsed lead time from work item start to verification. Contrasted with **resource utilisation**, which measures busyness while ignoring waiting time in queues (Chapter 12).

## Framework

The middle layer of Firmitas sitting between **philosophy** and **process**. It defines governance structures, phase gates, estimation rules, and risk/issue mechanics that remain consistent across an organisation while permitting tailored local processes (Chapter 6).

## Governance

The system of decision rights, guardrails, phase gates, and escalation paths through which leadership steers risk, investment, and compliance. Sound governance improves decision speed and quality rather than generating administrative ceremony (Chapter 16).

## In-team Architecture Review Board (ARB)

A peer-led architectural review mechanism staffed by active principal and lead engineers embedded within delivery domains, reviewing boundary changes against shared guardrails rather than acting as a detached external tribunal (Chapter 16).

## Interface Control Document (ICD)

A version-controlled specification defining the exact contract across a subsystem or discipline boundary - covering electrical or transport characteristics, data framing, units, timing bounds, fault behaviour, and independent verification methods (Chapters 11, 13, and 14).

## Issue

An event or condition that has already occurred and is actively degrading schedule, cost, scope, or technical integrity right now. Tracked separately from **risks** on an active issues register with an owner and immediate resolution plan (Chapter 10).

## Learning system

An organisational feedback loop capable of comparing actual outcomes against original assumptions, identifying structural causes without defensive blame, and modifying governance or technical practice before the next cycle (Chapters 5, 19, and 23).

## Local optimisation

Improving the apparent output, utilisation, or cost of a single team, discipline, or phase in a way that increases queues, integration defects, or lifecycle cost across the whole system (Chapters 4, 6, and 12).

## Management by exception

A governance discipline in which routine execution proceeds autonomously inside agreed guardrails and tolerances, while review forums focus exclusively on triggered risks, active issues, and boundary changes requiring leadership intervention (Chapters 10 and 16).

## Non-functional requirement (NFR)

A testable system constraint governing operational qualities such as latency, power budget, thermal envelope, electromagnetic compatibility, reliability, security, maintainability, or safety integrity. In embedded and physical products, NFRs frequently drive core architectural trade-offs (Chapters 11 and 15).

## Outcome

A measurable improvement in operational capability, reliability, safety, or total cost of ownership experienced by users and maintainers in the field. Contrasted with **output**, which counts artefacts, story points, or completed tasks regardless of operational fitness (Chapters 6, 18, and 21).

## Philosophy

The foundational layer of Firmitas comprising the twelve non-negotiable principles that constrain both governance frameworks and local team processes (Chapter 6 and Appendix A).

## Plan inertia

The organisational tendency to preserve an obsolete baseline schedule after its underlying assumptions have failed, forcing teams to compress verification and accumulate hidden rework until failure becomes undeniable (Chapters 1, 4, and 9).

## Process

The local operational layer of Firmitas covering day-to-day workflows, cadences, boards, and tooling. Expected to differ across hardware, firmware, and software disciplines while remaining faithful to the framework and philosophy (Chapters 6 and 14).

## Product system

The engineered technical artefact - hardware, mechanics, firmware, software, cloud services, and operational diagnostics - delivered into service by the **delivery system** (Chapters 6 and 13).

## Queue

Work waiting between steps for review, test equipment, component lead times, cross-team integration, or leadership decisions. Queues are the primary amplifier of cycle time and hidden risk in high-utilisation organisations (Chapter 12).

## Requirement Breakdown Structure (RBS)

A hierarchical decomposition linking high-level stakeholder and operational intent down through system and subsystem specifications to atomic, testable engineering requirements and verification methods (Chapter 11).

## Risk

An uncertain future event or condition which, if it occurs, will materially harm programme objectives, paired with an assessment of likelihood, impact, owner, mitigation action, and a **trigger date** (Chapter 10).

## Slack

Deliberately protected reserve capacity in team schedules, plans, and cognitive bandwidth used to absorb normal variation, resolve emerging friction, and improve engineering tools and architecture (Chapter 12).

## Stewardship

The leadership posture of treating delivery capability, architectural integrity, and people's judgement as long-term assets held in trust rather than consumables to be exhausted for single-quarter targets (Chapters 7, 19, and 23).

## System health

The capacity of both the **product system** and the **delivery system** to sustain predictable, high-quality delivery on the next programme as well as the current one (Chapters 6, 21, and 23).

## Technical debt

The ongoing carrying cost created when a design or implementation shortcut increases the friction and defect risk of future changes. Legitimate only when taken deliberately under four explicit governance conditions: bounded scope, priced carrying cost, scheduled repayment trigger, and joint leadership sign-off (Chapter 13).

## Trigger date

The specific calendar date or programme milestone on a risk entry by which either the preventive mitigation must be proven effective or pre-agreed contingency action is automatically invoked (Chapter 10).

## Utilisation

The percentage of available working hours allocated to scheduled tasks. Pushing utilisation toward one hundred percent causes queue lengths and wait times to grow non-linearly under normal engineering variability (Chapter 12).

## Work in progress (WIP)

The count of concurrent initiatives, features, or defects actively started but not yet verified as complete. Excess WIP at either portfolio or team level multiplies context-switching loss and delays every item in flight (Chapters 12, 18, and 21).

---
title: "Chapter 18: Commercial Context, AI, and Human Accountability"
---

# Chapter 18: Commercial Context, AI, and Human Accountability

Part Two closes at the two outer boundaries that increasingly determine whether a well-run engineering programme succeeds or is overwhelmed from outside: the **commercial and portfolio system** that funds and constrains active programmes, and the rapid rise of **AI-assisted engineering tools** reshaping how specifications, code, and verification artefacts are produced.

Both domains test the same core Firmitas conviction: tools and spreadsheets can accelerate analysis, yet economic trade-offs and engineering accountability remain irreducibly human leadership responsibilities.

---

## The programme's commercial and portfolio boundary

No programme runs in a vacuum. Even a disciplined delivery team will stall if the surrounding portfolio starts twice as many initiatives as shared specialists, test benches, and leadership attention can sustain. (*Utilitas* addresses portfolio economics, product strategy, and market value alignment in full; here we establish the boundary protections programme governance requires.)

### Protecting programme flow from portfolio overload and plan inertia

Excessive portfolio work in progress (WIP) inflicts the exact queueing penalty described in Chapter 12 at enterprise scale: engineers split across three "top-priority" projects lose weeks to context switching, cross-programme platform dependencies slip silently, and projects linger at "90 percent complete" for quarters.

Often leadership already possesses the risk and capacity data showing the portfolio is overloaded, yet **plan inertia** keeps every initiative running because pausing or sequencing work requires confronting stakeholder expectations built around an outdated annual roadmap.

At programme start, Gate reviews, and quarterly portfolio checkpoints, governance must force four explicit questions:

1. **What is the concrete cost of delay?** Which commercial, regulatory, or operational value decays fastest per week of wait? Prioritise by cost of delay, never by who shouted loudest or which project started earliest.
2. **What opportunity cost does starting this impose?** Which active team, shared HIL rig, or specialist is raided if this starts today? Starting fewer initiatives finishes more outcomes.
3. **Are Structured Foundations actually in place?** Starting full build before requirements, interfaces, and capability risks are bounded accelerates rework, not delivery.
4. **Can the portfolio absorb this programme's worst-case estimate?** If one programme hitting its priced worst case destabilises three sibling commitments, cross-programme dependencies must be logged and governed as first-class trigger-dated portfolio risks.

### Engineering choices as lifecycle economic decisions

Every significant technical choice carries economic weight across the product's full lifecycle - initial build cost, certification cost, cloud/hardware unit cost, field support cost, and future change cost.

Engineers shielded from unit-cost and operational economics over-engineer in a commercial vacuum; commercial managers shielded from technical debt economics buy short-term milestone speed at ruinous five-year maintenance cost. Sound governance evaluates major trade-offs against **total lifecycle cost to develop, operate, and maintain**, matching project funding to genuine one-off contracts and stable product/value-stream funding to long-lived platforms so institutional knowledge compounds rather than disbanding at project close.

---

## Governing AI like an external software house

> **Canonical home (*Governance & Accountability*):** This section defines the delivery governance, verification, and accountability rules for AI-assisted engineering. Lifecycle economic pricing sits in *Utilitas* (Chapter 9), code-craft and `AGENTS.md` comprehension gates sit in *Venustas* (Chapter 13), and all three pillars are consolidated in the companion [AI Engineering Playbook](../../ai-playbook/index.md).

Generative AI and automated engineering assistants have dramatically lowered the time required to draft requirements, generate boilerplate or protocol code, scaffold test suites, and summarise traceability links.

Enthusiasts mistake cheaper artefact generation for cheaper engineering. In reality, **as generation cost drops toward zero, the engineering bottleneck shifts decisively upstream to specification clarity and downstream to rigorous verification**.

The clearest operational mental model for governing AI in engineering is **treating AI tools exactly as you would govern a fast, literal-minded external software house**:

- An external contractor can produce code, tests, and documents rapidly when given an unambiguous specification and clear architectural seams.
- Left with a vague or catch-all prompt, an external contractor will fill every gap with plausible guesswork, mirror the blind spots of your specification in the tests it writes, ignore unstated operational edge cases, and hand back polished-looking deliverables whose hidden flaws remain your legal and operational problem in the field.
- Above all, **you never outsource engineering sign-off or system accountability to a contractor**.

```mermaid
flowchart LR
    SPEC["Human Intent &<br>Precise Specification<br>(RBS, ICDs, Guardrails)"]
    AI["AI / External Generation<br>Rapid draft code, tests,<br>docs & analysis"]
    QA["Independent Human QA &<br>Consequence-Calibrated V&V<br>(Bench, static, adversarial)"]
    ACC["Named Human Sign-Off<br>Recorded provenance &<br>full accountability"]

    SPEC -->|"Clear contract"| AI
    AI -->|"Untrusted candidate artefact"| QA
    QA -->|"Verified evidence"| ACC
    QA -.->|"Ambiguity or defect found"| SPEC

    style SPEC fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style AI fill:#FFF4CC,stroke:#B38F00,color:#4D3B00
    style QA fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style ACC fill:#EEEDFE,stroke:#534AB7,color:#3C3489
```
[[CAPTION:Figure]] AI writes the draft. People specify it, check it and sign for it.

### Four non-negotiable rules for AI-assisted delivery

1. **Tighten specification discipline as generation speeds up.** When human coding took weeks, an engineer hitting an ambiguous requirement paused and asked questions. An AI assistant silently invents a plausible assumption and emits five hundred lines of clean-looking code in seconds. Chapter 11's testable requirements and Chapter 13's explicit ICDs become more critical, not less, under AI acceleration.
2. **Defeat automation bias through adversarial verification.** Well-formatted AI output triggers *automation bias* - lulling tired reviewers into skimming prose or code that looks authoritative. Never let AI-generated tests serve as the sole proof for AI-generated code derived from the same prompt; both share identical blind spots. Require independent failure-mode thinking, boundary-value checks, static analysis, and real bench/HIL execution calibrated strictly to failure consequence.
3. **Record provenance and satisfy regulated tool qualification.** Under safety and quality standards (ISO 9001, IEC 61508, IEC 62304, ISO 26262, BS EN 50716, DO-178C), probabilistic generators cannot be treated as deterministic qualified compilers unless wrapped inside deterministic verification gates and human review records. Track where AI drafted safety- or compliance-relevant artefacts so review depth matches risk.
4. **Never automate accountability away.** Models cannot carry liability, explain trade-offs to an auditor, or answer a midnight field outage. Every merged pull request, baselined requirement, ADR, and automated deployment pipeline carries a **named human engineer** accountable for its fitness. Override switches and human review gates must remain practically exercisable under schedule pressure.

---

## What never changes

AI changes where hours are spent; it reinforces rather than relaxes the twelve Firmitas principles:

- **Principle 3 (Owned commitments):** Tools generate drafts; humans assess integration reality and own commitments.
- **Principle 4 (Knowledge closest to the work):** Domain and operational judgement determine whether fast generated output actually survives contact with physical hardware and real users.
- **Principle 6 (Decisions as first-class artefacts):** Accepting generated design, code, or traceability links into a baseline is an explicit engineering decision requiring human ownership and recorded rationale.
- **Principle 12 (Stewardship of people):** Treating AI speed as an excuse to hollow out senior engineering capability or stop developing junior engineers destroys the exact specification, systems-thinking, and risk-reasoning judgement an AI-accelerated organisation depends on to stay upright.

Part Two has set out the twelve structural elements of the Firmitas framework. Part Three addresses the hardest practical question remaining: what it takes for leaders and organisations to adopt these disciplines progressively and make them stick under real commercial pressure.

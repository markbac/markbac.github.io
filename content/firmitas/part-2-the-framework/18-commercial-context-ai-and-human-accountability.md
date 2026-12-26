---
title: "Chapter 18: Commercial Context, AI, and Human Accountability"
---

# Chapter 18: Commercial Context, AI, and Human Accountability

Part Two closes at the two outer boundaries that increasingly determine whether a well-run engineering programme succeeds or is overwhelmed from outside: the **commercial and portfolio system** that funds and constrains active programmes, and the rapid rise of **AI-assisted engineering tools** reshaping how specifications, code, and verification artefacts are produced.

Both domains test the same core Firmitas conviction: tools and spreadsheets can accelerate analysis, yet economic trade-offs and engineering accountability remain irreducibly human leadership responsibilities.

---

## The programme's commercial and portfolio boundary

No programme runs in a vacuum. A disciplined team will still stall if the organisation around it starts twice as much as its people can carry.

A programme cannot fix that alone, but it can insist on two things. Before it starts, someone must name what will wait as a result. And if its worst case would break another programme's promise, that goes on the risk register with a date.

*Utilitas* [Chapter 15](../../utilitas/part-2-the-framework/15-portfolio-flow-capital-allocation-and-kill-criteria.md) covers the rest: how many things to run at once, which to do first, and when to stop one.

### Engineering choices as lifecycle economic decisions

Every significant technical choice carries economic weight across the product's full lifecycle - initial build cost, certification cost, cloud/hardware unit cost, field support cost, and future change cost.

Engineers shielded from unit-cost and operational economics over-engineer in a commercial vacuum; commercial managers shielded from technical debt economics buy short-term milestone speed at ruinous five-year maintenance cost. Sound governance evaluates major trade-offs against **total lifecycle cost to develop, operate, and maintain**, matching project funding to genuine one-off contracts and stable product/value-stream funding to long-lived platforms so institutional knowledge compounds rather than disbanding at project close.

---

## Governing AI like an external software house

AI tools have made it much quicker to draft requirements, code, tests and reports. Drafting was rarely the hard part. As it gets cheaper, the effort moves to two other places: saying clearly what you want, and checking what you got.

A useful way to think about AI is as **a fast outside supplier that takes everything literally**. Give it a clear brief, and it returns useful drafts. Give it a vague one, and it fills the gaps with confident guesses. Either way, you would never let an outside supplier sign off its own work, and you never do that here.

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

### Four rules for using AI in delivery

1. **Write a clearer brief.** A person who meets a vague instruction stops and asks. An AI tool usually guesses.
2. **Check it independently.** Neat work looks correct. Do not let the tool's own tests be the only proof of the tool's own work.
3. **Record where it was used** when the work is regulated or safety matters.
4. **Name the person who answers for it.** A tool cannot explain a decision to an inspector or come out at midnight.

The [AI Engineering Playbook](../../ai-playbook/index.md) is the full guide for all three books. It has the detailed rules, a checklist to copy, and how strict to be for different kinds of work.

---

## What never changes

AI changes where hours are spent; it reinforces rather than relaxes the twelve Firmitas principles:

- **Principle 3 (Owned commitments):** Tools generate drafts; humans assess integration reality and own commitments.
- **Principle 4 (Knowledge closest to the work):** Domain and operational judgement determine whether fast generated output actually survives contact with physical hardware and real users.
- **Principle 6 (Decisions as first-class artefacts):** Accepting generated design, code, or traceability links into a baseline is an explicit engineering decision requiring human ownership and recorded rationale.
- **Principle 12 (Stewardship of people):** Treating AI speed as an excuse to hollow out senior engineering capability or stop developing junior engineers destroys the exact specification, systems-thinking, and risk-reasoning judgement an AI-accelerated organisation depends on to stay upright.

Part Two has set out the twelve structural elements of the Firmitas framework. Part Three addresses the hardest practical question remaining: what it takes for leaders and organisations to adopt these disciplines progressively and make them stick under real commercial pressure.

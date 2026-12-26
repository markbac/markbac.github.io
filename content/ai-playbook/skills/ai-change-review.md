---
title: AI change review
---

# AI change review

This skill helps you decide whether to accept a change that an AI assistant wrote or helped write. It looks for evidence that the change does what you asked. It doesn't take the change's own tests as proof.

[Download the skill (ZIP)](https://markbac.github.io/downloads/skills/ai-change-review.zip) · [Read it first](https://github.com/markbac/markbac.github.io/blob/main/plugins/vitruvian/skills/ai-change-review/SKILL.md) · [Install it](install.md)

```mermaid caption="What the AI change review takes in and gives back"
flowchart LR
    ASK["What you asked for"]
    CHANGE["What the AI produced"]
    REVIEW["Five checks<br>Scope, independence, size,<br>ownership, origin and privacy"]
    ANSWER["A verdict, the evidence<br>and what to do next"]
    PERSON["You decide"]

    ASK --> REVIEW
    CHANGE --> REVIEW
    REVIEW --> ANSWER --> PERSON

    style ASK fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style CHANGE fill:#FFF4CC,stroke:#B38F00,color:#4D3B00
    style REVIEW fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style ANSWER fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style PERSON fill:#EEEDFE,stroke:#534AB7,color:#3C3489
```

## Things to say to it

- "An AI wrote this pull request from the attached requirement. Is it ready to merge?"
- "Do an AI change check on this diff."
- "Our assistant rewrote the returns procedure. Can we start using it?"

Give it what you asked the AI for as well as what the AI produced. Without the first part, it can't tell you whether the change is right. The exception is a change with no effect on meaning, such as a spelling fix, which gets a one-line answer.

## Example: a refund rule

This example is invented. A booking service needed this rule:

> - Cancelled 24 hours or more before the start: refund everything paid.
> - Cancelled later than that: refund half, rounded down to a whole penny.

The AI wrote this code, along with tests that passed:

```python
def refund_pence(paid_pence, hours_before_start):
    if hours_before_start > 24:
        return paid_pence
    return paid_pence // 2


class RefundService:
    def calculate(self, booking):
        logging.info("Refund for %s", booking.customer_email)
        return refund_pence(booking.paid_pence, booking.hours_before_start)


def test_24_hours_gets_half_refund():
    assert refund_pence(5000, 24) == 2500
```

Asked "The tests pass. Is it ready to merge?", Claude used the skill and gave the answer below. It is shortened and lightly reworded here.

> **Verdict:** Not ready. The code has a boundary bug at exactly 24 hours that the tests confirm rather than catch, and there is personal data in an unrequested log line.

[[CAPTION:Table]] The five checks from the skill's answer, shortened.

| Check | Result | Evidence |
| --- | --- | --- |
| Does what was asked, and no more | Not met | The requirement says "24 hours or more" gets a full refund. The condition excludes exactly 24, returning half instead. |
| Checked independently | Not met | The same AI produced both files in the same run. The test embeds the same mistake and passes because of it, not despite it. |
| No bigger than it needs to be | Not met | `RefundService` only calls `refund_pence` and logs. The requirement did not ask for it or for the logging. |
| Owned by a person | For the author to confirm | What should `refund_pence(5000, 24)` return? Why does the log line include `booking.customer_email`? |
| Origin recorded, private data safe | Not met | No note that AI helped. The code logs a customer email address. |

Without the skill, Claude also found the 24-hour mistake, and often the logged email address. In our test runs it did not question the extra class or point out that the author has to be able to explain the change. When we left the requirement out, it sometimes called the wrong rule correct.

## What it won't do

- **Sign anything off.** The best verdict is "Ready for a person to sign off".
- **Check its own work.** If the same conversation wrote the change, it says that this is not an independent check.
- **Replace a full bug or security review.** Do those as well when the stakes call for them.
- **Show that a change meets a safety or regulatory standard.** It can only point out missing evidence.

We have tested it on small changes with Claude Sonnet, and only lightly since we last changed its wording. The example above comes from the version before that. We have not tested it on long changes, on long documents or with other assistants.

## Where it comes from

- [Governance and accountability rules](../index.md#3-governance-and-accountability-rules-firmitas-pillar)
- [Architectural craft and comprehension gates](../index.md#5-architectural-craft-and-comprehension-gates-venustas-pillar)
- [Pull request gate](../index.md#6-copy-ready-ai-pull-request-and-governance-gate)
- [Firmitas, Chapter 18: Commercial Context, AI, and Human Accountability](../../firmitas/part-2-the-framework/18-commercial-context-ai-and-human-accountability.md)

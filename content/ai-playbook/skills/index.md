---
title: Skills for the playbook
---

# Skills for the playbook

A skill is a short set of written instructions that an AI assistant reads when your request calls for it. These skills let an assistant apply this playbook and the Vitruvian Trilogy to your own work.

They are free to use and adapt under the MIT licence. To get them, see [Install the skills](install.md).

## Which skill, and when

The playbook treats AI like an outside supplier, and works in [four steps](../index.md#four-steps). A person asks for what is needed, the AI drafts it, someone checks the draft independently, and a named person accepts it. The skill below belongs to the third step.

```mermaid caption="Where the skill fits in the playbook's four steps"
flowchart LR
    SPEC["1. Ask<br>A person says what is needed"]
    AI["2. Draft<br>AI produces a candidate"]
    CHECK["3. Check<br>Look for independent evidence"]
    ACCEPT["4. Accept<br>A named person answers for it"]
    SKILL(["AI change review"])

    SPEC --> AI --> CHECK --> ACCEPT
    CHECK -.->|"Gaps found"| SPEC
    CHECK --- SKILL

    style SPEC fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style AI fill:#FFF4CC,stroke:#B38F00,color:#4D3B00
    style CHECK fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style ACCEPT fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style SKILL fill:#FFFFFF,stroke:#185FA5,color:#0C447C
```

[[CAPTION:Table]] The skills you can install now.

| Skill | Use it when | You get |
| --- | --- | --- |
| [AI change review](ai-change-review.md) | An AI wrote, or helped write, a change and you need to decide whether to accept it | A verdict, five checks with evidence, and what to do next |

More skills will join this page as they are ready.

## What to expect

- **They ask instead of guessing.** If something important is missing, the skill tells the assistant to say so.
- **They leave decisions to people.** A skill never signs work off or names an owner for you.
- **They can be wrong.** A skill improves an assistant's method, but not its knowledge. Check anything that matters.

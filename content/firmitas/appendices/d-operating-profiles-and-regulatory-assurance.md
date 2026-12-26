---
title: "Appendix D: Operating Profiles and Regulatory Assurance"
---

# Appendix D: Operating Profiles and Regulatory Assurance

A pilot does a full set of checks before every flight. You do not do them before you drive to the shops, and you would be silly to. You both look where you are going.

This book works in the same way. The twelve principles are for everybody. How much you write down depends on what happens if you are wrong.

---

## Three sizes

```mermaid
flowchart LR
    A{"Could a mistake<br>hurt somebody,<br>or break the law?"} -->|Yes| F["Full"]
    A -->|No| B{"Would it be slow<br>or costly to undo?"}
    B -->|Yes| M["Middle"]
    B -->|No| L["Light"]

    style A fill:#FAEEDA,stroke:#854F0B,color:#633806
    style B fill:#FAEEDA,stroke:#854F0B,color:#633806
    style F fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style M fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style L fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] Two questions choose the size. The number of people is not one of them.

- **Light** suits a small team trying something out, where a mistake is cheap.
- **Middle** suits most work with several teams, a paying customer and something that is hard to take back.
- **Full** suits work where people could be hurt, or where somebody outside has to approve it.

| | Light | Middle | Full |
| :--------------- | :--------------------- | :--------------------- | :--------------------- |
| **Estimates** | Three figures and a few assumptions, on one page | The form in Appendix C, signed at the first gate | The same, with time for outside approval |
| **Risks** | The top five, looked at every week | Both lists, with an owner and a date on every line | The same, linked to a formal study of what could cause harm |
| **What it must do** | A short description, with numbers for what matters | Each request, with a way to check it | Each one traced from the reason for it to the proof |
| **Decisions** | Half a page for anything hard to undo | The same, reviewed by people who do the work | The same, with nothing changed unless it is approved |
| **Gates** | A half-hour talk before you spend real money | Three gates, each with a written decision | Three gates, with an independent person involved |
| **Checking** | Check each change, and try to break it | Test the parts together, all the way through | The same, plus tests by people outside the team |

[[CAPTION:Table]] The same six habits, at three sizes.

A team of six with a light set of habits still gives honest ranges and still names its risks. It uses fewer pages.

---

## Three rules for choosing

**Go by the harm, and not by the size of the company.** Three people making a heart monitor need the full version from the first day. A large defence company choosing a canteen system does not.

**Split the work if you can.** Often only one part is dangerous. If you can put a wall round that part, use the full version inside the wall and the middle one outside. Then test the wall.

**Cut the paper, and keep the habit.** A risk list that shrinks from ten pages to ten lines is an improvement. If it loses its dates and its owners, it has stopped working.

Move up a size *before* you need to. Do it before the first paying customer, the first order for tools, or the first stranger who relies on it. Afterwards is too late, because you will be writing down reasons that nobody remembers.

---

## If somebody outside has to approve it

Standards for safety, quality and security look very different from each other. Most of them ask the same five questions.

| The question | Where your answer already is |
| :----------------------------------- | :----------------------------------------------- |
| What must it do, and who says so? | The list of what is needed (Chapter 11) |
| What could go wrong, and what did you do about it? | The risk list (Chapter 10) |
| Why did you design it like this? | The decisions and agreements (Chapter 13) |
| How do you know that it works? | The test results (Chapters 14 and 15) |
| Who decided that it was ready? | The gate records (Chapters 14 and 16) |

[[CAPTION:Table]] Five questions that an assessor is likely to ask.

If you keep these up to date as you work, you will have most of the evidence when the assessor arrives. If you do not, somebody will spend the last few months putting it together from memory.

Here are the standards that readers of this book are most likely to meet.

| Your work | Standard | What it cares about most |
| :----------------------- | :----------------------- | :----------------------------------- |
| Almost anything | ISO 9001 | Doing things consistently, and learning from mistakes |
| Electronics that keep people safe | IEC 61508 | How much you can rely on it, in four levels |
| Railways | EN 50126, EN 50716 and EN 50129 | A written case that it is safe |
| Cars and lorries | ISO 26262 | Keeping a fault in one part away from the others |
| Software in medical devices | IEC 62304 | The harm that a fault could do to a patient |
| Software in aircraft | DO-178C | A link from every need to the code and its tests |
| Connected industrial equipment | IEC 62443 | Keeping attackers out, and being able to update it |

[[CAPTION:Table]] Seven common standards. The more harm a fault could do, the more proof they ask for.

This table is a map, and it does not replace the standards. Read the one that applies to you, check which edition is in force, and talk to your assessor early. The [safety guideline](../../guidelines/safety-regulatory-and-certification.md#how-the-firmitas-records-line-up-with-common-standards) on the website goes through each one in more detail.

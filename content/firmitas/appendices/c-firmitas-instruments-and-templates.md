---
title: "Appendix C: Firmitas Instruments and Templates"
---

# Appendix C: Firmitas Instruments and Templates

Here are seven short forms and a score sheet. Copy the ones you need, change the words to suit your work, and leave the rest.

Each form asks for as little as it can. If you want to cut one down further, keep the lines in **bold**. They are the ones that people leave out, and they do most of the work.

The website has [longer versions for engineering teams](../../templates/trilogy-firmitas.md), in a form that you can keep with your code.

```mermaid
flowchart LR
    E["1. Estimate"] --> R["2. Risk list"]
    R -->|"It happens"| I["3. Issue list"]
    E --> G["4. Gate record"]
    R --> G
    I --> G
    D["5. Decision<br>6. Agreement<br>7. Shortcut"] --> G

    style E fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style R fill:#FAEEDA,stroke:#854F0B,color:#633806
    style I fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style D fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style G fill:#E6F1FB,stroke:#185FA5,color:#0C447C
```
[[CAPTION:Figure]] How the forms feed each other. By the time you reach a gate, most of what you need is already written.

---

## 1. An estimate

*Goes with Chapter 9.*

| | Best case | Most likely | Bad case | What would cause the bad case |
| :----------------- | :-------: | :-------: | :-------: | :------------------------- |
| First part | | | | |
| Second part | | | | |
| Joining them up | | | | |
| **The whole job** | | | | |

[[CAPTION:Table]] The estimate. The whole job is not always the sum of the parts, because some can happen at the same time.

Then add five lines underneath.

- **The date that somebody wants:** write it here, and keep it apart from the estimate.
- **What we are assuming:** for each one, who will check it, by when, and what it costs if we are wrong.
- **What is not included:**
- **Who will do the work, and agrees with these figures:**
- **What would make us estimate again:** an assumption that fails, a new request, or a risk that reaches its last useful day.

---

## 2. A list of risks

*Goes with Chapter 10. A risk has not happened yet.*

| Write | For example |
| :------------------------ | :--------------------------------------------------- |
| What might happen | The hotel's kitchen may be too small for 300 people |
| How likely, and why | Medium. The largest event they remember was 150 |
| What it would cost | About £6,000 more |
| **Who owns it** (one person) | Priya |
| What we will do, and what we will do if that fails | Visit by 12 April. If it is too small, get two quotes |
| **The last useful day** | 30 April |

[[CAPTION:Table]] One risk. Use a row for each risk, with these six headings across the top.

---

## 3. A list of issues

*Goes with Chapter 10. An issue is happening now.*

| Write | For example |
| :------------------------ | :--------------------------------------------------- |
| What has happened | The kitchen can serve 180 people, and we have 300 |
| Why | We saw it coming, and dealt with it in time |
| Who will sort it out (one person) | Tom |
| What they will do, and by when | Book a caterer by 19 April |
| **What it changes** | £6,000 more, and the menu two weeks late. Plan changed today |

[[CAPTION:Table]] One issue. When a risk happens, close it on the first list and open it here.

---

## 4. A gate record

*Goes with Chapters 8, 14 and 16. Fill it in during the meeting, and not afterwards.*

| Write | What to put |
| :------------------------ | :--------------------------------------------------- |
| Which gate, and the date | |
| Who decides (one person) | |
| Who was asked, among those doing the work | |
| What we have seen | What it must do, how it fits together, the estimate, the test results |
| **What is still open** | Every large risk or issue that we are carrying forward |
| The decision | Go on · Go on, with conditions · Wait and plan again · Stop |
| **The conditions, and who checks them** | |
| **Who accepts the open risks** | A name, and a signature |

[[CAPTION:Table]] A gate on one page. If "wait" and "stop" are never chosen, you have a ceremony and not a gate.

---

## 5. A decision

*Goes with Chapters 13 and 16. Write it on the day, in half a page.*

| Write | For example |
| :------------------------ | :--------------------------------------------------- |
| What we decided | To heat the hall with a heat pump |
| What was true at the time | The boiler had failed, and there was a grant until March |
| **What else we considered, and why not** | A new gas boiler. Cheaper now, dearer over ten years |
| What gets easier, and what gets harder | Lower bills. The hall takes longer to warm up |
| **What would make us look again** | If the hall is used for less than one day a week |

[[CAPTION:Table]] An architecture decision record, or ADR, without the jargon. The example is invented.

If you change your mind later, write a new one and point to it from the old one. Do not edit the old one. It was right on the day.

---

## 6. An agreement between two parts

*Goes with Chapters 11 and 13.*

| Write | What to put |
| :------------------------ | :--------------------------------------------------- |
| Who gives, and who receives | A name on each side |
| What passes across | Exactly what, in which units, and in which format |
| What each side can rely on | How often, how quickly and how good |
| **What happens when it fails** | How each side will notice, and what it does then |
| **How we test it** | Something that each side can try without the other |
| How we change it | How much notice, and who has to agree |

[[CAPTION:Table]] One page for each join. Engineers call it an interface control document, or ICD.

---

## 7. A shortcut

*Goes with Chapter 13.*

| Write | For example |
| :------------------------ | :--------------------------------------------------- |
| What we did, and what it cannot affect | Typed the prices in by hand. Only the summer list uses them |
| What it costs us to live with | An hour a week, and the risk of a typing mistake |
| **When we will put it right** | Before the autumn list, in the week of 7 September |
| **Who agreed** | The person who did it, and the person who wanted it sooner |

[[CAPTION:Table]] Four lines for each shortcut. If one is missing, it is a leak and not a loan.

---

## 8. The questions from Chapter 20, on one sheet

Score 2 if you always do it, 1 if you sometimes do, and 0 if you do not or cannot show it. Chapter 20 has the full questions, and says where to look for each one.

| | In a few words | Score |
| :---: | :------------------------------------------------------------ | :-----: |
| | **Do we make promises that we can keep?** | |
| 1 | The people who do the work helped to set the date | |
| 2 | The plan shows a bad case, with reasons | |
| 3† | We kept both numbers when an estimate did not suit | |
| 4 | A check has stopped or changed a project | |
| 5† | We wrote down the extra risk when we were asked to hurry | |
| | **Do we ask for things clearly?** | |
| 6 | We know where each request came from, and how to check it | |
| 7 | Two people would read our riskiest requests in the same way | |
| 8 | "Suitable" and "as required" have gone | |
| 9 | The person who needs it and the person who makes it both agreed | |
| 10 | Each request can be answered with yes or no | |
| 11 | We can say within a day what a change affects | |
| | **Do we know what we know?** | |
| 12 | A new person can find out why we made our biggest choices | |
| 13 | We have a list of the skills that we lack | |
| 14 | Every shortcut has a cost, a date and two signatures | |
| 15 | We could carry on without our three most experienced people | |
| 16† | We got proper help when we last lacked a skill | |
| | **Does it work after it is delivered?** | |
| 17 | The people who run it and repair it helped to plan it | |
| 18 | They could deal with the likeliest problems without us | |
| 19 | The people who make it have seen it being used | |
| 20 | We write down a shortcut on the day that we take it | |
| | **Do our leaders lead?** | |
| 21 | People know what they may decide for themselves | |
| 22 | A leaders' meeting has changed an important decision lately | |
| 23 | Leaders spend most of their time on problems | |
| 24† | After a failure, we look at the leaders' decisions first | |
| 25† | The first estimates were closer than the squeezed ones | |
| | **Total: points × 25 ÷ questions answered** | **/ 50** |

[[CAPTION:Table]] The score sheet. Leave out a question marked † if it has not come up in the past two years.

Then find your stage. Chapter 20 explains each one.

- **0 to 23:** Stage 1: one project
- **24 to 33:** Stage 2: the joins
- **34 to 43:** Stage 3: the business
- **44 to 50:** Stage 4: keep it

**Question 26, which has no score:** would the people who do the work agree with your answers?

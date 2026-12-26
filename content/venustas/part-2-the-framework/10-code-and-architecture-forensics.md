---
title: "Chapter 10: Code and Architecture Forensics"
---

# Chapter 10: Code and Architecture Forensics

A council with a thousand potholes and money for fifty does not start with the deepest. It starts with the ones on the busiest roads. A deep hole in a lane that nobody drives down can wait.

Old systems are the same. Every organisation has more mess than it has time to clear. **What matters is the mess that people have to drive over every day.**

People usually choose what to tidy by how ugly it looks, or by who complains loudest. There is a better way. Most work leaves a trail, and the trail shows where the trouble is. This chapter is about reading it. We call it forensics, because you look at the evidence before you decide who did it.

---

## Ask two questions, not one

"Is it a mess?" is only half of the question. The other half is "How often does anybody have to touch it?"

```mermaid
flowchart LR
    Q1{{"Do people touch<br>it often?"}} -->|"Yes"| Q2{{"Is it<br>a mess?"}}
    Q1 -->|"No"| L["Leave it alone,<br>however ugly"]
    Q2 -->|"Yes"| F["Start here"]
    Q2 -->|"No"| K["Keep it<br>that way"]

    style Q1 fill:#FAEEDA,stroke:#854F0B,color:#633806
    style Q2 fill:#FAEEDA,stroke:#854F0B,color:#633806
    style L fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    style F fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style K fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] Only one of the three endings needs your time.

Think of an office. There is an old cupboard in the basement that nobody has opened for four years. It is a disgrace, and it costs you nothing. The form that every new customer fills in is merely awkward. It wastes ten minutes, forty times a week.

Tidy the form. Shut the cupboard door.

The trouble is usually concentrated. In one study of large software systems, the fifth of the files that looked riskiest held 83% of the faults (Ostrand, Weyuker and Bell, 2004). Your share will be different. But it is common to find that a few places cause most of the pain.

---

## Where to find the trail

You rarely need to measure anything new. The records are already there, and they were made for another reason.

| If you look after | Look at | What it tells you |
| :----------------- | :------------------------------- | :----------------------------------- |
| A building | Repair invoices for two years | Which room, pipe or door keeps coming back |
| A service | Complaints and phone calls | Which step confuses people |
| A document | The list of past versions | Which page is always being corrected |
| A product | Returns, by cause | Which part fails, and how often |
| Software | The history of changes | Which files are changed most, and by whom |

[[CAPTION:Table]] The evidence is usually free.

Count for a year if you can. A month will show you only what was annoying this month.

---

## Three things to look for

### 1. What keeps coming back

List the ten things that people changed or repaired most often. Next to each, write down how many faults it caused. The ones that are high on both lists are your **hotspots**.

Then ask why. Something that is always being changed usually does too many jobs. If one form serves new customers, old customers and complaints, every new idea means changing that form.

Pick one or two hotspots and fix them properly. Do not start on all ten.

### 2. What always changes together

Every time a café changes a price, someone has to alter the menu, the till, the website and the board outside. One of them is always forgotten.

Nothing on the menu says that it is joined to the till. You can only see it by noticing that they **change together**. If two things in different places keep changing on the same day, they share something. Here, it is the price.

Put the shared thing in one place. If the price lives in one list, and the other four read from it, a change takes a minute.

Look hardest at pairs that belong to different teams. Those joins cause the most trouble, because each team sees only its own half.

### 3. Who is the only one who knows

The trail also shows who did the work. Look at each important part, and count the people who have worked on it recently.

| What you see | What it means | What to do |
| :----------------------------------- | :---------------------------- | :---------------------------------- |
| Two or three people, sharing the work | Healthy | Nothing |
| One person does nearly all of it | One resignation from trouble | Have a second person do the next job, with help |
| The people who made it have all left | Nobody is sure how it works | Record what it does now, before you change it |

[[CAPTION:Table]] Three patterns. The second one often looks like good service.

Engineers call this the **bus factor**: the number of people who would have to be hit by a bus before the work stopped. It is a grim name for a useful number. A number of one is a risk, even when that person is excellent. It is unfair on them, too. They can never take a proper holiday.

Never use these records to judge people. If you do, people will change what they record, and you will have lost both the trust and the evidence.

---

## An engineering example

This is SignalCore, the product from Chapter 1. It is invented.

The team is given time to improve the software, and everybody wants to start with the part that starts the system up. It is the biggest file, and it is famously ugly.

First, they spend an hour on the history of changes.

```plot type=scatter labels=yes title="Which files need attention?" xtitle="Times changed in a year" ytitle="Lines of code" width=520 height=300
Motor (14 faults) | 64 | 940 | | Start here
Heater (9) | 51 | 680 | | Start here
Messages (8) | 47 | 720 | | Start here
Cloud (11) | 44 | 810 | | Start here
Start-up (0) | 0 | 1180 | | Leave alone
Checksum (0) | 0 | 210 | | Leave alone
```
[[CAPTION:Figure]] The number after each name is its faults in a year. The biggest file is at the top left. Nobody has needed to touch it.

The ugly file has not been changed all year, and has caused no faults. They leave it alone.

The history shows something else. In eleven of the last fourteen jobs, the motor file changed together with a file in the cloud system and one in the factory's test equipment. Three teams were joined by one secret, and none of them had known. They write it down in one place that all three can use.

It took an hour, and it saved them from spending months on the wrong file.

The guideline on [defects and technical debt](../../guidelines/defects-and-technical-debt.md#worked-example-finding-the-files-that-cost-the-most) has the full table, the command that produces it, and the limits that we suggest.

---

## Try it on your own work

1. What have you repaired, corrected or explained most often this year?
2. What ugly thing could you leave alone, without any harm?
3. When you change one thing, what else do you always have to remember to change?
4. Which important job can only one person do? When is their next holiday?
5. What record do you already have that would answer these questions?

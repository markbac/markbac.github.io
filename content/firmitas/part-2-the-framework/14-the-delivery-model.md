---
title: "Chapter 14: The Delivery Model"
---

# Chapter 14: The Delivery Model

Nobody builds a house in two-week slices, starting with a quarter of the roof. Nobody should choose every paint colour before the foundations are dug, either. Some decisions have to come first and stay put. Others get better if you wait and see the light in the room. A good way of working knows the difference.

Most organisations inherit their way of working by habit. Some plan everything at the start and then follow the plan, even after it stops making sense. Others plan very little and find out as they go, even when a part takes six weeks to arrive.

Both habits suit some work. Neither suits a large job that mixes slow things with fast things, and most large jobs do.

Firmitas uses three phases. You **lay the foundations**, you **build in small steps**, and then you **prove that it works**.

```mermaid
flowchart LR
    SF["Structured<br>Foundations<br>Agree, and test<br>what is unsure"] -->|"Gate 1"| IDC["Iterative<br>Development Core<br>Build, join up<br>and learn"]
    IDC -->|"Gate 2"| RV["Rigorous<br>Validation<br>Prove it in<br>real conditions"]
    RV -->|"Gate 3"| OUT["In use"]
    IDC -.->|"We learned something"| SF
    RV -.->|"We learned something"| IDC

    style SF fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style IDC fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style RV fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style OUT fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
```
[[CAPTION:Figure]] Three phases, with a gate after each one. Learning can always send you back.

---

## Keep the frame firm and the daily work free

When several teams struggle to work together, it is tempting to buy a large ready-made method. Everybody gets the same meetings, the same calendar and the same job titles. From a distance it looks tidy.

It often disappoints, for three reasons.

1. **Meetings do not untangle the work.** If eighty people need two days to plan around each other, the way the work is divided needs attention. Chapter 13 covers that.
2. **Different work has different rhythms.** A web page can change by lunchtime. A mould for a plastic case takes weeks. Making both report every fortnight produces reports and very little else.
3. **Extra layers hide the truth.** Every person who passes a message on makes it a little smoother.

So agree a small number of things across the whole job: the phases, the gates, the joins between parts, the estimates and the risks. Then let each team run its own days in the way that suits its work.

---

## Phase 1: lay the foundations

The aim here is agreement. You will not get certainty, and trying to will waste months.

Before a kitchen refit you measure the room, check what is behind the wall, agree who is doing what, and get a price. You do not choose the spoons. Do the equivalent for your own work. By the end of this phase you should have six things:

1. **What it must do**, written clearly enough to test (Chapter 11).
2. **How it divides up**, and what passes between the parts (Chapter 13).
3. **An answer to your biggest doubts.** If the whole plan rests on one thing being possible, try it now.
4. **A list of risks**, each with an owner and a date (Chapter 10).
5. **An honest estimate**, given as a range by the people who will do the work (Chapter 9).
6. **The views of whoever will run it afterwards.** They know what goes wrong on a wet Tuesday.

If one of these is missing, stay in this phase. Rushing out of it does not save the time. It moves the guesswork to the point where the most people are being paid to wait for it.

---

## Phase 2: build in small steps

Now build, a little at a time, and join the pieces as you go.

Think of a choir. Each section can practise alone, but singing together for the first time on the night would be madness. They come together every few weeks, while there is still time to fix what they hear.

- **Let each part move at its own speed.** Some work goes in days and some in months.
- **Agree in advance where the parts will meet.** Pick real events, such as the day the first sample arrives, and join everything up that week.
- **Build thin and whole.** One small thing that works from end to end teaches you more than ten finished parts that have never met.
- **Call something done only when it works with its neighbours.** A part that passes its own test and has never been joined to anything is half done.

```timeline
Week 4 | First sample | Rough parts, joined on a bench | blue
Week 10 | First working slice | One job done from start to finish | blue
Week 18 | Most of it | Real parts, real users trying it | amber
Week 26 | All of it | Ready for the final checks | green
```
[[CAPTION:Figure]] An invented example. The parts meet four times, and each meeting is a chance to find out early.

The Guidelines have a [worked example](../../guidelines/planning-delivery-and-improvement.md#worked-example-three-disciplines-at-three-speeds) for hardware, firmware and software teams, which move at three different speeds.

---

## Phase 3: prove that it works

This phase should be dull. You have been testing all along, so the final checks ought to confirm what you already know. If you are still finding surprises, you left Phase 2 too early.

A restaurant does this with a trial evening before it opens. The food has been tasted for weeks. The question now is whether the whole place works, with real customers and a full kitchen.

By the end you should have four things:

1. **Proof** that it does what was agreed, in conditions like the real ones.
2. **Any records that the law or a regulator needs.** You should be collecting these as you go, because writing them up afterwards takes months.
3. **A yes from the people who will run it**, given after they have tried it.
4. **A plain list of what is still not right**, accepted by somebody with the authority to accept it.

---

## A gate must be able to say no

At the end of each phase there is a gate. Someone looks at the evidence and decides whether to go on.

| Gate | The question it asks |
| :--- | :--- |
| **Gate 1**: foundations complete | Do we know enough to start spending seriously? |
| **Gate 2**: development complete | Is it all built, joined up, and ready to be proved? |
| **Gate 3**: release readiness | Would we be happy to have people rely on it? |

[[CAPTION:Table]] Three gates, and the one question that each must answer.

If every gate has always said yes, you do not have gates. You have a calendar.

Saying "not yet" is the gate doing its job. It should always lead to a decision that somebody owns: get more evidence, do less, or stop.

```bpmnt
pool Gate review
  lanes Delivery team, Gate board, Sponsor
  lane Delivery team
  start Phase work complete
  task Gather the evidence
  lane Gate board
  task Check it against the gate's question
  xor Good enough?
    yes:
      task Record the decision and what is left
    not yet:
      lane Sponsor
      xor What does the gap need?
        more evidence:
          task Pause and fund the missing work
          -> Gather the evidence
        less scope:
          task Agree to do less and change the plan
          -> Record the decision and what is left
        no way forward:
          task Stop and free the people
          end Work stopped
  lane Sponsor
  task Release the money for the next phase
  end Next phase starts
```
[[CAPTION:Figure]] A gate that can say no: who checks, who decides, and where each answer leads.

---

## Keep one thread from the need to the proof

In the middle of a long job, someone will ask, "Why are we doing this bit?" You should be able to answer in a minute.

Keep a simple thread that links each need to what you built for it, and to the test that shows it works. It should run in both directions.

```mermaid
flowchart LR
    N["What people<br>need"] --> R["What it<br>must do"] --> B["What we<br>built"] --> P["How we know<br>it works"]
    P -.->|"Does this meet the need?"| N

    style N fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style R fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style B fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    style P fill:#FAEEDA,stroke:#854F0B,color:#633806
```
[[CAPTION:Figure]] The thread from need to proof. Engineers call this traceability.

The thread earns its keep in three ways. When something changes, you can see what else it touches. When somebody asks for proof, you have it. And when you find work with no need at the other end, you can stop doing it.

---

## An engineering example

This example is invented.

A company is making a water meter that sends its own readings. The case takes ten weeks to make, the electronics take six, and the app changes daily.

In the first phase, the team worries about one thing: will the signal get out of a metal pit in the pavement? They test it in week two with a borrowed radio. It does not. They move the aerial into the lid, on paper, at almost no cost.

At Gate 1 the board asks who will replace the batteries. Nobody has asked the crews. The board says "not yet", and the gate moves by two weeks. The crews explain that the pits flood every winter. The batteries move up into the lid beside the aerial, and its design changes again.

After that, the parts meet every six weeks. The last phase finds two small faults. The gate that said no cost two weeks. Finding out about the floods after the moulds were cut would have cost ten.

---

## Try it on your own work

1. Which phase are you really in? Would your team give the same answer?
2. What is your biggest doubt, and what is the cheapest way to test it this month?
3. When do all the parts next meet? Is it soon enough to fix what you find?
4. When did one of your gates last say no?
5. Pick a task from this week. Can you name the need that it serves?

Chapter 15 looks at quality, and why it cannot wait for the last phase.

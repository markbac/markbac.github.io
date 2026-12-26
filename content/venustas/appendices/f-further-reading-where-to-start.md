---
title: "Appendix F: Further Reading: Where to Start"
---

# Appendix F: Further Reading: Where to Start

Some books about design stay so far above the work that you cannot use them. Others are so close to it that they never mention the people. The books here avoid both.

This is a short list. It is grouped by the problem that you have, and each group begins with the one to read first. Many of them were written for people who write software. We say so where you need to be one. Appendix G has the full details of every book.

```mermaid
flowchart LR
    Q["What is<br>the trouble?"]
    Q --> P0["Too hard<br>to change"] --> B0["A Philosophy of<br>Software Design"]
    Q --> P1["Nobody dares<br>to touch it"] --> B1["Your Code as a<br>Crime Scene"]
    Q --> P2["The parts<br>do not fit"] --> B2["Building Evolutionary<br>Architectures"]
    Q --> P3["Good people<br>are leaving"] --> B3["Peopleware"]

    style Q fill:#FAEEDA,stroke:#854F0B,color:#633806
    style P0 fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style B0 fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style P1 fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style B1 fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style P2 fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style B2 fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style P3 fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style B3 fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] Four common troubles, and a book to begin with.

---

## 1. If you read only four

- ***A Philosophy of Software Design***, by John Ousterhout (2021 edition). It is short, and it is the clearest modern book on why things become hard to understand. The deep parts in Chapter 6 come from here.
- ***The Mythical Man-Month***, by Frederick Brooks (1995 edition). Read the chapters on making a system feel like the work of one mind. Read "No Silver Bullet" too, on the difficulty that belongs to the problem and the difficulty that we add. If you want the idea behind both books, look for David Parnas's paper of 1972. It is only a few pages long.
- ***The Practice of Programming***, by Brian Kernighan and Rob Pike (1999). It is for people who write software. It teaches simple, clear work by example.
- ***Making Embedded Systems***, by Elecia White (2024 edition). It is for people who write the software inside things. *Better Embedded System Software*, by Philip Koopman (2010), covers similar ground.

---

## 2. When you have inherited something old

These go with Chapters 10 and 17. All three are for people who write software.

- ***Your Code as a Crime Scene***, by Adam Tornhill (2024 edition). It uses the history of the work to find the few places that cause most of the trouble.
- ***Working Effectively with Legacy Code***, by Michael Feathers (2004). It shows how to make old software safe to change, one small step at a time.
- ***Refactoring***, by Martin Fowler (2018 edition). It is a catalogue of small, safe ways to tidy. You keep working while you do it.

---

## 3. When many parts have to fit together

These go with Chapters 7, 8, 9, 11, 12 and 13.

- ***Building Evolutionary Architectures***, by Neal Ford, Rebecca Parsons, Patrick Kua and Pramod Sadalage (2022 edition). It shows how to let a design grow, with automatic checks that protect the parts that matter.
- ***Fundamentals of Software Architecture***, by Mark Richards and Neal Ford (2020). It is a good first book on choosing between designs, when each of them costs you something.
- ***The Art of Designing Embedded Systems***, by Jack Ganssle (2008 edition). It is full of hard-won advice about electronics and software that have to work together. Michael Barr's *Embedded C Coding Standard* (2018) is a short set of rules to go with it.
- ***The C4 Model***, by Simon Brown (2022, with a new edition in 2026). It shows how to draw a system at four distances, like a map that you zoom into. His *Software Architecture for Developers* (2016) says more about the job.
- ***Docs Like Code***, by Anne Gentle (2022 edition). It shows how to keep documents beside the work, so that they stay true.
- ***Modern Software Engineering***, by Dave Farley (2021). It is about learning quickly and keeping things simple, and how each one helps the other.

---

## 4. When it is about the people

These go with Chapters 14, 15 and 16. You do not need to write software to enjoy any of them.

- ***Peopleware***, by Tom DeMarco and Timothy Lister (2013 edition). It is short and kind, and it makes the case for quiet, for trust and for teams that stay together.
- ***Drive***, by Daniel Pink (2009). It is about why people do good work. After a fair wage, money is not the main reason.
- ***Team Topologies***, by Matthew Skelton and Manuel Pais (2019). It shows how to give each team a part that it can hold in mind.
- ***Becoming a Technical Leader***, by Gerald Weinberg (1986). It is a warm book for anybody who is good at the work and has been asked to lead it. His *The Psychology of Computer Programming* (1998 edition) is about checking each other's work without hurting each other.
- ***The Manager's Path***, by Camille Fournier (2017), and ***An Elegant Puzzle***, by Will Larson (2019). Both are practical guides. The first goes through each step from helping one person to leading many. The second is about running large groups.

---

## 5. When you want to think about beauty

- ***It Must Be Beautiful***, edited by Graham Farmelo (2002). These are essays on the great equations of modern science, and on why the people who found them called them beautiful.
- ***Notes on the Synthesis of Form***, by Christopher Alexander (1964). An architect asks what makes a thing fit its purpose. It is not an easy book, and it will change how you look at a kettle.

---

## How to use this list

Choose one book. Read it with somebody who works on the same thing as you. Then find one place where it applies, and tidy that.

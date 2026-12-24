---
title: Venustas
subtitle: "Can we still change it? Building systems that stay clear for decades"
byline: Mark Bacon. Book III of the Vitruvian Engineering Trilogy
colours: {header: "#3C3489", primary: "#534AB7", strong: "#3C3489", secondary: "#534AB7", accent: "#BA7517", highlight: "#E2DFFC", subtitle: "#E2DFFC", accent-text: "#3C3489"}
footer:
  centre: "Trilogy: Firmitas (does it hold?), Utilitas (is it worth it?), **Venustas** (can we still change it?)"
  right: "© 2025–2026 Mark Bacon, CC BY-NC-ND 4.0"
  qr: https://markbac.github.io/venustas/
  qr-label: Read the book
---

## Why successful systems freeze {.abstract}

Many good products do not fail at launch. They succeed, and then they slowly freeze. Beauty in engineering is not cleverness or decoration. It is ease of understanding, for everyone who will ever touch the system. **Clear, simple, and easy for the next person to change.**

## 1. Story: twenty-nine reasonable Fridays {.wide}

SignalCore was the most profitable product in its division. Nobody made one reckless choice. Every shortcut looked sensible on the Friday it was merged, and together they froze the product solid.

```timeline
Year 1 | A new customer takes 5 weeks | Three engineers, no drama | #0F6E56
Year 2 | The first special case | A few lines in an `#ifdef`, shipped on a Friday | #BA7517
Year 3 | The seams leak | One moved pin tangles three codebases | #BA7517
Year 3.5 | Nobody dares to tidy | Each test waits four hours for a lab rig | #A32D2D
Year 4 | The same job takes 30 weeks | Only two people understand it. One leaves, one asks to move | #A32D2D
```

The estimate was honest and the margins were good. What was missing was care for the product and for the people who had to hold it in their heads. "Every change feels like defusing an unmapped minefield blindfolded," said one of them.

## 2. Hide: small interface, deep module

A good module offers a few clear operations and hides everything that is likely to change: chips, timing, retries, and board versions. Then a new part affects one module, not twenty files.

```iceberg waterline="The interface"
above: Three clear operations
above: Units and faults stated
below: State machine
below: Retries and timeouts
below: DMA and edge timing
below: Board differences
```

If callers must know what is below the line, the module is too shallow. Handle the awkward cases once, inside, where every caller benefits.

## 3. Find: fix what hurts, not what is ugly

Not all untidy code does harm. Use the version history to find the files that change often and also produce faults. Start there.

```plot type=scatter labels=yes title="SignalCore example: commits against size" xtitle="Commits in 12 months" ytitle="Lines of code" height=250
motor_sampler (14) | 64 | 940 | | Hotspot
heater_ctrl (9) | 51 | 680 | | Hotspot
telemetry_pack (8) | 47 | 720 | | Hotspot
frame_ingest (11) | 44 | 810 | | Hotspot
crypto_boot (0) | 0 | 1180 | | Leave alone
crc32_table (0) | 0 | 210 | | Leave alone
```

The number in brackets is escaped defects. The biggest file has none, and nobody has needed to change it, so it can wait.

## 4. Test: fast enough to be fearless

People tidy code when checking a change is quick and safe. Keep the logic separate from the hardware so that most tests run on a laptop, and save real boards for what only real boards can show.

```pyramid
Real hardware | 5% | Injected faults, every night | #3C3489
Virtual target | 15% | Every pull request, under 60 s | #185FA5
Laptop | 80% | Every save, under 3 s | #0F6E56
```

## 5. Simplify: many customers, few choices

Behind a long list of customer versions there are usually only a few real differences. Find them, and make each one a setting instead of a copy of the code.

```mermaid
flowchart LR
    Z["25 customer<br>special cases"] --> S["Thresholds"]
    Z --> H["Sensor driver"]
    Z --> T["Backhaul policy"]
    S --> O["One binary,<br>set up by data"]
    H --> O
    T --> O

    style Z fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style S fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style H fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style T fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style O fill:#E1F5EE,stroke:#0F6E56,color:#085041
```

## 6. Explain: a fault should tell its own story

Keep a small record that survives a crash: why the unit reset, where the code was, and the supply voltage and temperature at the time.

```hex-dissect ascii=no
bytes: EF BE AD DE 04 00 00 00 A4 31 01 08 96 0A 4C FF
0-3 | magic | valid record | grey
4-7 | reset cause | watchdog | #A32D2D
8-11 | program counter | 0x080131A4 | #534AB7
12-13 | supply | 2,710 mV | #BA7517
14-15 | board | -18.0 °C | #185FA5
```

It can replace weeks of guessing about a returned unit. This is a shortened version of the 64-byte record in the book.

## 7. Payoff: SignalCore, after eighteen months of steady repair {.wide}

The freeze can be reversed. The team repaired SignalCore while it stayed on sale, and gave its engineers protected time to do it: from under 4 uninterrupted hours a week to more than 15.

```compare
| Before | After
Firmware binaries | 22 | 1
Customer `#ifdef` flags | 29 | 0
Time to adapt for a new operator | 30 weeks | 5.5 weeks
Returns with no fault found | 38% | 6%
People who can maintain each part | 2 | 6
```

There was no big rewrite: the team fixed one hotspot at a time, on the main branch, behind tests that recorded how the old code behaved.

## 8. Principles: twelve in short {.wide}

```cards cols=4 style=top
1. Beauty is ease of understanding | Write for the next person, not to impress.
2. Narrow interfaces, deep modules | Show little, hide much, and state units and faults.
3. All disciplines build one system | Agree boards, cases, code, and factory tests together.
4. Handle variants with data | A setting is easier to test than another copy of the code.
5. New technology must earn its place | Ask which real problem it solves and what upkeep it adds.
6. Refactor on evidence | Fix what changes often and breaks, not what looks ugly.
7. Fast tests make change safe | If checking takes hours, nobody tidies anything.
8. Systems explain their own faults | Design the evidence in before the first failure.
9. Standards must reduce friction | Let tools check the rules. Drop rules that help nobody.
10. Fit teams to what people can hold | One team should be able to understand all it owns.
11. Lead the system and the team | Fix the bug, then fix the reason it could happen.
12. Craft needs quiet time | Protect long, uninterrupted blocks and the people who use them.
```

## 9. Ask: five questions for Monday {.wide}

```cards cols=5 style=top
Hotspots | Can we name our three worst?
Speed | Do most logic tests run on a laptop in under five seconds?
Variants | Do they live in data, not `#ifdef` forks?
Faults | Does a returned unit tell us why it failed?
Focus | Do engineers get three uninterrupted hours a day?
```

## In short {.summary}

Trust the team. Nothing arbitrary added, nothing essential missing.

### Two systems, not one

Look after the product and the organisation that builds it. A clean diagram cannot help an exhausted team.

### Not vanity

If only its author can follow it, it is not beautiful, however clever it is.

### Where it stops

Craft cannot rescue impossible dates or a product that nobody needs. It works only with Firmitas and Utilitas.


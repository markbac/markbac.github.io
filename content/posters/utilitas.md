---
title: Utilitas
subtitle: "Is it worth it? Building what customers use and the business can afford"
byline: Mark Bacon. Book II of the Vitruvian Engineering Trilogy
colours: {header: "#085041", primary: "#0F6E56", strong: "#085041", secondary: "#0F6E56", accent: "#BA7517", highlight: "#CDEFE3", subtitle: "#CDEFE3", accent-text: "#085041"}
footer:
  centre: "Trilogy: Firmitas (does it hold?), **Utilitas** (is it worth it?), Venustas (can we still change it?)"
  right: "© 2025–2026 Mark Bacon, CC BY-NC-ND 4.0"
  qr: https://markbac.github.io/utilitas/
  qr-label: Read the book
---

## Why good teams build the wrong thing {.abstract}

Good delivery is not enough. A team can meet every milestone and still build something that people cannot use and the business cannot afford. It happens when engineers never see the customer's world, and never see the money. **Go and see the work, then do the sums.**

## 1. Story: nobody missed a milestone {.wide}

A sensor for freight wagons ships on time, on budget, and to specification. There is a launch dinner. Eleven months later it is a commercial failure, and every decision that caused it had looked sensible in the room.

```compare
| What happened | Run deliberately
The customer | Engineers are kept away from the rail yard, to avoid "scope creep". Gloved crews cannot use the pairing screen in sleet | Three of the team spend two freezing nights in the yard before anyone writes the specification
The contract | "Automated alerts" means one thing to the buyer and another to the seller | Two clear options, both priced. The buyer gladly pays for the fuller one
The saving | £1.75 off the battery and £90,000 off the firmware become a £2.2m warranty bill | £1.80 more for a replaceable battery, and the firmware is reworked properly
The polish | Fourteen engineer-months on a custom database that nobody needed | "Good enough" is agreed first, so the talent goes where it matters
A year on | A third of units report useful data. The next order is frozen | 98.6% report useful data. A 40,000-wagon order is signed
```

Same twenty-four engineers, same market. The difference is that technical judgement and money sat in the same room before the choices became permanent.

## 2. Aim: how good is good enough? {.wide}

"Fast" and "easy to use" cannot be tested. Give each important quality a floor, a target, and a ceiling. Below the floor the product fails. Above the ceiling, extra effort buys the customer nothing.

```threshold
span: Unacceptable | More than 90 s: misses the shunting window | red | 2
pin: Floor, 90 s per wagon | red
span: Acceptable | Works, but slows the crew | amber | 2
pin: Target, 45 s | green
span: Worth paying for | The customer gets the full benefit | green | 2
pin: Ceiling, 30 s | grey
span: Stop polishing | Faster saves the crew nothing | grey | 2
```

This example is from installing a wagon sensor in gloves, in the rain. Agree the numbers before design starts, and stop when you reach them.

## 3. Source: take the first that fits

Work down this list and stop at the first option that truly fits. Fitness comes first: forcing an old part into a new job often costs more than starting again.

```cards cols=2 style=top
1. Reuse | As it is, if it fits the need and its lifetime cost | #0F6E56
2. Rework | A modest change, with no shoehorning | #185FA5
3. Buy | A proven product, behind an adapter | #BA7517
4. Build | Only what sets you apart, or what nobody sells | #534AB7
```

Compare lifetime cost, the skills you really have, and how hard it would be to switch later.

## 4. Price: count the whole life

The purchase price and the development budget are only part of the cost. Factory test time, data, support visits, updates, and disposal continue for years.

```chart type=waterfall title="Example base case, £k at present value" unit="k" height=330
Revenue | =2794
Before launch | -700
Materials | -1027
Factory test | -14
Cloud | -162
Field | -90
Upkeep | -162
Disposal | -31
NPV | =608
```

A cheaper battery or a skipped test fixture can look like a saving to one department and become a much larger cost to another. Put every cost on one page.

## 5. Range: show what could happen

A forecast cannot be more precise than the guesses inside it. Show a range, then change one input at a time to see which guess matters most.

```vega-lite
{
 "width": 460,
 "height": 190,
 "data": {
  "values": [
   {
    "input": "Volume",
    "side": "Pessimistic",
    "from": 608,
    "to": -315
   },
   {
    "input": "Volume",
    "side": "Optimistic",
    "from": 608,
    "to": 1853
   },
   {
    "input": "Unit margin",
    "side": "Pessimistic",
    "from": 608,
    "to": 388
   },
   {
    "input": "Unit margin",
    "side": "Optimistic",
    "from": 608,
    "to": 717
   },
   {
    "input": "Upfront cost",
    "side": "Pessimistic",
    "from": 608,
    "to": 428
   },
   {
    "input": "Upfront cost",
    "side": "Optimistic",
    "from": 608,
    "to": 688
   },
   {
    "input": "Running cost",
    "side": "Pessimistic",
    "from": 608,
    "to": 536
   },
   {
    "input": "Running cost",
    "side": "Optimistic",
    "from": 608,
    "to": 608
   }
  ]
 },
 "layer": [
  {
   "mark": {
    "type": "bar",
    "height": 26
   },
   "encoding": {
    "y": {
     "field": "input",
     "type": "nominal",
     "sort": [
      "Volume",
      "Unit margin",
      "Upfront cost",
      "Running cost"
     ],
     "title": null,
     "axis": {
      "labelLimit": 320
     }
    },
    "x": {
     "field": "from",
     "type": "quantitative",
     "title": "NPV (£k), changing one input at a time",
     "scale": {
      "domain": [
       -500,
       2000
      ]
     }
    },
    "x2": {
     "field": "to"
    },
    "color": {
     "field": "side",
     "type": "nominal",
     "title": null,
     "scale": {
      "domain": [
       "Pessimistic",
       "Optimistic"
      ],
      "range": [
       "#BA7517",
       "#0F6E56"
      ]
     },
     "legend": {
      "orient": "top"
     }
    }
   }
  },
  {
   "mark": {
    "type": "rule",
    "strokeWidth": 2
   },
   "encoding": {
    "x": {
     "datum": 608
    }
   }
  },
  {
   "mark": {
    "type": "rule",
    "strokeDash": [
     5,
     4
    ],
    "color": "#A32D2D"
   },
   "encoding": {
    "x": {
     "datum": 0
    }
   }
  }
 ]
}
```

The dashed line is breakeven. Test the widest bar first. All at their worst: **a £657k loss**. All at their best: **a £2,068k gain**. One number would have hidden both.

Turn the range into a question people can answer. Here the proposal pays back only if about **24,800 units** sell in five years. Ask sales whether they believe that number, and what evidence would change their mind. Then decide whether a small trial is worth paying for before the large commitment.

## 6. Delay: do the costliest wait first

Waiting has a price, so work out what each week of delay costs. Then divide it by the weeks of work left. That score, called **CD3**, tells you what to do first.

```chart type=bar title="Same work, same team: total delay cost, £k" unit="k" colours=amber
Highest CD3 first | 808
Biggest job first | 1216
All at once (at least) | 1450
```

Finishing one thing at a time usually earns money sooner than starting everything at once. The same team did the same work in all three cases.

## 7. Principles: twelve in short {.wide}

```cards cols=4 style=top
1. Engineering is economic | Every design choice changes cost, risk, and future options.
2. The customer is not the business | A signed order is not proof that the product helps.
3. Gaps get filled in someone's favour | Buyers assume more and sellers price less. Close gaps early.
4. Good enough wins | Once needs, quality, and upkeep are covered, ship it.
5. Faster is rarely cheaper | Rushed work moves the cost into the factory and the field.
6. Count the whole life | One team's saving can be another team's loss.
7. Use honest ranges | Four decimal places do not make a guess more certain.
8. Time has a price | Know what a week of delay costs before you argue about dates.
9. Reuse, rework, buy, build | Take them in that order, but only if the option fits.
10. Pay for useful information | A small trial can prevent a very expensive mistake.
11. Ignore sunk costs | Judge only what comes next, and agree in advance when to stop.
12. Listen to those closest | Share the real numbers and let the team help to solve them.
```

## 8. Ask: five questions for Monday {.wide}

```cards cols=5 style=top
Field | Have engineers watched the product being installed and maintained?
Limits | Does each key quality have a floor, a target, and a ceiling?
Range | Does the business case show a range and a breakeven volume?
Delay | Do engineers and buyers know what one week costs?
Stop | Did we agree in advance what would make us stop?
```

## In short {.summary}

Put engineers and money in the same room, and trust the people closest to the work.

### Two tribes, one problem

Engineers can act as if time were free. Executives can act as if shortcuts were. Both need the same numbers.

### Good enough is a virtue

Once it solves the problem, is safe, and can be maintained, stop. Spend the talent on something else.

### Where it stops

It can expose a product nobody needs. It cannot create the demand.


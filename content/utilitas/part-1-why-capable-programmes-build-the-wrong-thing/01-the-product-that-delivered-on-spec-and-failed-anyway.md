---
title: "Chapter 1: The Product That Delivered On Spec and Failed Anyway"
---

# Chapter 1: The Product That Delivered On Spec and Failed Anyway

Nobody on the FreightSense project missed a deadline.

FreightSense-M4 is a sensor that is bolted to the underside of a railway goods wagon. It listens for worn bearings and hot brakes, and sends a warning before something breaks. The company and the product are invented. The mistakes are common ones.

The project went very well. The team had said that it would take between 40 and 52 weeks, and most likely 44. It took 45. It cost almost exactly what was planned. It passed every test in the contract. At the launch dinner, people made speeches.

Eleven months later, only a third of the first 12,000 sensors were sending anything useful. Repairs had eaten three years of profit. The railway company had stopped its order for 40,000 more. Two senior engineers had been taken off next year's product to deal with complaints.

**Everything about the delivery had worked. The thing that they delivered had not.**

---

## The plan on paper

Eighteen months earlier, the board had seen a clear plan on twelve slides. The company would sell 52,000 sensors in five years, at £74 each. The plan showed a healthy profit.

To make the figures work, finance set two limits before any engineer saw the job.

1. Design must cost no more than £620,000. The team would save money by reusing software from an older product.
2. The parts for each sensor must cost less than £38.50.

Nobody meant any harm. Both limits looked sensible for that year's budget. But nobody asked what they would do to the next ten.

---

## Four quiet decisions

Four choices settled the matter. Each one made sense to the people in the room.

### 1. Nobody went to look

The sales team was worried that engineers would promise extra features if they met the customer. So the engineers were given a forty-page document instead. It said that the crew would link each sensor to its wagon with a tablet.

In a warm office, that took forty seconds and worked every time.

The real job is done at two in the morning, in sleet, by people in thick gloves. They have ninety seconds before the wagon moves. Thirty other sensors are within range. The screen did not respond to wet gloves. People linked sensors to the wrong wagon, or gave up.

One night in the yard would have shown it.

### 2. Two sides read one sentence in two ways

The contract said that the product would "deliver automated maintenance alerts into the operator's fleet management environment".

The customer read that and pictured a tidy list of repair jobs in the system that they already used. The supplier read it and priced a stream of raw warnings.

Both were fair readings. On the first busy night, one rough piece of track set off four hundred warnings in six minutes. By day four, the control room had switched them off. The argument about who should pay for the missing part lasted four months.

### 3. A small saving became a large bill

To meet the limit on parts, the team fitted a smaller battery that could not be changed. That saved £1.75 on each sensor.

To meet the limit on design, they reused the older software and did not alter it. That saved £90,000. The older product sat in a depot, where the phone signal was good. This one spent much of its day in tunnels and steel sheds. Whenever it lost the signal, it tried again every ninety seconds, and each try used power.

The batteries were meant to last seven years. They began to fail after ten months. Changing one meant taking a wagon out of service, at £185 a visit.

```chart type=bar title="One saving and its consequence, £k" unit="k" colours=blue
Saved on software | 90
Cost of replacing batteries | 2200
```
[[CAPTION:Figure]] In thousands of pounds. The design budget kept the saving. A different budget paid the bill, two years later.

### 4. Meanwhile, somebody was polishing

While nobody looked at the battery, a clever group spent fourteen months of work on a system for storing the readings. It could have handled ten million sensors at once.

There are only about 150,000 wagons that could ever carry one. A ready-made system at £400 a month would have done the job many times over.

They were good engineers, and they were proud of it. Nobody had told them when to stop.

---

## Why nobody noticed

Each check that the company made came back clean.

| The check | The answer | What it did not show |
| :------------------------------- | :------ | :----------------------------------------- |
| Does it do what the contract says? | Yes | The contract described the wrong job |
| Was the estimate honest? | Yes | It was an honest estimate for the wrong work |
| Did we keep to the budget? | Yes | The bill went to another budget, two years later |

[[CAPTION:Table]] Three good questions. None of them asks whether the thing is any use.

*Firmitas*, the first book, is about keeping promises. This team had learned half of it. They were honest about time, they left room for surprises, and they acted on risks. The other half says that you should see the work for yourself, and close the gaps in what has been agreed. That would have caught the first two mistakes.

It would not have caught the other two. A team can plan well, agree everything clearly, and still make something that costs more than it is worth. **That is what this book is about.**

---

## Try it on your own work

1. Who will use the thing that you are making? Has anybody on the team watched them at work?
2. Find one sentence in an agreement that two people could read in two ways. What would each of them expect?
3. What have you saved money on this year? Who will pay if it goes wrong, and when?
4. Is anybody polishing something that is already good enough?

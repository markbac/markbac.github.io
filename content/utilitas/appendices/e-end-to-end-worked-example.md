---
title: "Appendix E: End-to-End Worked Example"
---

# Appendix E: End-to-End Worked Example

Chapter 1 told the story of a product that was delivered on time, met its specification, and lost money. This is the story of a similar one that earned its keep. The difference lies in the questions that were asked before anything was built.

The programme is invented, and the numbers have been chosen to be realistic. You do not need to know anything about pumps to follow it.

---

## The job

A water company has 28,000 pumps spread over 1,850 sites. When one fails without warning, a crew goes out at night and an area may lose its water. Failures cost the company £4.2 million a year.

It asks a supplier of 35 people for a monitor, to be called PumpGuard-X3. Its list of requirements is precise. It wants a touchscreen on every pump, and every vibration sent over the internet as it happens.

---

## Weeks 1 and 2: go and look

The supplier could have priced the list. Instead, two of its engineers spent some days with the crews who look after the pumps. They learned three things on the first afternoon:

- **There is no phone signal where the pumps are.** Most of them sit in concrete chambers underground. At ground level, a short cable away, there is a cabinet with power and a good signal.
- **Nobody wants a touchscreen.** The chambers are wet, and the crews wear thick gloves. What they want is a light that they can see from the top of the ladder: green, amber or red.
- **Seconds do not matter.** A worn pump gives days of warning. If the crew hears two weeks ahead, a £6,400 emergency becomes a £680 repair in working hours. Hearing in one second instead of one hour is worth nothing.

```compare
| What was asked for | What was needed
On the pump | A touchscreen | A coloured light
The radio | Beside the pump, with no signal | In the cabinet above, where there is one
Information | Everything, as it happens | An early warning, within the hour
```
[[CAPTION:Figure]] Two weeks with the crews changed the product.

Leaving out the touchscreen saved £68 on each pump, or about **£1.9 million** across them all.

The supplier and the water company then agreed what "good enough" meant, so that nobody would pay for more than was useful.

| | Not acceptable below | Aim for | No extra value beyond |
| :--- | :--- | :--- | :--- |
| **Warning before a failure** | 10 days | 21 days | 45 days |
| **Time to fit one monitor** | 35 minutes | 20 minutes | 12 minutes |
| **Time for a warning to reach the planner** | 4 hours | 15 minutes | 1 minute |

[[CAPTION:Table]] What "good enough" meant, in numbers that both sides agreed.

> **What to take from it:** the list of requirements was precise, and it was wrong. An afternoon with the people who do the job was worth more than the document.

---

## Weeks 3 to 6: pay a little to find out

One question could change the price by about a million pounds. Would a £9.50 sensor hear a failing pump, or did every pump need one that cost £46?

Both sides could have guessed, and put the guess into a fixed price. Instead, the water company paid for four weeks of finding out. The sensor test was part of that, and cost £16,500. The team put both sensors on six real pumps, three healthy and three worn.

The answer was *"it depends"*. The cheap sensor worked well on three-quarters of the pumps. The others needed the expensive one. So the team designed one monitor that accepts either. Compared with fitting the expensive sensor everywhere, that saved about **£725,000**.

The contract for the main work followed from this. It had a target cost of £1.18 million, and the two sides agreed to share any saving or overspend equally. Both now had a reason to help.

> **What to take from it:** before a big decision, ask what one fact would change your mind, and what it would cost to learn it.

---

## Week 6: reuse, buy or build?

There were three main parts, and each had a different answer.

| Part | Decision | Why |
| :--- | :--- | :--- |
| **The company's existing radio board** | Do not reuse it | Its phone network would be switched off within three years. Replacing it would then mean visiting 1,850 sites, for about £330,000 |
| **The basic software and the secure connection** | Use what already exists | Many others maintain it. Writing it again would cost £160,000 and make the product no better |
| **The part that recognises a failing pump** | Build it | It is the reason that customers choose this product |

[[CAPTION:Table]] Three parts, three different answers.

Two small decisions also paid for themselves:

- **£36,000 on a test machine for the factory.** It cut the test for each monitor from about three minutes to twenty seconds. Over the whole order it saved £82,000.
- **£2.10 more on each sensor, for a plug that fits only one way.** Fitting became quicker, and fewer sensors came back faulty.

Each of these spends one team's money to save another's. That is why they had to be decided together.

---

## Weeks 7 to 39: when time is worth money

At the start, everyone agreed what a week of delay cost: **£38,000**, mostly in pump failures that could have been prevented.

In week 14 the connectors were late. Flying in a small batch would cost £4,800 and save three weeks. In many companies that request would have waited for the next budget meeting. Here it took twenty minutes, because three weeks were worth £114,000.

The monitor was finished in week 39 for £1.11 million. That was £70,000 under the target, and the two sides shared the saving.

> **What to take from it:** agree the price of a week early. Many arguments then answer themselves.

---

## Eighteen months later: were we right?

Before the main work started, the team had written down what it expected, as a range. When half the pumps had been fitted, it went back and checked.

| | Poor | Expected | Good | What happened |
| :--- | ---: | ---: | ---: | ---: |
| **Saving for the water company, each year** | £1.4m | £2.2m | £3.1m | **£2.45m** |
| **Supplier's cash after 18 months** | £310k | £740k | £1,150k | **£865k** |
| **Time to fit one monitor** | 30 min | 20 min | 16 min | **19 min** |

[[CAPTION:Table]] The forecast, and what happened. The forecast was a range, so it could be checked fairly.

The results were a little better than expected. That was not luck, and it was not accuracy to the last pound. The range was honest, the most doubtful figure had been tested first, and somebody went back to look. The water company then ordered monitors for the other half.

---

## The four choices that mattered

1. **Go and look** before pricing the list.
2. **Test the most expensive guess** before agreeing the price.
3. **Refuse to reuse** something just because it is already there.
4. **Count the whole cost**, including the factory, the fitting and the repairs, and not only the design.

None of these needed a finance degree. All of them happened before most of the money was spent.

---

## Try it on your own work

1. Who will use this, and when did one of you last watch them work?
2. Which item on the list would nobody miss?
3. Which guess, if it is wrong, costs the most? What would it take to test it?
4. What does a week of delay cost? Would your team and your finance department give the same answer?
5. What did you expect the last project to achieve, and has anybody checked?

Blank worksheets for these decisions are in [Appendix C](c-utilitas-instruments-and-worksheets.md).

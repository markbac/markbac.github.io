---
title: "Chapter 17: Aesthetic Anti-Patterns and Progressive Legacy Rehabilitation"
---

# Chapter 17: Aesthetic Anti-Patterns and Progressive Legacy Rehabilitation

A family wants a better kitchen. A builder suggests knocking the whole house down and starting again. "It will be cleaner," he says, "and much more modern." The family would have to live somewhere for two years, and pay for both houses.

Most people would laugh. But when something at work is old and tangled, "let's start again" can sound like courage.

This chapter is about a slower and duller way that works. First, it looks at four kinds of tidying that do harm.

---

## Four kinds of tidying that do harm

| What it looks like | Why it is tempting | What it leaves behind |
| :------------------------------ | :--------------------------------- | :--------------------------------- |
| **Shopping.** Using the newest thing because it is new | It is interesting, and it looks good on a CV | One more thing that everybody has to learn |
| **Showing off.** A clever trick where a plain way would do | It feels like skill | A puzzle for the next person |
| **Polishing a quiet corner.** Tidying what nobody uses | It is safe and satisfying | The same trouble as before, and less time to fix it |
| **Starting again.** Throwing it all away | The new one has no faults yet | Two things to look after, and an unhappy customer |

[[CAPTION:Table]] All four feel like care. None of them helps the person who has to use the thing tomorrow.

---

## Why starting again usually fails

The old one is ugly for a reason. Much of what looks like mess is something that somebody learned the hard way. There is a strange step in the form because of what happened in 2016. There is a strange line in the software because one railway's heaters behave oddly in the cold. Nobody wrote it down.

Start again, and you lose all of it. You will learn each lesson a second time, and your customers will be the ones to teach you.

Meanwhile, the old one still has to work. So you split your people in two. One half looks after the past and feels forgotten. The other half chases a target that keeps moving, because the old one is still being changed. What was going to take a year takes nearly three.

There are times when it is right. The thing may be small, or it may be truly beyond repair. But that is rare, and it is never as cheap as it looks on the first day.

---

## Mend it while you use it

The other way is to replace it a piece at a time, and never to stop using it.

```steps cols=3
Pick one place | The one that causes the most trouble. Leave the rest | red
Put a wall round it | Decide what goes in and what comes out. Everyone uses that door | blue
Record what it does | Even the odd things. Now you will notice if anything changes | blue
Replace a little | One piece at a time, behind the wall | green
Take away the old | If you leave it there, you have two | green
```
[[CAPTION:Figure]] Five steps. Then go back to the first, and pick another place.

**Pick one place.** Chapter 10 shows how to find it. Choose somewhere that your next few jobs will take you anyway, so that the work pays for itself.

**Put a wall round it.** Before you change the inside, agree how the rest of the world will talk to it (Chapter 6). Once everybody uses the door, you can do what you like behind it.

**Record what it does now.** This is the step that people skip. Do not write down what it should do. Write down what it does, including the parts that look wrong. Somebody may depend on them. If you want to change one of those, do it later, and on purpose.

**Replace a little at a time.** Each piece should be small enough to finish and use. If you are called away next month, everything still works, and it is a little better than it was.

**Take away the old one.** Until it is gone, you have made things worse. There are now two.

---

## Moving people across

When you have a better way, do not move everybody on one day. Put the next new customer on it first. They have nothing to unlearn. Then move the others, two at a time, when you would have been visiting them anyway.

Tell people how it is going, in terms that matter to them. Say how long a change takes now, and how long it took in the spring. Nobody outside your team cares how tidy it is.

---

## An engineering example

SignalCore, from Chapter 1, had twenty-nine exceptions and twenty-two versions. A complete rewrite had been suggested, and it would have taken more than a year.

The team chose one file instead, the one that dealt with the motors. They put a wall round it. Then they played back recordings from real railways, and wrote tests that checked for exactly what the old software did. One of those tests looks like this.

```c
/* Seam: host build links fake_adc.c; target build links stm32_adc.c */
extern int32_t hw_adc_read_raw(uint8_t ch);

/* Pins an undocumented legacy quirk before we refactor */
void test_french_heater_surge_blanking_matches_v3_recording(void) {
    fake_adc_load_capture("captures/op2_winter_surge_2025.csv");
    heater_decision_t out = legacy_heater_eval_window();
    ASSERT_EQ(out.trip_suppressed, true);  /* 180 ms inrush */
    ASSERT_EQ(out.duty_pct, 65);
}
```

You do not have to read the code. It says: *here is what the old software did on a winter day in France. Do the same, until we decide otherwise.* It runs in under two seconds.

After that, they could change the inside without fear. When a new railway arrived, they did not add a thirtieth exception. They built a proper setting, and used it for that customer first. Then they moved two of the old ones across with each release.

It never stopped working, and nobody had to wait for a new version. Appendix E tells the whole story.

---

## Try it on your own work

1. What does somebody want to throw away and start again? What does it know that nobody has written down?
2. Which of the four kinds of tidying are you fond of?
3. If you could mend only one place this year, which would it be?
4. What odd thing does it do that somebody might depend on?
5. What did you replace, and never take away?

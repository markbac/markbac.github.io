---
title: "Chapter 6: Conceptual Integrity and Deep Modules"
---

# Chapter 6: Conceptual Integrity and Deep Modules

Every boundary you draw inside a system creates an interface. Draw boundaries along the wrong seams, and every change forces engineers to read five files at once. Draw them cleanly around changeable secrets, and a twenty-person multi-disciplinary system remains as calm to reason about in Year 6 as it was in Month 3.

---

## Designing deep modules around hidden secrets

Combine David Parnas's rule of **information hiding** with John Ousterhout's rule of **deep modules**, and a practical design method emerges immediately:

1. **List the design secrets most likely to change or cause error:** A supplier, a part number, the order of steps, a file format, or what to do when something fails.
2. **Assign each secret to exactly one module** whose internal implementation owns that secret completely.
3. **Give that module the narrowest, clearest interface possible** expressed strictly in timeless domain concepts rather than implementation mechanics.

Think of two restaurants. In the first, you order "the fish". In the second, you must tell the kitchen which pan to use, how hot to make the oven, and when to turn it over. The second gives you more control, and nobody would call it better. If it changed its oven, every customer would have to learn a new order.

```iceberg waterline="The fish, please"
above: What you want
above: What it costs
above: When it is ready
below: Which supplier
below: Which pan and oven
below: Who is cooking tonight
below: What happens if it burns
```
[[CAPTION:Figure]] A good join. Everything below the line can change without the customer noticing.

The first restaurant shows what a good join gives you:

- **The inside can change.** A new oven or a new supplier needs no new menu.
- **The words belong to the user.** The menu says "fish", and not the name of the supplier's grade.
- **Problems arrive in a form you can act on.** "The fish is off tonight" is useful. "Burner three has failed" is not.

The same test works on a tax form, a door handle or a piece of software. The guideline on [interfaces and co-design](../../guidelines/interfaces-and-co-design.md#worked-example-a-narrow-software-interface) has an engineering version, with code.

---

## Pull complexity downward, never push it onto callers

When designing a module boundary, engineers often face a temptation: when an edge case gets tricky (such as partial buffer writes, bus contention, or counter wrap-around), expose an extra configuration parameter or error code and make the caller deal with it.

Resist that urge. Most modules have **one author and many callers** over a ten-year life. Pushing complexity upward multiplies cognitive load across every caller site and guarantees that at least one caller will forget to handle the edge case properly. Pulling complexity downward - handling alignment, retries, bounds checking, and safe defaults cleanly inside the module once - shrinks system-wide mental effort dramatically.

Apply three checks at every interface review:

- **Can we remove a parameter or setup step** by choosing a safe invariant inside the module?
- **If an internal dependency changes tomorrow,** do any types, error codes, or header includes in our public interface give the secret away?
- **Can a caller misuse this interface accidentally** (for example, calling functions in the wrong order or passing raw uncalibrated units), and can the type system or state machine make that misuse impossible to compile?

---

## Stewarding conceptual integrity through bought-in, in-team ARBs

Deep modules keep individual components clean; **conceptual integrity** keeps the whole system speaking one coherent dialect across error handling, concurrency, units, logging, and security boundaries.

It is lost in two opposite ways. In the first, every team invents its own habits, and whoever comes next has to learn six of them. In the second, a distant committee sends down rules that nobody on the ground had a say in.

The answer sits between the two. **The people who look after the design are people who work on it.** *Firmitas* [Chapter 16](../../firmitas/part-2-the-framework/16-governance-guardrails-and-decision-authority.md) explains how to set up reviews that way. From the craft side, three habits matter:

- **Keep the shared rules few.** Five to eight pages is plenty. Cover the things that everyone must do the same way, and let a tool check them where it can.
- **Review the real thing.** Look at the actual drawing, form or code together, not at slides about it.
- **Help to simplify it.** When a join turns out to be awkward, sit down with the people doing the work and make it smaller.

---

## Try it on your own work

1. Pick something that other people use and you look after. What do they have to know about the inside?
2. If you changed how it works tomorrow, who would notice? Should they?
3. Which step could you take off the user and do yourself, once?
4. Can someone use it in the wrong order? Could you make that impossible?
5. Which five things should everyone on your team do the same way?

Chapter 7 takes the same discipline to the joins between teams: how to shape together what must work together.

---
date: 2025-03-04T09:21:00
authors:
  - markbac
categories:
  - Embedded
  - Engineering practice
slug: fixing-misra-c-errors
---

# Fixing MISRA C Errors: More Than Just Cleaning Up the Report

MISRA C compliance is a crucial aspect of writing safe, reliable, and maintainable embedded software. If you've worked on an embedded system, you've likely encountered a long list of MISRA violations flagged by your static analysis tool. The temptation? Quick fixes—add a cast, suppress a warning, tweak a few lines—just to make the report look "cleaner."

<!-- more -->

But here’s the problem: **fixing the report isn't the same as fixing your code.**

## Why You Shouldn't Just "Silence" MISRA Errors

MISRA isn't just a box-ticking exercise; it's about improving **code quality, maintainability, and safety**. If you're only aiming for a clean report rather than understanding *why* the rule exists, you risk introducing *subtle, hard-to-debug issues*.

Think of it like fixing a leaking pipe.

* **The bad approach:** Wrap it in duct tape (a cast, a suppression, or an arbitrary code tweak). The leak stops *for now*, but the underlying problem (corrosion, pressure buildup, bad fittings) remains.
* **The right approach:** Investigate the root cause—why did it leak in the first place? Fix it properly, so it doesn’t fail catastrophically later.

### A Common Example: The Cast "Fix"

Your compiler warns about turning an integer into a pointer. You might be tempted to fix it by just adding a cast:

```c
uint32_t value = 0xDEADBEEF;
void* ptr = (void*)value; // Quiet compiler, but still a MISRA violation
```

The compiler goes quiet, but MISRA C:2012 doesn't. Rule 11.6 covers a cast between an integer and a `void` pointer, whether you write it out or not. You've also **hidden a fundamental issue**: the address may not be valid, or not aligned, on another processor. The real questions are:

* Why is an address being kept in an integer at all?
* Could the code point to a real, named object instead?
* If this is a hardware register, does the chip maker's header already define it?

Often the first question removes the problem:

```c
static uint8_t buffer[64];
uint8_t *ptr = buffer; /* No conversion, so nothing to excuse */
```

Some code, such as a driver, does have to turn a fixed address into a pointer. Keep that in one small place, and record it as a deviation.

Don't reach for a union to get round the cast. Rule 19.2 advises against unions, and it only moves the problem somewhere harder to see.

By focusing on the **cause**, not just the **symptom**, you end up with **better, more robust code**.

***

## The Goodhart's Law Trap: Fixing the Report, Not the Code

Goodhart’s Law states: *"When a measure becomes a target, it ceases to be a good measure."*

In MISRA compliance, this means:

* If your goal is *just* to reduce the number of violations, you’ll end up making superficial fixes that don’t improve quality.
* The real goal should be *writing safer, better code*—not just getting a "zero violations" report.

If you **blindly chase compliance**, you risk introducing:

* **Unnecessary complexity** (overuse of casts, suppressions, or macros just to pass MISRA checks).
* **Unreadable code** (full of workarounds rather than well-structured logic).
* **Hidden bugs** (fixing a violation without understanding why it was flagged).

***

## How to Approach MISRA Fixes the Right Way

Instead of treating MISRA as an annoyance, use it as a tool to make your code **safer, clearer, and more maintainable**. Here’s how:

1. **Understand the Rule**

   * Read the MISRA guidance to understand *why* the rule exists.
   * Look at real-world failures related to that rule—there’s usually a reason behind it.

2. **Investigate the Root Cause**

   * Is the warning a sign of poor design?
   * Would refactoring the code eliminate the issue in a *clean* way rather than just silencing it?

3. **Choose the Best Fix, Not the Quickest**

   * If a cast is required, make sure it’s really necessary—not just a way to make the warning disappear.
   * Refactor the logic if needed, even if it takes longer.

4. **Document Decisions**

   * If you *do* suppress a warning, explain *why* in the code comments.
   * Record it as a formal **deviation**: which rule, where, why, and who agreed. MISRA expects this, and a commit message alone is not enough.

5. **Focus on Code Quality, Not Just Metrics**

   * Aim for **readability, maintainability, and robustness**—not just a clean MISRA report.
   * If a fix makes the code worse, step back and rethink the approach.

***

## Final Thoughts

MISRA is **not your enemy**—it’s a guide to better code. The real win isn’t getting a "zero warnings" report; it’s writing software that’s **safe, robust, and maintainable**. If you treat MISRA as a learning tool rather than a bureaucratic hurdle, you’ll end up with **far better code**—not just a tidier report.

So next time you’re tempted to slap a cast on something just to make the warning disappear, ask yourself:

*"Am I fixing the problem, or just hiding the leak?"*

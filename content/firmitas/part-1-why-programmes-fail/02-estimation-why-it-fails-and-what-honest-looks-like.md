---
title: "Chapter 2: Estimation: Why It Fails and What Honest Looks Like"
---

# Chapter 2: Estimation: Why It Fails and What Honest Looks Like

Ask a builder on the phone what a loft conversion will cost, and a good one says "somewhere between forty and eighty thousand". Let the builder climb up and look at the beams, and the range shrinks. A builder who gives you one exact figure over the phone is not more skilled. That builder is guessing, and has not told you.

The programme in Chapter 1 failed at the moment a commitment was made without an honest estimate. That failure compounded the moment the honest estimate arrived and was ignored.

Understanding why requires looking closely at what estimation actually is, what corrupts it, and what a governance layer's response to an estimate reveals about the surrounding system.

Estimation is not a precise science. It is a structured act of professional judgement - the best available assessment, at a given point in time, of what a programme requires given what is currently known. Its quality depends on who produces it, what evidence they hold, and the environment in which they work. All three factors are shaped by the system surrounding the programme, not merely by individual skill.

Organisations routinely miss this when programmes overrun. They blame the estimate, revise the template, and tighten sign-off gates. None of that addresses the cause, because in most cases the estimate was not the failure. The environment that shaped the estimate - and the governance response that followed it - was.

---

## The cone of uncertainty

Honest estimation starts with a direct relationship: how accurately a programme can be estimated depends on how well the work is understood.

The cone of uncertainty describes that relationship. At the start of a programme - before requirements are settled, architecture is established, and major technical risks are investigated - uncertainty is wide. That width reflects genuine unknowns, not estimator incompetence. An honest assessment at this stage is a wide range. Demanding a single-point number early does not remove uncertainty; it manufactures false precision and drives the real uncertainty underground.

As requirements stabilise, architectural assumptions are tested, and technical risks are retired, the cone narrows. Only when the work is genuinely understood can estimates become narrow and reliable.

![Cone of Uncertainty](../images/cone-of-uncertainty.png)

[[CAPTION:Figure]] The cone of uncertainty.

The governance implication is direct. Demanding a single-point date before requirements exist asks for certainty the programme cannot yet support. Most organisations still insist on single-point numbers because single dates fit cleanly into spreadsheets and board packs. Engineers respond by supplying manufactured precision while unretired uncertainty shifts silently onto the risk register - or straight into the eventual overrun.

The cone of uncertainty never disappears because a governance forum refuses to look at it. The programme in Chapter 1 sat at the wide end of the cone when its contract date was fixed; six months later, that unacknowledged width surfaced as an eight-month delay.

---

## What corrupts estimation - the management side

### More detail produces false precision, not accuracy

Detailed task-level estimates feel more rigorous than high-level ones. A plan with two hundred line items looks thoroughly considered, yet it is no more accurate than a twenty-line plan if the underlying scope remains ambiguous.

Estimation accuracy tracks scope understanding, not task granularity. As Steve McConnell documents in *Software Estimation*, fine-grained task decomposition atop unresolved assumptions produces precision without accuracy. You cannot narrow the cone of uncertainty by slicing unknown work into smaller rows; you narrow it only by defining requirements, validating the architecture, and running technical spikes.

A high-level range grounded in real scope understanding serves programme governance far better than a granular task schedule built on guesswork. Unwarranted precision hides the investigative work still needed to earn a reliable plan.

### Estimates are not commitments

Many organisations treat asking for an estimate and receiving one as the creation of a commitment. Once engineering states a number, the team is held accountable for hitting it - even when dependencies slip, assumptions fail, or scope shifts beneath them.

Conflating the two corrupts both. An estimate is an assessment of probable effort under stated conditions. A commitment is an explicit agreement to deliver a defined outcome once those conditions and resources are secured - a distinction Chapter 9 formalises. When engineers know every provisional assessment will be locked in as a promise, honesty ceases to be safe.

### Past performance is not this programme

Estimation by analogy - assuming a programme will match the duration of the last similar product - routinely produces optimistic baselines. Historical data provides essential calibration, not a substitute for examining what has changed.

Differences between programmes matter at least as much as similarities. Team composition, regulatory assurance, hardware revision boundaries, and third-party interfaces alter effort non-linearly. An analogy that ignores those differences estimates yesterday's programme rather than the one on the bench.

### Parallel working does not compress timelines proportionally

Adding teams or running workstreams in parallel rarely compresses duration in proportion to headcount. Every parallel stream adds interface boundaries, integration risk, and coordination overhead.

Fred Brooks stated the law in 1975: adding people to a late software project makes it later. Communication paths grow combinatorially while integration effort across parallel streams goes uncounted in individual team plans. Five decades after *The Mythical Man-Month*, programmes still respond to schedule slip by adding headcount without accounting for the coordination tax that follows.

---

## What corrupts estimation - the engineering side

### The estimate covers what is known, not what exists

Engineers naturally price the work they can see: components they have built before and interfaces they already understand. They systematically underprice the work that remains structurally invisible at kick-off: cross-discipline integration, requirement clarification loops, supplier verification, and test-rig qualification.

Known tasks are straightforward to price; overruns live in the unexamined seams between them. An estimate without explicit investigation time for open questions and contingency for named risks prices an imagined programme rather than the real one.

### The happy path is not the most likely path

Estimates built by picturing uninterrupted execution describe best-case conditions, not probable reality. Hardware-firmware-software programmes encounter specification gaps, silicon errata, rig delays, and integration mismatches as normal work, not freak events.

In a three-point model, best case and most likely are distinct numbers because best case requires every enabling assumption to hold simultaneously. Most likely accounts for normal delivery friction.

### Non-functional requirements are not secondary

Development estimates frequently price functional behaviour first and treat performance, security, reliability, maintainability, testability, and regulatory evidence as polish to add near the end.

That approach defers cost rather than saving it. Non-functional qualities are structural properties of the architecture and daily implementation choices. Retrofitting power budgets, deterministic timing, or testability during system validation costs multiples of designing them in from the start. An estimate that omits non-functional work prices a prototype, leaving the gap between prototype and certifiable product to be paid late and expensively.

### The estimate does not state its conditions

The most consequential engineering-side omission is presenting a conditional estimate without stating its conditions.

Every early estimate rests on assumptions: that the hardware-software interface specification is stable, that a supplier library performs as advertised, that representative test hardware arrives by month two. Left unstated, those assumptions vanish when the number enters a board pack. When an assumption later breaks, engineering appears to have missed an unconditional promise.

Attaching explicit conditions and named risks to a three-point estimate prevents that distortion. Governance sees not merely a number, but the decisions and dependencies required to keep that number valid.

---

## The estimation environment

Every failure mode above responds to a single environmental test: whether the organisation makes honest estimation rational.

Where range estimates are accepted early, investigative spikes are funded, and stated conditions are actively managed, engineers produce candid assessments. The estimate proves reliable not because the estimators predicted the future, but because leadership managed the conditions the estimate depended on.

Where estimates are challenged as conservative, compressed toward pre-agreed dates, and treated as binding promises regardless of changing facts, engineers adapt. Some pad numbers to survive inevitable arbitrary cuts; others hand back whatever date ends the interrogation. Both adaptations replace real signal with defensive fiction.

---

## What good estimation looks like

Sound estimation narrows the cone deliberately, trading uncertainty for evidence through targeted investigation.

At project inception, an honest estimate is a range paired with the specific spikes, interface reviews, and supplier evaluations needed to narrow it, plus an agreed point at which the baseline will be updated. Once scope and architecture are sufficiently understood, the team produces a three-point estimate: best case (with enabling conditions stated), most likely (the realistic planning baseline), and worst case (pricing named risks if they materialise).

Governance must match its posture to the maturity of the evidence: fund the learning at the wide end of the cone, then plan and resource against the most likely case rather than turning best case into a target.

---

## When the estimation environment breaks down

In low-trust environments where honest numbers are routinely cut, teams often add defensive margin so the post-compression figure remains survivable. Management calls this sandbagging.

Defensive padding is a rational adaptation to arbitrary compression, yet its systemic cost is severe. Every padded number confirms management's suspicion that engineering inflates estimates. Management applies harder downward pressure; engineering adds deeper defensive buffers. Before long, neither layer can hold a factual conversation about what work actually takes.

More pressure never breaks that loop. Changing the environment breaks it: accepting honest ranges, managing stated conditions, and treating any gap between commercial ambition and engineering reality as a shared programme risk rather than an awkward number to suppress.

---
title: "Chapter 9: Growing Without Sprawl: Variants, Old Versions, and New Technology"
---

# Chapter 9: Growing Without Sprawl: Variants, Old Versions, and New Technology

A bakery opens a second shop. The new manager takes a photocopy of the recipe book and makes a few changes to suit local taste. It works, so the third shop does the same.

Ten shops later there are ten recipe books. A supplier changes the flour, and all ten need correcting. Four are corrected properly, three are corrected wrongly, and nobody can find the other three.

No one made a foolish decision. Copying was the quickest thing to do each time. This is how success turns into sprawl, and it happens to products, forms, contracts, spreadsheets and training courses just as easily as to bread.

Staying simple while you grow takes three habits: keep one original with settings, let old and new live side by side, and make new technology earn its place.

---

## One original, with settings

When somebody asks for a different version, do not start by making a copy. First ask what is *actually* different.

The bakery's ten books turn out to differ in three ways: how much salt, how long in the oven, and whether there are seeds on top. Everything else is the same. So there should be one recipe and a small card for each shop with three settings on it.

```mermaid
flowchart LR
    Z["Ten recipe books,<br>each slightly different"] --> Q["What is actually<br>different?"]
    Q --> O["One recipe"]
    Q --> C["A small card<br>for each shop"]
    Q --> X["A few optional<br>extras"]
    style Z fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style O fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style C fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style X fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] Replace copies with one original, a few settings and a few optional extras.

Three rules keep it that way:

- **Name the difference, not the customer.** "Less salt" can be used again. "The Bristol version" cannot.
- **Check the settings.** If a card says to bake for nine hours, somebody or something should object.
- **Allow a real exception.** Now and then a request is so different that it is a separate product. Say so openly, and price it as one. The danger is the separate product that nobody admits to.

---

## Old and new will live together

It is tempting to plan as though everyone will change over on the same day. They will not. Some customers still have last year's form. Some equipment is in places that are hard to reach. For years, the old and the new will have to work side by side.

- **Add, and do not redefine.** If box 7 on a form used to mean "date of birth", never reuse it for "date of joining". Old copies are still out there. Leave box 7 alone and add box 12.
- **Ignore politely what you do not recognise.** Something old will meet something new. It should carry on with the parts it understands.
- **Always keep a way back.** Before you change something that people depend on, know how you would return to yesterday, and practise it. If the new version is not clearly working, go back without a debate.

---

## Make new technology earn its place

People who are good at their work enjoy new tools. That is healthy, but every new tool also has to be learned, supported and one day replaced. A team that takes up each fashion ends up maintaining all of them. A team that refuses everything ends up struggling with problems that others solved years ago.

Put each proposal through three questions, in this order:

1. **Which problem that we have today does it solve?** "Everyone is using it" is not a problem.
2. **Can a small trial prove it?** Choose one corner of the work and a fixed number of weeks, and decide in advance what result would persuade you.
3. **Will it cost the whole team less over its life?** Count the learning, the hiring and the time spent running two ways of working at once. Then say what you will stop using.

A proposal that passes all three deserves proper training and a full changeover. Half a changeover is the worst result, because you pay for both.

---

## An engineering example

SignalCore, the railway monitor in Chapter 1, had a line of code for each customer's rules: *if this is the northern operator, turn the heater on at 2 degrees.* After four years there were twenty-nine special cases in the code, most of them for customers, and twenty-two versions of the software to build and test.

The way out was to notice that the operators did not need different software. They needed different *numbers*: when to turn the heater on, and how strongly. The team moved those numbers into a small settings file for each operator and checked it for sense when it was loaded. A similar tidy-up dealt with the different circuit boards, and one version of the software then served everyone.

After that, a new operator meant a new file, not a new product. Appendix E tells the full story.

---

## Where to start on Monday

1. Find something that your team keeps in several nearly identical versions.
2. Lay two of them side by side and mark only the differences that somebody needs.
3. Give each difference a name that does not mention a customer.
4. Merge those two first. Leave the rest until this one works.

Chapter 10 shows how to find the places where sprawl is already costing you the most.

The [components, reuse and variants guideline](../../guidelines/components-reuse-and-variants.md) shows the same approach in software and hardware, and the [release guideline](../../guidelines/release-update-and-production.md) covers updating products that are already in use.

---
date: 2025-05-15T09:18:00
authors:
  - markbac
categories:
  - Docs as Code
slug: sds-docs-as-code
---

# Writing a Software Design Specification Using Docs-as-Code

A software design specification says how a system works and why it was built that way. Too often it's a long document that's finished early, filed away, and wrong within a year. Keeping it as small text files beside the code gives it a much better chance of staying true.

<!-- more -->

The full instructions have moved. **[Writing a software design specification](../../guides/architecture-and-design/software-design-specification.md)** goes through each section, with examples. There's also a [template](../../templates/requirements-design-and-testing/software-design-specification.md) to copy.

Here's the short version.

## How it fits with the other documents

| Document | Answers |
| --- | --- |
| **RFC** | What are we thinking of doing? |
| **Decision record** | What did we choose, and why? |
| **Design specification** | How does it work now? |
| **Tests** | Does it really work that way? |

## Five things that keep it useful

1. **One topic to a file.** Short files are easier to review, and each can have an owner.
2. **Start with four:** an overview, the main parts, how they talk to each other, and what the system doesn't do well. Add others when somebody asks for them.
3. **Change it with the code.** If a change makes a page wrong, the same review should fix the page.
4. **Explain the odd bits.** Nobody needs to read what the code already says. They need to know why it waits 40 milliseconds.
5. **Be honest about the limits.** A page of known weaknesses is often the most useful page there is.

If somebody needs a signed copy, export a PDF from a tagged release, so you can always tell which version they have.

---

📘 Next in the series: [Making Docs Part of Your Agile Workflow](2025-05-15-docs-in-agile.md)

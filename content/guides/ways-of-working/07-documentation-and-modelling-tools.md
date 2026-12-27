---
title: Documentation and modelling tools
---

# Documentation and modelling tools

You can write a good letter with a pencil. The best pen in the shop won't help if you have nothing to say. But if the pen leaks, you'll write less.

Tools for writing and drawing are like that. They won't make a page good. They can make it easy to write, easy to find and easy to correct, and that decides whether anyone bothers.

## What a tool should make easy

Before you compare products, think about an ordinary day. Someone sees a mistake in the instructions. How many steps does it take them to put it right?

```mermaid
flowchart LR
    A["Spot a<br/>mistake"] --> B["Find where<br/>it's written"]
    B --> C["Correct it"]
    C --> D["Someone<br/>checks it"]
    D --> E["Everyone sees<br/>the new page"]
```

[[CAPTION:Figure]] Five steps. If they take ten minutes, people will do it. If they take a day, they won't.

That test tells you more than any list of features.

## Three common choices

| | Shared documents | Wiki | Plain text, kept with the product |
| --- | --- | --- | --- |
| **Like** | Word or Google Docs | Confluence | Markdown files in Git |
| **Good for** | Drafts, letters, comments from many people | Notes and pages that anyone can edit | Instructions that must match the product |
| **Watch out for** | Copies called "final 2" | Old pages that nobody removes | People who have never used Git |

[[CAPTION:Table]] Each is right for something. Many teams use two.

Try not to use all three for the same thing. If people have to guess where a page might be, they'll ask a person instead.

## Plain text, kept with the product

This way of working is called **docs as code**. You write in simple text files and store them beside the product. When the product changes, the pages change with it, and someone checks both together.

The usual format is **Markdown**, where a line that starts with `#` is a heading and a line that starts with `-` is a bullet. You can learn it in ten minutes, and you can still read the file without any special program.

A tool then turns the files into a website. MkDocs, Sphinx and Docusaurus are well-known ones. This site is made that way.

You gain a full history, the same checks as the product, and one place to look. The price is that everybody has to learn a little Git. For people who only want to correct a word, most Git services let you do it in a web browser. Show them that first.

There's more in the [docs as code primer](../../primers/docs-as-code.md).

## Drawing with words

A drawing that was made in a special program is hard to correct. The person who has the program has left, and all you have is a picture.

With tools such as **Mermaid** and **PlantUML**, you describe the drawing in words, and the computer draws it:

```text
flowchart LR
    Gardener --> Service
    Forecast --> Service
    Service --> Box
```

To add a part, you add a line. You can also see exactly what changed since last month.

You give up control over where things go. That's fine for boxes and arrows. For a poster, or a picture of the box itself, use a proper drawing tool and keep the original file next to the picture.

And don't forget the whiteboard. While you're still thinking, a photograph of a rough sketch is often the best tool of all. The [primer on PlantUML and Mermaid](../../primers/plantuml-and-mermaid.md) compares the two.

## Let the computer check

A computer can check the dull things every time that a page changes:

- Do all the links work?
- Do the drawings still draw?
- Are there spelling mistakes?
- Does every picture have a description?

It can't tell you whether the page makes sense. Leave that to a person, who now has time for it.

## Choosing

1. Write down who will write, who will read, and what they'll be doing at the time.
1. Try two tools with one real page.
1. Ask the person who likes computers least to correct a mistake in each.
1. Check that you can get everything out again, in case you leave.
1. Choose one, and move the important pages. Leave the rest behind.

Moving everything takes months and brings the rubbish with it. Most old pages won't be missed.

## Before you move on

- [ ] Anyone in the team can correct a page in a few minutes.
- [ ] People know where to look, without asking.
- [ ] Instructions are kept beside the thing that they describe.
- [ ] We can change our drawings without the person who drew them.
- [ ] Links and spelling are checked for us.
- [ ] We could take our pages somewhere else if we had to.

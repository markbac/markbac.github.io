---
date: 2025-03-05T09:52:00
authors:
  - markbac
categories:
  - Documentation
slug: mkdocs-plugins
---

# Supercharging Documentation with MkDocs and Plugins

Good documentation isn’t just a nice-to-have—it’s a **fundamental part of building scalable, maintainable, and well-structured projects**. Whether you’re working on APIs, software architectures, or internal processes, well-maintained documentation ensures knowledge is shared effectively.

<!-- more -->

Over the years, I’ve experimented with various tools—from **Confluence wikis** to **static Markdown files**—but one tool that consistently stands out for its simplicity and extensibility is **MkDocs**.

***

## What is MkDocs?

**MkDocs** is a **static site generator** designed specifically for project documentation. Unlike traditional wikis or heavyweight documentation systems, it follows a **Docs-as-Code** approach, where documentation is written in Markdown and version-controlled alongside the source code.

### Why Consider Using MkDocs?

- ✔ **Simple and Fast** – Uses Markdown, making it easy to write and maintain.
- ✔ **Static Site Generation** – Produces a lightweight, fast-loading site.
- ✔ **Version-Controlled** – Works seamlessly with Git for tracking changes.
- ✔ **Customisable** – A rich ecosystem of themes and plugins.
- ✔ **Docs-as-Code Friendly** – Ideal for CI/CD pipelines and automated builds.

### How MkDocs Fits into Docs-as-Code

The **Docs-as-Code** methodology treats documentation **like source code**—meaning it should be:

* **Written in a lightweight markup language** (Markdown)
* **Stored in a version control system** (Git, GitHub, GitLab, etc.)
* **Built, tested, and deployed automatically** (CI/CD integration)
* **Reviewed through pull requests** (ensuring accuracy and quality)

MkDocs fits perfectly into this model, providing:

* **Instant previewing** (`mkdocs serve` for live updates)
* **Automatic documentation builds** (e.g., GitHub Actions for deployment)
* **Static hosting** (GitHub Pages, Netlify, AWS S3)
* **Extensibility** (themes, plugins, API docs support)

This approach ensures documentation **stays up-to-date, peer-reviewed, and easily deployable**—avoiding the dreaded “outdated wiki” problem.

***

## MkDocs Configuration: `mkdocs.yml`

The **`mkdocs.yml`** file defines the structure and behaviour of your documentation site. Here's a breakdown of a typical configuration:

```yaml
site_name: My Project Documentation
site_url: https://docs.example.com
theme:
  name: material  # Using Material for MkDocs theme
  palette:
    scheme: slate  # Enables dark mode
  features:
    - navigation.tabs
    - navigation.sections
    - navigation.instant

plugins:  # Extra programs, each installed with pip
  - search  # Full-text search, built in
  - autorefs  # Cross-references across pages
  - macros  # Jinja-like templating
  - awesome-pages  # Custom navigation control

extra:
  version: "1.2.3"  # Custom variables for reuse

markdown_extensions:  # Extra Markdown features
  - admonition  # Callouts for warnings, notes, etc.
  - toc:  # Table of contents
      permalink: true
  - pymdownx.highlight  # Syntax highlighting
  - pymdownx.details  # Expandable content sections
  - pymdownx.superfences:  # Code blocks, and Mermaid diagrams
      custom_fences:
        - name: mermaid
          class: mermaid
          format: !!python/name:pymdownx.superfences.fence_code_format
```

**Plugins and Markdown extensions are different things**, and they go in different lists. A plugin changes how the site is built. An extension adds something that you can write on a page. If you put one in the wrong list, the build stops with an error.

To install everything in this example:

```sh
pip install mkdocs-material mkdocs-autorefs mkdocs-macros-plugin mkdocs-awesome-pages-plugin
```

***

## Useful Additions

MkDocs works well by itself. These are the additions I use most. The first is a theme, the next three are Markdown extensions, and the last two are plugins.

### 1. mkdocs-material

* The best theme for MkDocs, providing **modern UI elements**.

* Features **dark mode, tabbed navigation, instant search**.

* To install:

  ```sh
  pip install mkdocs-material
  ```

  Then enable it in `mkdocs.yml`:

  ```yaml
  theme:
    name: material
  ```

### 2. Admonitions

* Adds **callouts** like warnings, notes, and tips.
* Comes with MkDocs, so there's nothing to install. Add `admonition` to `markdown_extensions`.
* Example:
  ```markdown
  !!! note
      This is an important note.

  !!! warning
      Be careful with this setting.
  ```

### 3. Syntax highlighting

* Adds **colour to code blocks**, using Pygments.
* Comes with Material for MkDocs. Add `pymdownx.highlight` and `pymdownx.superfences` to `markdown_extensions`.

### 4. Table of contents

* Builds a **table of contents** from your headings, which MkDocs does already.
* Add this to give each heading a link that people can copy:
  ```yaml
  markdown_extensions:
    - toc:
        permalink: true
  ```

### 5. PlantUML diagrams

* Draws **UML diagrams** from text.

* Example usage:

  ````markdown
  ```plantuml
  @startuml
  Alice -> Bob: Hello
  Bob -> Alice: Hi
  @enduml
  ```
  ````

* Install:
  ```sh
  pip install mkdocs_puml
  ```

* Enable it, and say which PlantUML server should draw the diagrams:
  ```yaml
  plugins:
    - plantuml:
        puml_url: https://www.plantuml.com/plantuml/
        puml_keyword: plantuml  # The label on your code blocks
  ```

* That address is a public server, so your diagrams are sent to it. Run your own server for anything private.

### 6. PDF export

* Exports the whole site as **one PDF file**, for reading offline or printing.
* Install:
  ```sh
  pip install mkdocs-with-pdf
  ```
* Enable it by adding `with-pdf` to `plugins`. It relies on WeasyPrint, which needs some extra system libraries.

***

## Hosting and Deployment

Once you’ve built your documentation, you need to **deploy it somewhere accessible**. MkDocs makes this straightforward:

### Deploying to GitHub Pages (Free & Easy)

```sh
mkdocs gh-deploy
```

This pushes the built documentation to **GitHub Pages**, making it instantly available online.


***

## Final Thoughts

If you’re still managing documentation with **outdated wikis, scattered Markdown files, or proprietary tools**, it's time to consider MkDocs.

✅ **Simple to write and manage**

✅ **Version-controlled and automated**

✅ **Highly customisable with plugins**

✅ **Works seamlessly with CI/CD pipelines**

Whether you're documenting **APIs, software architectures, or internal processes**, MkDocs + Material Theme is a **lightweight yet powerful** solution that scales effortlessly.

# markbac.github.io

The source of two sites, built from the same Markdown with [techwright](https://github.com/markbac/techwright):

- **https://markbac.github.io/**: my personal home page, with every section and the blog.
- **https://tarf.co.uk/**: the same sections behind the tarf.co.uk home page.

## Layout

| Path | What it holds |
| --- | --- |
| `content/<section>/` | One techwright document per section: guidelines, standards, handbook, primers, reference, glossary, templates and checklists |
| `site/docs/blog/` | Blog posts, for MkDocs Material's blog plugin |
| `site/mkdocs.yml` | The markbac.github.io site. techwright writes the section pages and `techwright-nav.yml`, which this file inherits |
| `site/mkdocs.tarf.yml` | The tarf.co.uk site: inherits `mkdocs.yml` and changes the name, address and home page |
| `site/overrides/` | Both home pages (`partials/home-personal.html`, `partials/home-tarf.html`) and their section cards |
| `plugins/vitruvian/` | The [skills](https://markbac.github.io/ai-playbook/skills/) of the AI Engineering Playbook, as a Claude Code plugin. `.claude-plugin/marketplace.json` lists it |
| `tools/` | `skills.py` checks the skills and makes their ZIP files, and `try_skill.py` runs their test prompts |
| `py-doc.yml` | The sections, their Word and PDF outputs, lint settings and the two site targets |

## Build

```bash
pip install "techwright @ git+https://github.com/markbac/techwright"
techwright tools build         # once: the tool image with pandoc, the diagram tools and MkDocs
techwright lint content site/docs/blog
techwright build --keep-going  # build/<section>.docx and .pdf
techwright site build          # site/build (markbac.github.io) and site/build-tarf (tarf.co.uk)
techwright site build --target tarf
```

To work on the site with live reload, run `techwright site generate`, then `mkdocs serve` in `site/`
(or `mkdocs serve -f mkdocs.tarf.yml` for the tarf version).

## Publishing

`.github/workflows/site.yml` builds both sites on every push and pull request. On `main` it deploys
markbac.github.io with GitHub Pages, and pushes the tarf.co.uk build to
[markbac/web-content](https://github.com/markbac/web-content), which tarf.co.uk's host pulls by
webhook. The tarf push is off until the repository variable `TARF_DEPLOY` is `true`, and it needs a
`WEB_CONTENT_TOKEN` secret.

## Copyright

© Mark Bacon. Third-party material, such as the arc42 canvases in `content/templates/files/`, keeps
its own licence, given beside it. The skills in `plugins/vitruvian/` have their own MIT licence. The
books they draw on keep the licence stated on each book's first page.

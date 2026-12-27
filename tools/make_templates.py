"""Make the PDF and Word templates that give the downloads the website's colours.

    python tools/make_templates.py <techwright checkout> <reference.docx>

``templates/site.tex`` is techwright's own PDF template with this site's colours and title page. ``templates/site.docx`` is the Word
reference document that ``techwright init --templates`` writes, with the same colours and no sample text. ``templates/book.tex``, which the
books use, gets the colours too. Run it again when techwright's templates change. The colours are those of the
Neutralino UI kit in ``site/docs/assets/nt/nt-mkdocs.css``.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

HEADING, ACCENT, MUTED = "19418C", "3B6AB8", "5C5851"
CALLOUTS = {  # kind -> (background, edge)
    "note": ("EAF2FE", "3B6AB8"),
    "tip": ("E5F7F0", "146C4E"),
    "important": ("F1EDFE", "5941B8"),
    "warning": ("FEF7E2", "8C5F08"),
    "caution": ("FDECF2", "A62B56"),
}
LATEX = {
    "lgblue": HEADING, "lgaccent": ACCENT, "notegrey": MUTED,
    "noteblue": CALLOUTS["note"][0], "tipgreen": CALLOUTS["tip"][0], "importantpurple": CALLOUTS["important"][0],
    "warningamber": CALLOUTS["warning"][0], "cautionred": CALLOUTS["caution"][0],
}  # fmt: skip


TITLE_PAGE = r"""\begin{titlepage}
\thispagestyle{empty}
\vspace*{0.24\textheight}
{\color{lgaccent}\rule{3.2cm}{3pt}\par}
\vspace{0.9cm}
{\sffamily\color{lgblue}\fontsize{34}{40}\selectfont\bfseries\raggedright $book-title$\par}
\vspace{0.7cm}
{\sffamily\color{notegrey}\Large $author$\par}
\vfill
{\sffamily\color{notegrey}\normalsize \href{https://markbac.github.io/}{markbac.github.io}\par}
\end{titlepage}"""


WRAP_CODE = r"""% Long lines of code continue on the next line, and do not run off the page. Code with a language, then code without.
$if(highlighting-macros)$
\RecustomVerbatimEnvironment{Highlighting}{Verbatim}{commandchars=\\\{\},breaklines,breakanywhere,breaknonspaceingroup,breaksymbolleft={},breakindent=1.2em}
$endif$
\DefineVerbatimEnvironment{verbatim}{Verbatim}{breaklines,breakanywhere,breaknonspaceingroup,breaksymbolleft={},breakindent=1.2em}
% A sentence with a long word of code in it may have wider spaces, so that it stays inside the margin
\setlength{\emergencystretch}{6em}
"""


def own_title_page(text: str) -> str:
    """Replace the title page, whose labels for a document number and a date would be empty here."""
    start, end = text.index(r"\begin{titlepage}"), text.index(r"\end{titlepage}") + len(r"\end{titlepage}")
    text = text[:start] + TITLE_PAGE + text[end:]
    # techwright leaves the title out when it is also the first heading, so the pages use book_title, as the books do
    return text.replace("$title$", "$book-title$")


def wrap_code(text: str) -> str:
    """Let long lines of code continue on the next line. Otherwise they run off the page and the end is lost."""
    anchor = "$highlighting-macros$\n$endif$\n"
    if text.count(anchor) != 1:
        raise SystemExit("the template has changed where it sets the colours of code")
    return text.replace(anchor, anchor + WRAP_CODE)


def recolour_latex(text: str) -> str:
    """Set each named colour of a techwright LaTeX template."""
    for name, value in LATEX.items():
        text, count = re.subn(rf"(\\definecolor\{{{name}\}}\{{HTML\}}\{{)[0-9A-F]{{6}}", rf"\g<1>{value}", text)
        if count != 1:
            raise SystemExit(f"the template defines the colour {name} {count} times, not once")
    return text


def recolour_word(source: Path, target: Path) -> None:
    """Colour the headings, links and callout boxes of a Word reference document."""
    from docx import Document
    from docx.oxml.ns import qn
    from docx.shared import RGBColor

    document = Document(str(source))
    styles = {style.name: style for style in document.styles}
    colours = {f"Heading {n}": HEADING if n < 3 else ACCENT for n in range(1, 7)}
    colours |= {"Title": HEADING, "Subtitle": MUTED, "Author": MUTED, "Hyperlink": ACCENT, "TOC Heading": HEADING}
    for name, value in colours.items():
        if name in styles:
            colour = styles[name].font.color
            colour.rgb = RGBColor.from_string(value)
            for theme in ("themeColor", "themeTint", "themeShade"):  # a theme colour would win over ours
                colour._element.rPr.find(qn("w:color")).attrib.pop(qn(f"w:{theme}"), None)
    for kind, (fill, edge) in CALLOUTS.items():
        properties = styles[f"Div.{kind}"].element.pPr
        properties.find(qn("w:shd")).set(qn("w:fill"), fill)
        for side in properties.find(qn("w:pBdr")):
            side.set(qn("w:color"), edge if side.tag == qn("w:left") else fill)
    body = document.element.body  # the sample text would come before every document
    for element in list(body):
        if element.tag != qn("w:sectPr"):
            body.remove(element)
    document.save(str(target))


def main(techwright: str, reference: str) -> None:
    templates = Path(__file__).resolve().parent.parent / "templates"
    own = Path(techwright) / "src/techwright/pandoc/resources/latex_template.tex"
    note = "% Made by tools/make_templates.py from techwright's own template, with this site's colours and title page. Do not edit.\n"
    (templates / "site.tex").write_text(
        note + wrap_code(own_title_page(recolour_latex(own.read_text(encoding="utf-8")))), encoding="utf-8"
    )
    book = templates / "book.tex"
    book.write_text(recolour_latex(book.read_text(encoding="utf-8")), encoding="utf-8")
    recolour_word(Path(reference), templates / "site.docx")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])

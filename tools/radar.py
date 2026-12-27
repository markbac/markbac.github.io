"""Build the Tech Radar's directory and its chart from the four topic pages.

    python tools/radar.py          write them
    python tools/radar.py --check  only say whether they are up to date

The tables in ``content/radar/`` are the one place where an entry is written. Change a table, then run this.
"""

from __future__ import annotations

import json
import math
import re
import sys
from dataclasses import dataclass, replace
from html import escape
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DIRECTORY = ROOT / "content/radar/directory.md"
CHART = ROOT / "site/docs/radar-chart/index.md"
PAGES = {  # page -> (key and name on the chart, where its quarter starts, in degrees clockwise from the right)
    "languages-and-frameworks": ("Languages and frameworks", 180),
    "platforms-and-operations": ("Platforms and operations", 270),
    "tools-and-utilities": ("Tools and utilities", 90),
    "methods-and-patterns": ("Methods and patterns", 0),
}
RINGS = {"adopt": (30, 215), "trial": (215, 250), "assess": (250, 312), "hold": (312, 350)}  # inner and outer edge
COLOURS = {"adopt": "mint", "trial": "sky", "assess": "peach", "hold": "rose"}
ROW = re.compile(r"^\| (?:\[(?P<linked>[^\]]+)\]\((?P<target>[^)]+)\)|(?P<plain>[^|]+?)) \| (?P<text>[^|]+?) \| (?P<topics>[^|]+?) \|$")
LINK = re.compile(r"\[([^\]]+)\]\([^)]+\)")


@dataclass(frozen=True)
class Entry:
    title: str
    ring: str
    page: str
    text: str
    topics: tuple[str, ...]
    target: str | None
    number: int = 0
    x: float = 0
    y: float = 0


def read_entries(folder: Path = ROOT / "content/radar") -> list[Entry]:
    """Every row of the four pages, numbered from A to Z."""
    entries = []
    for page in PAGES:
        ring = ""
        for line in (folder / f"{page}.md").read_text(encoding="utf-8").splitlines():
            if line.startswith("## "):
                ring = line[3:].strip().lower()
            elif (row := ROW.match(line)) and not line.startswith(("| Entry |", "| ---")):
                if ring not in RINGS:
                    raise SystemExit(f"{page}.md: '{ring}' is not a ring")
                topics = tuple(t.strip() for t in row["topics"].split(","))
                entries.append(Entry(row["linked"] or row["plain"], ring, page, row["text"], topics, row["target"]))
    entries.sort(key=lambda e: e.title.casefold())
    names = [e.title.casefold() for e in entries]
    if twice := {n for n in names if names.count(n) > 1}:
        raise SystemExit(f"listed twice: {', '.join(sorted(twice))}")
    return [replace(entry, number=n) for n, entry in enumerate(entries, 1)]


def _spots(ring: str, count: int) -> list[tuple[float, float]]:
    """``count`` places in a quarter of a ring, as (radius, angle), as far apart as they will go."""
    inner, outer = RINGS[ring]
    for gap in (step / 2 for step in range(200, 39, -1)):
        rows = max(1, int((outer - inner - 24) // gap) + 1)
        middle = (inner + outer) / 2
        places = []
        for row in range(rows):
            radius = middle + (row - (rows - 1) / 2) * gap
            low, high = math.asin(min(1, 18 / radius)), math.pi / 2 - math.asin(min(1, 36 / radius))
            fits = max(1, int((high - low) * radius // gap)) if high > low else 0
            step = (high - low) / fits if fits else 0
            places += [(radius, low + step * (n + 0.5)) for n in range(fits)]
        if len(places) >= count:
            keep = [places[round(i * (len(places) - 1) / max(1, count - 1))] for i in range(count)]
            return keep if count > 1 else [places[len(places) // 2]]
    raise SystemExit(f"{count} entries do not fit in the {ring} ring")


def place(entries: list[Entry]) -> list[Entry]:
    """Give every entry its place on the chart."""
    placed = []
    for page, (_, start) in PAGES.items():
        for ring in RINGS:
            group = [e for e in entries if e.page == page and e.ring == ring]
            for entry, (radius, angle) in zip(group, _spots(ring, len(group)) if group else [], strict=True):
                # the angle is measured from the horizontal line, where no ring has its name
                turn = angle if start in (0, 180) else math.pi / 2 - angle
                turn += math.radians(start)
                placed.append(replace(entry, x=round(400 + radius * math.cos(turn), 1), y=round(400 + radius * math.sin(turn), 1)))
    return sorted(placed, key=lambda e: e.number)


def site_paths(config: Path = ROOT / "py-doc.yml") -> dict[str, str]:
    """The address on the site of each source file."""
    paths = {}
    for name, document in yaml.safe_load(config.read_text(encoding="utf-8"))["documents"].items():
        for order, source in enumerate(document.get("sources", [])):
            file = source if isinstance(source, str) else source.get("file")
            if not file:
                continue
            own = None if isinstance(source, str) else source.get("site_path")
            path = own or ("index" if order == 0 else Path(file).stem)
            paths[file] = f"{name}/{path}/".replace("/index/", "/")
    return paths


def directory(entries: list[Entry]) -> str:
    rows = "\n".join(
        f"| {e.number} | {f'[{e.title}]({e.target})' if e.target else e.title} | {e.ring.title()} | [{PAGES[e.page][0]}]({e.page}.md) |" for e in entries
    )
    counts = "\n".join(
        f"| [{name}]({page}.md) | " + " | ".join(str(sum(e.page == page and e.ring == ring for e in entries)) for ring in RINGS) + " |"
        for page, (name, _) in PAGES.items()
    )
    return f"""---
title: Directory
---

# Directory

All {len(entries)} entries, from A to Z. The numbers are the ones on the [radar chart](https://markbac.github.io/radar-chart/). To see what I think of an entry, open its page in the last column.

| No. | Entry | Ring | Page |
| --- | --- | --- | --- |
{rows}

[[CAPTION:Table]] Every entry on the radar.

## How many in each ring

| Page | Adopt | Trial | Assess | Hold |
| --- | --- | --- | --- | --- |
{counts}

[[CAPTION:Table]] The number of entries in each ring.
"""


def drawing(entries: list[Entry]) -> str:
    """The rings, their names and a numbered dot for each entry."""
    lines = []
    for ring, (_, outer) in reversed(RINGS.items()):
        edge = 'stroke-width="2"' if ring == "adopt" else 'stroke-width="1.5" stroke-dasharray="4,4"'
        lines.append(f'<circle cx="400" cy="400" r="{outer}" fill="url(#grad-{ring})" style="stroke: var(--nt-p-{COLOURS[ring]})" {edge}/>')
    lines.append('<line class="radar-grid-line" x1="45" y1="400" x2="755" y2="400" stroke-width="2" />')
    lines.append('<line class="radar-grid-line" x1="400" y1="45" x2="400" y2="755" stroke-width="2" />')
    for ring, (inner, outer) in RINGS.items():
        y = 400 - (inner + outer) / 2 + 4
        lines.append(
            f'<text class="radar-ring-label ring-{ring}" x="400" y="{y:g}" text-anchor="middle" font-size="12" font-weight="800" letter-spacing="1.5">{ring.upper()}</text>'
        )
    for name, start in PAGES.values():
        left, top = start in (90, 180), start >= 180
        side = 'x="55"' if left else 'x="745" text-anchor="end"'
        lines.append(f'<text class="radar-quad-title" {side} y="{38 if top else 775}" font-size="15" font-weight="800">{escape(name)}</text>')
    for e in entries:
        lines += [
            f'<g class="radar-blip" id="blip-{e.number}" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">',
            f'  <circle cx="{e.x}" cy="{e.y}" r="13" fill="transparent" pointer-events="all" class="touch-target" />',
            f'  <circle cx="{e.x}" cy="{e.y}" r="10" stroke-width="1.5" style="fill: var(--nt-p-{COLOURS[e.ring]}-ink); stroke: var(--nt-surface)" />',
            f'  <text x="{e.x}" y="{e.y + 3.5:.1f}" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">{e.number}</text>',
            f"  <title>{escape(e.title)} ({e.ring.title()})</title>",
            "</g>",
        ]
    return "\n".join(" " * 8 + line for line in lines)


def data(entries: list[Entry], paths: dict[str, str]) -> str:
    items = []
    for e in entries:
        item = {"id": e.number, "title": e.title, "ring": e.ring, "quadrant": e.page, "quadrant_name": PAGES[e.page][0]}
        item |= {"tags": e.topics, "body": LINK.sub(r"\1", e.text), "x": e.x, "y": e.y}
        if e.target:
            source = (Path("content/radar") / e.target).as_posix()
            while "/../" in source:
                source = re.sub(r"[^/]+/\.\./", "", source, count=1)
            item["link"] = f"../{paths[source]}"
        items.append(item)
    return f"  const blipsData = {json.dumps(items, ensure_ascii=False)};".replace("</", "<\\/")


def chart(text: str, entries: list[Entry], paths: dict[str, str]) -> str:
    """The chart page with its drawing and its data replaced."""
    for name, new in (("drawing", drawing(entries)), ("data", data(entries, paths))):
        start, end = (f"{'<!--' if name == 'drawing' else '/*'} radar.py: {name}{part} {'-->' if name == 'drawing' else '*/'}" for part in ("", " end"))
        before, rest = text.split(start)
        text = before + start + "\n" + new + "\n" + end + rest.split(end)[1]
    return text


def main(check: bool) -> int:
    entries = place(read_entries())
    new = {DIRECTORY: directory(entries), CHART: chart(CHART.read_text(encoding="utf-8"), entries, site_paths())}
    old = [path for path, text in new.items() if not path.exists() or path.read_text(encoding="utf-8") != text]
    for path in old:
        if check:
            print(f"{path.relative_to(ROOT).as_posix()} is out of date: run python tools/radar.py")
        else:
            path.write_text(new[path], encoding="utf-8", newline="\n")
    print(f"{len(entries)} entries")
    return 1 if check and old else 0


if __name__ == "__main__":
    raise SystemExit(main("--check" in sys.argv[1:]))

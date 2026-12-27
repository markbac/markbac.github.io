---
title: Python for supporting tools
---

# Python for supporting tools

This is for the small programs around a product: build scripts, document generators, test helpers. They start as twenty lines that one person needs. A year later, five people depend on them and nobody remembers how they work.

So the aim is code that somebody else can read in a hurry. Speed hardly ever matters here.

## The short version

- Let tools do the formatting and the checking.
- Give every function types, and every script a description.
- Say clearly what went wrong, and stop.
- Record what the script depends on, with versions.

## Style

Follow [PEP 8](https://peps.python.org/pep-0008/), the usual Python style. Don't argue about it, and don't do it by hand: [Ruff](https://docs.astral.sh/ruff/) formats the code and finds common mistakes. (Many teams use [Black](https://black.readthedocs.io/) for the formatting. Either is fine.)

| Thing | Style | Example |
| --- | --- | --- |
| Functions and variables | `snake_case` | `load_config` |
| Classes | `PascalCase` | `ConfigError` |
| Constants | `UPPER_CASE` | `MAX_RETRIES` |
| Line length | 88, unless you have a reason | |

[[CAPTION:Table]] The names and sizes that most Python code uses.

## Types

Add [type hints](https://peps.python.org/pep-0484/) to every function that other code calls. They tell the reader what goes in and what comes out, and the editor can warn about mistakes.

```python
def read_lines(path: Path) -> list[str]:
    ...
```

Say what's inside a list or a dictionary: `list[str]` is much more useful than `list`. If a type becomes hard to read, make it simpler. A small `dataclass` is often the answer.

## Descriptions and comments

Start each script by saying what it's for and how to run it:

```python
"""Build the PDF guides from the Markdown files.

Usage:
    python build_docs.py --input docs/
"""
```

Give each public function a one-line description. If the name already says it all, don't repeat it. Say what the reader can't see:

```python
def total_retries(tasks: list[Task]) -> int:
    """Count retries for all tasks, including those that were cancelled."""
```

Use comments for the reason, not the action:

```python
# The network drive sometimes needs a second try.
retry_once(copy_report)
```

Delete code that you don't use. Git remembers it.

## Errors

Check early, and say what's wrong in words that help:

```python
if not path.exists():
    raise FileNotFoundError(f"There's no config file at {path}")
```

Only catch an error if you can do something about it, or add something useful:

```python
try:
    data = json.loads(raw)
except json.JSONDecodeError as error:
    raise ConfigError(f"{path} isn't valid JSON") from error
```

Never write `except: pass`. It hides every problem, including the ones that you haven't thought of.

## Structure

Write small functions that do one thing. Keep reading files apart from working on what they contain, because then you can test the second part without any files.

```python
def load_config(path: Path) -> Config:
    return parse_config(path.read_text(encoding="utf-8"))
```

Import by name, and never with `*`. Ruff will sort the imports for you.

## Dependencies

Keep each project's packages in its own virtual environment, and keep that folder out of Git.

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
```

List what the project needs in `pyproject.toml`, together with the settings for your tools:

```toml
[project]
name = "doc-tools"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["pyyaml"]

[tool.ruff]
line-length = 88
```

Choose a Python version that still gets security fixes. The [Python website](https://devguide.python.org/versions/) lists them. If builds must be repeatable, also use a lock file, which records the exact version of everything.

## A script to copy

It takes options with `argparse`, which gives you `--help` for free. It uses `logging` and not `print`, so that people can ask for more detail or less.

```python
"""Count the words in a text file.

Usage:
    python count_words.py --input notes.txt
"""

import argparse
import logging
import sys
from pathlib import Path

logger = logging.getLogger(__name__)


def count_words(text: str) -> int:
    """Count anything separated by spaces or new lines."""
    return len(text.split())


def main() -> int:
    parser = argparse.ArgumentParser(description="Count the words in a text file.")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s %(message)s",
    )

    if not args.input.exists():
        logger.error("There's no file at %s", args.input)
        return 1

    logger.debug("Reading %s", args.input)
    logger.info("%d words", count_words(args.input.read_text(encoding="utf-8")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

The number it returns matters. A build server treats 0 as success and anything else as failure.

## Tests

A script that other people depend on needs a few tests. Test the functions that make decisions, and one run of the whole thing. If a bug gets through, add a test for it.

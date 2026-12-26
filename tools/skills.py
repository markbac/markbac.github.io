"""Check the Vitruvian skills and make a ZIP file of each.

    python tools/skills.py check [--base REF] [--site DIR]
    python tools/skills.py zip DIR [DIR ...]

--base also compares the branch with REF: a changed skill needs a new plugin version, and a changed
source gives a warning. --site also checks the skills' links to the site against a built copy of it.
"""

import argparse
import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import yaml

PLUGIN = "plugins/vitruvian"
MANIFEST = f"{PLUGIN}/.claude-plugin/plugin.json"
PAGES = "content/ai-playbook/skills"
SITE_URL = "https://markbac.github.io/"
FIELDS = {"name", "description", "license"}


@dataclass(frozen=True)
class Problem:
    level: str  # "error" or "warning"
    path: str  # relative to the repo root, with forward slashes
    message: str


def read(path: Path) -> str:
    """The text without a byte order mark, and with Unix line ends."""
    return path.read_text(encoding="utf-8-sig")


def skill_folders(root: Path) -> list[Path]:
    return sorted(p.parent for p in (root / PLUGIN / "skills").glob("*/SKILL.md"))


def load_sources(root: Path) -> dict[str, list[str]]:
    return yaml.safe_load(read(root / PLUGIN / "sources.yml")) or {}


def front_matter(text: str) -> dict | None:
    match = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    try:
        fields = yaml.safe_load(match[1]) if match else None
    except yaml.YAMLError:
        return None
    return fields if isinstance(fields, dict) else None


def check_skills(root: Path) -> list[Problem]:
    folders = skill_folders(root)
    if not folders:
        return [Problem("error", f"{PLUGIN}/skills", "there are no skills here")]
    problems = []
    rules = read(root / PLUGIN / "shared-rules.md").strip()
    sources = load_sources(root)
    if not rules:
        problems.append(Problem("error", f"{PLUGIN}/shared-rules.md", "the shared rules are empty"))
    names = {folder.name for folder in folders}
    for folder in sorted((root / PLUGIN / "skills").iterdir()):
        if folder.is_dir() and folder.name not in names:
            problems.append(Problem("error", f"{PLUGIN}/skills/{folder.name}", "this folder has no SKILL.md"))
    for name in sorted(set(sources) - names):
        problems.append(Problem("error", f"{PLUGIN}/sources.yml", f"{name} is listed, but there is no such skill"))
    for folder in folders:
        name = folder.name
        path = f"{PLUGIN}/skills/{name}/SKILL.md"
        text = read(folder / "SKILL.md")

        def error(message, where=path):
            problems.append(Problem("error", where, message))

        fields = front_matter(text)
        if fields is None:
            error("the front matter is missing or is not valid YAML")
        else:
            if fields.get("name") != name:
                error(f"the name {fields.get('name')!r} does not match its folder, {name!r}")
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
                error("a name is at most 64 lower-case letters, digits and single hyphens")
            if not 1 <= len(str(fields.get("description") or "")) <= 1024:
                error("the description must have 1 to 1024 characters")
            for extra in sorted(set(fields) - FIELDS):
                error(f"the front matter has {extra}, which not every tool understands")
        if len(text.splitlines()) >= 200:
            error("keep SKILL.md under 200 lines, and move detail to references/")
        if rules not in text:
            error(f"the shared rules differ from {PLUGIN}/shared-rules.md")
        links = set(re.findall(r"references/[\w./-]*\w", text))
        links |= {link for link in re.findall(r"\]\(([^)\s#]+)", text) if "://" not in link}
        for link in sorted(links):
            if not (folder / link).is_file():
                error(f"{link} does not exist")
        if not sources.get(name):
            error(f"{name} has no entry in sources.yml", f"{PLUGIN}/sources.yml")
        for source in sources.get(name) or []:
            if not (root / source).is_file():
                error(f"{name} uses {source}, which does not exist", f"{PLUGIN}/sources.yml")
        for needed in (f"{PAGES}/{name}.md", f"{PLUGIN}/tests/{name}/cases.yml"):
            if not (root / needed).is_file():
                error(f"{name} needs this file", needed)
    return problems


def check_links(root: Path, site: Path) -> list[Problem]:
    problems = []
    files = [f for folder in skill_folders(root) for f in sorted(folder.rglob("*.md"))]
    files += sorted((root / PAGES).glob("*.md"))
    for file in files:
        for url in sorted(set(re.findall(re.escape(SITE_URL) + r"[^\s)>\]\"'`]*", read(file)))):
            url = url.rstrip(".,;:!?*_")
            page = site / unquote(urlsplit(url).path).strip("/")
            if not (page.is_file() or (page / "index.html").is_file()):
                where = file.relative_to(root).as_posix()
                problems.append(Problem("error", where, f"{url} is not on the site"))
    return problems


def version_key(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def check_changes(root: Path, changed: set[str], base_version: str | None) -> list[Problem]:
    """What a pull request that changed these files still needs."""
    problems = []
    version = json.loads(read(root / MANIFEST))["version"]
    shipped = any(p.startswith(f"{PLUGIN}/skills/") or p == f"{PLUGIN}/LICENSE" for p in changed)
    if shipped and base_version is not None and version_key(version) <= version_key(base_version):
        message = f"a skill changed, so the version must be higher than {base_version}, not {version}"
        problems.append(Problem("error", MANIFEST, message))
    for name, paths in load_sources(root).items():
        if any(p.startswith(f"{PLUGIN}/skills/{name}/") for p in changed):
            continue
        for source in sorted(changed.intersection(paths or [])):
            problems.append(Problem("warning", source, f"the skill {name} uses this. Does it need to change too?"))
    return problems


def build_zips(root: Path, out: Path) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True)
    made = []
    for folder in skill_folders(root):
        files = {f"{folder.name}/LICENSE": root / PLUGIN / "LICENSE"}
        files |= {f"{folder.name}/{f.relative_to(folder).as_posix()}": f for f in folder.rglob("*") if f.is_file()}
        path = out / f"{folder.name}.zip"
        with ZipFile(path, "w") as archive:
            for name in sorted(files):
                info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))  # the same files give the same ZIP
                info.compress_type = ZIP_DEFLATED
                info.create_system = 3  # Unix, whatever made it, so that the permissions below count
                info.external_attr = 0o100644 << 16
                archive.writestr(info, files[name].read_bytes())
        made.append(path)
    return made


def git(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, encoding="utf-8")


def changed_files(root: Path, ref: str) -> set[str]:
    """Every path the branch touched since it left ref, with both ends of a move and names as they are."""
    diff = git(root, "diff", "--name-only", "--no-renames", "-z", f"{ref}...HEAD")
    if diff.returncode:
        sys.exit(f"cannot compare with {ref}: {diff.stderr.strip()}")
    return set(filter(None, diff.stdout.split("\0")))


def compare_with(root: Path, ref: str) -> list[Problem]:
    changed = changed_files(root, ref)
    old = git(root, "show", f"{ref}:{MANIFEST}")
    version = json.loads(old.stdout)["version"] if old.returncode == 0 else None
    return check_changes(root, changed, version)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check")
    check.add_argument("--base")
    check.add_argument("--site", type=Path)
    commands.add_parser("zip").add_argument("out", type=Path, nargs="+")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent

    if args.command == "zip":
        for out in args.out:
            for path in build_zips(root, out):
                print(path)
        return 0
    problems = check_skills(root)
    if args.base:
        problems += compare_with(root, args.base)
    if args.site:
        problems += check_links(root, args.site)
    for p in problems:
        print(f"::{p.level} file={p.path}::{p.message}")
    print(f"{len(skill_folders(root))} skills checked")
    return int(any(p.level == "error" for p in problems))


if __name__ == "__main__":
    sys.exit(main())

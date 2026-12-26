"""Run a skill's test prompts in clean Claude Code sessions, with or without the skill.

    python tools/try_skill.py SKILL --out DIR [--without] [--case ID] [--reps 3] [--jobs 4]

Each answer is saved as DIR/<case>-<rep>.md, for a person to read against the "expect" list in the
skill's cases.yml. It needs the claude command, signed in, and the runs count towards your usage.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins/vitruvian"


def run(skill: str, case: dict, without: bool, model: str) -> tuple[bool, str]:
    """Whether the skill started, and the answer."""
    # On Windows a finished run can hold its folder for a moment, so a failed tidy-up does not matter.
    with tempfile.TemporaryDirectory(prefix="try-skill-", ignore_cleanup_errors=True) as folder:
        for name in case["files"]:
            shutil.copy(PLUGIN / "tests" / skill / "files" / name, folder)
        command = [shutil.which("claude") or "claude", "-p", case["prompt"], "--model", model,
                   "--setting-sources", "project", "--no-session-persistence",
                   "--tools", "Skill,Read,Grep,Glob", "--output-format", "stream-json", "--verbose"]
        if not without:
            command += ["--plugin-dir", str(PLUGIN)]
        # Started from inside another Claude session, a run would inherit that session's settings.
        clean = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "ANTHROPIC_BASE"))}
        done = subprocess.run(command, cwd=folder, env=clean, stdin=subprocess.DEVNULL, capture_output=True,
                              encoding="utf-8", timeout=120)
    started, result = False, None
    for line in done.stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue  # a stray message rather than an event
        if event.get("type") == "assistant":
            for part in event["message"]["content"]:
                if part.get("type") == "tool_use" and part["name"] == "Skill":
                    started |= skill in json.dumps(part["input"])
        if event.get("type") == "result":
            result = event
    if result is None or result.get("is_error"):
        raise RuntimeError((result or {}).get("result") or done.stderr.strip() or "no answer")
    return started, result["result"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("skill")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--without", action="store_true", help="leave the skill out, to compare")
    parser.add_argument("--case")
    parser.add_argument("--reps", type=int, default=3)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--model", default="sonnet")
    args = parser.parse_args()

    cases = yaml.safe_load((PLUGIN / "tests" / args.skill / "cases.yml").read_text(encoding="utf-8"))
    cases = [c for c in cases if args.case in (None, c["id"])]
    if not cases:
        sys.exit(f"no case called {args.case}")
    args.out.mkdir(parents=True, exist_ok=True)
    failed = False
    with ThreadPoolExecutor(args.jobs) as pool:
        runs = [(case, rep, pool.submit(run, args.skill, case, args.without, args.model))
                for case in cases for rep in range(1, args.reps + 1)]
        for case, rep, future in runs:
            name = f"{case['id']}-{rep}"
            try:
                started, answer = future.result()
            except (RuntimeError, subprocess.TimeoutExpired) as problem:
                print(f"{name}: did not run: {problem}")
                failed = True
                pool.shutdown(wait=False, cancel_futures=True)
                break
            words = len(answer.split())
            wrong = "" if args.without or started == case["starts"] else "  <- unexpected"
            print(f"{name}: {words} words, skill {'started' if started else 'not started'}{wrong}", flush=True)
            head = f"<!-- skill started: {started}; {words} words -->\n\n"
            (args.out / f"{name}.md").write_text(head + answer + "\n", encoding="utf-8")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())

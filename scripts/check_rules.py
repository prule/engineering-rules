"""Check that the rules files follow the agreed format.

Errors fail the build: structure, word budget, vague words.
Warnings only report: a rule that names no file, command, path or number (judged by a reviewer).

    python3 scripts/check_rules.py [rules/*.md ...]
"""

import re
import sys
from pathlib import Path

# The always-loaded layer stays about 1,000 words: core plus one stack file.
WORD_BUDGET = {"core.md": 1050}
STACK_WORD_BUDGET = 300

# Hedges and summaries that the evals showed agents ignore. Rules say must, never or prefer.
VAGUE = re.compile(
    r"\b(should|consider|try|ideally|where appropriate|as appropriate|as an? roles?|as roles)\b|\be\.g\.|\betc\b",
    re.IGNORECASE,
)
CONCRETE = re.compile(r"`|\d")


def check(name, text):
    """Return (errors, warnings) for one rules file, each a list of 'name:line: message'."""
    errors, warnings = [], []
    lines = text.splitlines()

    def err(n, msg):
        errors.append(f"{name}:{n}: {msg}")

    # Stack files continue core.md, so they may start straight at a '## ' section.
    if not lines or not lines[0].startswith(("# ", "## ")):
        err(1, "the file must start with a '# ' title or a '## ' section")
    section, bullets = None, 0
    for n, line in enumerate(lines, 1):
        if n > 1 and line.startswith("# "):
            err(n, "only one '# ' title per file")
        elif line.startswith("## "):
            if section and not bullets:
                err(section, "section has no rules")
            section, bullets = n, 0
        elif line.startswith("- "):
            if not section:
                err(n, "a rule must sit under a '## ' section")
            bullets += 1
            if not CONCRETE.search(line):
                warnings.append(f"{name}:{n}: names no file, command, path or number: {line[2:60]}...")
        elif line.strip() and section:
            err(n, "under a section, write rules only as '- ' bullets")
        if m := VAGUE.search(line):
            err(n, f"vague word '{m.group(0)}': write must, never or prefer, and name the artefact")
    if section and not bullets:
        err(section, "section has no rules")
    if not section:
        err(1, "the file has no '## ' sections")

    words = len(text.split())
    budget = WORD_BUDGET.get(name, STACK_WORD_BUDGET)
    if words > budget:
        err(1, f"{words} words, over the budget of {budget}")
    return errors, warnings


def main(paths):
    paths = paths or sorted(Path(__file__).resolve().parent.parent.glob("rules/*.md"))
    errors, warnings = [], []
    for p in map(Path, paths):
        e, w = check(p.name, p.read_text())
        errors += e
        warnings += w
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}", file=sys.stderr)
    print(f"{len(paths)} files, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

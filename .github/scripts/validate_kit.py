"""Check the Stop Authority Kit files.

1. The expected kit files are present.
2. Every markdown file is UTF-8 text and is not empty.
3. Every relative link in a markdown file points to a file that exists.

Uses only the Python standard library. Exits with status 1 if any check fails.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]

REQUIRED = [
    "README.md",
    "CHANGELOG.md",
    "LICENSE",
    "checklist.md",
    "stop-authority-kit.md",
    "guides/first-stop-drill.md",
    "templates/drill-log.md",
    "templates/one-page-result.md",
    "templates/stop-owner-card.md",
    "examples/invoice-agent-worked-example.md",
    "examples/support-email-agent-worked-example.md",
]

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


def main() -> int:
    problems = []

    for name in REQUIRED:
        if not (ROOT / name).is_file():
            problems.append(f"missing file: {name}")

    md_files = sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.relative_to(ROOT).parts)
    links_checked = 0

    for path in md_files:
        rel = path.relative_to(ROOT).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            problems.append(f"not UTF-8 text: {rel}")
            continue
        if not text.strip():
            problems.append(f"empty file: {rel}")
            continue
        for match in LINK.finditer(text):
            target = match.group(1).strip("<>")
            if SCHEME.match(target) or target.startswith("#"):
                continue
            file_part = unquote(target.split("#", 1)[0])
            if not file_part:
                continue
            links_checked += 1
            if not (path.parent / file_part).exists():
                problems.append(f"broken link in {rel}: {target}")

    if problems:
        print("Kit check failed:")
        for p in problems:
            print("  " + p)
        return 1

    print(f"Kit check passed: {len(md_files)} markdown files, {links_checked} relative links, 0 problems.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

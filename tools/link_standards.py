#!/usr/bin/env python3
"""Turn bare standards codes in course Markdown into explicit links.

Every code must exist in one of the standards CSV registries. The linker uses
an exact whitelist (important for numeric Engineering codes such as 1.1.1 so
versions like Python 3.13.5 are left alone), skips fenced code blocks and
existing Markdown links, and is idempotent.

Run from anywhere:
    python3 tools/link_standards.py
    python3 tools/link_standards.py --check
"""

from __future__ import annotations

import argparse
import csv
import os
import re
import sys
from pathlib import Path

from course_common import REPO_ROOT

REFERENCE_REL = Path("standards/standards_reference.md")


def anchor_for(code: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", code.lower()).strip("-")
    return f"std-{slug}"


def load_code_map(repo: Path) -> dict[str, str]:
    mapping: dict[str, str] = {}
    standards_dir = repo / "standards"
    for name in (
        "cs_kas_2018_hs.csv",
        "cs_csta_2026_hs.csv",
        "engineering_cte_eng1.csv",
    ):
        path = standards_dir / name
        if not path.is_file():
            raise RuntimeError(f"Standards registry missing: {path}")
        with path.open(encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                code = (row.get("code") or "").strip()
                if code:
                    mapping[code] = anchor_for(code)
    return mapping


# Existing links/images, inline code spans, URLs, and raw HTML are preserved or
# handled as units before bare standard codes are considered.
CS_CODE = r"(?:H-[A-Z]{2}-\d{2}|HS-[A-Z]{2,3}(?:-[A-Z]{2})?-\d{2})"
ENG_CODE = r"\d{1,2}\.\d{1,2}\.\d{1,2}"

TOKEN_RE = re.compile(
    r"(?P<link>!?\[[^\]\n]*\]\([^)\n]*\))"
    r"|(?P<code>`[^`\n]+`)"
    r"|(?P<url><https?://[^>\s]+>|https?://[^\s)<]+)"
    r"|(?P<html><!--.*?-->|<[^>]+>)"
    rf"|(?P<cs>(?<![A-Za-z0-9-]){CS_CODE}(?![A-Za-z0-9-]))"
    rf"|(?P<eng>(?<![0-9.]){ENG_CODE}(?![0-9.]))"
)


def linkify_line(line: str, code_map: dict[str, str], ref_href: str) -> tuple[str, int]:
    count = 0

    def repl(match: re.Match[str]) -> str:
        nonlocal count
        kind = match.lastgroup
        raw = match.group(0)
        if kind == "code":
            inner = raw[1:-1]
            anchor = code_map.get(inner)
            if anchor:
                count += 1
                return f"[`{inner}`]({ref_href}#{anchor})"
            return raw
        if kind in ("cs", "eng"):
            anchor = code_map.get(raw)
            if anchor:
                count += 1
                return f"[{raw}]({ref_href}#{anchor})"
            return raw
        return raw

    return TOKEN_RE.sub(repl, line), count


def linkify_file(md: Path, repo: Path, code_map: dict[str, str]) -> tuple[str, int]:
    ref_path = repo / REFERENCE_REL
    rel_href = os.path.relpath(ref_path, start=md.parent).replace(os.sep, "/")
    text = md.read_text(encoding="utf-8")
    out_lines: list[str] = []
    total = 0
    in_fence = False
    fence_marker = ""
    for line in text.splitlines(keepends=True):
        stripped = line.lstrip()
        fence_match = re.match(r"(`{3,}|~{3,})", stripped)
        if fence_match:
            marker = fence_match.group(1)
            if not in_fence:
                in_fence = True
                fence_marker = marker[0]
            elif marker[0] == fence_marker:
                in_fence = False
                fence_marker = ""
            out_lines.append(line)
            continue
        if in_fence:
            out_lines.append(line)
            continue
        body = line.rstrip("\r\n")
        newline = line[len(body):]
        updated, n = linkify_line(body, code_map, rel_href)
        total += n
        out_lines.append(updated + newline)
    return "".join(out_lines), total


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo",
        type=Path,
        default=REPO_ROOT,
        help="Curriculum repository root (default: %(default)s)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Report files that would change and exit 1; do not write",
    )
    args = parser.parse_args()
    repo = args.repo.expanduser().resolve()
    ref_path = repo / REFERENCE_REL
    if not ref_path.is_file():
        print(
            f"ERROR: standards reference missing: {ref_path}. "
            "Run tools/generate_standards_reference.py first.",
            file=sys.stderr,
        )
        return 1
    code_map = load_code_map(repo)
    if not code_map:
        print("ERROR: no standard codes loaded from registries", file=sys.stderr)
        return 1

    courses_root = repo / "courses"
    files = []
    for md in sorted(courses_root.rglob("*.md")):
        rel = md.relative_to(courses_root)
        if any(part.startswith(".") for part in rel.parts):
            continue
        if "pdfs" in rel.parts:
            continue
        files.append(md)

    changed_files = []
    total_links = 0
    for md in files:
        updated, count = linkify_file(md, repo, code_map)
        if updated != md.read_text(encoding="utf-8"):
            changed_files.append(md.relative_to(repo).as_posix())
            total_links += count
            if not args.check:
                md.write_text(updated, encoding="utf-8")

    if args.check:
        if changed_files:
            print(
                f"OUT OF DATE: {len(changed_files)} file(s), {total_links} code(s) need links",
                file=sys.stderr,
            )
            for path in changed_files:
                print(f"  {path}", file=sys.stderr)
            return 1
        print(f"OK: all {len(files)} course Markdown files have linked standards")
        return 0

    print(
        f"Linked {total_links} standard code(s) across {len(changed_files)} of "
        f"{len(files)} course Markdown file(s); {len(code_map)} standards in whitelist"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

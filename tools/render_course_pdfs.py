#!/usr/bin/env python3
"""Render print-worthy course Markdown files under courses/ to PDF.

Layout: courses/<course>/<relative/path/file.md>
     -> courses/<course>/pdfs/<relative/path/file.pdf>

Only print/principal-review documents are rendered; internal README,
verification-report, and traceability Markdown files are skipped as PDFs.
Every invocation is greedy across all courses and regenerates the selected
PDFs from the current Markdown source. Run it on demand; no background service.

Rendering path: Markdown -> Pandoc HTML5 -> headless Chromium (via DevTools
Protocol) with running headers/footers, page numbers, tagged PDF, and document
outline. The print stylesheet and generated document-identity banner give all
courses consistent typography, tables, and callout styling.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from course_common import (
    CHROMIUM_CANDIDATES,
    DEFAULT_CSS,
    NODE_HELPER,
    REPO_ROOT,
    first_executable,
    infer_document_meta,
    make_banner,
    normalize_markdown,
    should_render_pdf,
)


def inject_html(html_text: str, banner: str, title: str, base_href: str) -> str:
    escaped_title = html.escape(title)
    if re.search(r"<title>.*?</title>", html_text, flags=re.S | re.I):
        html_text = re.sub(
            r"<title>.*?</title>",
            f"<title>{escaped_title}</title>",
            html_text,
            count=1,
            flags=re.S | re.I,
        )
    else:
        html_text = re.sub(
            r"(<head[^>]*>)",
            rf"\1\n<title>{escaped_title}</title>",
            html_text,
            count=1,
            flags=re.I,
        )
    html_text = re.sub(
        r"(<head[^>]*>)",
        lambda m: m.group(1) + f'\n<base href="{html.escape(base_href)}" />',
        html_text,
        count=1,
        flags=re.I,
    )
    html_text = re.sub(
        r"(<body[^>]*>)",
        lambda m: m.group(1) + "\n" + banner,
        html_text,
        count=1,
        flags=re.I,
    )
    return html_text


def render_one(
    course_dir: Path,
    md: Path,
    out: Path,
    *,
    pandoc: str,
    chromium: str,
    node: str,
    css: Path,
) -> None:
    """Render one Markdown file to a PDF at out, atomically."""
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp_pdf = out.with_name(f".{out.stem}.{os.getpid()}.tmp.pdf")
    meta = infer_document_meta(course_dir, md)

    header_left = meta["course"]
    header_right = meta["doc_type"]
    if meta["unit"]:
        header_right = f"{meta['unit']} · {header_right}"
    if meta["version"]:
        header_right += f" · {meta['version']}"
    footer_left = " · ".join(
        x for x in (meta["version"], meta["date"], "Draft for review") if x
    )
    title_bits = [meta["course"], meta["doc_type"]]
    if meta["unit"]:
        title_bits.insert(1, meta["unit"])
    if meta["version"]:
        title_bits.append(meta["version"])
    pdf_title = " — ".join(title_bits)

    with tempfile.TemporaryDirectory(prefix="course-pdf-") as td:
        tmpdir = Path(td)
        html_path = tmpdir / "document.html"
        local_css = tmpdir / "print.css"
        shutil.copyfile(css, local_css)

        pandoc_cmd = [
            pandoc,
            "--from=markdown+lists_without_preceding_blankline",
            "--to=html5",
            "--standalone",
            "--css=print.css",
            f"--resource-path=.:{md.parent}",
            "-o",
            str(html_path),
        ]
        source = normalize_markdown(md.read_text(encoding="utf-8"))
        proc = subprocess.run(
            pandoc_cmd, input=source, capture_output=True, text=True, timeout=120
        )
        if proc.returncode != 0:
            detail = (proc.stderr or proc.stdout or "").strip()[:1200]
            raise RuntimeError(f"pandoc exit {proc.returncode}: {detail}")

        html_text = html_path.read_text(encoding="utf-8")
        html_text = inject_html(
            html_text,
            make_banner(meta),
            pdf_title,
            md.parent.resolve().as_uri() + "/",
        )
        html_path.write_text(html_text, encoding="utf-8")

        cfg = {
            "chromium": chromium,
            "url": html_path.as_uri(),
            "outPath": str(tmp_pdf),
            "profileDir": str(tmpdir / "chromium-profile"),
            "headerLeft": header_left,
            "headerRight": header_right,
            "footerLeft": footer_left,
            "footerRight": "",
        }
        cfg_path = tmpdir / "print-config.json"
        cfg_path.write_text(json.dumps(cfg), encoding="utf-8")

        proc = subprocess.run(
            [node, str(NODE_HELPER), str(cfg_path)],
            capture_output=True,
            text=True,
            timeout=240,
        )
        if proc.returncode != 0:
            detail = (proc.stderr or proc.stdout or "").strip()[:1600]
            tmp_pdf.unlink(missing_ok=True)
            raise RuntimeError(f"pdf render exit {proc.returncode}: {detail}")

        if not tmp_pdf.exists() or tmp_pdf.stat().st_size == 0:
            tmp_pdf.unlink(missing_ok=True)
            raise RuntimeError("empty or missing PDF output")

    os.replace(tmp_pdf, out)


def render_course_pdfs(
    repo: Path,
    *,
    pandoc: str,
    chromium: str,
    node: str,
    css: Path,
) -> int:
    courses_root = repo / "courses"
    if not courses_root.is_dir():
        print(f"ERROR: courses directory not found: {courses_root}", file=sys.stderr)
        return 1
    if not css.is_file():
        print(f"ERROR: print stylesheet not found: {css}", file=sys.stderr)
        return 1
    if not NODE_HELPER.is_file():
        print(f"ERROR: PDF helper not found: {NODE_HELPER}", file=sys.stderr)
        return 1

    rendered = 0
    skipped = 0
    failures = 0

    courses = sorted(
        p for p in courses_root.iterdir()
        if p.is_dir() and not p.name.startswith(".")
    )
    for course_dir in courses:
        pdf_root = course_dir / "pdfs"
        for md in sorted(course_dir.rglob("*.md")):
            rel = md.relative_to(course_dir)
            if any(part.startswith(".") for part in rel.parts):
                continue
            # Do not feed generated PDF-tree Markdown back into the renderer.
            if rel.parts and rel.parts[0] == "pdfs":
                continue

            out = pdf_root / rel.with_suffix(".pdf")
            if not should_render_pdf(md):
                skipped += 1
                if out.exists():
                    out.unlink()
                    print(f"REMOVED stale non-print PDF {out.relative_to(repo)}")
                continue

            try:
                render_one(
                    course_dir,
                    md,
                    out,
                    pandoc=pandoc,
                    chromium=chromium,
                    node=node,
                    css=css,
                )
            except Exception as exc:  # noqa: BLE001
                failures += 1
                print(f"FAIL {md.relative_to(repo)}: {exc}", file=sys.stderr)
                continue

            rendered += 1
            print(f"OK {out.relative_to(repo)}")

    print(
        f"Rendered {rendered} PDF(s) under {courses_root}; "
        f"skipped={skipped}; failures={failures}",
        flush=True,
    )
    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo",
        type=Path,
        default=Path(os.environ.get("CURRICULUM_REPO", str(REPO_ROOT))),
        help="Curriculum repository root (default: %(default)s)",
    )
    parser.add_argument(
        "--pandoc",
        default=os.environ.get("PANDOC") or shutil.which("pandoc"),
        help="Pandoc executable (default: pandoc on PATH)",
    )
    parser.add_argument(
        "--chromium",
        default=os.environ.get("CHROMIUM") or first_executable(CHROMIUM_CANDIDATES),
        help="Headless Chromium executable (default: chromium on PATH)",
    )
    parser.add_argument(
        "--node",
        default=os.environ.get("NODE") or shutil.which("node"),
        help="Node executable (default: node on PATH)",
    )
    parser.add_argument(
        "--css",
        type=Path,
        default=DEFAULT_CSS,
        help="Print stylesheet (default: %(default)s)",
    )
    args = parser.parse_args()

    for label, value in (
        ("pandoc", args.pandoc),
        ("chromium", args.chromium),
        ("node", args.node),
    ):
        if not value:
            print(f"ERROR: {label} not found on PATH", file=sys.stderr)
            return 1

    repo = args.repo.expanduser().resolve()
    css = args.css.expanduser().resolve()
    return render_course_pdfs(
        repo,
        pandoc=args.pandoc,
        chromium=args.chromium,
        node=args.node,
        css=css,
    )


if __name__ == "__main__":
    raise SystemExit(main())

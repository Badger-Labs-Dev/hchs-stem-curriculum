#!/usr/bin/env python3
"""Build the local static HTML course library from Markdown sources.

Output (default: <repo>/site/):
  index.html                              course catalog
  <course>/index.html                     course library index
  <course>/<relative/path/file>.html      one page per Markdown document
  <course>/pdfs/...                       copies of print-edition PDFs
  assets/course_web.css                   web stylesheet

The build is greedy, deterministic, and on demand; it never edits Markdown
sources and does not run a background service. Run the PDF renderer first when
you want fresh PDF download links and copies in the site.
"""

from __future__ import annotations

import argparse
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
from pathlib import Path

from course_common import (
    REPO_ROOT,
    TOOLS_DIR,
    course_description,
    course_title,
    extract_h1,
    infer_document_meta,
    make_banner,
    normalize_markdown,
)

STANDARDS_REFERENCE_REL = Path("standards/standards_reference.md")


def esc(value: str) -> str:
    return html.escape(str(value), quote=True)


def rel_url(from_file: Path, target: Path) -> str:
    rel = os.path.relpath(target, start=from_file.parent)
    return Path(rel).as_posix()


def rewrite_doc_links(
    fragment: str,
    *,
    source_md: Path,
    out_html: Path,
    site_root: Path,
    repo: Path,
) -> str:
    """Map repo-local Markdown links to their generated site pages."""
    reference_md = (repo / STANDARDS_REFERENCE_REL).resolve()
    reference_html = site_root / "standards" / "standards_reference.html"
    href_re = re.compile(r'href="([^"]+)"')

    def repl(match: re.Match[str]) -> str:
        raw = html.unescape(match.group(1))
        if raw.startswith(("#", "http://", "https://", "mailto:", "tel:")):
            return match.group(0)
        path_part, sep, anchor = raw.partition("#")
        target = (source_md.parent / urllib.parse.unquote(path_part)).resolve()
        if target == reference_md:
            href = rel_url(out_html, reference_html)
            if sep:
                href += "#" + anchor
            return f'href="{esc(href)}"'
        return match.group(0)

    return href_re.sub(repl, fragment)


def wrap_tables(fragment: str) -> str:
    return re.sub(
        r"<table\b.*?</table>",
        lambda m: '<div class="table-wrap">' + m.group(0) + "</div>",
        fragment,
        flags=re.S | re.I,
    )


def build_toc(fragment: str) -> str:
    entries = []
    for m in re.finditer(
        r"<(h[23])\b[^>]*\bid=\"([^\"]+)\"[^>]*>(.*?)</\1>",
        fragment,
        flags=re.S | re.I,
    ):
        tag, anchor, inner = m.groups()
        text = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        if text:
            entries.append((tag.lower(), anchor, text))
    if not entries:
        return ""
    rows = "\n".join(
        f'<li class="toc-{tag}"><a href="#{esc(anchor)}">{esc(text)}</a></li>'
        for tag, anchor, text in entries
    )
    return (
        '<aside class="toc" aria-label="On this page">'
        '<p class="toc-title">On this page</p>'
        f"<ul>{rows}</ul></aside>"
    )


def render_fragment(pandoc: str, md: Path) -> str:
    source = normalize_markdown(md.read_text(encoding="utf-8"))
    cmd = [
        pandoc,
        "--from=markdown+lists_without_preceding_blankline",
        "--to=html5",
        f"--resource-path=.:{md.parent}",
    ]
    proc = subprocess.run(
        cmd, input=source, capture_output=True, text=True, timeout=120
    )
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or "").strip()[:1200]
        raise RuntimeError(f"pandoc exit {proc.returncode}: {detail}")
    return proc.stdout


def breadcrumbs(items: list[tuple[str, str | None]]) -> str:
    parts = []
    for label, href in items:
        if href:
            parts.append(f'<li><a href="{esc(href)}">{esc(label)}</a></li>')
        else:
            parts.append(f'<li aria-current="page">{esc(label)}</li>')
    return (
        '<nav class="breadcrumbs" aria-label="Breadcrumb">'
        f'<ol>{"".join(parts)}</ol></nav>'
    )


def page_shell(
    *,
    title: str,
    body: str,
    page_path: Path,
    site_root: Path,
    breadcrumb_html: str = "",
) -> str:
    css_href = rel_url(page_path, site_root / "assets" / "course_web.css")
    home_href = rel_url(page_path, site_root / "index.html")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{esc(title)}</title>
  <link rel="stylesheet" href="{esc(css_href)}" />
</head>
<body>
  <a class="skip-link" href="#content">Skip to content</a>
  <header class="site-header">
    <div class="site-header-inner">
      <a class="site-brand" href="{esc(home_href)}">Holy Cross STEM Curriculum</a>
      {breadcrumb_html}
    </div>
  </header>
  {body}
  <footer class="site-footer">
    <p>Generated course library — Markdown is the source of truth. Draft materials for teacher and principal review.</p>
  </footer>
</body>
</html>
"""


def build_home(site_root: Path, course_infos: list[dict]) -> None:
    out = site_root / "index.html"
    cards = []
    for info in course_infos:
        href = f"{info['name']}/index.html"
        cards.append(
            '<article class="course-card">'
            f'<h2><a href="{esc(href)}">{esc(info["title"])}</a></h2>'
            f'<p>{esc(info["description"])}</p>'
            f'<p class="course-meta">{info["docs"]} documents · {info["pdfs"]} print PDFs</p>'
            f'<a class="btn" href="{esc(href)}">Open course library</a>'
            "</article>"
        )
    body = f"""
  <main id="content" class="page-shell">
    <section class="hero">
      <p class="eyebrow">Draft course library</p>
      <h1>Holy Cross STEM Curriculum</h1>
      <p>Teacher and principal review materials for the proposed Holy Cross District High School
      STEM electives. Choose a course to browse its blueprint, scope and sequence, unit packets,
      and print-edition PDFs, or <a href="standards/standards_reference.html">browse the standards reference</a>
      to look up any code cited in the materials.</p>
    </section>
    <section aria-label="Courses">
      <h2 class="section-heading">Courses</h2>
      <div class="course-grid">{''.join(cards)}</div>
    </section>
  </main>
"""
    out.write_text(
        page_shell(
            title="Holy Cross STEM Curriculum",
            body=body,
            page_path=out,
            site_root=site_root,
        ),
        encoding="utf-8",
    )


def group_title(parent_rel: Path) -> str:
    if parent_rel == Path("."):
        return "Course documents"
    if parent_rel.parts == ("deliverables",):
        return "Deliverables"
    return parent_rel.as_posix().replace("_", " ").replace("-", " ").title()


def build_course_index(
    site_root: Path,
    course_dir: Path,
    entries: list[dict],
) -> None:
    course_site = site_root / course_dir.name
    out = course_site / "index.html"
    title = course_title(course_dir)
    desc = course_description(course_dir)

    grouped: dict[str, list[dict]] = {}
    for entry in entries:
        parent = entry["rel"].parent
        grouped.setdefault(group_title(parent), []).append(entry)

    order = list(grouped.keys())
    order.sort(key=lambda g: (0 if g == "Course documents" else 1, g))

    sections = []
    for group in order:
        items = []
        for entry in sorted(grouped[group], key=lambda e: e["rel"].as_posix()):
            meta = entry["meta"]
            badge = ""
            if meta["badge"]:
                badge_cls = ""
                if "ANSWER KEYS" in meta["badge"]:
                    badge_cls = " badge-answer"
                elif "STUDENT" in meta["badge"]:
                    badge_cls = " badge-student"
                elif "TEACHER" in meta["badge"]:
                    badge_cls = " badge-teacher"
                badge = (
                    f'<span class="doc-badge{badge_cls}">'
                    f'{esc(meta["badge"])}</span>'
                )
            bits = [meta["doc_type"]]
            if meta["unit"]:
                bits.insert(0, meta["unit"])
            if meta["version"]:
                bits.append(meta["version"])
            if meta["date"]:
                bits.append(meta["date"])
            html_href = entry["rel"].with_suffix(".html").as_posix()
            pdf_href = f"pdfs/{entry['rel'].with_suffix('.pdf').as_posix()}"
            pdf_link = (
                f'<a class="btn btn-small btn-secondary" href="{esc(pdf_href)}">PDF</a>'
                if entry["has_pdf"]
                else ""
            )
            items.append(
                '<li class="doc-item">'
                '<div class="doc-item-main">'
                f'<a class="doc-title" href="{esc(html_href)}">{esc(entry["title"])}</a>'
                f'<div class="doc-sub">{esc(" · ".join(bits))}{badge}</div>'
                "</div>"
                '<div class="doc-item-links">'
                f'<a class="btn btn-small" href="{esc(html_href)}">Read</a>'
                f"{pdf_link}"
                "</div>"
                "</li>"
            )
        sections.append(
            f'<section class="doc-group"><h2>{esc(group)}</h2>'
            f'<ul class="doc-list">{"".join(items)}</ul></section>'
        )

    home_href = rel_url(out, site_root / "index.html")
    crumb = breadcrumbs(
        [("Courses", home_href), (title, None)]
    )
    body = f"""
  <main id="content" class="page-shell">
    <header class="page-heading">
      <p class="eyebrow">Course library</p>
      <h1>{esc(title)}</h1>
      <p>{esc(desc)}</p>
    </header>
    {''.join(sections)}
  </main>
"""
    out.write_text(
        page_shell(
            title=f"{title} — Course Library",
            body=body,
            page_path=out,
            site_root=site_root,
            breadcrumb_html=crumb,
        ),
        encoding="utf-8",
    )


def build_standards_page(
    site_root: Path,
    repo: Path,
    *,
    pandoc: str,
) -> None:
    reference_md = repo / STANDARDS_REFERENCE_REL
    if not reference_md.is_file():
        raise RuntimeError(
            f"standards reference missing: {reference_md}; "
            "run tools/generate_standards_reference.py"
        )
    out = site_root / "standards" / "standards_reference.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    fragment = wrap_tables(render_fragment(pandoc, reference_md))
    home_href = rel_url(out, site_root / "index.html")
    crumb = breadcrumbs([("Courses", home_href), ("Standards Reference", None)])
    body = f"""
  <main id="content" class="page-shell">
    <div class="doc-layout no-toc">
      <article class="doc-content">{fragment}</article>
    </div>
  </main>
"""
    out.write_text(
        page_shell(
            title="Standards Reference — Holy Cross STEM Curriculum",
            body=body,
            page_path=out,
            site_root=site_root,
            breadcrumb_html=crumb,
        ),
        encoding="utf-8",
    )

    sources = repo / "standards" / "sources"
    if sources.is_dir():
        shutil.copytree(
            sources,
            out.parent / "sources",
            dirs_exist_ok=True,
        )


def build_doc_page(
    site_root: Path,
    course_dir: Path,
    md: Path,
    *,
    pandoc: str,
    entry: dict,
    repo: Path,
) -> None:
    course_site = site_root / course_dir.name
    out = course_site / entry["rel"].with_suffix(".html")
    out.parent.mkdir(parents=True, exist_ok=True)
    meta = entry["meta"]
    fragment = wrap_tables(render_fragment(pandoc, md))
    fragment = rewrite_doc_links(
        fragment,
        source_md=md,
        out_html=out,
        site_root=site_root,
        repo=repo,
    )
    toc_html = build_toc(fragment)

    home_href = rel_url(out, site_root / "index.html")
    course_href = rel_url(out, course_site / "index.html")
    crumb_label = meta["doc_type"]
    if meta["unit"]:
        crumb_label = f"{meta['unit']} · {crumb_label}"
    crumb = breadcrumbs(
        [("Courses", home_href), (meta["course"], course_href), (crumb_label, None)]
    )

    actions = []
    if entry["has_pdf"]:
        pdf_href = rel_url(
            out, course_site / "pdfs" / entry["rel"].with_suffix(".pdf")
        )
        actions.append(
            f'<a class="btn" href="{esc(pdf_href)}">Download PDF</a>'
        )
    actions.append(
        f'<a class="btn btn-secondary" href="{esc(course_href)}">Course library</a>'
    )
    actions_html = f'<div class="doc-actions">{"".join(actions)}</div>'

    if toc_html:
        layout = f'<div class="doc-layout"><article class="doc-content">{make_banner(meta)}{actions_html}{fragment}</article>{toc_html}</div>'
    else:
        layout = f'<div class="doc-layout no-toc"><article class="doc-content">{make_banner(meta)}{actions_html}{fragment}</article></div>'

    body = f'<main id="content" class="page-shell">{layout}</main>'
    title = entry["title"] or meta["doc_type"]
    out.write_text(
        page_shell(
            title=f"{title} — {meta['course']}",
            body=body,
            page_path=out,
            site_root=site_root,
            breadcrumb_html=crumb,
        ),
        encoding="utf-8",
    )


def discover_courses(repo: Path) -> list[Path]:
    courses_root = repo / "courses"
    if not courses_root.is_dir():
        raise RuntimeError(f"courses directory not found: {courses_root}")
    return sorted(
        p for p in courses_root.iterdir()
        if p.is_dir() and not p.name.startswith(".")
    )


def collect_course_entries(course_dir: Path) -> list[dict]:
    entries = []
    for md in sorted(course_dir.rglob("*.md")):
        rel = md.relative_to(course_dir)
        if any(part.startswith(".") for part in rel.parts):
            continue
        if rel.parts and rel.parts[0] == "pdfs":
            continue
        text = md.read_text(encoding="utf-8", errors="replace")
        meta = infer_document_meta(course_dir, md)
        title = extract_h1(text) or meta["doc_type"]
        pdf_src = course_dir / "pdfs" / rel.with_suffix(".pdf")
        entries.append(
            {
                "rel": rel,
                "meta": meta,
                "title": title,
                "has_pdf": pdf_src.is_file(),
            }
        )
    return entries


def build_site(
    repo: Path,
    out: Path,
    *,
    pandoc: str,
    css: Path,
) -> int:
    repo = repo.expanduser().resolve()
    out = out.expanduser().resolve()
    if out == repo:
        print("ERROR: output directory must not be the repository root", file=sys.stderr)
        return 1
    if not css.is_file():
        print(f"ERROR: web stylesheet not found: {css}", file=sys.stderr)
        return 1

    try:
        courses = discover_courses(repo)
    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    if not courses:
        print(f"ERROR: no courses found under {repo / 'courses'}", file=sys.stderr)
        return 1

    out.parent.mkdir(parents=True, exist_ok=True)
    tmp_root = Path(tempfile.mkdtemp(prefix=".site-build-", dir=out.parent))
    page_count = 0
    try:
        assets = tmp_root / "assets"
        assets.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(css, assets / "course_web.css")
        (tmp_root / ".nojekyll").write_text("", encoding="utf-8")

        course_infos = []
        for course_dir in courses:
            course_site = tmp_root / course_dir.name
            course_site.mkdir(parents=True, exist_ok=True)
            entries = collect_course_entries(course_dir)

            pdf_root = course_dir / "pdfs"
            if pdf_root.is_dir():
                shutil.copytree(
                    pdf_root,
                    course_site / "pdfs",
                    dirs_exist_ok=True,
                )

            for entry in entries:
                build_doc_page(
                    tmp_root,
                    course_dir,
                    course_dir / entry["rel"],
                    pandoc=pandoc,
                    entry=entry,
                    repo=repo,
                )
                page_count += 1

            build_course_index(tmp_root, course_dir, entries)
            page_count += 1
            course_infos.append(
                {
                    "name": course_dir.name,
                    "title": course_title(course_dir),
                    "description": course_description(course_dir),
                    "docs": len(entries),
                    "pdfs": len(list(course_site.rglob("*.pdf"))) if (course_site / "pdfs").is_dir() else 0,
                }
            )

        build_home(tmp_root, course_infos)
        page_count += 1

        build_standards_page(tmp_root, repo, pandoc=pandoc)
        page_count += 1

        if out.exists():
            shutil.rmtree(out)
        os.replace(tmp_root, out)
        tmp_root = None
    finally:
        if tmp_root is not None and tmp_root.exists():
            shutil.rmtree(tmp_root, ignore_errors=True)

    total_pdfs = sum(info["pdfs"] for info in course_infos)
    print(
        f"Built {page_count} HTML page(s) for {len(courses)} course(s) at {out}; "
        f"copied {total_pdfs} PDF(s); failures=0",
        flush=True,
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo",
        type=Path,
        default=REPO_ROOT,
        help="Curriculum repository root (default: %(default)s)",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Output directory (default: <repo>/site)",
    )
    parser.add_argument(
        "--pandoc",
        default=os.environ.get("PANDOC") or shutil.which("pandoc"),
        help="Pandoc executable (default: pandoc on PATH)",
    )
    parser.add_argument(
        "--css",
        type=Path,
        default=TOOLS_DIR / "course_web.css",
        help="Web stylesheet (default: %(default)s)",
    )
    args = parser.parse_args()

    if not args.pandoc:
        print("ERROR: pandoc not found on PATH", file=sys.stderr)
        return 1
    repo = args.repo.expanduser().resolve()
    out = args.out.expanduser().resolve() if args.out else repo / "site"
    css = args.css.expanduser().resolve()
    return build_site(repo, out, pandoc=args.pandoc, css=css)


if __name__ == "__main__":
    raise SystemExit(main())

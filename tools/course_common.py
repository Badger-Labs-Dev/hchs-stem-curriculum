#!/usr/bin/env python3
"""Shared metadata and Markdown helpers for the course publishing tools."""

from __future__ import annotations

import html
import re
import shutil
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = Path(__file__).resolve().parent
DEFAULT_CSS = TOOLS_DIR / "course_print.css"
NODE_HELPER = TOOLS_DIR / "print_pdf_cdp.mjs"
CHROMIUM_CANDIDATES = ("chromium", "chromium-browser", "google-chrome")

COURSE_TITLES = {
    "intro_cs": "Introduction to Computer Science",
    "intro_engineering": "Introduction to Engineering",
}

COURSE_DESCRIPTIONS = {
    "intro_cs": (
        "Full-year elective introducing computational thinking, Python programming, "
        "data, systems, and responsible computing."
    ),
    "intro_engineering": (
        "Full-year elective exploring engineering disciplines, design process, "
        "safety, materials, and team projects."
    ),
}

DOC_TYPES = [
    ("assessments_and_answer_keys", "Assessments, Answer Keys & Rubrics"),
    ("overview_and_teacher_notes", "Unit Overview & Teacher Notes"),
    ("student_handouts", "Student Handouts"),
    ("student_packet", "Student Packet"),
    ("teacher_packet", "Teacher Packet"),
    ("lesson_plans", "Lesson Plans"),
    ("project_guide", "Project Guide"),
    ("offline_fallback_kit", "Offline Fallback Kit"),
    ("materials_sources_qa_appendix", "Materials, Sources & QA Appendix"),
    ("qa_appendix", "QA Appendix"),
    ("package_index", "Package Index"),
    ("accessibility_udl_and_scaffolds", "Accessibility, UDL & Scaffolds"),
    ("verification_report", "Verification Report"),
    ("standards_traceability", "Standards Traceability"),
    ("course_blueprint", "Course Blueprint"),
    ("scope_and_sequence", "Scope and Sequence"),
    ("readme", "Package README"),
]


def first_executable(names: tuple[str, ...]) -> str | None:
    for name in names:
        path = shutil.which(name)
        if path:
            return path
    return None


def course_title(course_dir: Path) -> str:
    if course_dir.name in COURSE_TITLES:
        return COURSE_TITLES[course_dir.name]
    return course_dir.name.replace("_", " ").replace("-", " ").title()


def course_description(course_dir: Path) -> str:
    return COURSE_DESCRIPTIONS.get(
        course_dir.name,
        "Course materials and deliverables.",
    )


def infer_document_meta(course_dir: Path, md: Path) -> dict[str, str]:
    stem = md.stem
    lower = stem.lower()
    text = md.read_text(encoding="utf-8", errors="replace")[:4000]

    unit = ""
    m = re.search(r"units?[_ -]?(\d+)[-–_](\d+)", stem, re.IGNORECASE)
    if m:
        unit = f"Units {int(m.group(1))}–{int(m.group(2))}"
    else:
        m = re.search(r"unit[_ -]?0*(\d+)", stem, re.IGNORECASE)
        if m:
            unit = f"Unit {int(m.group(1))}"

    doc_type = "Course Document"
    for needle, label in DOC_TYPES:
        if needle in lower:
            doc_type = label
            break

    badge = ""
    if "answer_keys" in lower:
        badge = "TEACHER EDITION · ANSWER KEYS"
    elif "student" in lower:
        badge = "STUDENT EDITION"
    elif any(
        k in lower
        for k in ("teacher_packet", "teacher_notes", "overview_and_teacher")
    ):
        badge = "TEACHER EDITION"

    version = ""
    m = re.search(r"\bv(\d+(?:\.\d+)+)\b", stem, re.IGNORECASE)
    if not m:
        m = re.search(r"\bv(\d+(?:\.\d+)+)\b", text, re.IGNORECASE)
    if m:
        version = "v" + m.group(1)

    date = ""
    m = re.search(r"\b(\d{4}-\d{2}-\d{2})\b", stem)
    if not m:
        m = re.search(r"\b(\d{4}-\d{2}-\d{2})\b", text)
    if m:
        date = m.group(1)

    return {
        "course": course_title(course_dir),
        "unit": unit,
        "doc_type": doc_type,
        "badge": badge,
        "version": version,
        "date": date,
    }


def badge_class(badge: str) -> str:
    if "ANSWER KEYS" in badge:
        return "badge-answer"
    if "STUDENT" in badge:
        return "badge-student"
    if "TEACHER" in badge:
        return "badge-teacher"
    return ""


def make_banner(meta: dict[str, str]) -> str:
    kicker = meta["course"]
    if meta["unit"]:
        kicker += " · " + meta["unit"]
    kicker += " · " + meta["doc_type"]

    bits = []
    if meta["version"]:
        bits.append(meta["version"])
    if meta["date"]:
        bits.append(meta["date"])
    bits.append("Draft for review")
    meta_line = " · ".join(bits)
    badge = ""
    if meta["badge"]:
        cls = badge_class(meta["badge"])
        cls_attr = f" {cls}" if cls else ""
        badge = (
            f'<span class="doc-badge{cls_attr}">'
            f'{html.escape(meta["badge"])}</span>'
        )
    return (
        '<div class="doc-banner">'
        f'<div class="doc-kicker">{html.escape(kicker)}</div>'
        f'<div class="doc-meta">{html.escape(meta_line)}{badge}</div>'
        "</div>"
    )


def extract_h1(text: str) -> str:
    m = re.search(r"^\s*#\s+(.+?)\s*#*\s*$", text, re.MULTILINE)
    if not m:
        return ""
    title = m.group(1).strip()
    title = re.sub(r"[*_`]+", "", title)
    return re.sub(r"\s+", " ", title).strip()


def normalize_markdown(text: str) -> str:
    """Split packed leading metadata lines into separate paragraphs.

    Many source files put several bold-labelled metadata lines consecutively
    without blank lines; Pandoc would merge them into one run-on paragraph.
    Blank lines are inserted only in the pre-horizontal-rule header region and
    only between consecutive bold-led lines.
    """
    lines = text.splitlines()
    limit = len(lines)
    for idx, line in enumerate(lines[:120]):
        if line.strip() == "---":
            limit = idx
            break

    out: list[str] = []
    prev_meta = False
    in_code = False
    meta_re = re.compile(r"^\*\*[^*\n]{1,120}\*\*")
    for idx, line in enumerate(lines):
        if idx < limit:
            if line.strip().startswith("```"):
                in_code = not in_code
            if not in_code and prev_meta and meta_re.match(line):
                out.append("")
            out.append(line)
            if not in_code:
                prev_meta = bool(meta_re.match(line))
            else:
                prev_meta = False
        else:
            out.append(line)
            prev_meta = False
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def should_render_pdf(md: Path) -> bool:
    """Return True for print/principal-review documents.

    Internal README, verification, and traceability files stay HTML/CSV only.
    """
    name = md.name.lower()
    if name == "readme.md":
        return False
    if "verification_report" in name:
        return False
    if "standards_traceability" in name:
        return False
    return True

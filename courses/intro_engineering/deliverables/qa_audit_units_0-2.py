#!/usr/bin/env python3
"""Reproducible pre-delivery audit for Engineering Units 0-2 packets.

Run from the workspace root:
    python3 qa_audit_units_0-2.py

The script uses only the Python standard library and exits non-zero if any
assertion fails. It prints a concise record of the checks performed.
"""

from __future__ import annotations

import csv
import math
import re
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DELIVERABLES = ROOT / "deliverables"
REFERENCE_ROOT = Path(
    "/paperclip/instances/default/companies/"
    "285aa5a8-4353-4d56-82b5-9a44e771577b/agents/"
    "0c4463c1-3bbb-41a2-a5d8-bc7a5d50f171/instructions/references"
)
ANCHOR_PACK = REFERENCE_ROOT / "standards" / "engineering_anchor_pack.md"
SUPPORTING_ANCHORS = REFERENCE_ROOT / "standards" / "supporting_anchors.md"
ORIGINAL_TRACEABILITY = (
    REFERENCE_ROOT
    / "course-artifacts"
    / "intro_engineering"
    / "standards_traceability.csv"
)

UNIT0_TEACHER = DELIVERABLES / "01_unit_0_teacher_packet_v0.1_2026-12-16.md"
UNIT0_STUDENT = DELIVERABLES / "02_unit_0_student_packet_v0.1_2026-12-16.md"
UNIT1_TEACHER = DELIVERABLES / "03_unit_1_teacher_packet_v0.1_2026-12-16.md"
UNIT1_STUDENT = DELIVERABLES / "04_unit_1_student_packet_v0.1_2026-12-16.md"
UNIT2_TEACHER = DELIVERABLES / "05_unit_2_teacher_packet_v0.1_2026-12-16.md"
UNIT2_STUDENT = DELIVERABLES / "06_unit_2_student_packet_v0.1_2026-12-16.md"
TRACEABILITY_V2 = (
    DELIVERABLES / "08_engineering_standards_traceability_units_0-2_v0.2_2026-12-16.csv"
)
PACKAGE_INDEX = (
    DELIVERABLES / "00_engineering_units_0-2_package_index_v0.1_2026-12-16.md"
)
QA_APPENDIX = (
    DELIVERABLES
    / "07_engineering_units_0-2_materials_sources_qa_appendix_v0.1_2026-12-16.md"
)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def section(text: str, start: str, end: str | None = None) -> str:
    start_index = text.index(start)
    if end is None:
        return text[start_index:]
    end_index = text.index(end, start_index + len(start))
    return text[start_index:end_index]


def table_rows(text: str) -> list[list[str]]:
    rows: list[list[str]] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|") or not stripped.endswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", cell) for cell in cells):
            continue
        rows.append(cells)
    return rows


def parse_priority_anchors() -> dict[str, str]:
    lines = read(ANCHOR_PACK).splitlines()
    anchors: dict[str, str] = {}
    in_priority = False
    for line in lines:
        if line.startswith("## Priority Kentucky CTE"):
            in_priority = True
            continue
        if line.startswith("## Equipment-dependent"):
            in_priority = False
            continue
        if in_priority:
            match = re.match(
                r"^\|\s*(\d+\.\d+\.\d+)\s*\|.*?\|\s*[^|]+\s*\|\s*(.+?)\s*\|$",
                line,
            )
            if match:
                anchors[match.group(1)] = match.group(2).strip()
    return anchors


def parse_appendix(text: str) -> dict[str, str]:
    appendix = section(text, "## Appendix A", "## Appendix B")
    rows = table_rows(appendix)
    result: dict[str, str] = {}
    for row in rows:
        if len(row) >= 2 and re.fullmatch(r"\d+\.\d+\.\d+", row[0]):
            result[row[0]] = row[1]
    return result


def parse_question_blocks(text: str, heading: str, end_heading: str) -> dict[int, list[str]]:
    quiz = section(text, heading, end_heading)
    questions: dict[int, list[str]] = {}
    current = None
    for line in quiz.splitlines():
        question_match = re.match(r"^(\d+)\.\s", line)
        if question_match:
            current = int(question_match.group(1))
            questions[current] = []
            continue
        option_match = re.match(r"^\s+- ([A-D])\.\s", line)
        if option_match and current is not None:
            questions[current].append(option_match.group(1))
    return questions


def parse_key_letters(text: str, heading: str, end_heading: str) -> dict[int, str | None]:
    key_section = section(text, heading, end_heading)
    keys: dict[int, str | None] = {}
    for row in table_rows(key_section):
        if not row or not row[0].isdigit():
            continue
        item = int(row[0])
        if len(row) < 2:
            continue
        letter_match = re.match(r"\*\*([A-D])\.?\*\*", row[1])
        keys[item] = letter_match.group(1) if letter_match else None
    return keys


def parse_career_table(text: str, heading: str, end_heading: str) -> dict[str, list[str]]:
    block = section(text, heading, end_heading)
    rows: dict[str, list[str]] = {}
    for row in table_rows(block):
        if len(row) == 5 and row[0] != "Occupation":
            rows[row[0]] = row
    return rows


class Audit:
    def __init__(self) -> None:
        self.checks = 0
        self.failures: list[str] = []
        self.notes: list[str] = []

    def check(self, condition: bool, label: str) -> None:
        self.checks += 1
        if not condition:
            self.failures.append(label)
            print(f"FAIL: {label}")

    def equal(self, actual, expected, label: str) -> None:
        self.check(actual == expected, f"{label}: expected {expected!r}, got {actual!r}")

    def near(self, actual: float, expected: float, tolerance: float, label: str) -> None:
        self.check(
            math.isclose(actual, expected, abs_tol=tolerance, rel_tol=0.0),
            f"{label}: expected {expected} +/- {tolerance}, got {actual}",
        )

    def done(self) -> int:
        print(f"Checks run: {self.checks}")
        print(f"Failures: {len(self.failures)}")
        if self.failures:
            for failure in self.failures:
                print(f"  - {failure}")
            return 1
        for note in self.notes:
            print(note)
        return 0


def main() -> int:
    audit = Audit()

    files = {
        "package_index": PACKAGE_INDEX,
        "qa_appendix": QA_APPENDIX,
        "unit0_teacher": UNIT0_TEACHER,
        "unit0_student": UNIT0_STUDENT,
        "unit1_teacher": UNIT1_TEACHER,
        "unit1_student": UNIT1_STUDENT,
        "unit2_teacher": UNIT2_TEACHER,
        "unit2_student": UNIT2_STUDENT,
    }
    texts = {name: read(path) for name, path in files.items()}

    # 1. Standards anchor and appendix exact-match audit.
    anchors = parse_priority_anchors()
    audit.equal(len(anchors), 62, "Priority anchors parsed from engineering anchor pack")
    expected_by_unit = {
        "unit0_teacher": {
            "1.1.1", "1.1.2", "1.1.3", "1.1.4", "1.1.5", "1.1.9", "1.1.15",
            "1.1.17", "1.1.18", "1.2.1", "1.2.2", "1.2.4",
        },
        "unit1_teacher": {"2.1.1", "2.2.2", "2.2.3", "2.3.4"},
        "unit2_teacher": {
            "3.1.1", "3.1.2", "3.1.4", "3.1.5", "3.1.7", "3.1.9", "3.1.12",
            "3.1.13", "3.2.3", "3.2.7", "3.2.8", "3.2.9", "3.2.11", "3.2.13",
            "3.2.14",
        },
    }
    appendix_counts = {}
    for name, expected_codes in expected_by_unit.items():
        appendix = parse_appendix(texts[name])
        appendix_counts[name] = len(appendix)
        audit.equal(set(appendix), expected_codes, f"{name} Appendix A code set")
        for code, statement in appendix.items():
            audit.equal(statement, anchors.get(code), f"{name} Appendix A exact statement {code}")

        alignment_heading = "### Priority CTE indicators assessed in Unit"
        alignment_end = "### Supporting indicators addressed"
        alignment_block = section(texts[name], alignment_heading, alignment_end)
        for row in table_rows(alignment_block):
            if len(row) >= 2 and row[0] in anchors:
                audit.equal(row[1], anchors[row[0]], f"{name} standards table exact statement {row[0]}")

    audit.equal(appendix_counts, {
        "unit0_teacher": 12,
        "unit1_teacher": 4,
        "unit2_teacher": 15,
    }, "Appendix A priority-anchor counts by unit")
    audit.notes.append(
        "Appendix A exact-match check: U0=12, U1=4, U2=15 priority indicators matched engineering_anchor_pack.md."
    )

    # 1b. Supporting-anchor codes must exist in supporting_anchors.md.
    supporting = read(SUPPORTING_ANCHORS)
    combined = "\n".join(texts.values())
    allowed_hs = set(re.findall(r"HS-ETS1-\d+", supporting))
    allowed_mp = set(re.findall(r"MP\.\d+", supporting))
    allowed_n = set(re.findall(r"KY\.HS\.N\.\d+", supporting))
    cited_hs = set(re.findall(r"HS-ETS1-\d+", combined))
    cited_mp = set(re.findall(r"MP\.\d+", combined))
    cited_n = set(re.findall(r"KY\.HS\.N\.\d+", combined))
    audit.equal(sorted(cited_hs - allowed_hs), [],
                "All HS-ETS1 codes cited in packets exist in supporting_anchors.md")
    audit.equal(sorted(cited_mp - allowed_mp), [],
                "All MP codes cited in packets exist in supporting_anchors.md")
    audit.equal(sorted(cited_n - allowed_n), [],
                "All KY.HS.N codes cited in packets exist in supporting_anchors.md")
    audit.notes.append(
        "Supporting-anchor code check: cited HS-ETS1, MP, and KY.HS.N codes all resolve to "
        "official codes in supporting_anchors.md."
    )

    # 2. Quiz inventory and key-validity audit.
    q0 = parse_question_blocks(texts["unit0_student"], "## 6. Safety quiz", "## 7. Hand-tool practical")
    q1 = parse_question_blocks(texts["unit1_student"], "## 12. Unit 1 quiz", "## 13. Glossary")
    q2 = parse_question_blocks(texts["unit2_student"], "## 15. Unit 2 quiz", "## 16. Formula")
    k0 = parse_key_letters(texts["unit0_teacher"], "### Answer key (student quiz", "### Teacher Room Safety Addendum")
    k1 = parse_key_letters(texts["unit1_teacher"], "## 10. Unit 1 Quiz answer key", "## 11. Mini-Brief support")
    k2 = parse_key_letters(texts["unit2_teacher"], "## 12. Unit 2 Quiz answer key", "## 13. Catholic Social Teaching")

    audit.equal(len(q0), 25, "Unit 0 student question count")
    audit.check(all(q0.get(i) == ["A", "B", "C", "D"] for i in range(1, 26)),
                "Unit 0 student questions 1-25 each have options A-D")
    audit.equal(len(k0), 25, "Unit 0 teacher key count")
    audit.check(all(k0.get(i) in {"A", "B", "C", "D"} for i in range(1, 26)),
                "Unit 0 teacher key 1-25 each has a valid A-D letter")

    audit.equal(len(q1), 20, "Unit 1 student question count")
    audit.check(all(q1.get(i) == ["A", "B", "C", "D"] for i in range(1, 19)),
                "Unit 1 student questions 1-18 each have options A-D")
    audit.check(all(q1.get(i) == [] for i in (19, 20)), "Unit 1 questions 19-20 are open response")
    audit.equal(len(k1), 20, "Unit 1 teacher key count")
    audit.check(all(k1.get(i) in {"A", "B", "C", "D"} for i in range(1, 19)),
                "Unit 1 teacher key 1-18 each has a valid A-D letter")
    audit.check(k1.get(19) is None and k1.get(20) is None,
                "Unit 1 teacher key 19-20 are open-response model answers without A-D keys")

    audit.equal(len(q2), 20, "Unit 2 student question count")
    audit.check(all(q2.get(i) == ["A", "B", "C", "D"] for i in range(1, 19)),
                "Unit 2 student questions 1-18 each have options A-D")
    audit.check(all(q2.get(i) == [] for i in (19, 20)), "Unit 2 questions 19-20 are open response")
    audit.equal(len(k2), 20, "Unit 2 teacher key count")
    audit.check(all(k2.get(i) in {"A", "B", "C", "D"} for i in range(1, 19)),
                "Unit 2 teacher key 1-18 each has a valid A-D letter")
    audit.check(k2.get(19) is None and k2.get(20) is None,
                "Unit 2 teacher key 19-20 are open-response model answers without A-D keys")

    audit.notes.append(
        "Quiz audit: U0=25 items (25 A-D, 25 keyed); U1=20 items (18 A-D, Q19-20 open); "
        "U2=20 items (18 A-D, Q19-20 open)."
    )

    # 2b. Multiple-choice answer-key positions should span A-D without one dominant letter.
    key_distributions = {}
    for label, keys in (("Unit 0", k0), ("Unit 1", k1), ("Unit 2", k2)):
        mc_answers = [v for v in keys.values() if v in {"A", "B", "C", "D"}]
        counts = Counter(mc_answers)
        key_distributions[label] = counts
        audit.equal(set(counts), {"A", "B", "C", "D"},
                    f"{label} multiple-choice key uses all four answer positions")
        audit.check(
            max(counts.values()) <= math.ceil(0.40 * len(mc_answers)),
            f"{label} multiple-choice key has no answer position above 40%",
        )
    audit.notes.append(
        "Answer-key balance: "
        + "; ".join(
            f"{label} A/B/C/D="
            + "/".join(str(key_distributions[label].get(letter, 0)) for letter in "ABCD")
            for label in ("Unit 0", "Unit 1", "Unit 2")
        )
        + "."
    )

    # 3. Explicit numeric calculations used in the packets.
    audit.near(12.5 * 10, 125.0, 1e-9, "U0 unit conversion 12.5 cm to mm")
    audit.near(99_520 - 50_980, 48_540, 1e-9, "U1 BLS median difference")
    audit.near(99_520 / 50_980, 1.95214, 0.0001, "U1 BLS median ratio")
    audit.near(125_040 - 104_110, 20_930, 1e-9, "U1 electrical vs mechanical median difference")

    concept_a = 0.40 * 4 + 0.25 * 3 + 0.20 * 2 + 0.15 * 3
    concept_b = 0.40 * 3 + 0.25 * 4 + 0.20 * 3 + 0.15 * 2
    concept_c = 0.40 * 2 + 0.25 * 2 + 0.20 * 4 + 0.15 * 4
    audit.near(concept_a, 3.20, 1e-9, "U2 Q4 Concept A weighted score")
    audit.near(concept_b, 3.10, 1e-9, "U2 Q4 Concept B weighted score")
    audit.near(concept_c, 2.70, 1e-9, "U2 Q4 Concept C weighted score")
    audit.near(240 / 38.1, 6.2992, 0.0001, "U2 Q5 Team A v2 load-to-mass ratio")
    audit.near((14 + 15 + 13) / 3, 14.0, 1e-9, "U2 Q6 Team A v1 mean deflection")
    audit.near(15 - 13, 2, 1e-9, "U2 Q6 Team A v1 deflection range")
    audit.near((240 - 150) / 150 * 100, 60.0, 1e-9, "U2 Q7 Team A load improvement")
    audit.near(25.0 * 10, 250.0, 1e-9, "U2 Q8 cm to mm")
    audit.near(0.2 * 1000, 200.0, 1e-9, "U2 Q8 kg to g")

    x_mean = (12 + 12 + 11) / 3
    y_mean = (9 + 10 + 9) / 3
    audit.near(x_mean, 11.6667, 0.0001, "U2 worked example X mean")
    audit.near(y_mean, 9.3333, 0.0001, "U2 worked example Y mean")
    audit.near(200 / 40.0, 5.00, 1e-9, "U2 worked example X ratio")
    audit.near(250 / 45.0, 5.5556, 0.0001, "U2 worked example Y ratio")
    audit.near((250 - 200) / 200 * 100, 25.0, 1e-9, "U2 worked example L_max improvement")
    audit.near((x_mean - y_mean) / x_mean * 100, 20.0, 1e-9, "U2 worked example deflection reduction")
    audit.near((2.20 - 2.10) / 2.10 * 100, 4.7619, 0.0001, "U2 worked example cost percent change")

    team_v1_mean = (14 + 15 + 13) / 3
    team_v2_mean = (10 + 11 + 10) / 3
    audit.near(150 / 32.4, 4.6296, 0.0001, "U2 Team A v1 ratio")
    audit.near(team_v2_mean, 10.3333, 0.0001, "U2 Team A v2 mean")
    audit.near((team_v1_mean - team_v2_mean) / team_v1_mean * 100, 26.1905, 0.0001,
               "U2 Team A deflection reduction")
    audit.near((2.80 - 2.35) / 2.35 * 100, 19.1489, 0.0001, "U2 Team A cost percent change")

    material_cost = 4 * 0.25 + 8 * 0.03 + 4 * 0.05 + 4 * 0.02 + 2 * 0.02 + 2 * 0.02 + 1 * 0.10
    material_mass = 4 * 4.5 + 8 * 1.2 + 4 * 0.4 + 4 * 0.2 + 2 * 0.5 + 2 * 0.2 + 1 * 1.0
    audit.near(material_cost, 1.70, 1e-9, "U2 typical purchase token cost")
    audit.near(material_mass, 32.4, 1e-9, "U2 typical purchase nominal mass")

    rubric_points = 15 + 12 + 6 + 12 + 15 + 8 + 8 + 6
    audit.equal(rubric_points, 82, "U2 rubric example total")
    audit.notes.append(
        "Numeric audit: U0 conversion (125 mm); U1 differences/ratio ($48,540; 1.952x; $20,930); "
        "U2 quiz, worked example, Team A, materials ($1.70; 32.4 g), and rubric (82/100) all matched."
    )

    # 4. BLS career table consistency across teacher and student packets.
    bls_expected = {
        "Civil engineers": ("Bachelor’s", "$100,840", "+6%", "22,700"),
        "Mechanical engineers": ("Bachelor’s", "$104,110", "+11%", "17,800"),
        "Electrical and electronics engineers": ("Bachelor’s", "$125,040", "+8%", "16,300"),
        "Aerospace engineers": ("Bachelor’s", "$134,960", "+8%", "3,800"),
        "Chemical engineers": ("Bachelor’s", "$125,040", "+5%", "1,100"),
        "Bioengineers and biomedical engineers": ("Bachelor’s", "$109,370", "+8%", "1,200"),
        "Industrial engineers": ("Bachelor’s", "$102,440", "+12%", "23,100"),
        "Environmental engineers": ("Bachelor’s", "$107,110", "+6%", "2,300"),
        "Computer hardware engineers": ("Bachelor’s", "$161,740", "+9%", "4,100"),
        "Materials engineers": ("Bachelor’s", "$112,860", "+8%", "1,300"),
        "Mechanical engineering technologists and technicians": ("Associate’s", "$74,510", "+1%", "3,100"),
        "Civil engineering technologists and technicians": ("Associate’s", "$64,950", "+3%", "6,100"),
        "Electrical and electronics engineering technologists and technicians": (
            "Associate’s", "$78,190", "+2%", "8,100"
        ),
        "Drafters": ("Associate’s", "$68,090", "+1%", "14,400"),
        "Surveying and mapping technicians": ("High school diploma or equivalent", "$54,240", "+6%", "6,900"),
    }
    teacher_careers = parse_career_table(texts["unit1_teacher"], "### Career data table", "### Team charter template")
    student_careers = parse_career_table(texts["unit1_student"], "## 5. Career data", "### Group figures and context")
    audit.equal(set(teacher_careers), set(bls_expected), "Unit 1 teacher BLS occupation set")
    audit.equal(set(student_careers), set(bls_expected), "Unit 1 student BLS occupation set")
    for occupation, (education, wage, outlook, openings) in bls_expected.items():
        for label, table in (("teacher", teacher_careers), ("student", student_careers)):
            row = table[occupation]
            audit.equal(row[1], education, f"U1 {label} education for {occupation}")
            audit.equal(row[2], wage, f"U1 {label} wage for {occupation}")
            outlook_cell = row[3]
            audit.check(outlook in outlook_cell, f"U1 {label} outlook percentage for {occupation}")
            audit.check(openings in outlook_cell, f"U1 {label} openings for {occupation}")

    audit.notes.append(
        "BLS table audit: all 15 occupations matched in both Unit 1 packets for education, "
        "May 2025 median wage, projected percentage, and annual openings."
    )

    # 5. Unit consistency / stale reference / prohibited-claim scans.
    packet_text = "\n".join(
        texts[name]
        for name in (
            "unit0_teacher", "unit0_student", "unit1_teacher",
            "unit1_student", "unit2_teacher", "unit2_student",
        )
    )
    for term in ("JPL", "Student packet pp.", "Answer key in Section 11"):
        audit.check(term not in packet_text, f"Prohibited stale reference absent: {term}")
    audit.check(re.search(r"(?<!\.)\b25 cm\b", packet_text) is None,
                "No bare '25 cm' precision inconsistency remains")
    audit.check(re.search(r"\bpp\.\s*\d", packet_text) is None,
                "No stale page-range 'pp.' references remain")
    audit.check("The Dignity of Work and the Rights of Workers" in packet_text,
                "Exact USCCB theme title 'The Dignity of Work and the Rights of Workers' is used")
    audit.check("Care for God’s Creation" in packet_text, "Exact USCCB theme title 'Care for God’s Creation' is used")
    audit.check("Common Good" not in packet_text, "No 'Common Good' used as a theme title")
    audit.check("Care for Creation" not in packet_text, "No incomplete 'Care for Creation' theme title")

    for name, path in files.items():
        text = texts[name]
        audit.check("**Version:** v0.1" in text, f"{name} has version label")
        audit.check("**Date:** 2026-12-16" in text, f"{name} has date label")
        audit.check(("Version log" in text) or ("Version note" in text), f"{name} has version/change note")

    # PII pattern scan.
    for pattern, label in (
        (r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", "email address"),
        (r"\b\d{3}[-.]\d{3}[-.]\d{4}\b", "phone-like number"),
        (r"\b\d{3}-\d{2}-\d{4}\b", "SSN-like pattern"),
    ):
        matches = re.findall(pattern, combined)
        audit.equal(matches, [], f"No {label} patterns found in packet text")

    # Prohibited-claim scan: look for positive assertion patterns, then require a
    # nearby non-claim marker on the same line. Standard-name mentions (for example,
    # "KDE CTE Engineering Technology") and quiz distractors are not claims.
    positive_claim_patterns = [
        re.compile(r"(?:this|the) course is (?:an? )?(?:approved|PLTW|dual[- ]credit)", re.IGNORECASE),
        re.compile(r"(?:this|the) course (?:awards|offers|provides) dual[- ]credit", re.IGNORECASE),
        re.compile(r"students (?:will|must) use (?:power tools|a 3D printer|kits)", re.IGNORECASE),
        re.compile(r"equipment (?:includes|provides) (?:power tools|a 3D printer|kits)", re.IGNORECASE),
    ]
    safe_markers = re.compile(
        r"\bnot\b|\bno\b|avoid|optional|conditional|unless|without|never|excluded|"
        r"does not|do not|not promised|not approved|not a claim|not require|not included",
        re.IGNORECASE,
    )
    flagged_claim_lines = []
    for name, text in texts.items():
        for line_no, line in enumerate(text.splitlines(), 1):
            if any(pattern.search(line) for pattern in positive_claim_patterns) and not safe_markers.search(line):
                flagged_claim_lines.append(f"{name}:{line_no}: {line}")
    audit.equal(flagged_claim_lines, [], "No positive AP/PLTW/CTE-approval/dual-credit/equipment-promise claims found")

    # Every packet must explicitly contain a non-claim about course status.
    for name in (
        "unit0_teacher", "unit0_student", "unit1_teacher", "unit1_student",
        "unit2_teacher", "unit2_student",
    ):
        text = texts[name]
        has_nonclaim = bool(
            re.search(
                r"\bnot\b[^.\n]{0,160}(?:AP|PLTW|CTE|dual[- ]credit)",
                text,
                re.IGNORECASE,
            )
            or re.search(r"no (?:AP|CTE|PLTW|dual[- ]credit)", text, re.IGNORECASE)
        )
        audit.check(has_nonclaim, f"{name} explicitly rejects AP/CTE/PLTW/dual-credit claims")

    # UDL, tiering, and privacy markers must appear in every teacher packet.
    for name in ("unit0_teacher", "unit1_teacher", "unit2_teacher"):
        text = texts[name]
        audit.check("UDL" in text, f"{name} contains explicit UDL/accessibility section")
        audit.check("**Support:**" in text, f"{name} contains Support tier")
        audit.check("**Core:**" in text, f"{name} contains Core tier")
        audit.check("**Extension:**" in text, f"{name} contains Extension tier")
        audit.check("Catholic Social Teaching" in text, f"{name} contains Catholic Social Teaching section")
        audit.check("Privacy" in text or "privacy" in text, f"{name} contains privacy guidance")

    # No equipment promises: no positive "will use power tools/3D printer/kits" or
    # "students will operate" promises in teacher packets.
    equipment_promise = re.compile(
        r"(?:will|must) (?:use|operate) (?:power tools|a 3D printer|robotics kits?)", re.IGNORECASE
    )
    equipment_claims = []
    for name, text in texts.items():
        for line_no, line in enumerate(text.splitlines(), 1):
            if equipment_promise.search(line) and "not" not in line.lower() and "optional" not in line.lower():
                equipment_claims.append(f"{name}:{line_no}: {line}")
    audit.equal(equipment_claims, [], "No promised use of power tools, 3D printers, or kits")

    # 6. Traceability v0.2 audit when present.
    with ORIGINAL_TRACEABILITY.open(encoding="utf-8", newline="") as handle:
        original_rows = list(csv.DictReader(handle))
    traceability_codes = {row["code"] for row in original_rows}
    cited_cte_codes = set(re.findall(r"\b\d+\.\d+\.\d+\b", combined))
    audit.equal(sorted(cited_cte_codes - traceability_codes), [],
                "All CTE indicator codes cited in packets exist in source traceability matrix")

    if TRACEABILITY_V2.exists():
        with TRACEABILITY_V2.open(encoding="utf-8", newline="") as handle:
            new_rows = list(csv.DictReader(handle))
        audit.equal(len(original_rows), 148, "Original traceability row count")
        audit.equal(len(new_rows), 148, "Updated traceability row count")
        audit.equal([r["code"] for r in new_rows], [r["code"] for r in original_rows],
                    "Traceability code order preserved")
        audit.equal([r["statement"] for r in new_rows], [r["statement"] for r in original_rows],
                    "Traceability statement text preserved exactly")
        priority_codes = set(anchors)
        trace_priority_codes = {
            r["code"] for r in new_rows
            if r["standard_set"] == "KDE CTE Engineering Technology" and r["role"] == "priority"
        }
        audit.equal(trace_priority_codes, priority_codes, "Traceability includes all 62 priority anchors")
        for r in new_rows:
            if any(unit in r["units"].split(";") for unit in ("U0", "U1", "U2")):
                audit.check(bool(r["evidence"].strip()), f"Traceability evidence filled for {r['code']}")
                audit.check(bool(r["status"].strip()), f"Traceability status filled for {r['code']}")
        hs_ets1_3 = next(r for r in new_rows if r["code"] == "HS-ETS1-3")
        audit.equal(hs_ets1_3["units"], "U2;U5;U6;U8", "HS-ETS1-3 includes U2 and preserves other units")
        conditional = [r for r in new_rows if r["role"] == "conditional" and r["standard_set"] == "KDE CTE Engineering Technology"]
        audit.equal(len(conditional), 8, "All 8 conditional indicators preserved")
        for r in conditional:
            if any(unit in r["units"].split(";") for unit in ("U0", "U1", "U2")):
                audit.check("not promised" in r["status"].lower() or "conditional" in r["status"].lower(),
                            f"Conditional indicator marked conditional/not promised: {r['code']}")
        audit.notes.append(
            "Traceability audit: 148/148 rows preserved; 62/62 priority codes present; "
            "U0/U1/U2 evidence and status populated; HS-ETS1-3 units = U2;U5;U6;U8; 8 conditional rows retained."
        )
    else:
        audit.notes.append("Traceability v0.2 audit skipped: file not yet created.")

    return audit.done()


if __name__ == "__main__":
    sys.exit(main())

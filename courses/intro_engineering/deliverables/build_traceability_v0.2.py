#!/usr/bin/env python3
"""Build the Units 0-2 traceability matrix while preserving original rows."""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parent
ORIGINAL = Path(
    "/paperclip/instances/default/companies/"
    "285aa5a8-4353-4d56-82b5-9a44e771577b/agents/"
    "0c4463c1-3bbb-41a2-a5d8-bc7a5d50f171/instructions/references/"
    "course-artifacts/intro_engineering/standards_traceability.csv"
)
OUTPUT = ROOT / "deliverables" / "08_engineering_standards_traceability_units_0-2_v0.2_2026-12-16.csv"

PENDING = "planned_pending_review_not_field_tested"
PENDING_NOTE = "Packet v0.1 complete for teacher review; planned evidence pending classroom use; not field-tested."

# code: (unit_label, evidence, status, extra_note)
UPDATES: dict[str, tuple[str, str, str, str]] = {
    # Unit 0 — priority indicators
    "1.1.1": ("U0", "Unit 0 Lesson 0.2 safety tour; student packet Sections 3 and 5; Safety Quiz Q1–Q3, Q6, Q20; signed safety contract", PENDING, "Priority; safety-gate evidence."),
    "1.1.2": ("U0", "Unit 0 Lesson 0.3 OSHA/hazard instruction; student packet Section 3; Safety Quiz Q16", PENDING, "Priority; safety-gate evidence."),
    "1.1.3": ("U0", "Student packet Sections 3 and 5; Safety Quiz Q7–Q8; hand-tool practical Station 1; signed safety contract", PENDING, "Priority; safety-gate evidence."),
    "1.1.4": ("U0", "Student packet Section 3; Safety Quiz Q6, Q10–Q13; hand-tool practical Stations 2–4", PENDING, "Priority; safety-gate evidence."),
    "1.1.5": ("U0", "Hand-tool practical Station 3; teacher permission rule; Safety Quiz Q6, Q13", PENDING, "Priority; safety-gate evidence."),
    "1.1.9": ("U0", "Safety Tour Ticket (student packet Section 4); student packet Section 3 fire safety; Safety Quiz Q3–Q5; PASS demonstration; teacher room addendum", PENDING, "Priority; safety-gate evidence."),
    "1.1.15": ("U0", "Student packet Section 3 SDS/MSDS; Safety Quiz Q15, Q23; room SDS location verified on Safety Tour Ticket", PENDING, "Priority; safety-gate evidence."),
    "1.1.17": ("U0", "Hand-tool practical Stations 1–5; teacher demonstration/check-ins; Safety Quiz Q21", PENDING, "Priority; safety-gate evidence."),
    "1.1.18": ("U0", "Hand-tool practical station cards; Safety Quiz Q21; notebook prompts and written instructions", PENDING, "Priority; safety-gate evidence."),
    "1.2.1": ("U0", "Student packet Section 3 tool safety; Safety Quiz Q10, Q13; hand-tool practical Station 2", PENDING, "Priority; safety-gate evidence."),
    "1.2.2": ("U0", "Hand-tool practical Stations 3–4; Safety Quiz Q11–Q13", PENDING, "Priority; safety-gate evidence."),
    "1.2.4": ("U0", "Student packet Sections 3 and 7; Safety Quiz Q19; hand-tool practical Station 5", PENDING, "Priority; safety-gate evidence."),
    # Unit 0 — supporting indicators
    "1.1.6": ("U0", "Student packet Section 3; Safety Quiz Q25 safe-lifting check; Lesson 0.3 hazard discussion", PENDING, "Supporting; not a separate mastery gate."),
    "1.1.7": ("U0", "Student packet Section 3 ventilation/materials; Safety Quiz Q24; approved-material rule", PENDING, "Supporting; no chemical use required."),
    "1.1.8": ("U0", "Safety Tour Ticket marked safety areas/colors; Lesson 0.2 room tour; teacher room addendum", PENDING, "Supporting; local room verification."),
    "1.1.10": ("U0", "Safety Tour Ticket and student packet Section 3; Safety Quiz Q18; teacher room addendum", PENDING, "Supporting; local room verification."),
    "1.1.11": ("U0", "Safety Tour Ticket and student packet Section 3; teacher room addendum", PENDING, "Supporting; local room verification."),
    "1.1.12": ("U0", "Student packet Section 3 PPE/clothing; Safety Quiz Q7–Q8; hand-tool practical Station 1", PENDING, "Supporting; safety-gate practice."),
    "1.1.13": ("U0", "Student packet Section 3 PPE; Safety Quiz Q8; hand-tool practical Station 1", PENDING, "Supporting; safety-gate practice."),
    "1.1.16": ("U0", "Student packet Section 3 lab culture; Safety Quiz Q19; hand-tool practical Station 5 cleanup", PENDING, "Supporting; safety-gate practice."),
    "1.1.19": ("U0", "Lesson 0.8 measurement habits; Safety Quiz Q25; hand-tool practical Station 1 safety check", PENDING, "Supporting; ergonomic awareness only."),
    "1.2.3": ("U0", "Student packet Section 3 hand-tool safety; hand-tool practical Stations 2–4; Safety Quiz Q10–Q13", PENDING, "Supporting; teacher-approved hand tools only."),
    "1.3.1": ("U0", "Lesson 0.7 teacher-led awareness only; teacher may show examples; no student operation; no power tools promised", "awareness_only_not_field_tested", "Awareness only; power-tool operation is not part of the guaranteed core."),
    # Unit 0 — conditional indicators
    "1.3.2": ("U0", "Not assessed in guaranteed core; optional only if principal/facilities confirm equipment, safety certification, supervision, and budget", "conditional_not_promised", "Equipment-dependent; do not advertise unless separately approved."),
    "1.3.3": ("U0", "Not assessed in guaranteed core; optional only if principal/facilities confirm equipment, safety certification, supervision, and budget", "conditional_not_promised", "Equipment-dependent; do not advertise unless separately approved."),
    "1.3.4": ("U0", "Not assessed in guaranteed core; optional only if principal/facilities confirm equipment, safety certification, supervision, and budget", "conditional_not_promised", "Equipment-dependent; do not advertise unless separately approved."),

    # Unit 1 — priority indicators
    "2.1.1": ("U1", "Unit 1 Lessons 1.1 and 1.10; student packet Sections 1–2; Unit 1 Quiz Q1; Mini-Brief STEM context", PENDING, "Priority."),
    "2.2.2": ("U1", "Unit 1 Lessons 1.2–1.3; student packet Section 3 and discipline jigsaw; Quiz Q2–Q3, Q5; Mini-Brief career profile", PENDING, "Priority."),
    "2.2.3": ("U1", "Unit 1 Lessons 1.3–1.4; student packet Section 5 BLS table; Quiz Q4–Q8; Mini-Brief career profile", PENDING, "Priority; verify live BLS data before classroom use."),
    "2.3.4": ("U1", "Unit 1 Lessons 1.6–1.8; student packet Sections 7–9; Quiz Q9–Q15, Q19–Q20; Mini-Brief ethics analysis", PENDING, "Priority."),
    # Unit 1 — supporting CTE indicators
    "2.1.2": ("U1", "Unit 1 Lesson 1.5 source-based STEM in Society research card; student packet Section 6", PENDING, "Supporting exposure; sources must be teacher-verified."),
    "2.1.3": ("U1", "Unit 1 Lesson 1.5 source-based STEM in Society research card; student packet Section 6", PENDING, "Supporting exposure; sources must be teacher-verified."),
    "2.1.4": ("U1", "Unit 1 Lesson 1.5 historical/regional constraints research card; student packet Section 6", PENDING, "Supporting exposure; sources must be teacher-verified."),
    "2.2.1": ("U1", "Unit 1 Lesson 1.4 career research and source evaluation; student packet Sections 5–6; Mini-Brief career profile", PENDING, "Supporting."),
    "2.2.4": ("U1", "Unit 1 Lesson 1.4 alternative pathways and career-data research; student packet Sections 5–6; Mini-Brief career profile", PENDING, "Supporting."),
    "2.2.5": ("U1", "Unit 1 Lesson 1.4 STEM education/workforce context; student packet Sections 5–6; teacher source cards", PENDING, "Supporting."),
    "2.2.6": ("U1", "Unit 1 Lesson 1.4 uses official KYSTATS/Kentucky Future Skills Report resources as a Kentucky research starting point; no invented local data", PENDING, "Supporting; teacher must verify current state figures."),
    "2.2.7": ("U1", "Unit 1 Lesson 1.4 KYSTATS/Kentucky Future Skills Report source note; student packet Section 5", PENDING, "Supporting; teacher must verify current report date/content."),
    "2.2.8": ("U1", "Unit 1 Lesson 1.4 pros/cons and Kentucky workforce impact research; student packet Sections 5–6", PENDING, "Supporting."),
    "8.1.1": ("U1", "Unit 1 Lesson 1.3 discipline jigsaw; student packet Section 4 civil engineering card", PENDING, "Supporting exposure."),
    "10.1.1": ("U1", "Unit 1 Lesson 1.3 discipline jigsaw; student packet Section 4 manufacturing engineering card", PENDING, "Supporting exposure."),

    # Unit 2 — priority indicators
    "3.1.1": ("U2", "Unit 2 Lesson 2.1 process comparison; student packet Section 2; Unit 2 Quiz Q1", PENDING, "Priority."),
    "3.1.2": ("U2", "Unit 2 Lesson 2.1; DC1 problem framing (student packet Section 4); rubric A", PENDING, "Priority."),
    "3.1.4": ("U2", "DC1 criteria/constraints and decision matrix (student packet Sections 4 and 6); rubric A and C", PENDING, "Priority."),
    "3.1.5": ("U2", "DC1 full design cycle (student packet Sections 4–12); prototype, tests, iteration; rubric D and F", PENDING, "Priority."),
    "3.1.7": ("U2", "Concept sketches (Section 5), decision matrix (Section 6), prototype/test data (Sections 8–9); rubric B and E", PENDING, "Priority."),
    "3.1.9": ("U2", "Engineering notebook, technical memo (Section 11), design review (Section 12), portfolio (Section 13); rubric G and H", PENDING, "Priority."),
    "3.1.12": ("U2", "Iteration log and v2 redesign (student packet Sections 9–10); rubric F", PENDING, "Priority."),
    "3.1.13": ("U2", "Unit 1 team charter, DC1 roles/WBS/Gantt, role log, peer/self-assessment; rubric H", PENDING, "Priority."),
    "3.2.3": ("U2", "Decision matrix (Section 6), design review and defense (Section 12), final recommendation (Section 11); rubric C and H", PENDING, "Priority."),
    "3.2.7": ("U2", "Prototype v1 and v2 (student packet Sections 8–10); rubric D", PENDING, "Priority."),
    "3.2.8": ("U2", "DC1 test plan (student packet Section 8); teacher test-plan check; rubric D", PENDING, "Priority."),
    "3.2.9": ("U2", "Round 1/2 data sheets, summary calculations, graph, and CER (student packet Section 9); rubric E", PENDING, "Priority."),
    "3.2.11": ("U2", "Iteration log (Section 10) and individual design-process/CST reflection (Section 14); rubric F", PENDING, "Priority."),
    "3.2.13": ("U2", "Design review (Section 12) and portfolio checklist (Section 13); rubric H", PENDING, "Priority."),
    "3.2.14": ("U2", "Engineering notebook, technical memo (Section 11), and portfolio; rubric G", PENDING, "Priority."),
    # Unit 2 — supporting CTE indicators
    "3.1.3": ("U2", "Unit 2 Lesson 2.1 process comparison; student packet Section 2 process map quick check", PENDING, "Supporting."),
    "3.1.8": ("U2", "Optional spreadsheet for data analysis/graphing; paper fallback; student packet Sections 9 and 16; devices not required", PENDING, "Supporting; optional technology only."),
    "3.2.1": ("U2", "DC1 problem statement and stakeholder notes (student packet Section 4); Lesson 2.2 teacher checkpoint", PENDING, "Supporting."),
    "3.2.2": ("U2", "Student packet Section 4 prior-solution research notes with sources; Lesson 2.3", PENDING, "Supporting."),
    "3.2.4": ("U2", "Concept generation/sketching and weighted decision matrix (student packet Sections 5–6)", PENDING, "Supporting."),
    "3.2.5": ("U2", "Measurement, mean/range/ratio/percent change, load path, and geometry (student packet Sections 8–9 and 16); Lessons 2.9–2.11", PENDING, "Supporting; STEM principles applied in the model."),
    "3.2.6": ("U2", "Materials request, build plan, budget, and design viability check (student packet Section 7); rubric D", PENDING, "Supporting."),
    "3.2.10": ("U2", "Peer design-review feedback form and individual defense (student packet Section 12)", PENDING, "Supporting."),
    "3.2.12": ("U2", "Technical memo recommendation and design-review next step (student packet Sections 11–12)", PENDING, "Supporting."),
}

# Shared supporting anchors that gain U0-U2 evidence.
SHARED_UPDATES: dict[str, tuple[str | None, str, str, str]] = {
    "HS-ETS1-1": (
        None,
        "U1: 'Design for whom?' stakeholder criteria/constraints (Lesson 1.8; student packet Sections 4 and 9). U2: DC1 problem definition, user/stakeholder needs, criteria/constraints (Sections 1, 4).",
        PENDING,
        "Supporting anchor; U1/U2 evidence planned.",
    ),
    "HS-ETS1-2": (
        None,
        "U2: DC1 breaks the model into deck, supports, rails/joints, materials budget, and test rig (student packet Sections 2, 5, 7–8).",
        PENDING,
        "Supporting anchor; U2 evidence planned.",
    ),
    "HS-ETS1-3": (
        "U2;U5;U6;U8",
        "U2: DC1 weighted decision matrix and v1/v2 evaluation against cost, safety, reliability, accessibility, buildability, and environmental/material impacts (student packet Sections 6, 9, 12).",
        PENDING,
        "Supporting anchor; added U2 for Design Challenge 1 evaluation. Pending teacher review; not field-tested.",
    ),
    "MP.1-MP.8": (
        "all; emphasized U0;U1;U2;U3;U6",
        "U0: measurement, precision, unit conversion, notebook records, and range (Lessons 0.6, 0.8; student packet Section 8). U1: BLS table and case-evidence reasoning (Lessons 1.4, 1.7; Quiz Q4, Q6). U2: mean, range, load-to-mass ratio, percent change, weighted matrix, and graphing (Lessons 2.5, 2.9, 2.11; student packet Sections 6, 9, 16).",
        PENDING,
        "Supporting anchor; not a claim that every MP is mastered in every activity.",
    ),
    "KY.HS.N.4": (
        "U0;U2;U3;U5;U6",
        "U0: measurement with units and 12.5 cm = 125 mm conversion (Lesson 0.8; student packet Section 8). U2: unit conversions, 25.0 cm span, load/deflection units, and ratios (Lessons 2.9–2.11; Sections 8–9, 16).",
        PENDING,
        "Supporting anchor; added U0 and U2 for measurement/unit work.",
    ),
    "KY.HS.N.5": (
        "U0;U2;U3;U5",
        "U0: descriptive measurement tables with units (Lesson 0.8). U2: appropriate units for mass, load, deflection, ratios, and test variables (student packet Sections 8–9, 16).",
        PENDING,
        "Supporting anchor; added U0 and U2 for descriptive modeling.",
    ),
    "KY.HS.N.6": (
        "U0;U2;U3;U5",
        "U0: accuracy/precision and repeated measurements/range (Lesson 0.8). U2: nearest-1-mm deflection, repeated trials/range, nominal-mass estimates, and rounding rules (student packet Sections 8–9, 16).",
        PENDING,
        "Supporting anchor; added U0 and U2 for measurement limitations.",
    ),
}


def append_note(existing: str, addition: str) -> str:
    existing = existing.strip()
    addition = addition.strip()
    if not existing:
        return addition
    if addition.lower() in existing.lower():
        return existing
    return f"{existing} | {addition}"


def main() -> None:
    with ORIGINAL.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = reader.fieldnames
        rows = list(reader)
    assert fieldnames == [
        "standard_set", "code", "content_standard", "statement",
        "role", "units", "evidence", "status", "notes",
    ]
    assert len(rows) == 148, len(rows)

    by_code: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        by_code.setdefault(row["code"], []).append(row)

    seen_codes: set[str] = set()
    for code, (unit_label, evidence, status, extra_note) in UPDATES.items():
        matches = by_code.get(code, [])
        assert len(matches) == 1, (code, len(matches))
        row = matches[0]
        assert row["standard_set"] == "KDE CTE Engineering Technology", (code, row["standard_set"])
        assert unit_label in row["units"].split(";"), (code, row["units"], unit_label)
        row["evidence"] = evidence
        row["status"] = status
        row["notes"] = append_note(row["notes"], extra_note)
        if status == PENDING:
            row["notes"] = append_note(row["notes"], PENDING_NOTE)
        seen_codes.add(code)

    for code, (units, evidence, status, extra_note) in SHARED_UPDATES.items():
        matches = by_code.get(code, [])
        assert len(matches) == 1, (code, len(matches))
        row = matches[0]
        if units is not None:
            row["units"] = units
        row["evidence"] = evidence
        row["status"] = status
        row["notes"] = append_note(row["notes"], extra_note)
        seen_codes.add(code)

    assert len(seen_codes) == len(UPDATES) + len(SHARED_UPDATES)
    assert len(seen_codes) == 72, len(seen_codes)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {OUTPUT} with {len(rows)} rows; updated {len(seen_codes)} rows.")


if __name__ == "__main__":
    main()

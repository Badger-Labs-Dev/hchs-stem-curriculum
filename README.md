# Holy Cross STEM Curriculum

Working repository for two full-year high-school electives at Holy Cross District High School
(Latonia / Covington, Kentucky; Diocese of Covington):

1. **Introduction to Computer Science** (working title) - juniors/seniors, no AP, no prior CS.
2. **Introduction to Engineering** (working title) - juniors/seniors, no AP, no prior engineering/CAD.

Current stage: v0.1 draft (2026-12-16) - standards anchor packs, course blueprints, full-year
scope and sequences, traceability matrices, and full teacher/student packets for Introduction to
Computer Science Units 0-1 and Introduction to Engineering Units 0-2 are built. All are drafts
for teacher/principal review, not finalized syllabi. See `courses/` and the generated site.

## Confirmed inputs from the user

- State: Kentucky. School: Holy Cross High School in Latonia, Kentucky (Holy Cross District High
  School, Diocese of Covington).
- Private Catholic school; juniors and seniors; no AP.
- Both courses are **electives** and **full-year**.
- Course names/credit value/elective category, schedule slot, device OS and software-install policy,
  equipment/budget, and teacher details are not yet confirmed. Work proceeds on documented defaults
  and explicit open questions rather than blocking.

## Quick file map

| Path | What it is |
|---|---|
| `00_intake_and_assumptions.md` | Knowns, unknowns, defaults, and what must be confirmed with the principal |
| `standards/PROVENANCE.md` | Source versions, URLs, snapshot checksums, extraction rules, version-watch items |
| `standards/cs_anchor_pack.md` | CS anchor pack: hierarchy, 24 KAS + 30 CSTA priority anchors, rationale memo |
| `standards/cs_kas_2018_hs.csv` | All 51 KAS CS (Oct 2018 v1.2) high school standards, exact text, priority flag |
| `standards/cs_csta_2026_hs.csv` | All 46 CSTA 2026 high school foundational standards, exact text, priority flag |
| `standards/engineering_anchor_pack.md` | Engineering anchor pack: hierarchy, 62 CTE priority anchors, conditional list, rationale memo |
| `standards/engineering_cte_eng1.csv` | All 140 KDE CTE Engineering Technology "Engineering I" indicators, exact text, priority/conditional flags |
| `standards/supporting_anchors.md` | Shared support: KAS Math MP/N, KAS Science ETS1/SEPs/CCCs, STEL, AI4K12, Diocese/CST |
| `standards/sources/` | PDF/XLSX snapshots + `SHA256SUMS.txt` |
| `standards/standards_reference.md` | Generated anchored reference for all 237 standards (exact statements + local/official source links) used by course Markdown links |
| `courses/intro_cs/course_blueprint.md` | Course blueprint: facts, outcomes, assessment, UDL, AI policy, risks, build plan |
| `courses/intro_cs/scope_and_sequence.md` / `.csv` | 36-week unit plan (8 units + buffer) with standards mapping |
| `courses/intro_cs/standards_traceability.csv` | 97 standards with role, units, blank evidence/status for unit build |
| `courses/intro_cs/deliverables/` | Unit 0 and Unit 1 teacher/student/assessment packets, fallback kits, QA and README |
| `courses/intro_engineering/course_blueprint.md` | Engineering blueprint |
| `courses/intro_engineering/scope_and_sequence.md` / `.csv` | 36-week unit plan (10 units incl. buffer) with standards mapping |
| `courses/intro_engineering/standards_traceability.csv` | 140 CTE indicators + supporting anchors with role, units, blank evidence/status |
| `courses/intro_engineering/deliverables/` | Unit 0-2 teacher/student/assessment packets, package index, QA appendix |
| `courses/*/pdfs/` | Generated print-edition PDFs (print-worthy documents only; rebuilt by tools) |
| `agent/` | Paperclip agent instructions bundle source (AGENTS.md + references) |
| `tools/` | Standards reference generator/linker, on-demand PDF renderer (`render_course_pdfs.py`), and static site builder (`build_course_site.py`) with CSS and Chromium helper |
| `site/` | Generated local static HTML course library (gitignored; rebuild with tools) |

## Key decisions in v0.1

- **Anchor hierarchy.** Private Catholic school in the Diocese of Covington (which explicitly does
  not adopt Common Core, and leaves course decisions to the certified teacher and principal), so
  Kentucky standards are used as an external benchmark, not claimed as a legal mandate. CS uses
  KAS CS 2018 + 2026 CSTA HS foundational; Engineering uses KDE CTE Engineering Technology
  Engineering I indicators + KAS Science ETS1/SEPs + KAS Math practices/units + ITEEA STEL.
- **Equity/low-tech by default.** No paid platforms, no assumed devices at school or home, no
  assumed shop/3D printer/robotics kits. Equipment-dependent standards are explicitly conditional.
- **UDL and the Academic Enhancement Program are built in, not appended.** Tiered tasks, explicit
  instruction, reading/math scaffolds, accessible docs, privacy-safe practices.
- **Known unknowns stay visible.** 1.0 credit value, elective category, schedule slot/period length,
  device/software policy, equipment/budget, teacher experience, official course titles, and any
  dual-credit or CTE pathway are tracked in `00_intake_and_assumptions.md` and each blueprint.

## Build the local site and PDFs

From the repository root:

```bash
python3 tools/generate_standards_reference.py  # rebuild anchored standards reference from CSVs
python3 tools/link_standards.py                # link bare standards codes in course Markdown (idempotent)
python3 tools/render_course_pdfs.py            # selective print-edition PDFs
python3 tools/build_course_site.py             # local static HTML library in site/
```

Then open `site/index.html` in a browser. Every standards code in course
Markdown is an explicit link to its anchored entry in
`standards/standards_reference.md`; the site renders that page at
`site/standards/standards_reference.html` and copies the source snapshots into
`site/standards/sources/`, so code links work locally without external network
access. `generate_standards_reference.py` and `link_standards.py` both support
`--check` for validation. PDF generation is selective: it covers
teacher/student packets, assessments/answer keys, lesson plans, project guides,
offline kits, blueprints, scope and sequences, and similar print/principal-review
documents. Internal `README`, `verification_report`, and traceability Markdown do
not get PDFs. All scripts scan every directory under `courses/`, are safe to
rerun, and do not install background services. `site/` is generated and gitignored.

Markdown is the source of truth; PDFs and HTML are deterministic derived outputs.
Authoring rules (document metadata, heading structure, real Markdown lists,
`.callout .safety/.review/.teacher` blocks, table sizing, and naming) are in
`agent/instructions/AGENTS.md` and enforced by the renderer/CSS.

## Immediate next steps

1. Teacher/principal review of the v0.1 blueprints, scope, anchor packs, and the
   CS Units 0-1 / Engineering Units 0-2 packets; answer the confirmable questions
   (elective category/credit value, schedule, devices/install policy, equipment/budget,
   teacher assignment, official titles, CAD software access, safety supervision).
2. Build the next unbuilt CS unit (Unit 2: Functions, Modular Design & Teamwork) and
   continue Engineering Units 3+ as assigned tasks.
3. Resolve equipment-dependent engineering indicators; build the simulation/low-cost
   version of Unit 7 if equipment is not confirmed.
4. Run a teacher accessibility/usability and low-device/low-equipment stress test before
   publishing; decide later whether to host the static site privately (tailnet) or split
   a public-safe subset for GitHub Pages.

## Source and licensing notes

- KAS documents: public Kentucky Department of Education standards (snapshotted in `standards/sources/`).
- 2026 CSTA standards: (c) 2026 Computer Science Teachers Association, CC BY-NC-SA 4.0; see
  `standards/PROVENANCE.md` for the citation and DOI.
- ITEEA STEL (2020): copyrighted; only standard/practice/context names are cited; benchmark text
  not redistributed.
- KDE CTE Engineering Technology standards matrix: public KDE document; snapshotted.

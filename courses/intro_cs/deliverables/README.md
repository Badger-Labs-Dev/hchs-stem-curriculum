# Introduction to Computer Science — Units 0 and 1 Full Packets

**Version:** v0.1 (2026-12-16) — teacher-ready draft for teacher and principal review; not a finalized syllabus.
**Course:** Introduction to Computer Science (working title), full-year elective, grades 11-12, no AP, no prior computer science assumed.
**School:** Holy Cross District High School, Latonia (Covington), Kentucky; Diocese of Covington.

This package contains the full teacher and student materials for:

- **Unit 0 (2 weeks):** Launch — Computational Thinking, Design & Digital Citizenship
- **Unit 1 (6 weeks):** Algorithms & Programming Foundations in Python

Every unit includes period-level lesson plans, student readings and handouts, labs/activities, worked examples, tiered Support/Core/Extension versions, reading and math scaffolds, accessible/offline fallbacks, assessments with answer keys and rubrics, and teacher notes. The proposed traceability update and actual Python verification results are included.

**Path convention:** Paths containing `/` are relative to this README's folder (the workspace root). Bare filenames inside a unit packet refer to a companion file in that same unit folder. Code filenames without a folder are in `verified_code/unit1/` (or `verified_code/unit0/` for Unit 0).

---

## 1. Confirmed constraints and working defaults

### Confirmed

- Holy Cross District High School is a private Catholic high school in the Diocese of Covington, Latonia (Covington), Kentucky.
- Both courses are full-year electives for juniors and seniors (grades 11-12); neither is AP.
- No prior computer science experience is assumed.
- The Diocese of Covington does not adopt Common Core and leaves curriculum decisions to the certified teacher and principal; Kentucky standards are used as external benchmarks, not state mandates.
- The school has an Academic Enhancement Program and a tiered curriculum context; UDL, privacy, and accommodation practices are built into these packets.

### Working defaults to confirm (not silently assumed)

| Item | Working default in v0.1 | Question for teacher/principal |
|---|---|---|
| Credit value and elective category | 1.0 full-year general elective | Confirm credit value and whether the course is general, technology/business, science, or math |
| Schedule and calendar | 36 weeks, 5 meetings/week, 45-50 minute periods | Confirm period length, schedule slot, block schedule, and calendar interruptions |
| Device and software policy | Python 3.11+ preferred (verified on 3.13.5), IDLE or school-approved local editor; no paid platform or student account | Confirm OS, Python installation, approved editor/browser Python, and device availability |
| Home internet and accounts | None required; every device activity has a paper/offline fallback | Confirm school policy for any optional digital tool |
| Assessment policy | Suggested weights and retake/revision options are labeled as drafts | Confirm grading weights, retake policy, mastery reporting, and late-work rules |
| AUP and AI policy | School AUP and AI policy control; no student AI account is required or assumed | Confirm student AI-use rules, disclosure, and citation expectations |
| Accessibility and AT | WCAG 2.1 AA target for teacher-created digital materials; read-aloud, large print, keyboard-only, and paper options | Confirm school-specific assistive technology and accommodation workflow |
| Official titles and status | Working titles only; alignment only; no AP, PLTW, CTE approval, or dual-credit claim | Confirm official titles and any future approval path before publishing |
| Service linkage | Optional extension only | Principal approval required before promising service hours |

---

## 2. Packet index

### Shared supports

| File | Contents |
|---|---|
| `units/shared/accessibility_udl_and_scaffolds.md` | UDL planning table, Support/Core/Extension model, reading/vocabulary/math scaffolds, sentence frames, accessibility commitments, IEP/504 privacy rules, assessment access, inclusive grouping, AI/academic-integrity norms, low-cost materials kit, and preflight QA checklist |

### Unit 0 — Launch: Computational Thinking, Design & Digital Citizenship (2 weeks)

| File | Contents |
|---|---|
| `units/unit0/01_unit0_overview_and_teacher_notes.md` | Unit purpose, standards alignment, 10-day pacing calendar, guardrails, common misconceptions, prep checklist, materials/budget, assessment plan, safety/privacy/ethics, offline summary, and review flags |
| `units/unit0/02_unit0_lesson_plans.md` | Period-level plans for Days 1-10 with objectives, opening, direct instruction, guided practice, independent/team work, closure, checks for understanding, differentiation, teacher notes, and offline fallbacks |
| `units/unit0/03_unit0_student_handouts.md` | Student readings, "My CS Connection" goal card, computational thinking and flowchart guides, Everyday Algorithm Mini-Design guide, digital citizenship scenarios, AI literacy reading, glossary, and self-assessment |
| `units/unit0/04_unit0_assessments_and_answer_keys.md` | Daily checks and answer notes, Everyday Algorithm Mini-Design rubric and exemplars, 30-point Unit 0 Quiz, answer key and scoring guide, Support/Extension quiz versions, and retake guidance |
| `units/unit0/05_unit0_offline_fallback_kit.md` | Paper/offline asset kit and fallback map for every Unit 0 activity, including flowchart symbols, command cards, scenario cards, timeline cards, and paper IPO trace cards |

**Unit 0 priority anchors assessed:** [`H-AP-02`](../../../standards/standards_reference.md#std-h-ap-02), [`H-IC-02`](../../../standards/standards_reference.md#std-h-ic-02), [`HS-ALG-IM-09`](../../../standards/standards_reference.md#std-hs-alg-im-09), [`HS-SOC-CE-46`](../../../standards/standards_reference.md#std-hs-soc-ce-46).
**Unit 0 exposure anchors:** [`H-AP-07`](../../../standards/standards_reference.md#std-h-ap-07), [`H-CS-01`](../../../standards/standards_reference.md#std-h-cs-01), [`H-IC-03`](../../../standards/standards_reference.md#std-h-ic-03), [`HS-SOC-HI-38`](../../../standards/standards_reference.md#std-hs-soc-hi-38).

### Unit 1 — Algorithms & Programming Foundations in Python (6 weeks)

| File | Contents |
|---|---|
| `units/unit1/01_unit1_overview_and_teacher_notes.md` | Unit purpose, standards alignment, scope-alignment flag, outcomes, 30-day pacing calendar, guardrails, common misconceptions, prep checklist, materials/budget, assessment plan, safety/privacy/ethics, offline summary, and review flags |
| `units/unit1/02_unit1_lesson_plans_weeks1-3.md` | Period-level plans for Days 1-15 with objectives, opening, direct instruction, guided practice, independent/team work, closure, checks for understanding, differentiation, teacher notes, and offline fallbacks |
| `units/unit1/03_unit1_lesson_plans_weeks4-6.md` | Period-level plans for Days 16-30, including decomposition, code-reading stations, labs, practicals, project sprints, showcase, and portfolio |
| `units/unit1/04_unit1_student_handouts_weeks1-3.md` | Student readings and worked examples for variables, input/output, expressions, strings, Booleans, conditionals, loops, trace tables, debugging, Labs 1-3, glossary, and self-assessment |
| `units/unit1/05_unit1_student_handouts_weeks4-6.md` | Decomposition, light-touch lists, built-in functions, random/probability simulation, code-reading stations, project planning, peer feedback, and walkthrough guides |
| `units/unit1/06_unit1_assessments_and_answer_keys.md` | Weekly checks, Labs 1-3 rubrics and sample solutions, Mid-Unit Practical (40 points), Unit 1 Final Practical (40 points), full answer keys and scoring guides, debugging log template/rubric, and Support/Extension versions |
| `units/unit1/07_unit1_project_guide.md` | Interactive Tool project brief, constraints, milestones, deliverables, 100-point rubric tied to priority anchors, exemplars, tiers, test-table template, and teacher notes |
| `units/unit1/08_unit1_offline_fallback_kit.md` | Paper/offline assets and fallback map for every device activity, including printed code cards, human-computer simulation, trace tables, bug cards, paper tests, and paper project prototype |

**Unit 1 priority anchors assessed:** [`H-AP-05`](../../../standards/standards_reference.md#std-h-ap-05), [`H-AP-14`](../../../standards/standards_reference.md#std-h-ap-14), [`H-AP-23`](../../../standards/standards_reference.md#std-h-ap-23), [`H-CS-03`](../../../standards/standards_reference.md#std-h-cs-03), [`HS-ALG-PS-01`](../../../standards/standards_reference.md#std-hs-alg-ps-01), [`HS-ALG-PS-02`](../../../standards/standards_reference.md#std-hs-alg-ps-02), [`HS-ALG-PS-03`](../../../standards/standards_reference.md#std-hs-alg-ps-03), [`HS-PRO-RD-17`](../../../standards/standards_reference.md#std-hs-pro-rd-17), [`HS-PRO-TR-19`](../../../standards/standards_reference.md#std-hs-pro-tr-19).
**Unit 1 exposure anchors:** [`H-AP-06`](../../../standards/standards_reference.md#std-h-ap-06), [`H-AP-13`](../../../standards/standards_reference.md#std-h-ap-13).
**Preview only in Unit 1:** [`HS-PRO-VD-16`](../../../standards/standards_reference.md#std-hs-pro-vd-16) (mastery remains in Unit 3).

### Traceability, verification, and Python code

| Path | Contents |
|---|---|
| `traceability/standards_traceability_v0.2_proposed.csv` | Proposed update to the 97-row v0.1 traceability matrix. All original codes, statements, roles, and unit mappings are preserved; evidence/status/notes are added for 19 U0/U1 mapped standards plus a Unit 1 preview note for [`HS-PRO-VD-16`](../../../standards/standards_reference.md#std-hs-pro-vd-16) |
| `verification/verify_code.py` | Reproducible verification harness: runs every mapped Python case, checks standards against the reference anchor files, audits Markdown tables and internal file references, and writes the JSON results and Markdown report |
| `verification/verification_report.md` | Human-readable verification report with environment details, source fingerprints, file-by-file results, standards checks, document QA, manual QA, and open items |
| `verification/verification_results.json` | Full machine-readable results and captured outputs for all 78 Python cases |
| `verified_code/unit0/` | 2 Python 3 files for the optional Unit 0 preview |
| `verified_code/unit1/` | 48 Python 3 files: 46 runnable examples/answer keys/sample solutions plus 2 intentionally broken debugging stimuli |

---

## 3. Standards snapshot and scope decision

The v0.1 course artifacts and anchor pack are the source of truth and were not overwritten. The proposed v0.2 CSV keeps all 97 v0.1 rows and adds evidence only in the `evidence`, `status`, and `notes` columns.

- **Priority statements (13):** checked word-for-word against `standards/cs_anchor_pack.md` (KAS CS 2018 and CSTA 2026 priority anchor tables).
- **Exposure statements (6):** checked word-for-word against the v0.1 `standards_traceability.csv`, because the anchor pack contains priority anchor tables only. The report records this distinction.
- **All standard codes cited in `units/`:** verified to exist in the v0.1 traceability CSV; no invented codes.
- **Proposed statuses:** `drafted_for_review` for priority anchors with drafted mastery evidence; `addressed_draft` for exposure anchors; `preview_only` for [`HS-PRO-VD-16`](../../../standards/standards_reference.md#std-hs-pro-vd-16) in Unit 1.

**Scope decision requiring teacher sign-off (Unit 1, Section 2.4):** The v0.1 scope maps [`HS-ALG-PS-01`](../../../standards/standards_reference.md#std-hs-alg-ps-01), [`HS-ALG-PS-02`](../../../standards/standards_reference.md#std-hs-alg-ps-02), and [`HS-PRO-RD-17`](../../../standards/standards_reference.md#std-hs-pro-rd-17) to Unit 1, while also placing user-defined functions/procedures in Unit 2 and richer data structures in Unit 3. The v0.1 Unit 1 packet handles these anchors at an **initial foundational level**:

- [`HS-ALG-PS-01`](../../../standards/standards_reference.md#std-hs-alg-ps-01): scalar variables plus a light-touch introduction to lists (literal, indexing, `len`, `append`, iteration); deeper data structures in Unit 3.
- [`HS-ALG-PS-02`](../../../standards/standards_reference.md#std-hs-alg-ps-02): control-structure choices (conditionals, `for`, `while`) and named sub-steps in pseudocode; user-defined functions with parameters/returns in Unit 2; no `def` functions required in Unit 1.
- [`HS-PRO-RD-17`](../../../standards/standards_reference.md#std-hs-pro-rd-17): analyzing built-in function calls, variables, strings, and light-touch lists; user-defined function parameters/returns deepen in Unit 2.

The proposed traceability notes flag this decision explicitly rather than claiming full mastery before it is taught.

---

## 4. Verification performed

Actual verification was run on 2026-12-16 with Python 3.13.5. Full details and real captured outputs are in `verification/verification_report.md` and `verification/verification_results.json`.

| Check | Result |
|---|---|
| Python files executed | 50 files (2 Unit 0 + 48 Unit 1), 78 deterministic cases: **78 passed, 0 failed** |
| Intentionally broken examples | `u1_bug_hunt_buggy.py` confirmed to raise `SyntaxError: expected ':'`; `u1_quiz2_part_c_buggy.py` confirmed to print correctly for valid input but time out on invalid input because it never re-reads input |
| Priority standard wording | 13/13 exact matches to `cs_anchor_pack.md` |
| Exposure standard wording | 6/6 exact matches to the v0.1 traceability CSV |
| Traceability preservation | 97/97 v0.1 rows preserved; immutable fields unchanged |
| Lesson-plan structure | 40 periods checked: all required segments present; all 40 within 45-50 minutes |
| Markdown tables | 160 tables checked, 0 formatting errors |
| Internal file references | 268 resolved, 0 missing; 7 recognized source labels |
| Unfinished-token scan | 0 draft-marker matches |
| Documented Python errors | `SyntaxError`, `TypeError`, `ValueError`, `NameError`, and `ZeroDivisionError` messages checked by actual execution |

The verification report also records source SHA-256 fingerprints for the anchor pack and v0.1 traceability CSV.

---

## 5. What is complete vs. what still needs review

### Complete in this delivery (v0.1)

- Unit 0 overview, 10 period-level lesson plans, student handouts/readings, Everyday Algorithm Mini-Design + rubric, 30-point quiz + answer key, offline paper kit, glossary, and self-assessment.
- Unit 1 overview, 30 period-level lesson plans, student handouts/readings, worked examples and trace tables, Labs 1-3 with sample solutions and rubrics, Mid-Unit Practical and Final Practical with answer keys, Interactive Tool project guide and 100-point rubric, debugging log template/rubric, offline paper kit, glossary, and self-assessment.
- Shared UDL/accessibility and scaffolds guide.
- Support/Core/Extension versions and reading/math scaffolds throughout.
- Offline/paper fallback for every device activity.
- Proposed v0.2 traceability evidence rows and actual Python/standards verification.
- All student-facing materials are original; no paid platform, required student account, or required home internet is assumed.

### Still needs teacher/principal review or confirmation

1. Credit value, elective category, official course titles, and department ownership.
2. Schedule slot, period length, school calendar, and any block-schedule adaptation.
3. Device OS, device availability, Python 3 installation/version, approved editor, and whether optional Python previews are offered.
4. Unit 1 scope interpretation for [`HS-ALG-PS-01`](../../../standards/standards_reference.md#std-hs-alg-ps-01), [`HS-ALG-PS-02`](../../../standards/standards_reference.md#std-hs-alg-ps-02), and [`HS-PRO-RD-17`](../../../standards/standards_reference.md#std-hs-pro-rd-17) (initial mastery in U1; deeper mastery in U2-3).
5. Grading weights, retake/revision policy, mastery reporting, and late-work rules.
6. School AUP, AI-use policy, student disclosure/citation rules, and whether AI-generated code is previewed in Unit 1 or deferred to Unit 2.
7. School-specific assistive technology, large-print/translation workflow, and confidentiality process for IEP/504 accommodations.
8. Any locally specific examples or statistics added later; no local statistics are asserted in this draft.
9. KDE's reported December 2026 KAS CS update and KAS Technology 2026 regulatory status should be re-checked before final syllabus publication.
10. Optional service-learning linkage requires principal approval before promising service hours.

---

## 6. Suggested teacher quick start

1. Read `units/unit0/01_unit0_overview_and_teacher_notes.md` and `units/shared/accessibility_udl_and_scaffolds.md`.
2. Confirm the working defaults that affect planning: device/Python access, period length, grading weights, and school AI/AUP policy.
3. Print the Unit 0 handouts, assessments, and offline kit. Unit 0 can run fully unplugged.
4. For Unit 1, decide whether students will use Python 3 on school devices or the paper fallback kit; run `python3 verification/verify_code.py` if you want to re-check the code locally.
5. Use the project guide and practicals as written or adjust weights to school policy. Record student evidence in the traceability matrix using actual evidence rather than planned activities.
6. Before final publication, resolve the review items in Section 5 and update the version/date/change log.

---

## 7. Sources and licensing

Source versions and URLs were verified 2026-12-16 in the project standards registry and anchor packs.

| Source | Version / date | URL / license |
|---|---|---|
| Kentucky Academic Standards for Computer Science (KAS CS) | October 2018, v1.2 | https://www.education.ky.gov/curriculum/standards/kyacadstand/Documents/Kentucky_Academic_Standards_Computer_Science.pdf — public KDE document; used as an external benchmark |
| 2026 CSTA PK-12 Computer Science Standards, High School Foundational | 2026; DOI 10.1145/3820482 | https://csteachers.org/pk12standards/ — CC BY-NC-SA 4.0; attribute, noncommercial, share-alike for adaptations |
| Kentucky Academic Standards for Mathematics | Adopted 2019 | https://www.education.ky.gov/curriculum/standards/kyacadstand/Documents/Kentucky_Academic_Standards_Mathematics.pdf — supporting anchors |
| Kentucky Academic Standards for Technology | 2019; 2026 revision in regulatory process | https://www.education.ky.gov/curriculum/standards/kyacadstand/Documents/KAS_Technology.pdf — supporting context; not a KAS CS code |
| AI4K12 Five Big Ideas in AI | Current | https://ai4k12.org/ — supporting AI literacy context |
| Diocese of Covington curriculum policy | Retrieved 2026-12-16 | https://covdio.org/schools/curriculum |
| Holy Cross District High School academic structure | Retrieved 2026-12-16 | https://hchscov.com/academics/academic-structure |
| Holy Cross District High School curriculum guide | 2026 upload | https://hchscov.com/wp-content/uploads/2026/03/holy-cross-district-high-school-curriculum-guide.pdf |

**Watch items:** KDE reported a KAS CS update for December 2026; KAS Technology 2026 is in regulatory process. Re-check before printing a final syllabus. Do not claim AP, PLTW, CTE program approval, or dual-credit status without explicit approval.

---

## 8. Version log

- **v0.1 (2026-12-16):** Initial delivery of Introduction to Computer Science Unit 0 and Unit 1 full packets, shared accessibility/UDL scaffolds, proposed v0.2 traceability evidence rows, verified Python 3 code, and verification report. Prepared for teacher and principal review.

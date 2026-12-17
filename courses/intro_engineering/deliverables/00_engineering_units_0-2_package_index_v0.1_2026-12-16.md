# Introduction to Engineering — Units 0–2 Package Index

**Version:** v0.1  
**Date:** 2026-12-16  
**Prepared by:** Hypatia, STEM Curriculum Specialist (Paperclip agent)  
**Audience:** Certified teacher; principal/facilities reviewer  
**Status:** Complete draft package for teacher/principal review; not yet reviewed, field-tested, or approved.

---

## 1. Purpose and package status

This index organizes the v0.1 teacher-ready packets for the first three units of **Introduction to Engineering** at Holy Cross District High School (Diocese of Covington, Kentucky):

- **Unit 0 (2 weeks):** Launch—Safety, Lab Culture & What Engineering Is
- **Unit 1 (2 weeks):** STEM in Society, Engineering Disciplines, Ethics & Teams
- **Unit 2 (4 weeks):** Engineering Design Process & Project Management (Design Challenge 1)

The package is a complete draft for review. It has been checked for standards alignment, arithmetic, quiz keys, source access, low-cost/equipment-free feasibility, accessibility/UDL, privacy, copyright, safety, and non-claim language. It has **not** been classroom-tested or approved by the teacher, principal, Diocese, or a CTE partner. No CTE program approval, PLTW affiliation, AP designation, dual credit, licensure, or university endorsement is claimed.

---

## 2. File inventory

| File | Contents | Primary audience |
|---|---|---|
| `00_engineering_units_0-2_package_index_v0.1_2026-12-16.md` | This index: inventory, confirmed constraints/defaults, open questions, review sequence | Teacher; principal; project lead |
| `01_unit_0_teacher_packet_v0.1_2026-12-16.md` | Unit 0 overview, safety gate, 100% quiz key, retake/remediation policy, hand-tool practical rubric/record sheet, ten lesson plans, Room Safety Addendum, UDL, CST, materials, pacing, review notes | Teacher; principal/facilities reviewer |
| `02_unit_0_student_packet_v0.1_2026-12-16.md` | Student reading, lab-culture rules, Safety Contract, 25-item Safety Quiz, Hand-Tool Practical self-check, notebook setup, CST reflection | Students |
| `03_unit_1_teacher_packet_v0.1_2026-12-16.md` | Unit 1 overview, ten lesson plans, discipline/career jigsaw, verified 15-occupation BLS table, source-evaluation guide, NSPE ethics process, Challenger/Hyatt case briefs, Mini-Brief rubric, team-charter guide, quiz key, UDL, CST, source list | Teacher; principal reviewer |
| `04_unit_1_student_packet_v0.1_2026-12-16.md` | Student readings, role comparison, 15-occupation career table, source checklist, NSPE canons, documented cases, CST reading/reflection, Mini-Brief templates, team charter, glossary, 20-item quiz | Students |
| `05_unit_2_teacher_packet_v0.1_2026-12-16.md` | Full Design Challenge 1 teacher guide (scenario, criteria/constraints, tiering, materials store/budget, safety, test protocol, worked example, design review, portfolio), 100-point rubric, 20 lesson plans, WBS/Gantt/roles/risk tools, quiz key, UDL, CST, fallbacks, source notes | Teacher; principal/facilities reviewer |
| `06_unit_2_student_packet_v0.1_2026-12-16.md` | Student DC1 packet: problem brief, criteria/constraints, concept sketches, decision matrix, materials request, test plan, data tables, iteration, technical memo, design-review forms, portfolio checklist, formula/reference sheet, 20-item quiz | Students |
| `07_engineering_units_0-2_materials_sources_qa_appendix_v0.1_2026-12-16.md` | Consolidated budgets/materials, equipment-free fallbacks, UDL/accessibility/privacy/copyright/safety/CST summary, source-verification log, real QA audit results, limitations, review checklist | Teacher; principal; accreditation-file reviewer |
| `08_engineering_standards_traceability_units_0-2_v0.2_2026-12-16.csv` | Updated 148-row traceability matrix preserving original codes/statements/order; U0–U2 evidence/status populated; conditional indicators retained | Curriculum lead; principal; accreditation file |
| `qa_audit_units_0-2.py` | Reproducible Python standard-library audit for anchor wording, codes, quizzes, arithmetic, BLS table, traceability, non-claims, PII, UDL/tiering/privacy, and version controls | QA reviewer; curriculum lead |
| `build_traceability_v0.2.py` | Reproducible script that builds the v0.2 traceability CSV from the project source matrix and records evidence/status updates | Curriculum lead; QA reviewer |

The workspace root also contains the reference anchor packs and v0.1 course artifacts supplied by the project; those source files were not modified.

---

## 3. Confirmed constraints and planning defaults

### Confirmed constraints (do not reopen without operator direction)

| Item | Confirmed constraint |
|---|---|
| State and school | Kentucky; Holy Cross District High School, Latonia (Covington), Diocese of Covington |
| Course type | Full-year elective; no AP designation for these courses |
| Grade levels | Juniors and seniors (grades 11–12) |
| Courses | Introduction to Computer Science and Introduction to Engineering (working titles) |
| Prior experience | No prior engineering or CAD experience assumed for Introduction to Engineering |
| Budget/equipment reality | Low-cost, classroom-safe core required; no assumption of shop access, power tools, 3D printer, robotics kits, paid CAD, 1:1 devices, or home internet |
| Standards posture | Kentucky standards and the KDE CTE Engineering Technology matrix are benchmarks; Diocese does not adopt Common Core and teacher/principal decide curriculum; no religion standards added silently |
| Course-status claims | No CTE approval, PLTW affiliation, AP designation, or dual credit may be claimed |

### Planning defaults used in the packets

| Unconfirmed item | Default used | Question for teacher/principal |
|---|---|---|
| Credit value and elective category | 1.0 full-year elective credit; general elective for planning | What credit value and elective category will appear on the transcript? |
| Schedule and calendar | 36-week year; 5 meetings/week; 45–50 minute periods; Unit 0 = 10 periods, Unit 1 = 10 periods, Unit 2 = 20 periods | What is the actual schedule, period length, and school calendar? |
| Class size/teams | Unit 2 assumes teams of 3–4 and about 5–6 teams per class (planning context ~19 students/class) | What is actual enrollment and team count? Adjust design-review scheduling if more than 6 teams. |
| Device/internet/software policy | No device, account, or home-internet requirement; paper is primary; optional spreadsheets/approved devices only | What device, printing, CAD, and software policy applies? |
| Room safety facilities | Teacher verifies exits, extinguisher types/locations, eyewash/wash access, first aid, SDS access, and emergency plan in the local Room Safety Addendum before Lesson 0.2 | Which room will be used, and what are its verified safety features? |
| Approved hand tools and PPE | Scissors, metric/customary rulers, tape/glue; other hand tools and ANSI-rated eye protection only after school approval and inventory | Which hand tools and PPE are approved, inspected, stored, and supervised? Are parent signatures required? |
| Consumables and equipment budget | Unit 0 core uses ordinary classroom supplies; Unit 1 printing under ~$25/class if projected/shared; Unit 2 token budget ≤$4/team, typical $1.25–$2.00/team, ~$10–$16 for 8 teams; optional scale ~$15–$25 | What is the approved budget, and what supplies are already in stock? |
| Engineering equipment-dependent indicators | [1.3.2](../../../standards/standards_reference.md#std-1-3-2)–[1.3.4](../../../standards/standards_reference.md#std-1-3-4) remain conditional and are **not promised**; no shop, power tools, 3D printer, or kits | Will any equipment-dependent indicators be added after principal/facilities approval? |
| Teacher assignment and prep | One certified teacher can run the core with ordinary classroom materials; teacher prepares materials store, sample bridge, test rig, and load sets | Who teaches, what prior CAD/engineering experience exists, and how much prep time is allocated? |
| AI/acceptable-use policy | No AI use required; any student AI use follows school policy and disclosure | What is the school AI and acceptable-use policy? |
| Official titles and CTE/dual-credit status | Working titles used; no CTE pathway, PLTW, AP, or dual-credit status claimed | Will the school pursue any official title, pathway, or dual-credit arrangement separately? |

---

## 4. Unit sequence at a glance

| Unit | Weeks / periods | Essential question | Main evidence and gate | Priority CTE indicators assessed |
|---|---|---|---|---|
| **Unit 0** — Launch: Safety, Lab Culture & What Engineering Is | 2 weeks / 10 periods | How do engineers work safely and responsibly, and what makes engineering a distinct way of solving problems? | Safety Contract; Safety Quiz at 100%; Hand-Tool Practical; notebook setup; exit tickets | [1.1.1](../../../standards/standards_reference.md#std-1-1-1), [1.1.2](../../../standards/standards_reference.md#std-1-1-2), [1.1.3](../../../standards/standards_reference.md#std-1-1-3), [1.1.4](../../../standards/standards_reference.md#std-1-1-4), [1.1.5](../../../standards/standards_reference.md#std-1-1-5), [1.1.9](../../../standards/standards_reference.md#std-1-1-9), [1.1.15](../../../standards/standards_reference.md#std-1-1-15), [1.1.17](../../../standards/standards_reference.md#std-1-1-17), [1.1.18](../../../standards/standards_reference.md#std-1-1-18), [1.2.1](../../../standards/standards_reference.md#std-1-2-1), [1.2.2](../../../standards/standards_reference.md#std-1-2-2), [1.2.4](../../../standards/standards_reference.md#std-1-2-4) (12) |
| **Unit 1** — STEM in Society, Engineering Disciplines, Ethics & Teams | 2 weeks / 10 periods | How do engineering decisions shape people and communities, and what does ethics require of engineers? | Engineering & Ethics Mini-Brief; team charter/peer feedback; source/citation check; Unit 1 Quiz | [2.1.1](../../../standards/standards_reference.md#std-2-1-1), [2.2.2](../../../standards/standards_reference.md#std-2-2-2), [2.2.3](../../../standards/standards_reference.md#std-2-2-3), [2.3.4](../../../standards/standards_reference.md#std-2-3-4) (4) |
| **Unit 2** — Engineering Design Process & Project Management (DC1) | 4 weeks / 20 periods | How do engineers turn an ill-defined need into a tested solution, and how do they manage the work? | Design Challenge 1 Portfolio; Design Review; Unit 2 Quiz; individual reflection/CST reflection; role log/peer assessment | [3.1.1](../../../standards/standards_reference.md#std-3-1-1), [3.1.2](../../../standards/standards_reference.md#std-3-1-2), [3.1.4](../../../standards/standards_reference.md#std-3-1-4), [3.1.5](../../../standards/standards_reference.md#std-3-1-5), [3.1.7](../../../standards/standards_reference.md#std-3-1-7), [3.1.9](../../../standards/standards_reference.md#std-3-1-9), [3.1.12](../../../standards/standards_reference.md#std-3-1-12), [3.1.13](../../../standards/standards_reference.md#std-3-1-13), [3.2.3](../../../standards/standards_reference.md#std-3-2-3), [3.2.7](../../../standards/standards_reference.md#std-3-2-7), [3.2.8](../../../standards/standards_reference.md#std-3-2-8), [3.2.9](../../../standards/standards_reference.md#std-3-2-9), [3.2.11](../../../standards/standards_reference.md#std-3-2-11), [3.2.13](../../../standards/standards_reference.md#std-3-2-13), [3.2.14](../../../standards/standards_reference.md#std-3-2-14) (15) |
| **Total** | **8 weeks / 40 periods** | — | — | **31 priority CTE indicators assessed across Units 0–2** |

**Design Challenge 1:** Teams build and test a low-cost **Courtyard Footbridge Model** spanning **25.0 cm**, with loads capped at **300 g** (Support target 100 g; Core 200 g; Extension 300 g). It is a model only—never represented as safe for people or vehicles. Teams complete problem framing, concept sketches, a weighted decision matrix, a test plan, two test rounds, data analysis, iteration, a technical memo, design review, portfolio, and CST reflection.

---

## 5. Assessment and safety gate quick map

| Assessment | Unit | Purpose / rule |
|---|---|---|
| Safety Contract | Unit 0 | Signed acknowledgment of lab rules; parent/guardian copy if school requires |
| Safety Quiz | Unit 0 | 25 items; **pass = 25/25 (100%)**; unlimited retakes after reteaching, no academic penalty |
| Hand-Tool Practical | Unit 0 | Teacher-observed stations; **no safety-critical item below level 3**; retake/recheck after reteaching; safety gate for tool use |
| Engineering Notebook | Unit 0 (ongoing) | Dated entries, units, sketches, corrections, evidence |
| Engineering & Ethics Mini-Brief | Unit 1 | Career profile plus documented-case ethics analysis using NSPE canons and a CST theme; at least two cited sources |
| Team Charter / Peer Feedback | Unit 1 | Roles, norms, decision/conflict plan, Safety Stop; reused in Unit 2 |
| Design Challenge 1 Portfolio and Design Review | Unit 2 | 100-point rubric; criteria/constraints, sketches, decision matrix, test plan, data, iteration, memo, design review, defense, reflection |
| Unit Quizzes | Units 1–2 | Unit 1: 20 items (18 multiple choice + 2 short answer), 100 points; Unit 2: 20 items (18 multiple choice + 2 short answer), 100 points |

**Gate rule:** No student uses tools or equipment until the Unit 0 contract, 100% safety quiz, hand-tool practical, and teacher permission are complete. The teacher completes the local Room Safety Addendum before the safety tour. Students may continue paper-based learning during remediation.

---

## 6. Materials and budget at a glance

- **Unit 0:** Paper/cardstock scraps, student-safe scissors, rulers, pencils/erasers, tape/glue, and a notebook or folded booklet. No specialized equipment purchase required. Optional hand tools/PPE/prop extinguisher only after school approval; power tools, 3D printer, and kits are **not promised**.
- **Unit 1:** Printed/shared student packet and teacher source pack, chart paper/notebook pages, optional index cards, timer, and optional calculators. Printing/paper estimate is **well under $25/class** if projected/shared. No textbooks, licenses, kits, accounts, or home internet.
- **Unit 2:** Materials store with cardstock, index cards, craft sticks, straws, tape, string, paper clips, and glue; reusable scissors/rulers; teacher-provided supports, catch tray, cup, and load sets. Token budget **≤$4.00/team**; typical use **$1.25–$2.00/team**; approximately **$10–$16 for 8 teams**. Optional scale **$15–$25** one-time; optional printed packets/posters **$10–$20**. No family/student purchase required.
- **Low-tech fallback:** Every core task has a paper or classroom-material version. No equipment-dependent step is required to meet the priority indicators assessed in Units 0–2.

Detailed lists, optional items, and safety cautions are in each packet and in `07_engineering_units_0-2_materials_sources_qa_appendix_v0.1_2026-12-16.md`.

---

## 7. Standards and QA snapshot

- **Primary benchmark:** KDE CTE Engineering Technology Engineering I indicators (140 total; 62 priority anchors in the course pack). Units 0–2 assess **31 priority indicators**: 12 in Unit 0, 4 in Unit 1, and 15 in Unit 2. Exact statements in each teacher packet Appendix A were matched to `engineering_anchor_pack.md`.
- **Supporting lenses:** KAS Science HS-ETS1-1..3, SEPs, and CCCs; KAS Mathematics MP.1–MP.8 and KY.HS.N.4–N.6; KAS Technology; ITEEA STEL standard/practice/context names only (no benchmark text reproduced). All cited supporting codes were checked against `supporting_anchors.md`.
- **Traceability:** `08_engineering_standards_traceability_units_0-2_v0.2_2026-12-16.csv` preserves all **148** original rows, code order, and exact statement text. All **62** priority CTE codes remain present; U0/U1/U2 evidence and status are populated; HS-ETS1-3 units are `U2;U5;U6;U8`; all **8** conditional CTE rows remain flagged conditional/not promised.
- **Verified in packets:** 25-item Unit 0 safety quiz (all A–D, all keyed); 20-item Unit 1 quiz (18 A–D + 2 open, all A–D keyed); 20-item Unit 2 quiz (18 A–D + 2 open, all A–D keyed); rebalanced answer positions across A–D.
- **Arithmetic checked:** Unit 0 conversion; Unit 1 BLS median differences/ratio; Unit 2 weighted scores, load-to-mass ratios, means/ranges, percent changes, unit conversions, worked example, Team A data, $1.70/32.4 g materials example, and 82/100 rubric example all matched independent calculations.
- **BLS data checked:** All 15 occupations in both Unit 1 packets matched education, May 2025 median wage, 2025–35 projected growth, and annual openings.
- **Reproducible audit:** `python3 qa_audit_units_0-2.py` reports **458 checks run, 0 failures** on 2026-12-16. The script and full results are documented in the QA appendix.
- **Source-access caveat:** Cited official pages mostly returned HTTP 200 directly; BLS, OSHA, and USCCB returned HTTP 403 to direct automated requests and were inspected via the read-only `r.jina.ai` text mirror with HTTP 200. Recheck live official pages before classroom use. The project registry's Diocese curriculum URL returned HTTP 404 at final check; the packets do not cite that URL or claim diocesan curriculum approval.

---

## 8. What is complete vs. what still needs review

### Complete in this v0.1 package

- Six full teacher/student packets for Units 0–2, including unit overviews, period-level lesson plans, readings, handouts/forms, worked examples, assessments, rubrics, answer keys, teacher notes, pacing guardrails, equipment-free fallbacks, tiered Support/Core/Extension, UDL/accessibility, CST reflections, and non-claim/source notes.
- Unit 0 safety contract, 25-item 100% quiz and key, retake/remediation policy, hand-tool practical rubric and record sheet, and local Room Safety Addendum template.
- Unit 1 verified career/discipline materials, NSPE ethics process, documented Challenger and Hyatt Regency case briefs, Mini-Brief rubric/guidance, team charter, and quiz key.
- Unit 2 full Design Challenge 1 packet: criteria/constraints, concept sketches, decision matrix, prototype/test plan, data/iteration, design review, technical memo, portfolio, 100-point rubric, teacher notes, quiz key, and project-management tools.
- Updated 148-row traceability matrix and reproducible audit/build scripts.
- Consolidated materials/source/QA appendix and this package index.

### Still requires teacher/principal review or local verification

- Confirm official course title, credit value/category, schedule, period length, class size/team count, and grading weights.
- Complete the local Room Safety Addendum and verify actual exits, extinguisher types/locations, eyewash/wash access, first aid, SDS access, and emergency plan.
- Confirm approved hand tools, PPE inventory/condition, supervision, storage, and whether parent/guardian signatures are required.
- Confirm consumables budget, local prices, materials-store stock, test-rig/load-set method, and optional scale availability.
- Confirm device/printing/software/CAD policy, home-internet expectations, AI/acceptable-use policy, and academic-integrity language.
- Review source citations and recheck live BLS/OSHA/USCCB/KYSTATS pages near the start of the school year; confirm the current diocesan curriculum page if needed for the accreditation file.
- Review case sensitivities and any local career speakers/employer examples with the principal; no endorsement is implied.
- Implement IEP/504 accommodations privately; plan accessible materials and alternatives (large print, read-aloud, scribe, oral defense, adapted tools).
- Decide separately whether any CTE pathway, dual-credit, AP, PLTW, or equipment-dependent activity will be pursued; none is claimed or promised in this package.
- Classroom field-test the timing, sample bridge, test rig, and unit assessments; revise in a later version rather than overwriting this v0.1 draft.

---

## 9. Suggested review sequence

1. **Principal/facilities review:** confirm course status/non-claims, room safety, approved tools/PPE, budget, schedule, and whether any equipment-dependent option is being considered.
2. **Teacher content review:** read the three teacher packets alongside the student packets; check reading level, case selection, grading weights, retake language, and local sensitivities.
3. **Local preparation:** complete the Unit 0 Room Safety Addendum; inventory reusable tools/supplies; build one sample bridge and calibrate the 25.0 cm test rig/load sets; print/share needed pages.
4. **Accessibility planning:** review IEP/504 accommodations privately and prepare large-print templates, reading supports, sentence frames, calculators, and oral/scribe alternatives.
5. **Pre-class verification:** recheck live BLS and other official source pages; confirm source links/printouts; ensure the Unit 0 safety gate is ready before any tool use.
6. **After teaching:** record timing, student work evidence, and changes needed; create v0.2 revision notes without overwriting this reviewed draft.

---

## 10. Source and QA pointers

- Full source URLs, direct/mirror HTTP results, numeric checks, quiz audits, traceability verification, and limitations: `07_engineering_units_0-2_materials_sources_qa_appendix_v0.1_2026-12-16.md`.
- Re-run QA from the package workspace:

```bash
python3 qa_audit_units_0-2.py
```

- Standards evidence and planning notes: `08_engineering_standards_traceability_units_0-2_v0.2_2026-12-16.csv`.
- Course anchor packs and v0.1 artifacts remain in the project reference directory supplied with the task; they were not overwritten.

---

## 11. Version log

- **v0.1 (2026-12-16):** Initial package index for Engineering Units 0–2. Catalogs six teacher/student packets, traceability v0.2, QA appendix, and reproducible scripts; records confirmed constraints, planning defaults, budgets, standards coverage, QA results, non-claims, open review questions, and suggested review sequence. Not yet reviewed, field-tested, or approved.


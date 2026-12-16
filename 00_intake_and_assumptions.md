# Intake, knowns, unknowns, and working assumptions

Last updated: 2026-12-16 (v0.1).

## Confirmed (use these as constraints)

| Item | Value |
|---|---|
| State | Kentucky |
| School | Holy Cross District High School, Latonia (Covington), Kentucky; Diocese of Covington |
| School type | Private Catholic high school |
| Students | Juniors and seniors (grades 11-12) |
| AP | No AP for these courses |
| Course 1 | Computer science ("Introduction to Computer Science" working title) |
| Course 2 | Introduction to engineering ("Introduction to Engineering" working title) |
| Course status | Both are **electives** |
| Length | Both are **full-year** courses |
| Credit value / category | Not confirmed; planning assumes 1.0 elective credit; category (general/technology/science/math) unknown |
| Schedule slot / period length | Unknown; pacing assumes 5 meetings/week, 45-50 min, 36 weeks |
| Device OS / software install policy | Unknown; design avoids assuming installs or paid tools |
| Equipment / lab / budget | Unknown; engineering core is low-cost classroom-safe materials |
| Teacher assignment | Unknown |

## School context from public sources (hchscov.com and its curriculum guide/student handbook;
verify current-year details with the school before using in a syllabus)

- Graduation: 26.5 credits and 100 service hours; 4 English, 4 Religion, 4 Math (Algebra I and
  Geometry required), 3 Social Studies, 3 Science, 1 Fine Art, 1 PE/Health, 6 Electives (0.5
  Personal Finance required). 7 classes per semester. Two credits of foreign language and Algebra II
  are not required to graduate but recommended for college admission.
- Programs: multi-tiered curriculum (Honors College Prep, College Prep, general, AP, Dual Credit);
  Academic Enhancement Program for students with diagnosed learning disabilities; Dual Credit
  partnerships with Thomas More, NKU, Campbellsville, and Xavier; AP courses exist elsewhere in the
  school (not for our two new courses).
- Existing relevant courses: Computer Applications; Intro to Web Design (HTML, grade 10-11);
  Mechanical Drawing/CAD (TurboCAD, 0.5 cr); Architectural Drawing (0.5 cr); Industrial Arts I;
  Personal Finance. Science includes Honors Physics, AP Physics 1, Honors Chemistry, AP Biology,
  etc. No current programming/CS course and no engineering-design course.
- School profile (school website): 337 students; average class size 19; 32.6% free/reduced lunch;
  average ACT 22 (2024); 90% extracurricular participation; 78% of seniors receiving college
  scholarships (2024).
- Accreditation: AdvancED-SACS and Kentucky Non-Public School Commission (per school site; check
  current status).
- Diocese of Covington: publishes curriculum frameworks for its schools; explicitly does not adopt
  Common Core State Standards; the certified teacher and principal decide when/how standards are
  taught and what tools are used (https://covdio.org/schools/curriculum).

## Open questions and how the work handles them

| Open question | Impact if different | Working default in v0.1 |
|---|---|---|
| Credit value (1.0?) | Graduation audit, enrollment, schedule | 1.0 full-year elective; all scope is 36 weeks and can be compressed/extended via buffer |
| Elective category (general/technology/business/science/math) | Transcript, college admissions, department ownership | Treated as general elective; categories discussed in blueprints |
| Schedule slot / period length / calendar | Pacing, lab time, double periods | 5x/week x 45-50 min; each unit includes flexible activities and a buffer; block-schedule adaptation needed if applicable |
| Device OS (Windows/macOS/ChromeOS) and install policy | Python/CAD tool choice | CS: Python 3 preferred, browser fallback; Engineering: existing TurboCAD if permitted; paper-first alternatives |
| Student device availability / home internet | Access and homework design | No required home internet; in-class labs with offline/paper alternatives; no paid platforms |
| Equipment, shop, 3D printer, electronics kits, budget | Which engineering indicators are promised | Core is low-cost classroom-safe; 8 indicators marked conditional; simulation/low-cost Unit 7 fallback |
| Teacher CS/CAD/engineering background | Prep time and scaffolding | Blueprints call for teacher notes, worked examples, and keys; co-planning with CAD teacher |
| Official course titles | Catalog/transcript, PLTW naming risk | Working titles used; avoid "Introduction to Engineering Design" unless PLTW licensed |
| Dual-credit / CTE pathway interest | Credentialing, rigor, enrollment | Not assumed; alignment only; the CTE matrix is a benchmark, not an approved program claim |
| School AI/acceptable-use policy | Student AI rules, tool approval | Draft AI-use section defaults to school approval required; no student accounts without approval |

## Design decisions already made (and why)

1. **Kentucky standards are benchmarks, not mandates** - Diocese of Covington states it does not
   adopt Common Core and leaves curriculum to the teacher/principal; using KAS/CSTA/CTE aligns with
   college readiness and gives an auditable record without misstating legal requirements.
2. **Two primary benchmarks per course** - current state framework plus current national/CTE
   standard (KAS CS 2018 + CSTA 2026; KDE CTE Engineering Technology + KAS Science ETS1/Math/STEL).
   This hedges the pending KAS CS/Technology revisions.
3. **Priority vs supporting standards** - not every standard can be assessed for mastery in a
   first-year course; 24+30 CS anchors and 62 engineering anchors are priority; the rest are
   exposure/support. All priority anchors are mapped in the traceability matrix.
4. **No hidden prerequisites** - CS has no coding prerequisite; Engineering has no CAD prerequisite
   and embeds math support. This matters for juniors/seniors with varied preparation.
5. **Budget and equity guardrails** - no paid software, no required devices/home internet, no
   promised shop equipment; low-cost consumables; accessible materials; UDL/learning-disability
   supports designed in (school has a signature Academic Enhancement Program).
6. **Catholic identity is integrated, not decorative** - ethics/capstone reflection uses Catholic
   Social Teaching themes; optional service linkage to the 100-hour requirement.
7. **Privacy and safety** - no student accounts on unapproved platforms, no real PII in datasets,
   defensive security only, school safety plan for any tools/fabrication.

## What must be confirmed before finalizing the syllabus

Minimum: elective category + credit value; official course titles; schedule slot/period length;
device OS/software-install policy; teacher assignment; engineering equipment/budget and safety
supervision/CAD access; school AI/acceptable-use policy. These are listed in each blueprint's
"Risks and open questions" table and at the top of each anchor pack.

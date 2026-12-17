# Introduction to Computer Science — Unit 0 Teacher Packet
## Launch: Computational Thinking, Design & Digital Citizenship (2 weeks)

**Version:** v0.1 (2026-12-16) — draft for teacher and principal review; not yet a finalized syllabus.
**Course:** Introduction to Computer Science (working title), full-year elective, grades 11-12, no AP, no prior computer science assumed.
**School:** Holy Cross District High School, Latonia (Covington), Kentucky; Diocese of Covington.
**Packet files:**
- `01_unit0_overview_and_teacher_notes.md` (this file)
- `02_unit0_lesson_plans.md` (period-level plans, Days 1-10)
- `03_unit0_student_handouts.md` (student readings, labs, templates)
- `04_unit0_assessments_and_answer_keys.md` (checks, quiz, keys, rubrics)
- `05_unit0_offline_fallback_kit.md` (paper assets and fallback map)
- Shared supports: `units/shared/accessibility_udl_and_scaffolds.md`

---

## 1. Unit at a glance

| Item | Plan |
|---|---|
| Unit title | Launch: Computational Thinking, Design & Digital Citizenship |
| Duration | 2 weeks, 10 class periods (pacing assumes 5 meetings/week, 45-50 minute periods) |
| Essential question | What is computer science, and how do we turn a problem into a plan a computer can follow? |
| Big ideas | Computer science is more than coding; computational thinking (decomposition, pattern recognition, abstraction, algorithm design); precision and ambiguity; human-centered design; minimum viable product (MVP) → feedback → iteration; digital citizenship, privacy, and safety; computing impacts through a Catholic Social Teaching ethics lens; personal goals and careers |
| Major formative task | Everyday Algorithm Mini-Design + peer trace (v1 → feedback → v2 + reflection) |
| Summative checks | Unit 0 Quiz (30 points) and Everyday Algorithm Mini-Design rubric (20 points) |
| Device requirement | None. Unit 0 runs fully unplugged. Day 10 includes an optional Python preview with a paper fallback. |
| Prior knowledge assumed | None. Reading and math scaffolds are built in. |
| Working assumptions to confirm | 45-50 minute periods, 5 meetings/week, general elective / 1.0 credit; confirm schedule, credit category, school AUP/AI policy, and grading weights |

**Why this unit comes first.** Students arrive with uneven ideas about what computer science is and whether they belong in it. Unit 0 builds a shared vocabulary, a studio culture, and a design habit before any code is required. Every activity is low-tech and accessible, so device or network outages do not block learning. The algorithms students design here become the plans they will code in Unit 1.

---

## 2. Standards alignment (exact codes and wording)

Standards are external benchmarks for this private Catholic school; the Diocese of Covington leaves curriculum decisions to the certified teacher and principal. Priority-anchor statements below match `cs_anchor_pack.md` v0.1 (2026-12-16); exposure-anchor statements match the corresponding rows of the v0.1 `standards_traceability.csv`. Footnote markers such as `*` are preserved from the source sets.

### 2.1 Priority anchors assessed in Unit 0

| Code | Set | Exact standard statement | Evidence in this unit |
|---|---|---|---|
| [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02) | KAS CS 2018 | Use a development process in creating a computational artifact that leads to a minimum viable product followed by reflection, analysis, and iteration. | Everyday Algorithm Mini-Design v1 → peer trace → v2 + reflection; Quiz Part C; Day 5 exit ticket |
| [H-IC-02](../../../standards/standards_reference.md#std-h-ic-02) | KAS CS 2018 | Evaluate and assess how computing impacts personal, ethical, social, economic, and cultural practices. | Day 7-9 impact analysis and case study; Unit 0 Quiz Part D; Day 7/9 exit tickets |
| [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09) | CSTA 2026 | Design a computing technology using human-centered design principles. | Mini-Design user profile, problem statement, constraints, accessibility check; Quiz Part B item 4; peer usability trace |
| [HS-SOC-CE-46](../../../standards/standards_reference.md#std-hs-soc-ce-46) | CSTA 2026 | Connect computing knowledge and skills acquired to students’ personal goals and career aspirations. | Day 1 and Day 10 "My CS Connection" goal card; Unit 0 Quiz Part E; portfolio goal |

### 2.2 Exposure / supporting anchors addressed in Unit 0

| Code | Set | Exact standard statement | How it is addressed |
|---|---|---|---|
| [H-AP-07](../../../standards/standards_reference.md#std-h-ap-07) | KAS CS 2018 | Create prototypes that use algorithms to solve computational problems by leveraging prior student knowledge and personal interests. | Classroom Robot v1 (Day 2) and Everyday Algorithm prototype (Days 4-5); students choose tasks connected to their own interests |
| [H-CS-01](../../../standards/standards_reference.md#std-h-cs-01) | KAS CS 2018 | Explain how abstractions hide the underlying implementation details of computing systems embedded in everyday objects. | Day 6 "Everyday Abstractions" diagram and exit ticket; Quiz Part B item 2 |
| [H-IC-03](../../../standards/standards_reference.md#std-h-ic-03) | KAS CS 2018 | Research how computational innovations that have revolutionized aspects of our culture might have evolved from a need to solve a problem. | Day 7 problem → innovation timeline card sort; history trajectory response |
| [HS-SOC-HI-38](../../../standards/standards_reference.md#std-hs-soc-hi-38) | CSTA 2026 | Analyze the historical trajectory of a specific computing technology and how its development is linked to societal and environmental factors. | Day 7 "Technology Trajectory" short response (problem, change over time, societal/environmental factors) |

### 2.3 Supporting anchors (not primary mastery claims)

- **KAS Mathematics (2019):** MP.1 (make sense of problems and persevere in solving them), MP.3 (construct viable arguments and critique the reasoning of others), MP.6 (attend to precision), MP.7 (look for and make use of structure).
- **KAS Technology (2019; 2026 revision in regulatory process):** concept areas Digital Citizen (DC), Computational Thinker (CT), Innovative Designer (ID), Global Collaborator (GC). Cite concept names only; do not treat as KAS CS codes.
- **AI4K12 Five Big Ideas in AI:** Societal Impact (introduced in Day 9); brief preview of Perception/Representation and Reasoning.
- **Catholic Social Teaching (USCCB):** Life and Dignity of the Human Person; Call to Family, Community, and Participation; Rights and Responsibilities; Option for the Poor and Vulnerable; Care for God's Creation. Used as an ethics lens, not as extra academic standards.

**Scope note for teacher review:** The v0.1 scope and sequence maps [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09) to U0, U6, and U7. U0 introduces human-centered design through a low-tech user-centered algorithm design; U6 and U7 deepen and assess it. No course-artifact conflict is created by this unit, but confirm that the U0 treatment is sufficient as the first mastery checkpoint.

---

## 3. Learning outcomes ("I can" statements)

By the end of Unit 0, students can:

1. Explain what computer science is and is not, and name the five KAS CS concept areas.
2. Break a problem into smaller parts (decomposition), spot patterns, and use abstraction to focus on what matters.
3. Write a precise algorithm using sequence, decisions, and repetition, and represent it as a flowchart or structured pseudocode.
4. Test an algorithm through a literal peer trace, identify ambiguity or missing steps, and revise it through an MVP cycle with reflection.
5. Explain how abstraction hides implementation details in everyday computing systems.
6. Describe how a computing technology developed from a problem and analyze its benefits, harms, and equity impacts.
7. Demonstrate safe, respectful digital citizenship, including privacy habits and phishing awareness, consistent with school acceptable-use expectations.
8. Evaluate a computing scenario using accessibility, equity, and Catholic Social Teaching themes.
9. Connect computing knowledge and skills to personal goals, interests, and possible careers.

---

## 4. Pacing calendar (10 periods)

| Day | Focus | Priority / exposure codes | Main evidence |
|---|---|---|---|
| 1 | Welcome to Computer Science; course norms; baseline survey | [HS-SOC-CE-46](../../../standards/standards_reference.md#std-hs-soc-ce-46) (priority); [H-IC-02](../../../standards/standards_reference.md#std-h-ic-02) (intro) | Ungraded baseline; exit ticket; CS connection card |
| 2 | Computational thinking: decomposition, patterns, abstraction, algorithms; Classroom Robot | [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02) (intro); [H-CS-01](../../../standards/standards_reference.md#std-h-cs-01); [H-AP-07](../../../standards/standards_reference.md#std-h-ap-07) | Classroom Robot v1; exit ticket |
| 3 | Precise algorithms, ambiguity, flowcharts, pseudocode | [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02); [H-AP-07](../../../standards/standards_reference.md#std-h-ap-07) | Flowchart trace; exit ticket |
| 4 | Human-centered design; Everyday Algorithm Mini-Design launch (v1) | [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09); [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02); [H-AP-07](../../../standards/standards_reference.md#std-h-ap-07) | User profile + constraints; v1 draft |
| 5 | Peer trace, feedback, revision v1 → v2 + reflection | [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02); [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09); [H-AP-07](../../../standards/standards_reference.md#std-h-ap-07) | Peer trace record; v2; reflection; Check #1 |
| 6 | How computing works: input-process-output and abstraction | [H-CS-01](../../../standards/standards_reference.md#std-h-cs-01) | Everyday Abstractions diagram; exit ticket |
| 7 | History and impacts of computing; digital divide | [H-IC-02](../../../standards/standards_reference.md#std-h-ic-02); [H-IC-03](../../../standards/standards_reference.md#std-h-ic-03); [HS-SOC-HI-38](../../../standards/standards_reference.md#std-hs-soc-hi-38) | Timeline card sort; Technology Trajectory response |
| 8 | Digital citizenship, privacy, passwords, phishing, school AUP | [H-IC-02](../../../standards/standards_reference.md#std-h-ic-02) | Scenario analysis; Digital Citizenship Plan; exit ticket |
| 9 | Impacts, accessibility, AI basics, Catholic Social Teaching lens | [H-IC-02](../../../standards/standards_reference.md#std-h-ic-02); [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09); [H-CS-01](../../../standards/standards_reference.md#std-h-cs-01) | Case study; mini-design responsible-design check; exit ticket |
| 10 | Unit 0 Quiz; portfolio setup; optional Python preview; Unit 1 bridge | [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02); [H-IC-02](../../../standards/standards_reference.md#std-h-ic-02); [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09); [HS-SOC-CE-46](../../../standards/standards_reference.md#std-hs-soc-ce-46) | Unit 0 Quiz (30 pts); portfolio goal card; reflection |

### Block-schedule adaptation

- Pair Days 1-2, 3-4, 5-6, 7-8, and 9-10 into five 90-minute blocks if the school uses block scheduling.
- Each pair keeps a 5-minute break between the two lessons.
- Day 5's peer trace and Day 10's quiz must not be shortened; compress the Day 7 card sort or the optional Day 10 Python preview if a block runs short.

### Pacing guardrails

- **Protect first:** Day 3-5 algorithm design, peer trace, and revision (the core [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02) / [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09) evidence); Day 8 digital citizenship scenarios; Day 10 quiz and portfolio goal.
- **Can compress:** Day 7 timeline card sort (15-minute version); Day 6 optional device inspection; Day 10 Python preview (optional).
- **Re-entry after interruptions:** begin the next class with a 5-minute retrieval starter from the exit-ticket bank in `04_unit0_assessments_and_answer_keys.md`. Keep the class debugging/design log and portfolio so students do not rely on memory alone.
- **If devices are unavailable:** Unit 0 needs no devices. Use `05_unit0_offline_fallback_kit.md`.

---

## 5. Common misconceptions and quick corrections

| Misconception | Quick correction |
|---|---|
| "Computer science is just coding." | Coding is one tool. CS also includes algorithms, data, systems, networks, security, design, and impacts (the five KAS CS concept areas). |
| "An algorithm has to involve math or a computer." | Everyday routines are algorithms. A computer executes algorithms, but people design and follow them too. |
| "The computer will figure out what I mean." | Computers follow instructions literally. Ambiguity causes bugs; precision and testing catch it. |
| "Debugging means I failed." | Debugging and revision are normal parts of design. An MVP is supposed to change after feedback. |
| "More detail is always better." | Detail should be *precise* and *useful*. Abstraction hides detail that does not matter for the task. |
| "Flowcharts and pseudocode are not real computer science." | They are planning tools used by professionals; they are language-independent and make logic easier to test. |
| "Private browsing means I am invisible." | Private browsing reduces local history; it does not hide activity from websites, networks, or school systems. |
| "Free apps have no cost." | Many free services collect data or show ads. Students should ask what data a tool collects and why. |
| "Accessibility is only for a few people." | Accessible design benefits many users (bright rooms, noisy rooms, one-handed use, new users) and respects human dignity. |
| "The digital divide is just about owning a phone." | Access also includes reliable internet, usable devices, skills, time, language, and support. |
| "AI always knows the answer." | AI systems find patterns in data and can be wrong, outdated, or biased. People must verify and take responsibility. |
| "A peer trace is just a friend approving my work." | A trace is a literal test: the tester acts like a computer and records exactly where steps are unclear or fail. |

---

## 6. Preparation checklist

### Before the unit (at least one week ahead)

- [ ] Print student handouts (`03_unit0_student_handouts.md`) and assessments (`04_unit0_assessments_and_answer_keys.md`). Prepare large-print or digital accessible copies as needed.
- [ ] Print and cut reusable card sets from `05_unit0_offline_fallback_kit.md`: flowchart symbols reference, Classroom Robot command cards, digital citizenship scenario cards, timeline cards. Cardstock and lamination are optional, not required.
- [ ] Gather low-cost materials: paper, index cards, markers or pencils, tape, and folders/notebooks for portfolios (optional school-supplied notebooks, about $3-5 per student).
- [ ] Confirm the school's current acceptable-use policy (AUP) and AI-use policy so Day 8-9 language matches school rules. If the AI policy is not yet finalized, teach the draft norms in this packet and flag them as pending.
- [ ] Decide whether to offer the optional Day 10 Python preview. If yes, confirm Python 3 is installed on lab devices and allowed by school policy; otherwise use the paper trace card.
- [ ] Prepare a class set of the unit's accessible vocabulary list (included in the student handouts). No student accounts or paid platforms are needed.

### Each day

- [ ] Read the day's lesson plan in `02_unit0_lesson_plans.md` and the matching student handout.
- [ ] Prepare the opening question, exit ticket, and answer-key pointer (see Section 8).
- [ ] Have the paper fallback ready for any optional device activity.
- [ ] Plan purposeful pairs or teams of 2-3; keep groups flexible and avoid assigning fixed "ability" groups publicly.
- [ ] Check in privately with any student who has documented IEP/504 accommodations; follow accommodations as written without disclosing them.

---

## 7. Materials and budget

| Item | Use | Estimated cost |
|---|---|---|
| Student handout and assessment packets (printed) | Readings, labs, quiz, rubrics | Standard school printing; cost depends on school copier policy |
| Paper, index cards, sticky notes | Classroom Robot steps, flowchart drafting, timeline cards, exit tickets | Under $15 for the unit |
| Markers or colored pencils | Flowcharts and card sorts | Reusable class set; under $15 |
| Tape | Floor/desk robot paths and card display | Under $5 |
| Folders or notebooks | Student portfolio | Optional; about $3-5 per student if school-supplied |
| Chart paper (optional) | Class norms and word wall | Under $10 |
| Devices and Python 3 | Optional Day 10 preview only | $0 software; IDLE is bundled with Python. No paid platform or student account required. |
| Home internet | Not required | $0 |

**No-equipment fallback:** every Unit 0 activity has a complete paper version in `05_unit0_offline_fallback_kit.md`.

---

## 8. Assessment plan and answer-key pointers

### Suggested unit weighting (teacher confirms against school grading policy)

| Component | Points | Suggested unit weight | Notes |
|---|---|---|---|
| Unit 0 Quiz | 30 | 40% | Summative check of priority anchors; one retake/revision option after reteaching |
| Everyday Algorithm Mini-Design | 20 | 40% | Includes v1, peer trace record, v2, and reflection; revision encouraged |
| Daily checks, exit tickets, participation, portfolio setup | — | 20% | Completion and growth; not compliance-only grading |

- The Day 1 baseline survey is **not graded** and should not require names or personal details. Use it to plan support.
- Grade the learning, not compliance. Allow students to revise the mini-design after feedback. For the quiz, offer a parallel retake after reteaching, with the higher score capped or recorded per school policy.
- Standards-referenced feedback is preferred: report which priority anchors are secure, developing, or not yet evidenced.
- **Academic integrity / AI use (draft, pending school approval):** Unit 0 work is individual or collaborative as assigned. Students should write in their own words and cite any outside source (including AI tools, if approved by the school). Explain ideas orally when asked. AI-detection tools are not used as proof of misconduct.

### Daily checks and exit tickets

See `04_unit0_assessments_and_answer_keys.md` Section 2 for every day's check, example responses, and scoring notes.

### Unit 0 Quiz and rubric

- Student quiz: `04_unit0_assessments_and_answer_keys.md` Section 4.
- Answer key with explanations and standard tags: same file, Section 5.
- Mini-Design rubric and exemplar analysis: same file, Section 3.
- Accessibility supports: read-aloud, chunked sections, word bank, sentence frames, and extra time per IEP/504. These supports do not change the standard being assessed.

### Answer-key pointer table

| Item | Where to find the key |
|---|---|
| Daily exit tickets and checks (Days 1-9) | `04_unit0_assessments_and_answer_keys.md`, Section 2 |
| Classroom Robot sample algorithm and trace | `04_unit0_assessments_and_answer_keys.md`, Section 2 (Day 2) |
| Everyday Algorithm Mini-Design rubric and exemplars | `04_unit0_assessments_and_answer_keys.md`, Section 3 |
| Unit 0 Quiz answer key | `04_unit0_assessments_and_answer_keys.md`, Section 5 |
| Offline flowchart symbol key | `05_unit0_offline_fallback_kit.md`, Asset 1 |
| Digital citizenship scenario answers | `04_unit0_assessments_and_answer_keys.md`, Section 2 (Day 8) |
| Optional Python preview expected output | `verified_code/unit0/u0_hello.py` and `verified_code/unit0/u0_input_preview.py`; `verification/verification_report.md` |

---

## 9. Safety, privacy, ethics, and Catholic identity

- **Physical safety:** Unit 0 activities are classroom-safe and low-motion. If the Classroom Robot activity moves around the room, set clear boundaries, keep aisles clear, and do not allow blindfolds or physical contact.
- **Online safety:** Teach defensive digital citizenship only. Scenarios use fictional people and messages; do not ask students to share real passwords, account details, or personal online experiences.
- **Privacy and PII:** No real student data in examples, cards, or datasets. Baseline surveys may be anonymous. Portfolios should use initials or a class ID if displayed publicly. Follow school policy for any digital tool; no third-party accounts are required.
- **AI literacy:** Day 9 introduces how AI systems find patterns in data and can be wrong or biased. Use teacher-created examples; do not require students to create accounts or use unapproved tools.
- **Copyright and licensing:** All student readings and handouts in this packet are original teacher-created materials. Any outside source or image added later must be cited with its license. KAS/KDE standards are public Kentucky standards; CSTA 2026 is CC BY-NC-SA 4.0 (attribute, noncommercial, share-alike for adaptations). ITEEA STEL is not used in this unit.
- **Catholic identity:** Days 8-9 use Catholic Social Teaching as an ethics lens (human dignity, common good, rights and responsibilities, option for the poor and vulnerable, care for creation). Keep the tone respectful and invitational, not preachy. Do not add religion standards to the course standards. An optional service-learning extension is described below.

**Optional service connection:** Students may adapt their Everyday Algorithm or a digital citizenship resource (for example, a plain-language safety tip sheet) for a school or parish audience. If the principal approves and the work meets the school's service criteria, it may count toward the 100-hour service requirement; this is optional and never required for a grade.

---

## 10. Offline fallback summary

Unit 0 is fully unplugged by design. The only device-based activities are optional extensions.

| Activity | Device version (optional) | Paper / offline fallback |
|---|---|---|
| Day 6: inspect a device's settings/about screen to see hidden components | Teacher-guided device inspection (no accounts, no network) | Printed "Layers of a Device" diagram; students label layers for a microwave, phone, or traffic light |
| Day 7: look up a technology timeline or local broadband data | Only with teacher verification and approved sources | Printed timeline cards (fictional/general facts, no unverified statistics); students write their own trajectory response |
| Day 10: Python preview (`print`, `input`) | Run `verified_code/unit0/u0_hello.py` and `verified_code/unit0/u0_input_preview.py` | Paper IPO strip and "human interpreter" trace card (Asset 10) |

Full paper assets are in `05_unit0_offline_fallback_kit.md`.

---

## 11. What is complete vs. what still needs teacher/principal review

### Complete in this packet (v0.1)

- Unit overview, standards alignment against the CS anchor pack, pacing calendar, pacing guardrails, common misconceptions, preparation checklist, materials/budget, safety/privacy/ethics notes, and answer-key pointers.
- Ten period-level lesson plans with objectives, openings, direct instruction, guided practice, independent/team work, closure, checks for understanding, differentiation, and offline fallbacks.
- Student readings, handouts, templates, glossary, and a self-assessment.
- Everyday Algorithm Mini-Design guide and rubric; Unit 0 Quiz with answer key, scoring guide, and Support/Extension versions.
- Paper/offline fallback kit for every activity.
- Proposed traceability evidence rows in `traceability/standards_traceability_v0.2_proposed.csv`.
- Automated checks confirming code outputs and standard wording; see `verification/verification_report.md`.

### Still needs teacher/principal review or confirmation

1. **Credit value and elective category** (working assumption: 1.0 general elective).
2. **Schedule slot, period length, and school calendar** (working assumption: 5 meetings/week, 45-50 minute periods, 36 weeks).
3. **Device OS and software policy**, and whether to offer the optional Day 10 Python preview.
4. **School AUP and AI policy**, including whether student AI use is allowed and how to cite it.
5. **Grading weights and retake policy**, aligned with school grading policy.
6. **Teacher assignment and prep time**; confirm the teacher is comfortable with the low-tech launch model.
7. **Local examples and any Kentucky-specific statistics** added later must be verified with an official source and dated. No local statistics are asserted in this draft.
8. **Optional service-learning linkage** requires principal approval before promising service hours.

---

## 12. Version log and sources

- **v0.1 (2026-12-16):** Initial Unit 0 packet. Built from CS anchor pack v0.1 (KAS CS 2018 + CSTA 2026), course blueprint v0.1, scope and sequence v0.1, and school profile v0.1.

**Source references (retrieved/compiled 2026-12-16):**
- KAS CS 2018 (Kentucky Department of Education), anchor pack and standards registry.
- 2026 CSTA PK-12 Computer Science Standards, High School Foundational (CC BY-NC-SA 4.0).
- KAS Mathematics (2019), KAS Technology (2019; 2026 revision in process), AI4K12 Five Big Ideas in AI, USCCB Catholic Social Teaching themes.
- Diocese of Covington curriculum policy (https://covdio.org/schools/curriculum).
- Holy Cross District High School profile and 2026 curriculum guide (https://hchscov.com).
- Watch items: KAS CS update reported for December 2026; KAS Technology 2026 implementation; confirm all local details before publishing.

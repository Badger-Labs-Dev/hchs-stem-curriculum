# Introduction to Computer Science — Unit 1 Teacher Packet
## Algorithms & Programming Foundations in Python (6 weeks)

**Version:** v0.1 (2026-12-16) — draft for teacher and principal review; not yet a finalized syllabus.
**Course:** Introduction to Computer Science (working title), full-year elective, grades 11-12, no AP, no prior computer science assumed.
**School:** Holy Cross District High School, Latonia (Covington), Kentucky; Diocese of Covington.
**Packet files:**
- `01_unit1_overview_and_teacher_notes.md` (this file)
- `02_unit1_lesson_plans_weeks1-3.md` (Days 1-15)
- `03_unit1_lesson_plans_weeks4-6.md` (Days 16-30)
- `04_unit1_student_handouts_weeks1-3.md` (readings, worked examples, Labs 1-3)
- `05_unit1_student_handouts_weeks4-6.md` (decomposition, lists, built-ins, reading code, project prep)
- `06_unit1_assessments_and_answer_keys.md` (checks, practicals, keys, rubrics, debugging log)
- `07_unit1_project_guide.md` (Interactive Tool project brief, rubric, exemplars, tiers)
- `08_unit1_offline_fallback_kit.md` (paper fallbacks and printable assets)
- Shared supports: `units/shared/accessibility_udl_and_scaffolds.md`
- Verified code: `verified_code/unit1/` (every runnable example and answer-key program)

---

## 1. Unit at a glance

| Item | Plan |
|---|---|
| Unit title | Algorithms & Programming Foundations in Python |
| Duration | 6 weeks, 30 class periods (pacing assumes 5 meetings/week, 45-50 minute periods) |
| Essential question | How do we express logic precisely so a computer can execute it? |
| Big ideas | Programs as precise algorithms; variables, data types, input/output; expressions and units; Boolean logic and conditionals; definite and indefinite loops; accumulators; decomposition; light-touch lists; using built-in functions and libraries; code tracing and systematic debugging; evaluating correctness, clarity, efficiency, and usability; testing with normal, boundary, and invalid cases; iterative refinement from user feedback |
| Weekly checks/labs | Week 1 Lab 1 (Profile Card / Mad Lib); Week 2 Lab 2 (Decision Tool); Week 3 Lab 3 (Study Log Summary / Loop Patterns); Week 4 decomposition + code-reading stations |
| Summative checks | Mid-Unit Practical (Quiz 1, 40 points); Unit 1 Final Practical (Quiz 2, 40 points); Interactive Tool project with rubric |
| Major project | Interactive Tool (quiz, converter, probability game, or teacher-approved alternative) with one-page design plan, code, test evidence, user feedback, and reflection |
| Device requirement | Python 3 preferred (IDLE bundled with Python, or another school-approved local editor). No paid platforms, no accounts, no required home internet. Every device activity has a paper fallback. |
| Prior knowledge assumed | Unit 0 computational thinking and algorithm design; no coding prerequisite |
| Working assumptions to confirm | 45-50 minute periods, 5 meetings/week; Python 3.11+ installed or school-approved browser Python; grading weights; school AI/AUP policy |

**Why this unit matters.** Unit 1 turns the algorithms students planned in Unit 0 into runnable programs. Students learn a small, powerful subset of Python and, just as importantly, how to read, trace, test, debug, and evaluate code. The unit deliberately slows down to build precision and a systematic debugging habit before adding user-defined functions in Unit 2 and richer data structures in Unit 3.

---

## 2. Standards alignment (exact codes and wording)

Standards are external benchmarks for this private Catholic school; the Diocese of Covington leaves curriculum decisions to the certified teacher and principal. Priority-anchor statements below match `cs_anchor_pack.md` v0.1 (2026-12-16); exposure-anchor statements match the corresponding rows of the v0.1 `standards_traceability.csv`. Footnote markers such as `*` are preserved from the source sets.

### 2.1 Priority anchors assessed in Unit 1

| Code | Set | Exact standard statement | Evidence in this unit |
|---|---|---|---|
| [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05) | KAS CS 2018 | Decompose problems into smaller components through systematic analysis, using constructs such as procedures, modules, and/or objects. | Day 16 decomposition worksheet; Interactive Tool design specification (inputs, processes, outputs, sub-steps); Quiz 1 Part D; Quiz 2 Part E; project rubric criterion 1 |
| [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) | KAS CS 2018 | Evaluate algorithms in terms of their efficiency, correctness, and clarity.* | Labs 2-3 and project code review/test tables; Quiz 1 Part E; Quiz 2 Part D (loop vs. formula comparison); project rubric criterion 4 |
| [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) | KAS CS 2018 | Evaluate key qualities (including correctness, usability, readability, and efficiency) of a program.* | Day 10, 23-27 readability/code review checklists; project README and self-evaluation; Quiz 2 Part D; project rubric criterion 4 |
| [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) | KAS CS 2018 | Develop guidelines that convey systematic troubleshooting strategies that others can use to identify and fix errors. | Debugging log (minimum 5 entries); Day 9 troubleshooting guide; Quiz 1 Parts B/E; Quiz 2 Part C; debugging-log rubric |
| [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01) | CSTA 2026 | Design an algorithm using appropriate data structures to solve a problem or express an idea. | Day 16-17 design work; Interactive Tool design spec choosing variables and lists; Quiz 1 Part D; Quiz 2 Part E; project rubric criterion 1 |
| [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02) | CSTA 2026 | Optimize the design of an algorithm using procedural abstraction and control structures. | Control-structure choices in Labs 2-3 and project (Days 8, 14, 16, 21, 23); pseudocode sub-steps; Quiz 1 Part D; Quiz 2 Part E; project rubric criterion 1 |
| [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03) | CSTA 2026 | Evaluate algorithms for efficiency, correctness, and clarity, using metrics or test cases. | Test tables with normal, boundary, and invalid cases (Labs 2-3, project, Days 10, 24); Quiz 1 Part E; Quiz 2 Parts C-D; project rubric criterion 3 |
| [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) | CSTA 2026 | Analyze how a segment of code works, including the role of parameters, return values, and data structures. | Code-reading stations (Day 19); built-in function parameters/returns (Day 18); Quiz 1 Part A; Quiz 2 Parts A-B; demo/code walkthrough (Day 28) |
| [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) | CSTA 2026 | Evaluate a computing technology’s alignment with design specifications and responsible design values, including its correctness, effectiveness, and user experience. | Design spec ↔ test results ↔ user feedback alignment (Days 21-28); project reflection; Quiz 2 Part E; project rubric criterion 3 |

### 2.2 Exposure / supporting anchors addressed in Unit 1

| Code | Set | Exact standard statement | How it is addressed |
|---|---|---|---|
| [H-AP-06](../../../standards/standards_reference.md#std-h-ap-06) | KAS CS 2018 | Justify the selection of specific control structures when tradeoffs involve implementation, readability, and program performance and explain the benefits and drawbacks of choices made. | Day 14 "for vs. while" justification cards; Quiz 2 Part D algorithm comparison; project design rationale |
| [H-AP-13](../../../standards/standards_reference.md#std-h-ap-13) | KAS CS 2018 | Use and adapt classic algorithms to solve computational problems.* | Classic loop patterns: accumulator, counting, running maximum/longest, digit sum, input validation, and a nested-loop multiplication table (Days 11-17; extension adds max/min without built-ins) |

### 2.3 Supporting anchors (not primary mastery claims)

- **KAS Mathematics (2019):** MP.1, MP.2, MP.4, MP.6, MP.7, MP.8; KY.HS.N.4 (units in context), KY.HS.N.5 (appropriate units), KY.HS.N.6 (level of accuracy). Used especially in the converter work and rounding/formatting.
- **KAS Technology (2019; 2026 revision in regulatory process):** concept area Computational Thinker (CT). Cite the concept name only; do not treat it as a KAS CS code.
- **AI4K12 Five Big Ideas in AI:** Representation and Reasoning (brief conceptual link: data and logic are represented in specific ways). No AI system building in Unit 1.
- **Catholic Social Teaching (USCCB):** Human dignity, common good, rights and responsibilities, option for the poor and vulnerable. Used in responsible design and user-feedback work (plain language, accessibility, honesty about probability/randomness, privacy).

### 2.4 Scope alignment note — flag for teacher review

The v0.1 scope and sequence maps [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01), [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02), and [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) to Unit 1, while also placing user-defined functions/procedures in Unit 2 and lists/tuples/dictionaries in Unit 3. To keep the sequence coherent and avoid teaching the same content twice, Unit 1 handles these anchors at an **initial, foundational level**:

- **[HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01) (appropriate data structures):** Unit 1 teaches scalar variables (`int`, `float`, `str`, `bool`) and a **light-touch introduction to lists** (list literal, indexing, `len`, `append`, iteration) because students need a simple collection for the Interactive Tool (for example, quiz questions or scores). Lists, tuples, dictionaries, file data, and data dictionaries are deepened in Unit 3.
- **[HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02) (procedural abstraction and control structures):** Unit 1 emphasizes choosing and combining control structures (conditionals, `for`, `while`) and names reusable sub-steps in pseudocode/design. User-defined functions with parameters and return values are taught and mastered in Unit 2. Unit 1 does **not** require students to write `def` functions.
- **[HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) (parameters, return values, data structures):** Unit 1 analyzes code that calls built-in functions (`input`, `print`, `int`, `float`, `len`, `round`, `range`, `random.randint`) and explains their arguments/parameters and return values, along with variables, strings, and lists. User-defined function parameters/returns are deepened in Unit 2.

**Decision needed:** Confirm whether this initial-mastery interpretation is acceptable, or whether the scope should be revised to move [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01)/02 and [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) fully to Units 2-3. The current packet flags this transparently rather than implying mastery that has not yet been taught.

**No conflict with reviewed artifacts is silently changed.** The v0.1 scope and traceability files remain untouched; proposed evidence rows are in `traceability/standards_traceability_v0.2_proposed.csv`.

---

## 3. Learning outcomes ("I can" statements)

By the end of Unit 1, students can:

1. Explain how a program is an algorithm expressed in a precise language, and describe the input-process-output model.
2. Use variables, data types (`int`, `float`, `str`, `bool`), and f-strings to store and display information.
3. Read user input, convert types when needed, and handle simple invalid input with a `while` validation loop.
4. Apply arithmetic operators and order of operations to compute results, including unit conversions and rounding, and explain why `0.1 + 0.2` is not exactly `0.3`.
5. Use string indexing, slicing, `len`, and common string methods to process text.
6. Write Boolean expressions, `if`/`elif`/`else` branches, and predict which branch runs.
7. Write definite (`for`) and indefinite (`while`) loops, use the accumulator pattern, and trace loop variables with a trace table.
8. Decompose a problem into inputs, processes, outputs, and sub-steps; choose between a scalar variable and a list; and use pseudocode to plan before coding.
9. Use built-in functions and the `random` library, explaining arguments and return values.
10. Read, trace, and explain a segment of code, including the roles of parameters/arguments, return values, and data structures.
11. Diagnose syntax, runtime, and logic errors using a systematic troubleshooting process, and write a debugging log entry others can follow.
12. Design and run a test plan with normal, boundary, and invalid cases; evaluate correctness, clarity, efficiency, and usability; and refine a tool based on user feedback.

---

## 4. Pacing calendar (30 periods, 6 weeks)

### Week 1 — Programs, variables, input/output, expressions, strings

| Day | Focus | Priority / exposure codes | Main evidence |
|---|---|---|---|
| 1 | From algorithms to programs; Python environment; first program; intro to errors | [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) (intro); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) (intro); [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02) (support) | `u1_hello.py`; prediction vs. output; debugging log entry #1 |
| 2 | Variables and data types (`int`, `float`, `str`, `bool`); `type()`; f-strings | [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) (clarity) | `u1_profile_card.py`; variable trace; check #1 |
| 3 | `input()` and type conversion (`int`, `float`, `str`); `ValueError`/`TypeError` preview | [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01) | `u1_greeting_input.py`; `u1_age_in_ten.py`; debugging log |
| 4 | Expressions, arithmetic, precedence, `/`, `//`, `%`, `**`; unit conversion; floating point | [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); KAS Math MP.2/MP.6, KY.HS.N.4/N.6 | `u1_expressions.py`; `u1_temperature_converter.py`; test 3 cases |
| 5 | Strings: indexing, slicing, methods, concatenation; **Lab 1**; Week 1 check | [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) | `u1_string_basics.py`; Lab 1; Week 1 check |

### Week 2 — Boolean logic, conditionals, debugging; Lab 2

| Day | Focus | Priority / exposure codes | Main evidence |
|---|---|---|---|
| 6 | Boolean logic and comparison operators; truth tables | [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) | `u1_boolean_demo.py`; truth-table worksheet; check #2 |
| 7 | `if`/`else`, syntax, indentation, flowchart ↔ code | [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) | `u1_if_else_demo.py`; trace; check #3 |
| 8 | `elif` chains, ordering, nested conditions, boundary cases | [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) | `u1_grade_classifier.py`; `u1_ticket_price.py`; boundary trace |
| 9 | Debugging: syntax, runtime, logic errors; tracebacks; troubleshooting process | [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) (priority); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) | `u1_bug_hunt_buggy.py` → fixed; debugging log; Lab 2 launch |
| 10 | **Lab 2: Decision Tool** completion; peer code review; Week 2 check | [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) | Lab 2 + test table; code review; Week 2 check |

### Week 3 — Loops, accumulators, tracing; Lab 3

| Day | Focus | Priority / exposure codes | Main evidence |
|---|---|---|---|
| 11 | `for` loops and `range()`; loop trace tables | [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) | `u1_for_range_demo.py`; trace; check #4 |
| 12 | Accumulator pattern; looping over strings; light-touch lists | [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01); [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03) | `u1_count_vowels.py`; `u1_digit_sum.py`; trace tables |
| 13 | `while` loops, sentinels, input validation, infinite loops | [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) | `u1_while_sum.py`; `u1_input_validation.py`; debugging log |
| 14 | Choosing `for` vs. `while`; loop tracing; nested loops extension; **Lab 3** launch | [H-AP-06](../../../standards/standards_reference.md#std-h-ap-06) (exposure); [H-AP-13](../../../standards/standards_reference.md#std-h-ap-13) (exposure); [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02)/03; [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) | Loop-choice cards; `u1_code_reading_sample.py`; Lab 3 draft |
| 15 | **Lab 3: Study Log Summary** completion; Week 3 check | [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01)/02/03; [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) | Lab 3 + tests; Week 3 check; debugging log |

### Week 4 — Decomposition, lists, built-ins, code reading; Mid-Unit Practical

| Day | Focus | Priority / exposure codes | Main evidence |
|---|---|---|---|
| 16 | Decomposition, stepwise refinement, pseudocode, data-structure choice | [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05) (priority); [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01)/02; [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) | Decomposition worksheet; project idea decomposition |
| 17 | Lists (light introduction): literals, indexing, `len`, `append`, iteration | [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) | `u1_list_basics.py`; `u1_list_total.py`; check #5 |
| 18 | Built-in functions (parameters/returns) and `random`; probability simulation | [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) (priority); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) | `u1_builtin_functions.py`; `u1_dice_roll.py`; `u1_probability_sim.py` |
| 19 | Code reading stations: trace, explain, identify parameters/returns/data structures | [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) | Code-reading stations; plain-English explanations; check #6 |
| 20 | **Mid-Unit Practical (Quiz 1, 40 pts)**; project proposal/design draft | [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01)/02/03; [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05)/14/23; [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) | Quiz 1; project proposal |

### Week 5 — Interactive Tool project build and iteration

| Day | Focus | Priority / exposure codes | Main evidence |
|---|---|---|---|
| 21 | Project design specification and test plan (normal/boundary/invalid) | [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01)/03; [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) | Design spec; test plan; teacher checkpoint |
| 22 | Build Sprint 1: skeleton, inputs, validation, first core feature | [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05); [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01)/02; [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) | Working v1; test table entries; debugging log |
| 23 | Build Sprint 2: main logic, readability, peer code review #1 | [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) | v2; peer review notes; readability checklist |
| 24 | Testing, boundary/invalid cases, debugging clinic | [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) | Test table (8+ cases); bug fixes; debugging log |
| 25 | User feedback and responsible design review; plan refinements | [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) | User test notes; feedback triage; refinement plan |

### Week 6 — Refine, document, showcase, final practical, reflection

| Day | Focus | Priority / exposure codes | Main evidence |
|---|---|---|---|
| 26 | Refine to v2; write README and test summary; evaluate alignment with spec | [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) | Final v2; README; test summary; debugging log |
| 27 | Final checks, submission checklist, teacher conferences/checkpoints | [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) | Complete project packet; conference notes |
| 28 | Showcase and code walkthroughs (explain a code segment) | [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) | Walkthrough; peer feedback forms |
| 29 | **Unit 1 Final Practical (Quiz 2, 40 pts)** | All Unit 1 priority anchors | Quiz 2 |
| 30 | Reflection, portfolio, bridge to Unit 2 (functions/modular design); buffer/retakes | [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) | Reflection; portfolio checklist; self-assessment |

### Block-schedule adaptation

If the school uses 90-minute blocks, pair consecutive days (1-2, 3-4, etc.) with a 5-minute break. Protect Lab 2 (Days 9-10), Lab 3 (Days 14-15), the Mid-Unit Practical (Day 20), project gates (Days 21, 24, 26, 27), the showcase (Day 28), and the Final Practical (Day 29). If a block runs short, move the Day 14 nested-loop extension to enrichment or Day 30.

### Pacing guardrails

- **Protect first:** Labs 1-3, Mid-Unit Practical, project build/test/feedback days (21-26), showcase (28), Final Practical (29), and the debugging log.
- **Can compress or move to enrichment:** Day 14 nested loops; Day 18 probability simulation (students can still meet [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) via built-ins); Day 27 extension work; Day 30 buffer.
- **If devices are unavailable for an extended period:** teach Unit 1 as a "paper Python" course using printed code, trace tables, and human-computer simulation (see `08_unit1_offline_fallback_kit.md`), and have students submit a flowchart/pseudocode Interactive Tool with a paper test plan. The rubric criteria remain the same.
- **If devices are limited (station rotation):** rotate timed stations; pair programming (driver/navigator) doubles device access without lowering the reasoning demand; offline trace stations run in parallel.
- **Re-entry after interruptions:** use 5-minute retrieval starters from the check bank; maintain the debugging log and portfolio so students do not depend on memory alone.

---

## 5. Common misconceptions and quick corrections

| Misconception | Quick correction |
|---|---|
| "`input()` gives me a number when I type digits." | `input()` always returns a string (`str`). Convert with `int()` or `float()` before doing math. |
| "`=` and `==` are the same." | `=` assigns a value to a variable; `==` compares two values and returns `True`/`False`. |
| "`print()` sends a value back to my program." | `print()` displays output and returns `None`. `input()` displays a prompt and returns the entered string. |
| "`/` and `//` are interchangeable." | `/` produces a float quotient; `//` gives floor division (whole-number quotient); `%` gives the remainder. Use `//` and `%` for minutes/seconds or digits. |
| "`range(5)` includes 5." | `range(5)` produces 0, 1, 2, 3, 4; the stop value is exclusive. `range(1, 6)` produces 1-5. |
| "`random.randint(1, 6)` stops at 5." | `randint(a, b)` includes both endpoints (1 through 6). This differs from `range`. |
| "Indentation is just neatness." | In Python, indentation defines which lines belong inside an `if` or loop. A missing or extra indent changes the logic or causes an `IndentationError`. |
| "`elif` order doesn't matter." | Conditions are checked top to bottom. Put the most specific or highest threshold first; e.g., `score >= 90` before `score >= 80`. |
| "Strings are not case-sensitive." | In Python, `"Yes" == "yes"` is `False`. Normalize with `.strip().lower()` when appropriate. |
| "I can change a string in place with `word.upper()`." | Strings are immutable. `.upper()` returns a new string; assign it: `word = word.upper()`. |
| "Lists start at 1." | Lists and strings are 0-indexed: the first item is at index 0; the last is at `-1`. |
| "`0.1 + 0.2 == 0.3` is True." | Binary floating-point cannot represent all decimals exactly; `0.1 + 0.2` is `0.30000000000000004`. Round for display and compare floats with care. |
| "A `while` loop will stop on its own." | The condition is rechecked each pass; something inside the loop must change the condition (for example, updating the counter or re-reading input), or the loop runs forever. |
| "If the code runs, it is correct." | A program can run and still produce wrong output (logic error). Test normal, boundary, and invalid cases against expected results. |
| "Shorter code is always better code." | Correctness, clarity, usability, and efficiency all matter. A clear loop or named variable is often better than a clever one-liner. |
| "Debugging means changing things until it works." | Use a systematic process: reproduce, read the error/trace, isolate, hypothesize, change one thing, retest, and record what you learned. |
| "AI-generated code is probably right because it looks clean." | Verify by running tests and explaining each line. AI can produce plausible but incorrect or insecure code. Follow school AI rules and cite help. |

---

## 6. Preparation checklist

### Before the unit (at least one week ahead)

- [ ] Confirm device/software policy: whether Python 3 can be installed, which editor is allowed (IDLE or school-approved local editor), and whether a browser Python tool is approved. Do not assume any student account or paid platform.
- [ ] Test Python on lab devices: `python3 --version` (target Python 3.11+; Python 3.13 verified for this packet). Open IDLE or the approved editor and run one sample file.
- [ ] Print student handouts (weeks 1-3 and 4-6), Lab sheets, project guide, and assessments. Prepare large-print/accessible copies and paper fallback packs.
- [ ] Print or copy the debugging log template (minimum 5 entries per student).
- [ ] Prepare folders/portfolios for students; set up a class folder or shared drive for code files if permitted. Do not require home internet or personal accounts.
- [ ] Prepare the printable paper assets in `08_unit1_offline_fallback_kit.md`: trace-table templates, "human computer" cards, operator reference cards, function-machine cards, list index cards.
- [ ] Confirm the school AI/acceptable-use policy and how students should cite outside code or AI assistance.
- [ ] Decide project options and check that no option requires personal data, paid tools, or network access.
- [ ] Plan pair-programming norms and accessible grouping. Follow IEP/504 accommodations privately.

### Each week

- [ ] Print the week's handouts, lab sheets, and check/quiz forms; keep answer keys separate.
- [ ] Dry-run the week's code examples and verify expected outputs against `verified_code/` and `verification/verification_report.md`.
- [ ] Prepare differentiated versions (Support/Core/Extension) and sentence frames.
- [ ] Check debugging logs and project checkpoints; plan reteaching clinics based on exit tickets.

### Each day

- [ ] Review the lesson plan and the matching student handout.
- [ ] Prepare the opening retrieval prompt and exit ticket.
- [ ] Test the day's code file(s) in the exact environment students will use.
- [ ] Have the paper fallback ready for students without a working device.
- [ ] Identify the day's key misconception to watch for and the quick correction.

---

## 7. Materials and budget

| Item | Use | Estimated cost |
|---|---|---|
| Python 3 + IDLE (or school-approved local editor) | Writing and running programs | $0 (free/open source; IDLE bundled with Python) |
| Lab computers or student devices | In-class coding and testing | Existing school devices; not assumed for every student |
| Printed student handouts, labs, quizzes, and project guide | Daily work and assessments | Standard school printing |
| Paper, index cards, sticky notes | Trace tables, "human computer" activities, variable/index-card models | Under $25 for the unit |
| Folders or notebooks | Portfolio and debugging log | Optional; about $3-5 per student if school-supplied |
| Markers/chart paper (optional) | Word wall and flowcharts | Reusable; under $15 |
| Calculators (optional) | Unit conversion and rounding checks | $0 if students use paper arithmetic; school calculators if available |
| Headphones (optional) | Any captioned video the teacher adds | Not required; no video required in this packet |
| Paid platforms, accounts, home internet, textbook | Not required | $0 |

**No-equipment fallback:** every lesson and lab has a paper version in `08_unit1_offline_fallback_kit.md` and in the student handouts.

---

## 8. Assessment plan and grading guidance

### Suggested Unit 1 weighting (confirm with school grading policy)

| Component | Suggested weight | Evidence | Notes |
|---|---|---|---|
| Labs 1-3, daily checks, debugging log | 25% | Lab deliverables, test tables, checks, debugging log (min. 5 entries) | Lowest stakes; revision encouraged |
| Mid-Unit Practical (Quiz 1) | 15% | Code tracing, bug fixing, short program, design/evaluation | Retake/revise after reteaching |
| Unit 1 Final Practical (Quiz 2) | 15% | Code reading, bug fixing/testing, algorithm evaluation, decomposition/responsible design | Cumulative; supports mastery reporting |
| Interactive Tool project | 40% | Design spec, code, test evidence, user feedback, refinement, README, walkthrough, reflection | Rubric in `07_unit1_project_guide.md` |
| Portfolio/process/self-assessment | 5% | Debugging log, reflection, self-assessment, peer feedback | Growth and process evidence |

These weights align with the course blueprint's assessment principles (practice/labs/quizzes, unit projects, portfolio/participation) but are a unit-level proposal; the teacher should confirm the school's grading scale and weighting policy. If the school uses different weights, preserve the evidence types.

### Assessment principles
- Standards-referenced rubrics; report secure/developing/not-yet-evidenced for each priority anchor.
- Grade learning, not compliance. Allow revision and re-demonstration.
- Use in-class code walkthroughs/conferences to verify authorship and understanding. Do not rely on AI-detection tools.
- Assess process artifacts (design spec, test tables, debugging log, version history) alongside the finished program.
- Provide accessible formats (read-aloud, large print, keyboard-only, oral explanation, extra time per IEP/504) without lowering the reasoning demand.

### Academic integrity and AI use (draft — school approval required)
- Default for graded code: write your own code; cite any external code, library, or AI assistance in comments and in the README; be able to explain every part of your submission in a code walkthrough.
- Students may analyze AI-generated code as a taught skill in Unit 2 ([HS-PRO-RD-18](../../../standards/standards_reference.md#std-hs-pro-rd-18)) and Unit 6; Unit 1 focuses on building and verifying their own code.
- Do not use AI-detection tools as proof of misconduct. Use process evidence (plans, drafts, test logs, conferences) and brief oral explanations.
- Confirm the school's acceptable-use and technology policy and adapt this section.

### Answer-key pointers

| Item | Where to find the key |
|---|---|
| Code outputs for every example | `verified_code/unit1/` + `verification/verification_report.md` (actual Python 3 runs) |
| Weekly checks 1-4 | `06_unit1_assessments_and_answer_keys.md`, Section 2 |
| Lab 1 sample solutions and rubric | `06_unit1_assessments_and_answer_keys.md`, Section 3 |
| Lab 2 sample solution and rubric | `06_unit1_assessments_and_answer_keys.md`, Section 4 |
| Lab 3 sample solution and rubric | `06_unit1_assessments_and_answer_keys.md`, Section 5 |
| Mid-Unit Practical (Quiz 1) + key | `06_unit1_assessments_and_answer_keys.md`, Sections 6-7 |
| Unit 1 Final Practical (Quiz 2) + key | `06_unit1_assessments_and_answer_keys.md`, Sections 8-9 |
| Debugging log template and rubric | `06_unit1_assessments_and_answer_keys.md`, Section 10 |
| Interactive Tool project guide, rubric, exemplars | `07_unit1_project_guide.md` |
| Offline/paper fallbacks | `08_unit1_offline_fallback_kit.md` |

---

## 9. Safety, privacy, ethics, and Catholic identity

- **Physical safety:** Classroom computer use follows school lab/device rules; keep cords clear, use ergonomic seating, and take screen breaks. No tools or hazardous materials are used in Unit 1.
- **Privacy and PII:** Programs must not collect, display, or store real student personal information. Use fictional names, initials, or synthetic numbers. If students test user-input programs, they should enter made-up data. No third-party accounts, no home internet requirement.
- **Online safety:** All code runs locally or in a school-approved environment. Do not paste sensitive information into any online tool. Downloading external code requires teacher approval and license/attribution review.
- **Defensive security:** Unit 1 does not teach attacks, malware, or bypassing security. The input-validation and error-handling work is defensive and reliability-focused.
- **Accessibility:** Text-based programs are read on screen; provide large-print/high-contrast settings, read-aloud, keyboard-only workflows, and paper trace alternatives. Prompt students to use plain-language prompts and clear error messages (responsible design). Never use color alone to convey meaning in any handout or chart.
- **Copyright and licensing:** All student materials are original. Python is open source; any external library or code snippet added by the teacher must be checked for license and cited. No paywalled textbook content is included.
- **Catholic identity:** Responsible design and user-feedback work uses Catholic Social Teaching themes (human dignity, common good, rights and responsibilities, option for the poor and vulnerable) as an ethics lens, with a respectful, non-preachy tone. Do not add religion standards to course standards.

**Optional community connection:** A student who extends the Interactive Tool for a school or parish audience (for example, a plain-language unit converter or a practice quiz for a younger class) may, with principal approval, document it for the school's 100-hour service requirement. This is optional and never required for a grade.

---

## 10. Offline fallback summary

Unit 1 is device-rich by design, but every device activity has a paper fallback. The full asset kit is in `08_unit1_offline_fallback_kit.md`.

| Device-based activity | Paper/offline fallback |
|---|---|
| Running Python examples (Days 1-5, 11-19) | Printed code cards + trace tables; partner acts as "computer"; human variable/index-card models |
| Typing programs (Labs 1-3) | Paper code-completion frames, pseudocode templates, hand-traced test tables |
| Debugging with tracebacks (Days 9, 24) | Printed traceback cards; "bug clinic" packets with line numbers; debugging checklist |
| Input/output programs (Days 3, 7-8, 13) | Input cards and output cards; partner reads prompt, user answers with a card, tracer records stored values |
| Randomness/probability (Day 18) | Dice or card draws; tally sheet; compare experimental to theoretical probability |
| Mid-Unit and Final Practicals (Days 20, 29) | Paper quiz/practical with code tracing, bug fixing, pseudocode, and paper test tables |
| Project build (Days 21-27) | Paper prototype: flowchart/pseudocode, screen storyboard, "paper computer" test runs, paper test table, printed code walkthrough |
| Showcase (Day 28) | Printed code + oral walkthrough with trace table |
| Portfolio (Day 30) | Paper folder with design spec, test table, debugging log, README, reflection |

---

## 11. What is complete vs. what still needs teacher/principal review

### Complete in this packet (v0.1)

- Unit overview, standards alignment against the CS anchor pack, scope-alignment note, outcomes, 30-period (6-week) pacing calendar, pacing guardrails, common misconceptions, prep checklist, budget, safety/privacy/ethics, assessment plan, and answer-key pointers.
- Thirty period-level lesson plans (Days 1-30) with objectives, openings, direct instruction, guided practice, independent/team work, closure, checks for understanding, differentiation, teacher notes, and offline fallbacks.
- Student handouts and readings for Weeks 1-3 and 4-6, including worked examples, trace tables, Lab 1-3 guides, glossary, code-reading stations, and project planning templates.
- Mid-Unit Practical (Quiz 1) and Final Practical (Quiz 2) with answer keys, rubrics, Support modifications, and Extension challenges.
- Interactive Tool project guide with criteria, constraints, milestones, deliverables, rubric, exemplars, and tiered versions.
- Debugging log template and rubric.
- Paper/offline fallback kit for every device activity.
- 48 Python 3 files in `verified_code/unit1/` covering examples, answer keys, labs, and sample project solutions (46 runnable programs plus 2 intentionally broken debugging examples); `verification/verification_report.md` records real execution results.
- Proposed traceability evidence rows in `traceability/standards_traceability_v0.2_proposed.csv`.

### Still needs teacher/principal review or confirmation

1. **Device and Python policy:** confirm Python 3 installation/version, approved editor (IDLE or local IDE), and whether any browser Python environment is permitted. Do not assume accounts.
2. **Scope alignment decision (Section 2.4):** confirm the initial-mastery treatment of [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01), [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02), and [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) in Unit 1, with deepening in Units 2-3. This is the main instructional-design choice requiring sign-off.
3. **Schedule and pacing:** confirm 45-50 minute periods/5 days per week or adapt to block schedule; verify calendar interruptions.
4. **Grading weights, retake policy, and reporting format:** confirm against school policy.
5. **Project options and user-feedback protocol:** confirm acceptable project choices and whether students may test with peers outside class (use fictional users/data; no PII).
6. **Academic integrity/AI policy:** confirm school policy and adapt Section 8; decide whether AI-generated code evaluation is previewed in Unit 1 or deferred to Unit 2.
7. **Accessibility accommodations:** confirm any school-specific AT tools, keyboard-only workflows, or read-aloud supports.
8. **Optional service-learning linkage:** principal approval required before promising service hours.

---

## 12. Version log and sources

- **v0.1 (2026-12-16):** Initial Unit 1 packet. Built from CS anchor pack v0.1 (KAS CS 2018 + CSTA 2026), course blueprint v0.1, scope and sequence v0.1, and school profile v0.1. All Python code examples and answer keys executed and checked with Python 3.13.5 (see `verification/verification_report.md`).

**Source references (retrieved/compiled 2026-12-16):**
- KAS CS 2018 (Kentucky Department of Education), anchor pack and standards registry.
- 2026 CSTA PK-12 Computer Science Standards, High School Foundational (CC BY-NC-SA 4.0, DOI 10.1145/3820482).
- KAS Mathematics (2019); KAS Technology (2019; 2026 revision in process); AI4K12 Five Big Ideas in AI.
- Diocese of Covington curriculum policy (https://covdio.org/schools/curriculum).
- Holy Cross District High School profile and 2026 curriculum guide (https://hchscov.com).
- Watch items: KAS CS update reported for December 2026; KAS Technology 2026 implementation; confirm all local details before publishing.

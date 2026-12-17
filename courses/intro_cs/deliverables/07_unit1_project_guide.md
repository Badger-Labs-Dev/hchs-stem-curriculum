# Introduction to Computer Science — Unit 1 Project Guide
## Interactive Tool Project (Weeks 4-6)

**Version:** v0.1 (2026-12-16)
**Teacher use note:** Sections 1-5 and 8-9 are student-facing; Sections 6, 7, 10, and 12 contain teacher answer keys and exemplar analysis. Use the student-facing rubric (Section 4) and student checklist (Section 5) as handouts; keep the alignment/tagged rubric (Section 6) for planning and grading.

**Essential question:** How do we express logic precisely so a computer can execute it?

---

## 1. The challenge

Design, build, test, and refine a small **interactive Python tool** for a specific user. The tool must solve a real, low-stakes problem using the programming ideas from Unit 1: input, variables and types, expressions, conditionals, loops, lists (light introduction), and/or the `random` library. You will use a human-centered design process: understand the user, define the problem and constraints, build an MVP, test it, collect feedback, and improve it.

**Working assumptions:** Python 3, text-based interface (keyboard/screen), no graphics libraries, no third-party accounts, no internet required. Every project can be completed on paper if devices are unavailable.

---

## 2. Project options (or teacher-approved alternative)

### Option A — Quiz Game
**What it does:** Asks the user a set of questions, validates answers, tracks a score, gives feedback, and optionally replays.
**Good for:** Students who enjoy making study tools or trivia; practices lists, loops, conditionals, input validation, and arithmetic (percentage).
**Sample solution (teacher key):** `verified_code/unit1/u1_interactive_tool_sample.py` — 5-question multiple-choice quiz with validation, scoring, feedback branches, and replay loop.
**Support scaffold:** `verified_code/unit1/u1_quiz_support_starter.py` — 2-question starter to extend.
**Ideas:** CS foundations, study-skills quiz for a younger class, local history facts (verify facts!), math practice questions, safe internet habits.

### Option B — Unit Converter
**What it does:** Shows a menu of conversions (for example, Celsius ↔ Fahrenheit, kilometers ↔ miles), validates the menu choice, asks for a value, computes and displays the result with units.
**Good for:** Students who like formulas and precise output; practices input validation, conditionals, floating-point arithmetic, rounding, and units (KAS Math KY.HS.N.4-N.6).
**Sample solution (teacher key):** `verified_code/unit1/u1_unit_converter_sample.py` — menu with 3 conversions, validation loop, units, and 2-decimal rounding.
**Ideas:** Temperature, distance, time (minutes/seconds using `//` and `%`), recipe scaling (clearly labeled as approximate), study-time conversion.

### Option C — Probability / Dice Game
**What it does:** Simulates dice rolls or card draws, optionally lets the user guess or track wins/losses over several rounds, and compares experimental results with expected probability.
**Good for:** Students interested in sports, games, and probability; practices `import random`, `randint`/`choice`, loops, accumulators, and honest communication about randomness and simulation.
**Reference code:** `verified_code/unit1/u1_dice_roll.py` and `u1_probability_sim.py`.
**Ideas:** Roll two dice and track totals; guess high/low; simulate free-throw percentages; compare 60 trials vs. 6,000 trials.

### Option D — Teacher-approved alternative
Examples: a study-session planner, a library fine calculator (fictional rules), a club attendance/points tracker, a "which review activity should I do?" random picker. It must:
- be text-based and low-cost,
- use only Unit 1 concepts plus standard-library tools approved by the teacher,
- not collect real personal data,
- not provide medical, legal, financial, or safety advice,
- be small enough to finish in the project window.

**Approval rule:** Your teacher must approve your design specification before you begin coding.

---

## 3. Requirements and deliverables

### Core requirements (all students)
1. **Design specification (one page):** user, purpose, inputs (with types/ranges), outputs, rules, data structure(s), constraints, responsible design values.
2. **Pseudocode or flowchart** for the main logic, including at least one decision and one loop.
3. **Working program** (or complete paper prototype with pseudocode and trace evidence if no device is available) that:
   - reads at least one input and converts it to the right type,
   - uses at least one conditional (`if`/`elif`/`else`) or loop in a meaningful way (Core+ should use both),
   - validates at least one input (so invalid input gets a safe, clear response),
   - uses at least one list OR `random` (depending on the option; a converter may use variables only if justified),
   - produces clear, labeled output with units or scores,
   - collects no real personal data and requires no account or paid tool.
4. **Test table:** at least 6 test cases (Core: 8+) including normal, boundary, and invalid cases, with expected vs. actual results and pass/fail.
5. **Debugging log:** at least 3 entries specific to the project (plus earlier Unit 1 entries; 5 total for the unit).
6. **User feedback record:** at least 3 specific observations from a user test; at least 2 refinements implemented or planned with rationale.
7. **README:** title, what it does, how to run/use, sample run, test summary, known limitations, credits/outside help.
8. **Reflection:** 3-5+ sentences citing specific evidence (a bug, a test, a user change).
9. **Code walkthrough:** 3-minute explanation of a code segment during the showcase or conference.

### Tiered project expectations

| Element | Support | Core | Extension |
|---|---|---|---|
| Scope | 2-3 questions in a quiz or 1-2 conversions in a converter | Full option as described (4+ quiz questions or 3 conversions) | Full option plus one substantial feature (replay menu, statistics, second mode, random order) |
| Control structures | At least one loop and one condition | Meaningful use of conditionals and loops | Nested conditions or loop with multiple accumulators; justify control-structure choices |
| Data structure | One list or justified scalar variables | At least one list used appropriately (or justified variables for converter) | Two parallel lists / list of items; explain why the structure fits |
| Validation | One validation check (e.g., menu choice or yes/no) | Validation for every input that can reasonably be wrong | Validation + clear error messages + recovery without crashing |
| Tests | 4 tests (at least one of each type) | 6-8 tests covering normal, boundary, invalid, and recovery | 10+ tests; discuss coverage and one untested edge case |
| User feedback | 2 observations + 1 refinement | 3+ observations + 2 refinements | Test with two user profiles; compare tradeoffs |
| Walkthrough | Explain main flow with sentence frames | Explain a 5-line segment + one bug/fix | Explain parameters/return values and efficiency/readability tradeoff |

---

## 4. Student-friendly rubric

| Criterion | Weight | What success looks like |
|---|---|---|
| **1. Problem decomposition and design** | 15 | A specific user and purpose; clear inputs, outputs, rules, constraints; logical sub-steps; an appropriate variable/list choice explained in the design spec. |
| **2. Correctness and logic** | 20 | The program meets the requirements and produces correct outputs for valid inputs; conditionals and loops are used correctly; boundaries handled; invalid inputs get a safe, clear response. |
| **3. Testing and debugging** | 20 | A complete test table with normal, boundary, and invalid cases (expected vs. actual); bugs are diagnosed systematically; debugging log shows hypotheses and retests. |
| **4. Code quality** | 15 | Readable names, consistent indentation, clear prompts, helpful comments; no unnecessary repetition; clear, reasonably efficient logic. |
| **5. User feedback and responsible design** | 15 | User test yields specific feedback; tool is refined with evidence; output is accurate, accessible, privacy-safe, and honest about limits; alignment with the design spec is evaluated. |
| **6. Code walkthrough** | 10 | Explains what the tool does and how a segment works, including variables, control flow, and a function call; answers questions accurately. |
| **7. Documentation and reflection** | 5 | README is clear and complete (how to run/use, sample, limitations, credits); reflection cites specific evidence and identifies next steps. |

**Total: 100 points.**

### Performance bands (teacher confirms with school scale)
- 90-100: Exemplary — ready to share with a real user after teacher review.
- 80-89: Proficient — meets all core requirements with clear evidence.
- 70-79: Developing — mostly working; gaps in testing, validation, or reflection.
- Below 70: Needs revision — use teacher feedback and resubmit per policy.

---

## 5. Student submission checklist

- [ ] Approved design specification (one page)
- [ ] Pseudocode or flowchart of main logic
- [ ] Program file (or paper prototype + pseudocode + trace evidence)
- [ ] Test table with normal, boundary, and invalid cases (expected vs. actual)
- [ ] Debugging log (project entries; 5 total for Unit 1)
- [ ] User feedback record and refinement notes
- [ ] README (purpose, how to run/use, sample run, test summary, limitations, credits)
- [ ] Reflection
- [ ] Prepared 3-minute walkthrough (what it does, a 5-line segment, one bug/fix, one design choice, one limitation)

---

## 6. Teacher rubric with priority-anchor alignment (100 points)

| Criterion | Pts | 4 — Exemplary | 3 — Proficient | 2 — Developing | 1 — Beginning | 0 — Missing | Anchors |
|---|---|---|---|---|---|---|---|
| **1. Problem decomposition & design specification** | 15 (scale 15/11/7/4/0) | Specific user, purpose, inputs/outputs/rules/constraints; clear sub-steps; well-justified data structure (variable vs. list) | All required components present; clear sub-steps; reasonable data-structure justification | Some components vague or missing one; data structure weak/unjustified | Major gaps; scope unclear | No spec | [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05), [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01), [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02) |
| **2. Correctness & logic** | 20 (scale 20/15/10/5/0) | All requirements met; correct outputs; robust boundaries and invalid input; clean control flow | Requirements met; minor boundary or edge issue | Core works but some requirements/branches missing or wrong | Major logic errors; program frequently fails | Not working | [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02), [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03), [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) |
| **3. Testing & debugging evidence** | 20 (scale 20/15/10/5/0) | 8+ tests incl. normal/boundary/invalid/recovery; accurate expected vs. actual; debugging log systematically documents hypotheses/retests | 6+ tests incl. all three types; log has specific entries | 4-5 tests; limited debugging narrative | Minimal tests; no retest evidence | None | [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03), [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03), [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) |
| **4. Code quality** | 15 (scale 15/11/7/4/0) | Clear names/prompts/indentation/comments; no unnecessary repetition; readable and efficient; explains segment accurately | Readable; minor naming/comment issues | Some readability problems; hard to follow | Confusing/unreadable | None | [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23), [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14), [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) |
| **5. User feedback & responsible design** | 15 (scale 15/11/7/4/0) | Specific user observations; 2+ meaningful refinements; evaluates alignment with spec and responsible design (accessibility, accuracy, privacy, limits) | 3 specific observations; 2 refinements; responsible-design reflection | General observations; 1 refinement; limited alignment evaluation | Vague feedback; no real refinement | None | [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19), [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23), [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03) |
| **6. Code walkthrough** | 10 (scale 10/7/4/2/0) | Explains a segment accurately, including parameters/return values, control flow, data structure; answers questions | Explains main flow and a segment accurately; minor gaps | General explanation; limited connection to code | Cannot explain code | None | [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17), [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) |
| **7. Documentation & reflection** | 5 (scale 5/4/3/2/0) | Complete README; reflection cites specific evidence and next steps | Complete README; specific reflection | Partial README or general reflection | Minimal | None | [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23), [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19), [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) |

**Standards coverage:** This rubric provides primary evidence for all nine Unit 1 priority anchors: [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05), [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14), [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23), [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03), [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01), [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02), [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03), [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17), [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19). Use the practicals and labs for additional evidence, especially for students whose project choice emphasizes only some anchors.

---

## 7. Milestones and checkpoints

| Day | Milestone | Teacher checkpoint | Evidence |
|---|---|---|---|
| 16 | Choose option; decomposition worksheet | Scope check: small enough, safe, no PII | Decomposition worksheet |
| 20 | Project proposal / design plan v1 | Approve project direction | Proposal |
| 21 | Design specification + test plan | **Gate 1:** spec and 6+ tests approved | Design spec + test plan |
| 22 | Build Sprint 1: skeleton, input, validation | **Gate 2:** checkpoint 1 exit ticket | Working skeleton; 2 tested cases |
| 23 | Build Sprint 2: main logic, readability | Peer code review #1 | Revision; review notes |
| 24 | Test table (8+ cases), debugging clinic | **Gate 3:** test table completeness check | Test table; debugging log |
| 25 | User test + responsible design review | Review feedback triage | Feedback record; 2 refinements |
| 26 | Final v2 + README + test summary | Draft review as needed | Complete packet draft |
| 27 | Submission + 3-minute conference | **Gate 4:** submission checklist | Final packet; conference notes |
| 28 | Showcase & code walkthrough | Walkthrough evidence | Feedback forms; teacher notes |
| 30 | Reflection + portfolio + Unit 2 bridge | Portfolio check | Reflection; self-assessment |

### Pacing guardrails
- If the project falls behind, protect: design spec, a working core path, test table with all three test types, debugging log, user feedback/refinement, and walkthrough. Move extra features (menus, replay, statistics) to extension.
- If a device is unavailable, the paper prototype option remains fully valid; use `08_unit1_offline_fallback_kit.md`.

---

## 8. How to test your tool (student guide)

1. **Write expected outputs before running.** Use your rules and do the math by hand.
2. **Test normal cases** (typical valid inputs).
3. **Test boundary cases** (exactly at cutoffs: 1, 5, 0, 90, 100, age 12/13, 1 minute, 0 sessions).
4. **Test invalid cases** (out-of-range numbers, blank, letters, invalid menu choices) and confirm the program responds safely instead of crashing or looping forever.
5. **Record actual output** in the test table; mark pass/fail.
6. **Fix one bug at a time**, then rerun the failing test and the earlier passing tests (regression check).
7. **Show the tool to a user**, observe silently, and write down specific confusion points.

**Sample Converter test table (actual verified results):**

| Test # | Type | Input | Expected output | Actual output | Pass? |
|---|---|---|---|---|---|
| 1 | Normal | Choice 1; 100 | `100 converts to 212.00 °F.` | `100 converts to 212.00 °F.` | Yes |
| 2 | Normal | Choice 2; 32 | `32 converts to 0.00 °C.` | `32 converts to 0.00 °C.` | Yes |
| 3 | Normal | Choice 3; 10 | `10 converts to 6.21 miles.` | `10 converts to 6.21 miles.` | Yes |
| 4 | Boundary | Choice 1; -40 | `-40 converts to -40.00 °F.` | *Student verifies* | Check |
| 5 | Invalid / recovery | Choice 9, then 1; 100 | Prompt again, then `100 converts to 212.00 °F.` | `Please choose 1, 2, or 3: ... 212.00 °F.` | Yes |

**Sample Quiz test table (verified results for the teacher sample):**

| Test # | Type | Input | Expected output | Actual output | Pass? |
|---|---|---|---|---|---|
| 1 | Normal (all correct) | B, C, B, B, A; no | 5/5, 100%, "Great work!" | 5/5, 100%, "Great work!" | Yes |
| 2 | Normal (3/5) | B, C, B, A, B; no | 3/5, 60%, "Good effort..." | 3/5, 60%, "Good effort..." | Yes |
| 3 | Low score | A, A, A, A, A; no | 1/5, 20%, "Keep practicing..." | 1/5, 20%, "Keep practicing..." | Yes |
| 4 | Invalid/recovery | D, then B; C; B; B; A; no | Invalid prompt, then 5/5 | `Please enter A, B, or C:` then 5/5 | Yes |
| 5 | Wrong answer feedback | B; A; B; B; A; no | Q2 "Not quite. The correct answer is C." | Matches | Yes |

---

## 9. Student README template and reflection frame

```text
Title:

What this tool does:

How to run/use it (or how to use the paper prototype):

Sample run (input -> output):

Test summary (tests run, categories, results):

Known limitations:

Credits / outside help (include AI assistance if permitted and used):
```

**Reflection frame:**
- "My tool helps ___ by ___."
- "The most important bug I fixed was ___. I found it by ___."
- "A user changed my design when they ___; I revised ___ because ___."
- "My tool aligns with my design spec by ___; one limitation is ___."
- "One thing I would improve next is ___."

---

## 10. Sample project code, README exemplar, and strong/developing analysis (teacher key)

### 10.1 Unit Converter sample (verified)
Code: `verified_code/unit1/u1_unit_converter_sample.py`
Actual verified outputs:
- Choice 1, 100 → `100 converts to 212.00 °F.`
- Choice 2, 32 → `32 converts to 0.00 °C.`
- Choice 3, 10 → `10 converts to 6.21 miles.`
- Invalid choice 9, then 1, 100 → prompts again, then `100 converts to 212.00 °F.`

**Sample README (abbreviated):**
```text
Title: Study Unit Converter
What this tool does: Converts temperatures (C<->F) and kilometers to miles.
How to run/use it: Run u1_unit_converter_sample.py in Python 3. Enter 1, 2, or 3.
Sample run: Choose 1, enter 100 -> 100 converts to 212.00 °F.
Test summary: 5 tests; normal (C->F, F->C, km->mi), invalid choice recovery; all passed.
Known limitations: Conversion factor is rounded to 6 decimal places; no invalid-number
(e.g., text) handling yet; negative temperatures are accepted as valid.
Credits: Original class example; Python standard library only.
```

### 10.2 Quiz Game sample (verified)
Code: `verified_code/unit1/u1_interactive_tool_sample.py`
Actual verified results:
- All correct (B, C, B, B, A; no): `You scored 5 out of 5.` / `Score: 100%` / `Great work!` / `Thanks for playing!`
- 3/5 (B, C, B, A, B; no): `Score: 60%` / `Good effort. Review the missed ideas.`
- 1/5 (A, A, A, A, A; no): `Score: 20%` / `Keep practicing. You can retry the quiz.`
- Invalid answer D followed by B on Q1: prompts `Please enter A, B, or C:` and then continues.

**Support scaffold:** `verified_code/unit1/u1_quiz_support_starter.py` (verified with A, B → `Score: 2/2`). It does not yet validate choices or replay; those are appropriate next steps for a Support student or Core extension.

### 10.3 Strong vs. developing project analysis

**Strong project characteristics:**
- The design spec names a specific user and constraints (e.g., "new student using a shared cafeteria computer; plain language; no login; works keyboard-only").
- The program handles normal, boundary, and invalid inputs; error messages tell the user what to do next.
- The test table has expected outputs written before running and includes a recovery case (invalid input followed by valid input).
- The debugging log shows a hypothesis and retest, e.g., "I thought the loop wasn't updating `number`; I added a print and saw it stayed at 0; I added the re-prompt inside the loop; retested 0 then 7 → Odd."
- The user test produced a specific change, e.g., "My tester did not know they had to type `1` instead of `C`; I added the numbers to the menu labels."
- The README states a real limitation instead of claiming perfection (e.g., "Non-numeric input still crashes; I would catch that in a later version").
- The walkthrough accurately explains a 5-line segment and one bug fix without reading from notes.

**Developing project (common pattern):**
- Design spec says "for students" with vague inputs/outputs.
- Program works for one happy path; no validation; invalid input crashes or loops forever.
- Test table has only one test: "It worked."
- No debugging log or only "I fixed it."
- Reflection says "I learned a lot" with no evidence.
- Walkthrough cannot explain why a loop stops or what a function returns.
**Teacher feedback:** Narrow the scope to one user and 2-3 core paths; add one validation loop; write expected outputs before running; add one negative test; ask the student to explain the loop condition and one fix in a 2-minute conference. Revise and resubmit per policy.

---

## 11. Academic integrity, AI use, accessibility, and safety

- **Ownership and explanation:** Students should write their own code and be able to explain every part in a short walkthrough. External code, libraries, or AI help (if school policy allows) must be cited in the README/comments per school rules.
- **Process evidence:** Teachers verify understanding through conferences, walkthroughs, design specs, test tables, and debugging logs. AI-detection tools are not used as proof of misconduct.
- **Privacy/safety:** No real names, health data, or other personal information; use fictional data. Tools must not give medical, legal, financial, or safety advice. No external accounts or network calls.
- **Accessibility:** Plain-language prompts, clear error messages, labeled output with units, keyboard-only operation, no reliance on color alone. Offer a paper option and read-aloud support as needed.
- **Copyright/licensing:** Student code may use Python's standard library (`random` only; no external packages required). Any added code or media must be checked for license and cited.
- **Catholic Social Teaching lens:** Reflections may use human dignity, common good, option for the poor and vulnerable, rights and responsibilities, and care for creation to evaluate who the tool serves and who might be excluded. Keep it reflective, not devotional or preachy.

---

## 12. What needs teacher review

1. Approve the project options and any student-proposed alternative (scope, safety, privacy).
2. Confirm the rubric weights and performance bands against school grading policy; adapt if the school uses a different scale.
3. Confirm whether the teacher sample code may be shown to students before or after building (recommendation: show the converter sample structure before Day 21; keep the quiz sample solution for after students draft their own quiz design, or use the 2-question starter for Support).
4. Confirm the AI-use/attribution policy.
5. Confirm device/offline scenario: if no devices, use the paper prototype path and adjust the walkthrough to use printed code/pseudocode.
6. Confirm the user-test protocol (fictional users/classmates; no personal data; no external participants without school approval).

---

## 13. Version log

- **v0.1 (2026-12-16):** Initial project guide. Sample solutions and test tables verified in Python 3.13.5; see `verification/verification_report.md`.

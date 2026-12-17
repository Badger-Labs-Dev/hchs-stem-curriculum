# Introduction to Computer Science — Unit 1 Lesson Plans, Weeks 4-6 (Days 16-30)

**Version:** v0.1 (2026-12-16)
**Period length:** 45-50 minutes. Timings are suggestions; adjust to the school bell schedule.
**Companion files:** `01_unit1_overview_and_teacher_notes.md`, `05_unit1_student_handouts_weeks4-6.md`, `06_unit1_assessments_and_answer_keys.md`, `07_unit1_project_guide.md`, `08_unit1_offline_fallback_kit.md`, and `verified_code/unit1/`.
**Standards note:** Codes are for teacher planning; keep them out of the student-facing main flow.

---

## Week 4 — Decomposition, Lists, Built-ins, Code Reading; Mid-Unit Practical

### Day 16 — Decomposition, Stepwise Refinement, and Data-Structure Choice

**Learning targets:**
- I can break a problem into inputs, processes, outputs, and smaller sub-steps.
- I can write pseudocode before coding and choose appropriate variables or a list.
- I can explain why decomposition makes a program easier to build and test.

**Standards addressed:** [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05) (priority); [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01) (priority); [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02) (priority); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14).

**Materials:** Decomposition worksheet; Interactive Tool project options sheet (`07_unit1_project_guide.md`); index cards or sticky notes; sample project brief.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Pose a big problem: "Build a school lunch menu lookup tool." Ask: "Could you write this in one step? What are the pieces?" Collect ideas on the board. | Identify pieces (menu data, user input, matching, output, warnings). |
| Direct instruction | 12 min | Teach systematic decomposition: identify **inputs**, **processes**, **outputs**, and **sub-steps**. Model **stepwise refinement** for a small tool (e.g., a quiz game or unit converter): start with a one-sentence description, break into 4-6 steps, then expand one step into pseudocode. Introduce **procedural abstraction in pseudocode**: name a repeated sub-step (e.g., `GET_VALID_ANSWER`) and explain that in Unit 2 they will write reusable procedures/functions in Python. Teach a simple data-structure choice: one value → variable; multiple related values → list (light-touch intro). | Take notes; label the parts of the sample decomposition. |
| Guided practice | 10 min | Decompose a second teacher-chosen tool (e.g., a temperature converter or a two-question quiz) as a class. Ask: "What is the input? What is stored? What repeats? What is the output? Which data structure fits?" | Contribute to the class decomposition; write pseudocode for one sub-step. |
| Independent / team work | 16 min | Students choose an Interactive Tool option (quiz, converter, probability game, or teacher-approved alternative) and complete the decomposition worksheet: purpose, user, inputs, outputs, rules, data structure, 4-6 sub-steps, and one test idea. Teacher checks each plan for scope (small enough for 2 weeks) and safety/privacy. | Complete decomposition worksheet; draft a one-paragraph plan; peer-check with a partner. |
| Closure | 3 min | Exit ticket: "What is one sub-step in your tool, and what data does it need?" | Complete exit ticket. |

**Checks for understanding:**
- Decomposition worksheet names at least 3 inputs/outputs and 4 sub-steps.
- Data-structure choice is justified (variable vs. list).
- Project scope is realistic for 2 weeks.

**Differentiation:**
- **Support:** Provide a fill-in decomposition template (Inputs / Processes / Outputs / Sub-steps) with sentence frames; suggest a 2-3 question quiz or one-conversion converter to keep scope manageable.
- **Core:** Complete the worksheet for a standard project option.
- **Extension:** Decompose two options and justify your choice using clarity, feasibility, and user value. Identify one repeated sub-step that would become a reusable procedure in Unit 2.

**Teacher notes:**
- Keep projects small and text-based; no graphics libraries, accounts, or external data are required.
- Approve project plans early to prevent scope creep.
- Do not require `def` functions in Unit 1; keep procedural abstraction in pseudocode/design.

**Offline fallback:** Paper decomposition tree and IPO chart; index cards for steps; no device needed.

---

### Day 17 — Lists: Storing and Processing Collections (Light Introduction)

**Learning targets:**
- I can create a list, access items by index, find its length, add items with `append()`, and iterate over it.
- I can choose between separate variables and a list.
- I can trace a loop over a list.

**Standards addressed:** [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01) (priority); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) (priority); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [HS-PRO-VD-16](../../../standards/standards_reference.md#std-hs-pro-vd-16) (preview/exposure only; mastery in Unit 3).

**Materials:** `u1_list_basics.py`; `u1_list_total.py`; index cards for "human list"; list reference card; debugging log.

| Segment | Time | What the teacher does | Students do |
|---|---|---|---|
| Opening | 5 min | Ask: "If you need to store five quiz scores, would you create five variables? What if you later need 30 scores?" | Discuss repetition and maintenance; propose a list. |
| Direct instruction | 12 min | Teach list basics: `scores = [88, 92, 79]`; indexing `scores[0]`, `scores[-1]`; `len(scores)`; `scores.append(95)`; `for score in scores:`. Run `u1_list_basics.py` and verify outputs: `[88, 92, 79]`, `3`, `88`, `79`, `[88, 92, 79, 95]`, then `Score: 88` through `Score: 95`. Run `u1_list_total.py` and verify: `Total: 354`, `Average: 88.5`, `Highest: 95`, `Lowest: 79`. Explain that lists are 0-indexed and mutable. Note: Unit 3 will cover list methods, tuples, dictionaries, and files in depth. | Take notes; trace list indexes and appends; predict outputs. |
| Guided practice | 10 min | Draw a list as a row of boxes indexed 0, 1, 2... on the board. Trace appending and indexing. Ask: "What happens if you use `scores[3]` before appending?" (IndexError in real Python; preview the error type.) | Draw/trace; predict outputs; identify index positions. |
| Independent / team work | 15 min | Students write a program that stores 4-5 fictional scores/ratings in a list, loops to compute the total and average, and prints the result. Add a check (e.g., "Above 80?"). Test with two different lists. | Write, trace, run, test, log. |
| Closure | 4 min | Check #5: given `items = ["pencil", "paper", "eraser"]`, what is `items[1]`, `len(items)`, and `items[-1]`? (`paper`, `3`, `eraser`). | Complete check. |

**Checks for understanding:**
- Correct list literal, indexing, `len`, and iteration.
- Program produces correct total/average and handles the chosen list.
- Check #5 correct.

**Differentiation:**
- **Support:** Provide a list starter with the first values entered; a reference card showing index positions; use one list and one loop only.
- **Core:** Complete the list summary program with two test lists.
- **Extension:** Write a loop to find the maximum value without using `max()`, then compare your result and readability with `max(scores)`. Explain which is clearer and why.

**Teacher notes:**
- Stay light on list methods: literal, index, `len`, `append`, iterate. Save insertion/removal/slicing and dictionaries for Unit 3.
- Watch for confusing `len(list)` (number of items) with the last index (`len(list) - 1`).

**Offline fallback:** Index cards laid in a row labeled 0, 1, 2...; append a card; trace the loop on paper. Partner acts as the interpreter.

---

### Day 18 — Built-in Functions, Parameters/Return Values, and `random`

**Learning targets:**
- I can explain the roles of arguments/parameters and return values when calling a function.
- I can use `len`, `int`, `float`, `round`, `print`, and `input`.
- I can import `random`, use `randint` and `choice`, and explain why simulation results vary.

**Standards addressed:** [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) (priority); [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14).

**Materials:** `u1_builtin_functions.py`; `u1_dice_roll.py`; `u1_probability_sim.py`; "function machine" cards; dice or decks of cards for offline simulation.

| Segment | Time | What the teacher does | Students do |
|---|---|---|---|
| Opening | 5 min | Ask: "What is the difference between `len('cat')` and `print('cat')`?" One gives back `3`; the other displays `cat` and gives back `None`. | Predict; discuss "return value" vs. "display". |
| Direct instruction | 12 min | Teach function-call anatomy: `function_name(argument)`; arguments supply values to parameters; the call returns a value. Run `u1_builtin_functions.py` and verify: `Length of 'cat': 3`, `Integer value of '42': 42`, `Float value of '3.5': 3.5`, `Rounded 3.14159 to 2 places: 3.14`, `This print returns None.`, `Return value stored in result: None`. Teach `import random`: `random.randint(1, 6)` includes both endpoints; `random.choice(["A", "B", "C"])` picks one item; `random.seed(7)` makes results reproducible for testing. Run `u1_dice_roll.py` (seed 7 → `You rolled 3 and 2. Total: 5`). Run `u1_probability_sim.py` (seed 2026, 6000 rolls → 964 sixes, 0.161; theoretical 0.167). Explain why experimental probability varies around the theoretical value and why more trials usually reduce variation. | Take notes on parameters/return values; trace function calls; observe simulation output. |
| Guided practice | 10 min | Evaluate expressions as a class: `len("Python")`, `int("42") + 8`, `round(3.14159, 2)`, `random.randint(1, 6)` (range of possible values). Ask: "Which function prints? Which function returns a value we can store?" | Evaluate; classify print vs. return. |
| Independent / team work | 15 min | Students build a small random tool: a dice roller, a random-study-prompt picker, or a "pick a review question" program that uses `random.choice` or `randint`. If they run a simulation, record trial count and result; test with a fixed seed and without a seed. | Write, test, record results, explain variation. |
| Closure | 4 min | Exit ticket: "What does `input()` return? What does `print()` return? What does `random.randint(1, 6)` include?" | Complete exit ticket. |

**Checks for understanding:**
- Correctly distinguishes `print()` (displays, returns `None`) from value-returning functions.
- Random program runs; student can explain why repeated runs differ (unless seeded).
- Exit ticket: `input()` returns a string; `print()` returns `None`; `randint(1, 6)` includes 1 and 6.

**Differentiation:**
- **Support:** Provide a function reference card (`print`, `input`, `int`, `float`, `len`, `round`, `range`, `random.randint`, `random.choice`) with what each takes and returns; a dice-roller starter.
- **Core:** Build the random tool and record results.
- **Extension:** Compare 60 trials vs. 6,000 trials (or a teacher-provided output) and explain accuracy/limitations. Justify a simulation design choice (trial count, metric) using correctness, clarity, and efficiency.

**Teacher notes:**
- No external libraries beyond the Python standard library (`random`).
- `random.randint(a, b)` includes both endpoints; this is a common quiz point and a frequent source of off-by-one errors.
- If students ask about true randomness, explain that `random` is pseudorandom and sufficient for classroom simulations; cryptographic randomness is a separate topic.

**Offline fallback:** "Function machine" cards (input → parameter → function → return value); roll dice or draw cards and tally results on a paper frequency table; compare with theoretical probability.

---

### Day 19 — Code Reading: Parameters, Return Values, and Data Structures

**Learning targets:**
- I can read a segment of code line by line and explain what it does in plain English.
- I can identify variables, control flow, data structures, and the roles of parameters/return values in a code segment.
- I can complete a trace table without running the code.

**Standards addressed:** [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) (priority); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19).

**Materials:** `u1_code_reading_sample.py`; `u1_list_total.py`; Code Reading Stations cards (4 stations); trace-table template.

| Segment | Time | What the teacher does | Students do |
|---|---|---|---|
| Opening | 5 min | Display `u1_code_reading_sample.py` without running it: "What does this program print?" Give 60 seconds. | Predict individually; compare with a partner. |
| Direct instruction | 12 min | Teach the **Read → Predict → Trace → Explain** routine. Model it on `u1_code_reading_sample.py`: trace `number` through `range(1, 5)` (1, 2, 3, 4); only even numbers (2, 4) add `number * 2`; total = 4 + 8 = 12; output `12`. Model `u1_list_total.py`: identify the list, the loop, `len(scores)` as an argument whose return value is 4, and `round`/formatting. Explain that user-defined functions with parameters come in Unit 2, but built-in calls already use parameters and return values. | Follow the trace; write the plain-English explanation. |
| Guided practice | 10 min | Read a second short segment as a class. Ask students to identify: What is the input? What is stored? What repeats? What is the output? Where is a function call with a return value? | Answer; annotate the code. |
| Independent / team work | 16 min | **Code Reading Stations** (4 stations, 4 minutes each): (1) arithmetic/types, (2) if/elif, (3) for/while accumulator, (4) list iteration. At each station: predict output, complete a trace table, write a one-sentence plain-English explanation. | Rotate through stations; complete trace and explanation; check against answer key after. |
| Closure | 3 min | Check #6: what is the output of `print(round(10 / 4, 1))`? (`2.5`) What does `len(["a", "b", "c"])` return? (`3`). | Complete check. |

**Checks for understanding:**
- Trace table rows match the actual iteration values.
- Plain-English explanation captures purpose, not just syntax.
- Check #6 correct.

**Differentiation:**
- **Support:** Provide trace tables with the first row completed, a sentence frame ("This code ___; it repeats ___; it prints ___"), and shorter snippets.
- **Core:** Complete all four stations with traces and explanations.
- **Extension:** Write your own 5-7 line code segment that includes a loop, a condition, and a function call; trade with a partner and trace each other's code.

**Teacher notes:**
- Reading code is a separate skill from writing code; give it dedicated time and celebrate accurate verbal explanations.
- Encourage students to say what a segment *would do for a user*, not just list variable values.

**Offline fallback:** Printed code station cards and trace tables; no device needed.

---

### Day 20 — Mid-Unit Practical (Quiz 1) and Project Proposal

**Learning targets:**
- I can demonstrate code tracing, bug fixing, short program writing, and algorithm evaluation.
- I can submit a project proposal/design plan for the Interactive Tool.

**Standards addressed (assessed):** [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01); [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03).

**Materials:** Mid-Unit Practical (Quiz 1) and answer key; reference sheet (operators/syntax only); project proposal template; conference sign-up.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 4 min | Quick retrieval: "What does a trace table show, and what are the three parts of an accumulator?" Pairs compare. | Recall and compare; ask clarifying questions. |
| Direct instruction | 3 min | Explain Quiz 1 structure, scoring, allowed reference sheet, no notes/answer keys, accessibility supports, and the project-proposal expectation. | Listen; note what is allowed. |
| Guided practice | 4 min | Model one Part A trace step and one project-proposal scope check (user, inputs/outputs, one data structure). | Practice one trace step with a partner; check proposal scope; ask questions. |
| Independent work (assessment) | 26 min | Administer **Mid-Unit Practical (Quiz 1, 40 points)**: Part A trace/predict (12), Part B find/fix (8), Part C write a short program (10), Part D design/data structure (5), Part E evaluate/troubleshoot (5). Read aloud or provide Support version per IEP/504. | Complete Quiz 1 independently. |
| Independent / team work | 10 min | Students begin the project proposal (one-page design plan v1) using the decomposition worksheet and project options sheet. Check that every student has a realistic, privacy-safe project idea. | Draft project proposal; choose tier; sign up for a teacher checkpoint. |
| Closure | 3 min | Exit ticket: "Which project option did you choose and why? What is one part you need help with?" | Complete exit ticket. |

**Checks for understanding:**
- Quiz 1 scored with the key/rubric; record priority-anchor evidence for the traceability matrix.
- Project proposal identifies user, purpose, inputs/outputs, and a data structure.
- Use quiz results to form clinic groups for Days 21-24.

**Differentiation:**
- **Support:** Provide the Support version of Quiz 1 (trace table with first row, word bank, sentence frames; same standards, reduced barriers). Allow oral response/extra time per IEP/504.
- **Core:** Standard Quiz 1.
- **Extension:** Complete the optional optimization/evaluation challenge (e.g., compare loop vs. formula in Part D or write an additional test case that would catch an off-by-one error).

**Teacher notes:**
- Do not grade the proposal heavily; use it as a gate to ensure project scope is appropriate.
- Protect quiz integrity: keep keys secured; use alternate forms if students are absent.

**Offline fallback:** Quiz 1 and project proposal are fully paper-based; no device needed.

---

## Week 5 — Interactive Tool Project Build and Iteration

### Day 21 — Project Design Specification and Test Plan

**Learning targets:**
- I can write a clear design specification (user, purpose, inputs, outputs, rules, constraints).
- I can write a test plan with normal, boundary, and invalid cases.
- I can identify responsible design values for my tool (accuracy, clarity, accessibility, privacy, honesty).

**Standards addressed:** [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01) (priority); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03) (priority); [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05) (priority); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) (priority); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23).

**Materials:** Interactive Tool project guide (`07_unit1_project_guide.md`); design spec and test plan templates; `u1_unit_converter_sample.py`; `u1_interactive_tool_sample.py` (teacher reference).

| Segment | Time | What the teacher does | Students do |
|---|---|---|---|
| Opening | 5 min | Ask: "What makes a tool easy to use for a real person?" Collect ideas: clear prompts, sensible errors, plain language, no confusing steps, honest results, accessible text. | Brainstorm usability and responsible-design values. |
| Direct instruction | 12 min | Teach the design specification components: title, user, purpose, inputs (types and valid ranges), outputs, rules, data structures, constraints, responsible design values. Teach test-case design: **normal** (typical valid input), **boundary** (edge of valid range), and **invalid** (out-of-range or unexpected input). Model a test plan for `u1_unit_converter_sample.py`: choice 1 + 100°C → `212.00 °F`; choice 2 + 32°F → `0.00 °C`; choice 3 + 10 km → `6.21 miles`; invalid choice 9 then 1. Model a user-feedback question set. | Take notes; help build the class test plan. |
| Guided practice | 10 min | Review the two sample project structures (`u1_unit_converter_sample.py` and `u1_interactive_tool_sample.py`) and ask: "Which data structures does each use? What are the normal/boundary/invalid tests? How does each handle bad input?" | Analyze sample; identify tests and design choices. |
| Independent / team work | 16 min | Students complete the one-page design specification and test plan (minimum 6 tests: 2 normal, 2 boundary, 2 invalid). Teacher checkpoints approve each plan. Students start a project folder or paper packet. | Write spec + test plan; conference with teacher; begin project skeleton. |
| Closure | 2 min | Exit ticket: "What is one boundary case for your tool, and what should happen?" | Complete exit ticket. |

**Checks for understanding:**
- Design spec clearly identifies user, inputs, outputs, rules, and data structure.
- Test plan includes all three categories (normal, boundary, invalid) and expected outputs.
- Teacher checkpoint sign-off.

**Differentiation:**
- **Support:** Use the project template with prompts; if building a quiz, use `u1_quiz_support_starter.py` (2 questions) and add one question. Provide sample test cases; require 4 tests instead of 6 (still including one of each type).
- **Core:** Full design spec and 6+ tests.
- **Extension:** Add a second mode/menu or a replay feature to the design; identify which tests would catch regressions in the original mode.

**Teacher notes:**
- Approve each design before students build to prevent scope creep and unsafe/unethical ideas.
- No personal data collection, no external accounts, no network calls. Remind students that their tools will be tested with fictional data only.

**Offline fallback:** Paper design spec, flowchart/pseudocode, and test plan; partner can act as the "computer" for a paper prototype.

---

### Day 22 — Build Sprint 1: Skeleton, Inputs, and Validation

**Learning targets:**
- I can build a working program skeleton with input collection and validation.
- I can implement at least one core decision or loop and test it.
- I can log progress and bugs systematically.

**Standards addressed:** [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05); [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01); [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14).

**Materials:** Project files or paper packets; computers/Python (or offline packets); checkpoint 1 checklist; debugging log.

| Segment | Time | What the teacher does | Students do |
|---|---|---|---|
| Opening | 5 min | Model incremental building: start with a tiny skeleton, run it, add one feature, run it again. Explain why building in small pieces makes debugging easier. | Observe; identify the smallest first feature in their own project. |
| Direct instruction | 8 min | Review checkpoint 1 expectations: program runs; user is prompted clearly; inputs are converted and validated; at least one decision or loop is implemented; first tests are recorded. Review input validation pattern and common bugs (missing `int()`, loop update missing, `elif` order). | Check own plan against the checkpoint list. |
| Guided practice | 5 min | Quick clinic (choose based on Quiz 1): input conversion, validation loops, or branch order. | Attend/complete mini-practice as needed. |
| Independent / team work | 25 min | Students build Sprint 1. Teacher circulates with the checkpoint list and asks "What does this line do? What have you tested?" If pairing, define driver/navigator roles and switch halfway. Students add at least 2 test results to the test table and write debugging log entries. | Build, test, log, checkpoint. |
| Closure | 4 min | Checkpoint 1 exit ticket: "What works now? What does not work yet? What is your next step?" | Complete exit ticket; show teacher if requested. |

**Checks for understanding:**
- Program skeleton runs and reads/converts/validates input.
- At least one core decision or loop works and is tested.
- Checkpoint 1 completed; debugging log updated.

**Differentiation:**
- **Support:** Provide a starter file with comments and one working input section; focus on completing the core happy path with one validation check.
- **Core:** Complete checkpoint 1 as described.
- **Extension:** Add a menu or replay loop, or implement an additional validation edge case; explain the tradeoff between extra features and clarity.

**Teacher notes:**
- Reward small verified progress over large unverified code.
- If a student is stuck for more than 5 minutes, use the debugging process together rather than typing the fix for them.

**Offline fallback:** Paper prototype: write pseudocode/screen storyboard; partner acts as the computer while the designer traces two inputs.

---

### Day 23 — Build Sprint 2: Main Logic, Readability, and Peer Code Review

**Learning targets:**
- I can implement the main logic of my tool using conditionals, loops, lists, and/or random as needed.
- I can improve readability (clear names, indentation, comments, prompts).
- I can give and use specific peer code-review feedback.

**Standards addressed:** [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) (priority); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) (priority); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19).

**Materials:** Project files; readability checklist; peer code review form; `u1_interactive_tool_sample.py` as a teacher reference.

| Segment | Time | What the teacher does | Students do |
|---|---|---|---|
| Opening | 5 min | Show two versions of the same logic: one with cryptic names and no indentation/clarity, one with clear names and comments. Ask: "Which is easier to debug? Why?" | Compare; name readability features. |
| Direct instruction | 8 min | Teach a readability checklist: descriptive variable names; consistent indentation; clear prompts; comments explaining *why*, not restating every line; no copy-pasted duplicate logic; clear output labels and units. Explain the tradeoff between concise code and clear code ([H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) clarity). Explain what peer review looks for and how to phrase feedback. | Take notes; apply checklist to own code. |
| Guided practice | 5 min | Model a short code review of a teacher sample: identify one strength, one readability issue, and one test gap. | Observe; ask questions. |
| Independent / team work | 25 min | Students complete their main logic, run their test table, and participate in peer review #1 (15 minutes max): swap code/projects, complete the review form, and discuss. Each designer revises at least one item and adds a debugging log entry. | Build, test, review, revise, log. |
| Closure | 4 min | Exit ticket: "One readability improvement I made today, and one question my reviewer asked." | Complete exit ticket. |

**Checks for understanding:**
- All required project features are implemented or explicitly in progress.
- Readability checklist addressed; peer review is specific.
- Tests updated; at least one revision made based on review.

**Differentiation:**
- **Support:** Provide a readability checklist with examples and a review form with sentence frames; focus on completing the core path and one revision.
- **Core:** Complete main logic, full peer review, and revision.
- **Extension:** Refactor duplicate logic into clearer repeated steps or a list-based structure; explain how readability and maintainability improve.

**Teacher notes:**
- Do not let peer review turn into editing someone else's file; reviewers describe issues and ask questions.
- Reinforce that code is read by humans as well as run by machines.

**Offline fallback:** Printed code/pseudocode exchange; reviewers annotate line numbers and write specific questions; partner acts as the computer on the test table.

---

### Day 24 — Testing, Boundary Cases, and Debugging Clinic

**Learning targets:**
- I can build and run a complete test table with normal, boundary, and invalid cases.
- I can compare expected vs. actual results and isolate bugs.
- I can fix bugs systematically and retest to make sure old cases still pass.

**Standards addressed:** [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03) (priority); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) (priority); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19).

**Materials:** Test-table template; debugging log; sample defective program; `u1_quiz2_part_c_buggy.py` (teacher example of an infinite-loop bug); project files.

| Segment | Time | What the teacher does | Students do |
|---|---|---|---|
| Opening | 5 min | Ask: "What is a boundary case?" Collect examples: age exactly 12, weight exactly 1 lb, 0 items, score 100, blank or invalid choice. | Suggest boundary cases for their own tool. |
| Direct instruction | 10 min | Teach test-table columns: Test ID, purpose (normal/boundary/invalid), input, expected output, actual output, pass/fail, notes. Teach regression checking: after a fix, rerun earlier tests. Model a debugging clinic on a sample bug (e.g., validation loop that doesn't re-read input, or division by zero when count is 0): reproduce → read/trace → isolate → hypothesize → fix → retest → record. | Copy test-table format; follow the model debugging sequence. |
| Guided practice | 5 min | Students write two additional boundary/invalid tests for a sample tool before touching their own code. | Write tests; compare with a partner. |
| Independent / team work | 25 min | Students complete a test table with at least 8 cases (including at least 2 boundary and 2 invalid), run them, fix failing cases, and update the debugging log with a clear troubleshooting narrative. Teacher circulates for debugging conferences. | Test, debug, fix, retest, document. |
| Closure | 5 min | Check #7: submit the test table to the teacher for a quick completeness check. Exit ticket: "Which bug was hardest to find, and what test revealed it?" | Complete check and exit ticket. |

**Checks for understanding:**
- Test table has normal, boundary, and invalid cases with expected vs. actual and pass/fail.
- Debugging log entry shows hypothesis and retest.
- Previously passing tests still pass after fixes.

**Differentiation:**
- **Support:** Provide a test case starter list and a trace table with the first row filled; focus on 5 tests (including one of each type).
- **Core:** Complete 8+ tests and debugging log.
- **Extension:** Evaluate test coverage: what input combinations are still untested? Add a test that would catch a subtle bug (e.g., whitespace/case in a yes/no answer or a value at the exact boundary). Explain limitations of your testing.

**Teacher notes:**
- Test tables are strong evidence for [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03) and [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19); collect them as part of the project.
- Remind students that "I tested it once and it worked" is not enough evidence; the test must match the requirement.

**Offline fallback:** Paper test execution: partner acts as the computer for each test; trace failing cases. No device needed.

---

### Day 25 — User Feedback and Responsible Design Review

**Learning targets:**
- I can conduct a short user test and record specific usability feedback.
- I can evaluate my tool against its design specifications and responsible design values.
- I can triage feedback into must-fix vs. nice-to-have improvements.

**Standards addressed:** [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) (priority); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) (priority); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09) (supporting from Unit 0).

**Materials:** User-testing protocol; feedback form; responsible-design checklist (plain language, accessibility, privacy, accuracy, honesty); project files.

| Segment | Time | What the teacher does | Students do |
|---|---|---|---|
| Opening | 5 min | Ask: "What would make this tool frustrating for a first-time user?" Prompt for specific barriers: confusing prompts, unclear errors, too many choices, output without units, text that is hard to read, asking for unnecessary information. | Brainstorm usability and accessibility issues. |
| Direct instruction | 10 min | Teach a short **user test protocol**: give the user a task, ask them to think aloud, observe silently, record where they hesitate or get confused, and ask "What did you expect here?" Do not explain the tool during the test. Teach responsible design values: accurate output (especially for converters/probability), plain language, clear errors, accessibility, no unnecessary personal data, honesty about randomness/uncertainty. Teach feedback triage: must-fix (wrong, confusing, inaccessible, privacy risk) vs. nice-to-have. | Take notes; practice asking a neutral user-test question. |
| Guided practice | 5 min | Model a 3-minute user test on `u1_unit_converter_sample.py`; classify the feedback as must-fix or nice-to-have. | Observe; classify feedback. |
| Independent / team work | 25 min | Students exchange tools (or use the paper prototype) and conduct a 5-minute user test. They record at least 3 specific feedback items, triage them, and implement at least 2 high-value refinements. They add a user-feedback/refinement section to their project packet. | Test, record, triage, refine, document. |
| Closure | 5 min | Exit ticket: "One thing I changed because of a user, and why it matters for responsible design." | Complete exit ticket. |

**Checks for understanding:**
- User-test notes contain specific observations (not just "it was good").
- At least two refinements implemented or planned with rationale.
- Reflection connects a change to a responsible-design value (clarity, accuracy, accessibility, privacy, honesty).

**Differentiation:**
- **Support:** Provide a feedback form with sentence frames ("When I typed ___, I expected ___. Instead, ___.") and require 2 refinements.
- **Core:** Complete 3+ feedback items, triage, and 2 refinements.
- **Extension:** Test with two user profiles (e.g., a first-time user and a user in a hurry) and compare feedback; evaluate a tradeoff between speed/clarity and features.

**Teacher notes:**
- Use fictional data only during user tests; no real personal information should be entered into any tool.
- Remind students that a user's confusion is feedback about the design, not an insult.
- If time is short, the teacher can act as a user for several students; the paper prototype works well for this.

**Offline fallback:** Paper prototype usability test: the user follows the flowchart/pseudocode while the tester notes confusion and asks what they expected; revise the paper prototype.

---

## Week 6 — Refine, Document, Showcase, Final Practical

### Day 26 — Refine, Document, and Verify Alignment

**Learning targets:**
- I can finalize version 2 of my tool and verify it against my design specifications and test plan.
- I can write a short README (purpose, how to run/use, sample run, known limitations).
- I can evaluate correctness, effectiveness, usability, and responsible design.

**Standards addressed:** [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) (priority); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03) (priority); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) (priority); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) (priority); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05).

**Materials:** Project guide; README template (in project guide and student handout); test summary template; sample README for `u1_interactive_tool_sample.py` or `u1_unit_converter_sample.py`.

| Segment | Time | What the teacher does | Students do |
|---|---|---|---|
| Opening | 5 min | Ask: "What belongs in a README a real user would actually read?" Collect: title, what it does, how to run/use, sample input/output, known limitations, credits/attribution. | Brainstorm README contents; notice plain-language need. |
| Direct instruction | 10 min | Model a short README and test summary for a sample tool. Teach alignment evaluation: Does the program match each item in the design spec? Do the test results support the claim? Are outputs accurate and clearly labeled (units, score, feedback)? Are error messages helpful and safe? Are there responsible-design limits (e.g., simulation varies; tool is not medical/financial advice)? | Take notes; identify alignment criteria. |
| Guided practice | 5 min | Review a sample reflection paragraph and identify where it cites specific test/user evidence rather than vague claims. | Critique the sample; revise one sentence to be more specific. |
| Independent / team work | 25 min | Students finalize version 2, rerun all tests, write the README and test summary, and complete the alignment/reflection section. They verify no personal data is collected and prompts are accessible. | Finalize, test, document, reflect. |
| Closure | 5 min | Exit ticket: "What is one limitation of your tool that a user should know?" | Complete exit ticket. |

**Checks for understanding:**
- Final v2 matches design spec; all test cases recorded and passing or explained.
- README is clear, plain-language, and includes how to run/use and known limitations.
- Reflection cites specific evidence (test results, user feedback).

**Differentiation:**
- **Support:** Provide a README fill-in template and test summary frame; accept a shorter reflection focused on one bug fix and one user change.
- **Core:** Complete final v2, README, test summary, and reflection.
- **Extension:** Add a replay/menu feature or optimize a repeated step; explain the tradeoff and what new tests were needed.

**Teacher notes:**
- Keep documentation honest: if a feature was not completed, say so under "known limitations."
- This day's evidence strongly supports [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) and [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); make sure the alignment section is completed, not skipped.

**Offline fallback:** Paper README and test summary; trace tables serve as test evidence; no device needed.

---

### Day 27 — Final Checks, Submission Checklist, and Conferences

**Learning targets:**
- I can verify that my project packet is complete and ready for submission.
- I can explain a short segment of my code and one bug I fixed.
- I can use teacher conference feedback to make a final correction if needed.

**Standards addressed:** [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19).

**Materials:** Submission checklist (project guide); conference sign-up; project files/paper packets; rubric copies.

| Segment | Time | What the teacher does | Students do |
|---|---|---|---|
| Opening | 5 min | Walk through the submission checklist. Clarify that a complete packet includes design spec, code (or paper prototype), test table, debugging log, user feedback/refinement notes, README, reflection, and attribution. | Check off items they already have. |
| Direct instruction | 8 min | Model a 3-minute code walkthrough: "What the tool does → one 5-line segment → one bug and how I found it → one design choice → one limitation." Explain how conferences verify understanding and authorship (no reliance on AI detection). | Note the walkthrough structure; choose a code segment. |
| Guided practice | 5 min | Pair rehearsal of the 3-minute walkthrough; partner asks one "why" question. | Rehearse; refine explanation. |
| Independent / team work | 25 min | Students finish missing items, submit the project packet, and attend short teacher conferences (3 minutes each; others continue independent work or help peers). Teachers record evidence for priority anchors and note any missing pieces. | Complete checklist; submit; conference; correct gaps. |
| Closure | 5 min | Exit ticket: "One bug I fixed and how I found it." | Complete exit ticket. |

**Checks for understanding:**
- Submission checklist complete.
- Student can explain a code segment and a bug fix accurately in a short conference.
- Teacher records evidence for [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17), [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03), [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19), etc.

**Differentiation:**
- **Support:** Provide a prioritized checklist (must-have items first); allow the explanation to use a flowchart or read from notes; conduct a shorter, scaffolded conference.
- **Core:** Complete packet and walkthrough.
- **Extension:** Mentor a peer on a debugging issue or prepare an additional demo of an advanced feature.

**Teacher notes:**
- Use conference notes/code walkthroughs (not style-detection tools) to verify understanding.
- Keep teacher conferences brief; students can peer-review while waiting.

**Offline fallback:** Paper projects are fully acceptable with pseudocode/flowchart, paper test tables, and printed code; the walkthrough uses the paper packet.

---

### Day 28 — Showcase and Code Walkthroughs

**Learning targets:**
- I can explain how my code works, including a segment with variables, control flow, and a function call.
- I can give specific, respectful feedback to peers.
- I can evaluate peers' tools for correctness, usability, and responsible design.

**Standards addressed:** [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) (priority); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) (priority); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) (priority); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14).

**Materials:** Showcase schedule; peer feedback forms; printed code/pseudocode for offline; rubric copies.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 4 min | Set norms for specific, kind, useful feedback. Give question stems: "What happens if ___?" "How does the user know ___?" "Which test would show ___?" | Review stems; prepare 1-minute demo. |
| Direct instruction | 5 min | Model a 3-minute walkthrough and 2-minute Q&A. Emphasize explaining what the code does for the user, then the logic. | Observe; note the walkthrough structure. |
| Guided practice | 5 min | Lead a quick pair rehearsal: each student explains one code segment for 1 minute using the sentence frame; partners give one specific feedback note. | Rehearse one segment; give and receive one feedback note. |
| Independent / team work | 28 min | Small-group showcases (groups of 4-5; 3 min per student + 2 min feedback/Q&A). Each student completes a feedback form for at least two peers. Teacher circulates and collects evidence for [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) and [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) via brief questions. | Present; answer questions; give feedback. |
| Closure | 3 min | Exit ticket: "One idea I would borrow from a peer, and one insight I had about my own tool." | Complete exit ticket. |

**Checks for understanding:**
- Walkthrough accurately explains a code segment and its controls/data.
- Peer feedback forms are specific (question or suggestion, not just praise).
- Teacher notes capture code-reading evidence for students who did not present yet.

**Differentiation:**
- **Support:** Provide a walkthrough sentence frame and allow the student to point to a flowchart; allow paired presentations if appropriate.
- **Core:** Complete the walkthrough and peer feedback.
- **Extension:** Lead a "bug hunt" challenge where peers try to find an untested edge case.

**Teacher notes:**
- If time is tight, split showcases across Day 27 and Day 28 or use two concurrent groups.
- Ensure quiet students get a scheduled slot; do not let the same students dominate.

**Offline fallback:** Printed code or pseudocode walkthroughs; peer feedback on paper. No device needed.

---

### Day 29 — Unit 1 Final Practical (Quiz 2)

**Learning targets:**
- I can demonstrate mastery of Unit 1 priority anchors through code reading/tracing, bug fixing/testing, algorithm evaluation, and decomposition/responsible design.

**Standards addressed (assessed):** [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01); [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19).

**Materials:** Unit 1 Final Practical (Quiz 2) and answer key; reference sheet (syntax/operators only); calculators optional; accessible versions.

| Segment | Time | What the teacher does | Students do |
|---|---|---|---|
| Opening | 3 min | Quick retrieval: "Name one debugging step and one type of test case." Prepare materials for the practical. | Recall; prepare materials; ask questions. |
| Direct instruction | 2 min | Review Quiz 2 structure, scoring, allowed reference sheet, no notes/answer keys, and accessibility supports. | Listen; check materials. |
| Guided practice | 3 min | Model one trace-table entry and one Part B explanation using the reference sheet. | Practice one quick trace entry; ask clarifying questions. |
| Independent work (assessment) | 35 min | Administer **Unit 1 Final Practical (Quiz 2, 40 points)**: Part A code reading/trace (10), Part B predict/explain (6), Part C find/fix + test (8), Part D algorithm evaluation (6), Part E decomposition & responsible design (10). Read aloud/provide Support version per IEP/504. | Complete Quiz 2 independently. |
| Closure | 2 min | Collect quizzes; preview Day 30 reflection and portfolio completion. | Submit quiz. |

**Checks for understanding:**
- Quiz 2 scored with the key/rubric; record priority-anchor evidence.
- Students below proficiency on an anchor are offered targeted reteaching/retake per policy.

**Differentiation:**
- **Support:** Provide the Support version (trace table with first row, word bank, sentence frames; same standards). Read aloud/extra time/oral response per IEP/504.
- **Core:** Standard Quiz 2.
- **Extension:** Optional challenge: design a test plan for a complicated rule set or optimize a loop vs. formula solution with justification.

**Teacher notes:**
- Keep the assessment low-risk and growth-oriented; it is one piece of evidence alongside the project and labs.
- Secure keys; create an alternate version of arithmetic values for absent students if needed.

**Offline fallback:** Quiz 2 is entirely paper-based; no device needed.

---

### Day 30 — Reflection, Portfolio, Bridge to Unit 2; Buffer/Retakes

**Learning targets:**
- I can reflect on my growth in programming, debugging, and design.
- I can organize my Unit 1 portfolio and identify evidence of my learning.
- I can explain how functions/modular design in Unit 2 could improve my tool.

**Standards addressed:** [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) (reflection/portfolio evidence).

**Materials:** Reflection frame; portfolio checklist; self-assessment; Unit 1 project and assessments; Unit 2 preview (functions).

| Segment | Time | What the teacher does | Students do |
|---|---|---|---|
| Opening | 5 min | Ask: "What is one bug you are proud of finding? What did you learn from it?" Allow 2-3 volunteers to share. | Share or reflect privately. |
| Direct instruction | 8 min | Guide the reflection frame: what I can do now; a piece of code I understand that I did not understand before; how I debug; how I used feedback; what I would change next. Preview Unit 2: identify repeated or reusable steps in their project and imagine naming them as functions (`get_valid_number()`, `show_menu()`). Explain that functions reduce repetition and make testing easier. | Take notes; scan their project for repeated steps. |
| Guided practice | 5 min | Model one reflection sentence frame citing a specific bug and test result; pairs check one portfolio checklist item and one possible function idea. | Draft one reflection sentence; check a portfolio item with a partner; test one function idea. |
| Independent / team work | 23 min | Students complete the Unit 1 reflection and self-assessment, assemble the portfolio (design spec, code/paper prototype, test table, debugging log, user feedback, README, quizzes, reflection), and complete the "bridge to Unit 2" task: name two sub-steps that could become functions. Teachers hold optional retake/conference slots. | Reflect; assemble; identify two function ideas. |
| Closure | 4 min | Exit ticket: "Name one part of your project that could become a reusable function in Unit 2." | Complete exit ticket. |

**Checks for understanding:**
- Portfolio complete against checklist.
- Reflection is specific and cites evidence (a bug, a test, a user change).
- Exit ticket names a plausible reusable sub-step ([H-AP-05](../../../standards/standards_reference.md#std-h-ap-05) bridge).

**Differentiation:**
- **Support:** Provide reflection sentence frames and a portfolio checklist with checkboxes; help sequence the portfolio pieces.
- **Core:** Complete reflection, portfolio, and bridge task.
- **Extension:** Write a one-paragraph plan for refactoring the project into 2-3 functions in Unit 2, naming inputs and return values for each.

**Teacher notes:**
- Use this day as built-in buffer if earlier days slipped; protect the reflection/portfolio minimum.
- Celebrate growth and specific debugging persistence. Avoid comparing students' projects publicly.

**Offline fallback:** Paper portfolio and reflection; all materials can be completed without devices.

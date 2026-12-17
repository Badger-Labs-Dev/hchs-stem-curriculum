# Introduction to Computer Science — Unit 1 Lesson Plans, Weeks 1-3 (Days 1-15)

**Version:** v0.1 (2026-12-16)
**Period length:** 45-50 minutes. Timings are suggestions; adjust to the school bell schedule.
**Companion files:** `01_unit1_overview_and_teacher_notes.md`, `04_unit1_student_handouts_weeks1-3.md`, `06_unit1_assessments_and_answer_keys.md`, `08_unit1_offline_fallback_kit.md`, and `verified_code/unit1/`.
**Standards note:** Codes are for teacher planning; keep them out of the student-facing main flow.

---

## Week 1 — Programs, Variables, Input/Output, Expressions, and Strings

### Day 1 — From Algorithms to Programs; First Python Program

**Learning targets:**
- I can explain how a program is an algorithm written in a precise language.
- I can describe the input-process-output (IPO) model.
- I can run a Python program, predict its output, and recognize that errors are normal.

**Standards addressed:** [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) (introduced); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) (introduced); [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02) (support from Unit 0); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) (clarity).

**Materials:** `u1_hello.py`; Python 3 / IDLE or approved editor (or printed code + paper trace cards); debugging log template; projector or board for demo.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Retrieval from Unit 0: "Write three precise steps to open your locker." Then ask: "How is a program different from those steps?" | Write steps; share one difference (a program is written in a language a computer can execute). |
| Direct instruction | 12 min | Define **program** and **IPO** (input → process → output). Show `u1_hello.py` on screen or as a printed card. Predict output before running, then run it. Point out the `print()` function, quotation marks, and parentheses. Introduce the three error families at a high level: **syntax** (Python cannot parse the code), **runtime** (code starts but crashes), **logic** (code runs but gives the wrong result). Explain that errors are data for debugging, not failure. | Predict output; record prediction in debugging log; note the three error types. |
| Guided practice | 10 min | Guide students through running `u1_hello.py` and changing the message. Ask them to predict the output before each run. Show one safe typo (for example, remove a closing quote) to demonstrate that Python points to a line. Do not shame errors; model curiosity. | Run the file; modify the message; observe the result; record what changed. |
| Independent / team work | 14 min | Students write and run a 2-3 line "Hello, Holy Cross" program. Pair check: partner predicts the output before it runs. Students start debugging log entry #1: "My prediction / what happened / what I checked." | Write, predict, run, and record. |
| Closure | 4 min | Exit ticket: "What is the difference between an algorithm and a program?" Preview Day 2 variables. | Complete exit ticket. |

**Checks for understanding:**
- `u1_hello.py` runs and matches the verified output (`Hello, world!` / `I am learning Python.`).
- Student program's predicted output matches actual output.
- Debugging log entry #1 exists.

**Differentiation:**
- **Support:** Provide the starter file with comments; a copy/type checklist; keyboard shortcuts (F5 in IDLE); sentence frame "A program is ___; it differs from an algorithm because ___." Allow a printed trace card if the device is unavailable.
- **Core:** Complete as described.
- **Extension:** Write a program that prints a 3-line pattern or banner using only `print()`; explain why the computer displays each line separately.

**Teacher notes:**
- Do not require students to install anything during class; confirm device setup before the lesson.
- Keep the first program tiny. Confidence and a repeatable run cycle matter more than content volume.
- If a device fails, pair students or use the paper IPO card; never let a device issue stall the lesson.

**Offline fallback:** Printed `u1_hello.py` + paper IPO/trace card; partner acts as the interpreter and writes exactly what `print` displays.

---

### Day 2 — Variables and Data Types

**Learning targets:**
- I can store values in variables and use them in output.
- I can identify `int`, `float`, `str`, and `bool` values.
- I can use `type()` and f-strings to inspect and display data.

**Standards addressed:** [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) (readable names).

**Materials:** `u1_profile_card.py`; student handout Reading 1 + variable trace table; index cards (for offline variable boxes).

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Show `print(type("5"))` and `print(type(5))`. Ask: "Are these the same value? Why or why not?" | Predict; discuss the difference between text and a number. |
| Direct instruction | 12 min | Teach variables as labeled storage boxes: `grade = 11`. Cover four data types: `int` (whole number), `float` (decimal number), `str` (text in quotes), `bool` (`True`/`False`). Teach naming conventions (clear lowercase names with underscores; no spaces; don't start with a digit; avoid reserved words). Introduce `type()` and f-strings: `f"{name} is in grade {grade}."` Run `u1_profile_card.py` and show the output. | Take notes on the four types and f-string pattern; trace variable values. |
| Guided practice | 10 min | Trace `u1_profile_card.py` as a class: list each variable, its value, and its type. Ask students to predict what changes if `grade = 12`. Show the actual `TypeError` message from `"16" + 10` (`TypeError: can only concatenate str (not "int") to str`) and explain that `str` and `int` are different types. | Complete the variable trace table; predict; observe the error. |
| Independent / team work | 14 min | Students write an "About This Program" card with at least five variables (fictional character, fictional grade, a decimal, a Boolean, and a string) and display them with f-strings. Pair check: partner identifies each variable's type before running. | Write, trace, run, compare prediction to output. |
| Closure | 4 min | Check #1: "What are the four data types, and what does `type()` tell you?" Exit ticket: "Why is `"16" + 10` an error?" | Complete check/exit ticket. |

**Checks for understanding:**
- Variable trace table is accurate.
- Program uses at least 5 variables and correct f-string syntax; output matches prediction.
- Check #1: correct types and description of `type()`.

**Differentiation:**
- **Support:** Provide a variable frame (`name = "___"`, `grade = ___`, etc.), a type reference card, and a sample output to match. Reduce the number of required variables to 3 if needed while still covering all four types across the class.
- **Core:** Five variables as described.
- **Extension:** Swap the values of two variables using a temporary variable; trace both values before and after. Explain why a temporary variable is needed.

**Teacher notes:**
- Use fictional data only; do not ask students to enter real ages, addresses, or other personal information.
- Watch for missing quotes around strings and missing `f` before f-strings.

**Offline fallback:** Draw labeled boxes for each variable on paper; write values on slips and move them between boxes; trace the output. Index cards can represent variable names and values.

---

### Day 3 — Input and Type Conversion

**Learning targets:**
- I can use `input()` to get information from a user.
- I can explain that `input()` returns a string and convert it with `int()` or `float()`.
- I can write a short interactive program and test it with sample inputs.

**Standards addressed:** [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) (clear prompts).

**Materials:** `u1_greeting_input.py`; `u1_age_in_ten.py`; `u1_type_conversion_demo.py`; conversion reference card; debugging log.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Ask: "If a user types `16`, what type does `input()` give back?" Take predictions, then demonstrate with `type(input(...))` or the handout trace. | Predict; discover it is `str`. |
| Direct instruction | 12 min | Teach `input("prompt")` returns a string. Show `u1_greeting_input.py` and `u1_age_in_ten.py` with sample runs (`Ada`; `16`). Teach `int()`, `float()`, and `str()` with `u1_type_conversion_demo.py` (outputs: `26`, `5.0`, `16 years`). Show the real `ValueError` from `int("sixteen")`: `invalid literal for int() with base 10: 'sixteen'`. Explain that `int()` only works on whole-number text. | Take notes on conversion functions; trace sample runs. |
| Guided practice | 10 min | Trace `u1_age_in_ten.py` with input `16`, then with `0`. Ask students to identify the exact line where conversion happens. Show what happens if `int()` is removed: `"16" + 10` raises `TypeError`. | Trace; locate the conversion line; explain the error. |
| Independent / team work | 14 min | Students write and run a two-input program (for example, favorite hobby + minutes per week, or first name + last name) that converts a numeric input and computes a result. Test with two inputs and record expected vs. actual in the debugging log. | Write, test, log. |
| Closure | 4 min | Exit ticket: "Why do we need `int()` after `input()` when we want to do math?" | Complete exit ticket. |

**Checks for understanding:**
- Program uses `input()` and converts numeric input before arithmetic.
- Two test runs with expected vs. actual recorded.
- Exit ticket: `input()` returns `str`; `int()` converts to whole number.

**Differentiation:**
- **Support:** Provide a partially completed program with the conversion line highlighted; conversion reference card (`int("7") -> 7`, `float("2.5") -> 2.5`, `str(7) -> "7"`); sentence frames.
- **Core:** Complete as described; choose a two-input program.
- **Extension:** Add a validation check (`if age < 0: print("Please enter a nonnegative age")`) or build a program that converts seconds to minutes and seconds using `//` and `%` (preview of Day 4).

**Teacher notes:**
- Remind students that prompts are for humans: clearer prompts reduce mistakes (responsible design).
- Students may ask about `try/except`; note that it will be addressed later, and for now inputs are assumed to be valid whole numbers unless validated with a loop (Day 13).

**Offline fallback:** Use input cards (`Ada`, `16`) and a paper trace table: for each line, write the displayed text, the stored value, and the value's type. Partner acts as the computer.

---

### Day 4 — Expressions, Arithmetic, Unit Conversion & Floating Point

**Learning targets:**
- I can use arithmetic operators, including `//`, `%`, and `**`, and apply order of operations.
- I can translate a formula into Python and test it with normal and boundary values.
- I can explain why `0.1 + 0.2` is not exactly `0.3` and round for display.

**Standards addressed:** [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); supporting KAS Mathematics MP.2, MP.6, KY.HS.N.4 (units in context), KY.HS.N.6 (accuracy).

**Materials:** `u1_expressions.py`; `u1_float_precision.py`; `u1_temperature_converter.py`; formula cards; calculators optional.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Mental math: "What is `2 + 3 * 4`?" Some students will say 20, some 14. Reveal that Python evaluates `2 + 3 * 4` as `14` because multiplication happens first; parentheses change the order. | Compute; compare; record the order-of-operations rule. |
| Direct instruction | 12 min | Teach arithmetic operators: `+`, `-`, `*`, `/` (float result), `//` (floor division), `%` (remainder), `**` (exponent). Run `u1_expressions.py`: outputs `14`, `20`, `3.75`, `3`, `3`, `16`. Explain precedence and parentheses. Show `u1_float_precision.py`: `0.1 + 0.2` → `0.30000000000000004`; `0.1 + 0.2 == 0.3` → `False`; `round(0.1 + 0.2, 2)` → `0.3`; the rounded comparison is `True`. Explain that binary floating-point cannot represent some decimals exactly; round for display and compare carefully. Introduce the temperature formula: F = C × 9/5 + 32. | Take notes; compute each expression; record the float precision result and the display strategy (`round` / `:.1f`). |
| Guided practice | 10 min | Run/trace `u1_temperature_converter.py` with 0, 100, and -40. Record actual outputs: `0.0°C = 32.0°F`, `100.0°C = 212.0°F`, `-40.0°C = -40.0°F`. Ask students to verify the formula by hand and identify why `-40` is a useful boundary test. | Trace; verify by hand; compare expected vs. actual. |
| Independent / team work | 14 min | Students choose one conversion formula (Celsius ↔ Fahrenheit, kilometers ↔ miles using 0.621371, or minutes ↔ hours using `//` and `%`) and write a program with three test cases (normal, boundary, and one negative or zero case). They record expected and actual values. | Write program; choose tests; record results. |
| Closure | 4 min | Exit ticket: "What is the difference between `/` and `//`? Give an example." | Complete exit ticket. |

**Checks for understanding:**
- Expression work: correct order of operations and operator use.
- Converter program: formula correct, formatting/rounding appropriate, three tests recorded.
- Exit ticket: `/` gives float quotient; `//` gives whole-number quotient.

**Differentiation:**
- **Support:** Provide formula cards with substitution frames: `F = ___ * 9 / 5 + 32`; show a worked example; permit `round(value, 1)` or `:.1f`; allow calculator/paper arithmetic.
- **Core:** Complete the converter with three tests.
- **Extension:** Investigate integer division with negative numbers or build a two-way converter with a menu (preview of project). Explain why display rounding should not be confused with exact equality.

**Teacher notes:**
- Do not require memorizing operator precedence rules beyond common cases; teach students to use parentheses for clarity.
- Connect units and rounding to KAS Math KY.HS.N.4-N.6: label units in output and round to a reasonable level of accuracy. Avoid claiming a measurement precision that the input does not support.

**Offline fallback:** Use expression cards and a paper "evaluation order" worksheet; work through the converter by hand with a printed trace table; no device needed.

---

### Day 5 — Strings, Lab 1, and Week 1 Check

**Learning targets:**
- I can use string indexing, slicing, `len()`, and common string methods.
- I can build a short interactive program that combines variables, input, conversion, arithmetic, and strings.
- I can check my own work against a test table.

**Standards addressed:** [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) (readability); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) (clarity).

**Materials:** `u1_string_basics.py`; `u1_initials.py`; `u1_mad_lib.py`; Lab 1 sheet (Support/Core/Extension); letter cards for the offline string activity; Week 1 check.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Write `COMPUTER` on the board or lay out letter cards. Ask: "If the first letter is at index 0, what is at index 3? What is the index of the last letter?" | Predict indexes; notice that `len("Computer")` is 8 and the last index is 7 (`-1`). |
| Direct instruction | 12 min | Teach string indexing (`word[0]`, `word[-1]`), slicing (`word[0:3]`), `len()`, `.upper()`, `.lower()`, `.strip()`, and concatenation (`"Holy" + " " + "Cross"`). Run `u1_string_basics.py` and verify outputs: `8`, `C`, `r`, `Com`, `COMPUTER`, `computer`, `space`, `Holy Cross`. Emphasize that strings are immutable: `.upper()` returns a new string, so assign it or print it. Show `u1_initials.py` (first/last name → initials) and `u1_mad_lib.py`. | Take notes; predict outputs for each operation before running. |
| Guided practice | 8 min | Trace `u1_initials.py` with `ada` and `lovelace`. Ask: "What does `.strip()` remove, and why is it useful on input?" Show that leading/trailing spaces can break comparisons. | Trace; explain the role of `.strip()`. |
| Independent / team work | 18 min | **Lab 1: Profile Card / Mad Lib** (see student handout). Support: complete a starter with 3 inputs and blanks. Core: 5 inputs/variables, string operations, and clear prompts. Extension: initials generator + a 3-case test table. Students run at least 2 test inputs and record expected vs. actual. | Build Lab 1; test; peer check. |
| Closure | 7 min | **Week 1 Check** (short, 10 points; see assessment file): types, input conversion, expressions, string indexing, and output prediction. | Complete Week 1 Check. |

**Checks for understanding:**
- `u1_string_basics.py` outputs match the verified list.
- Lab 1 runs with at least two inputs; output is clear and correctly formatted.
- Week 1 Check scored and used to plan Day 6-9 clinics.

**Differentiation:**
- **Support:** Provide a Lab 1 starter with `input()` prompts already written and blanks for variables; a string-method reference card; a reduced test table (2 cases).
- **Core:** Complete Lab 1 with at least 4 inputs/variables and 3 tests.
- **Extension:** Add an initials feature using `[0].upper()`, or format a "membership card" with slicing/uppercase; include 4 test cases (normal, spaces around input, lowercase, unusual name).

**Teacher notes:**
- Do not collect real student names in a shared file; use fictional names or initials for examples.
- `.strip()` is a simple accessibility/robustness habit that prevents invisible-space bugs; reinforce it whenever students read strings.

**Offline fallback:** Use letter cards for indexing/slicing; students complete the printed Lab 1 starter on paper and trace two inputs with a partner. No device needed.

---

## Week 2 — Boolean Logic, Conditionals, Debugging; Lab 2

### Day 6 — Boolean Logic and Comparison Operators

**Learning targets:**
- I can use comparison operators and `and`, `or`, `not`.
- I can complete a truth table and translate an English condition into Python.
- I can predict whether a Boolean expression is `True` or `False`.

**Standards addressed:** [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17).

**Materials:** `u1_boolean_demo.py`; truth-table worksheet; operator reference card; "Condition Translator" worksheet.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Pose real-life conditions: "You can ride the coaster if you are at least 48 inches tall AND you have a ticket." Ask: "What happens if you are 50 inches tall with no ticket?" | Evaluate conditions; notice that `and` requires both parts to be true. |
| Direct instruction | 12 min | Teach comparison operators (`==`, `!=`, `<`, `<=`, `>`, `>=`) and logical operators (`and`, `or`, `not`). Emphasize `=` (assignment) vs. `==` (comparison). Build a truth table on the board for `a and b`, `a or b`, and `not a`. Run `u1_boolean_demo.py` and verify outputs: `True`, `True`, `False`, `True`, `True`, `True`. Explain that comparison expressions produce Boolean values (`True`/`False`). | Complete the truth table; predict outputs before running. |
| Guided practice | 10 min | Translate English conditions into Python as a class: "score is at least 7" → `score >= 7`; "age is under 5 or over 64" → `age < 5 or age > 64`; "not a member" → `not is_member`. Check operator direction and boundary words ("at least" = `>=`, "more than" = `>`). | Translate phrases; check boundary meanings. |
| Independent / team work | 15 min | Students complete the Condition Translator (8 phrases) and create 2 of their own conditions for a fictional scenario (for example, a library fine or a club eligibility rule). Then predict and run `u1_boolean_demo.py` with a changed `score` value. | Translate, write, predict, test. |
| Closure | 4 min | Exit ticket: "What is the difference between `=` and `==`? Write one condition that uses `and`." | Complete exit ticket. |

**Checks for understanding:**
- Truth table accurate for all four input combinations.
- Condition Translator correct, especially boundary operators (`>=` vs `>`).
- Exit ticket distinguishes assignment from comparison.

**Differentiation:**
- **Support:** Provide an operator reference card with plain-language translations ("at least" = `>=`, "at most" = `<=`, "not equal" = `!=`), a partially filled truth table, and sentence frames.
- **Core:** Complete as described.
- **Extension:** Explore De Morgan's laws with Python: compare `not (a and b)` with `(not a) or (not b)` for all truth values, and explain why they match.

**Teacher notes:**
- Many errors come from boundary wording. Require students to translate the phrase first, then write the operator.
- Strings compare case-sensitively; preview that `"Yes" == "yes"` is `False`, which matters when normalizing input.

**Offline fallback:** Paper truth-table worksheet and condition cards; no device needed. A partner reads a condition and the student says true/false.

---

### Day 7 — `if`/`else` Statements and Indentation

**Learning targets:**
- I can write a correct `if`/`else` statement with a colon and proper indentation.
- I can trace which branch runs for a given input.
- I can map a flowchart decision to Python code.

**Standards addressed:** [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23).

**Materials:** `u1_if_else_demo.py`; flowchart from Unit 0; printed code strips or paper blocks for indentation; debugging log.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Show the Unit 0 umbrella flowchart. Ask: "How would this decision look in Python?" | Suggest `if`/`else` syntax; connect diamond to condition. |
| Direct instruction | 12 min | Teach the syntax: `if condition:` followed by an indented block; `else:` followed by an indented block. Emphasize the colon and consistent 4-space indentation; indentation defines the block. Run `u1_if_else_demo.py` with `temperature = 68`: output `It is cool today. Bring a jacket.` Change to 70 and re-run/predict. Explain that Python checks the condition once and runs exactly one branch. | Take notes; predict branch for 68 vs. 70. |
| Guided practice | 10 min | Give students a program with a missing colon and one with an indentation error; ask them to fix it on paper. Then trace a two-branch program with three inputs. Show the actual error message: `SyntaxError: expected ':'`. | Fix errors; trace branches. |
| Independent / team work | 15 min | Students write an `if`/`else` program that reads a number (for example, a temperature, study minutes, or quiz score) and prints a helpful message for each branch. Require two tests: one for each branch. Record a debugging log entry if anything failed. | Write, test both branches, log. |
| Closure | 4 min | Check #3: predict the output of a short `if`/`else` snippet for two inputs. Exit ticket: "Why does Python need a colon and indentation?" | Complete check/exit ticket. |

**Checks for understanding:**
- Program runs for both branches; indentation correct.
- Check #3: correct branch and output.
- Exit ticket: colon introduces the block; indentation groups the lines inside it.

**Differentiation:**
- **Support:** Provide a skeleton with `if ___:` / `else:` and a condition bank; highlight where to indent; allow two branches only.
- **Core:** Complete as described.
- **Extension:** Add input validation (`if number < 0: ...`) and a third branch using `elif` (preview of Day 8), with tests for each path.

**Teacher notes:**
- Do not allow copy-pasting from online without explanation; the goal is understanding the syntax and control flow.
- Reinforce that `else` is optional and that indentation must be consistent across the file.

**Offline fallback:** Use paper "code blocks" (strips) to show indentation; students lay out the blocks under `if`/`else` and trace a branch.

---

### Day 8 — `elif` Chains, Ordering, and Boundary Cases

**Learning targets:**
- I can write an `if`/`elif`/`else` chain for multiple cases.
- I can order conditions correctly and explain why order matters.
- I can identify and test boundary cases.

**Standards addressed:** [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23).

**Materials:** `u1_grade_classifier.py`; `u1_ticket_price.py`; boundary-case cards; test-table template.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Show a flawed grade classifier that checks `score >= 60` first and `score >= 90` later. Ask: "What grade does 95 get? Why?" | Discover that 95 gets the first matching branch (likely D or "pass"), so order matters. |
| Direct instruction | 12 min | Teach `elif`: Python checks conditions top to bottom and runs only the first true branch. Rule of thumb: put the most specific or highest threshold first, and make conditions mutually exclusive. Run `u1_grade_classifier.py` with 90, 89.9, 60, 59.9 and show outputs (`A`, `B`, `D`, `F`). Introduce **boundary cases** (exactly at a cutoff) and combined conditions (`is_student == "yes" and age < 18`). Run `u1_ticket_price.py` with 3, 12, 16/yes, 16/no, 65 and verify outputs ($0, $8, $10, $12, $9). | Take notes; predict boundary outputs before running. |
| Guided practice | 10 min | Trace `u1_ticket_price.py` for four inputs; annotate which branch runs and why. Ask students to reorder the conditions incorrectly and observe the wrong price, then restore the correct order. | Trace; explain branch order; test a reordered version. |
| Independent / team work | 15 min | Students extend or build a multi-branch classifier (for example, ticket pricing, shipping bands, or a study-plan advisor) with at least 3 branches and at least 3 boundary tests. Record expected vs. actual. | Write, test, record. |
| Closure | 4 min | Exit ticket: "Why must `score >= 90` come before `score >= 80` in an `elif` chain? What is a boundary case?" | Complete exit ticket. |

**Checks for understanding:**
- Correct branch selection for boundary values (e.g., 90, 89.9, 12, 13).
- At least 3 recorded tests including at least two boundaries.
- Exit ticket: explains first-match behavior and defines boundary.

**Differentiation:**
- **Support:** Provide an ordered skeleton with blanks and a 3-case test table; keep combined conditions optional.
- **Core:** Build a 3-branch classifier with 4 tests (2 boundaries).
- **Extension:** Add a nested condition or a combined `and`/`or` condition; create a test case that would fail if the branch order were reversed, and explain why.

**Teacher notes:**
- Ordering problems are common; ask students to read the chain as a decision tree and check the first-match rule.
- Remind students that equality strings are case-sensitive; use `.strip().lower()` when asking yes/no questions.

**Offline fallback:** Decision-tree worksheet and branch cards; students physically order the branches and trace sample inputs on a test table.

---

### Day 9 — Debugging and Systematic Troubleshooting; Lab 2 Launch

**Learning targets:**
- I can classify syntax, runtime, and logic errors.
- I can read a Python traceback to find the line and error type.
- I can apply a systematic troubleshooting process and record it in a debugging log.

**Standards addressed:** [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) (priority); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03).

**Materials:** `u1_bug_hunt_buggy.py`; `u1_bug_hunt_fixed.py`; traceback cards; debugging log template; Lab 2 sheet.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Show the real traceback from `u1_bug_hunt_buggy.py`: line 7 `SyntaxError: expected ':'`. Ask: "What information does Python already give us?" | Identify file, line, arrow, and error type. |
| Direct instruction | 12 min | Teach the three error families with real examples: **syntax** (`SyntaxError: expected ':'`), **runtime** (`TypeError: can only concatenate str (not "int") to str`, `ValueError: invalid literal for int() with base 10: 'sixteen'`, `NameError: name 'score' is not defined`, `ZeroDivisionError: division by zero`), and **logic** (runs but wrong output, e.g., wrong operator or boundary). Teach the systematic debugging process: (1) reproduce the problem, (2) read the error/trace, (3) isolate the smallest piece, (4) form a hypothesis, (5) change one thing, (6) retest, (7) record what happened. Introduce rubber-duck explanation and trace tables. | Take notes on error types; copy the debugging steps into the debugging log template. |
| Guided practice | 10 min | Debug `u1_bug_hunt_buggy.py` together. Identify four issues: (1) `input()` returns strings, so scores need `int()`; (2) `score1 + score2 + score3 / 3` divides only score3 and would concatenate strings — needs conversions and parentheses; (3) missing colon after `if`; (4) `>` should be `>=` because average 7 should pass. Compare with `u1_bug_hunt_fixed.py`; test 7,7,7 → `PASS` and 6,7,7 → `Try again`. | Find and explain the bugs; test the fixed version. |
| Independent / team work | 15 min | Launch **Lab 2: Decision Tool** (shipping cost, ticket pricing, school event eligibility, or teacher-approved alternative). Students choose Support/Core/Extension, start the program, and write debugging log entry #2 using the 7-step format. | Plan and build Lab 2 draft; log a bug/decision. |
| Closure | 3 min | Exit ticket: "Name one error type and how you would find it." | Complete exit ticket. |

**Checks for understanding:**
- Bug hunt: identifies all four issues and tests the fixed version.
- Debugging log entry uses the 7-step process with a specific hypothesis.
- Lab 2 draft has a clear input and at least one decision.

**Differentiation:**
- **Support:** Provide the buggy code with line numbers, the four-error checklist, and a fixed-code reference; Lab 2 starter (`u1_shipping_cost.py`) with blanks.
- **Core:** Identify the bugs with less prompting; build the decision tool with at least 2 branches and 4 tests (normal, boundary, invalid).
- **Extension:** Write a second buggy example and swap with a partner as a "bug clinic"; explain which bug would be hardest to find with only one test and why.

**Teacher notes:**
- Model self-talk: "I expected X, I got Y, so I will check Z." Normalize confusion and partial progress.
- Never use real passwords or personal data in bug examples.

**Offline fallback:** Printed buggy code packets with traceback cards; students annotate line numbers, write the fixed code on paper, and trace test inputs. Partner acts as the computer.

---

### Day 10 — Lab 2 Completion, Peer Code Review & Week 2 Check

**Learning targets:**
- I can complete and test a decision tool using normal, boundary, and invalid cases.
- I can give specific code-review feedback on correctness, clarity, and readability.
- I can show what I know about booleans, conditionals, and debugging.

**Standards addressed:** [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) (priority); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) (priority); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) (priority); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03) (priority); [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) (priority).

**Materials:** Lab 2 sheet and rubric; `u1_shipping_cost.py` sample; code review checklist; Week 2 Check.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Show three anonymized common bug patterns from the week (e.g., missing conversion, wrong branch order, `>` vs. `>=`). Ask students to name the fix. | Diagnose the three patterns. |
| Direct instruction | 8 min | Teach the peer code review checklist: clear prompts; inputs converted; validation present; branch order and boundaries correct; outputs match requirements; variable names/indentation readable; comments explain *why* where needed. Model a review of `u1_shipping_cost.py` (weight ≤ 0 → error; weight ≤ 1 → $4/$9; ≤ 5 → $6/$12; else → $9/$16). | Take notes on the checklist; observe the model review. |
| Guided practice | 7 min | Show a flawed decision program and ask pairs to find two specific problems and one strength. | Review sample; give specific feedback. |
| Independent / team work | 18 min | Students complete Lab 2, run their test table (minimum 4 cases including a boundary and an invalid input), and exchange with a partner for a 5-minute code review. They revise at least one thing based on feedback and write a debugging log entry. | Finish Lab 2; test; review; revise; log. |
| Closure | 7 min | **Week 2 Check** (10 points; see assessment file): booleans, `if`/`elif` ordering, output prediction, and a debugging scenario. | Complete Week 2 Check. |

**Checks for understanding:**
- Lab 2 test table completed with expected vs. actual and pass/fail.
- Code review includes at least one specific suggestion and one strength.
- Week 2 Check scored; use results to plan loop reteaching.

**Differentiation:**
- **Support:** Provide a code review sentence frame ("On line ___, ___ works well because ___. I wonder what happens if ___. Have you tested ___?"), a Lab 2 starter, and a reduced test table (3 cases).
- **Core:** Complete Lab 2 with 4+ tests and a full peer review.
- **Extension:** Add a third decision factor (e.g., membership or distance) and test all branches; evaluate whether the extra rule improves usability or adds confusion.

**Teacher notes:**
- Praise specific revision moves ("You changed the order after testing 12 and 13") to reinforce process thinking.
- Keep review anonymous if students are sensitive; focus on the code, not the coder.

**Offline fallback:** Paper code review of printed programs; partner acts as the computer for each test case; trace tables document branch order.

---

## Week 3 — Loops, Accumulators, and Tracing; Lab 3

### Day 11 — `for` Loops and `range()`

**Learning targets:**
- I can write a `for` loop using `range()`.
- I can explain that `range(stop)` stops *before* the stop value.
- I can trace a loop's variable and predict its output.

**Standards addressed:** [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14).

**Materials:** `u1_for_range_demo.py`; loop trace-table template; number cards for the "human range" activity.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Ask: "Count from 0 to 4 out loud. How many numbers did you say?" Then show `range(5)` produces `0, 1, 2, 3, 4` — five numbers, stopping before 5. | Count; connect to `range(5)`. |
| Direct instruction | 12 min | Teach `for` syntax and `range()` forms: `range(stop)`, `range(start, stop)`, `range(start, stop, step)`. Run `u1_for_range_demo.py` and verify outputs: `range(5): [0, 1, 2, 3, 4]`, `range(2, 6): [2, 3, 4, 5]`, `range(1, 10, 2): [1, 3, 5, 7, 9]`, `range(5, 0, -1): [5, 4, 3, 2, 1]`, and `Step 0`, `Step 1`, `Step 2`. Build a trace table with columns `iteration`, `step`, `output`. Emphasize indentation and the off-by-one misconception. | Copy the `range` forms; trace the loop; predict outputs before running. |
| Guided practice | 10 min | Give three short loops; pairs predict the number of iterations and the output, then run to check. Include `range(1, 6)`, `range(0, 10, 2)`, and `range(4, 0, -1)`. | Predict; trace; verify. |
| Independent / team work | 15 min | Students write three short `for` loops: (1) print 1-5, (2) print even numbers 0-10, (3) count down from 5 to 1. For each, write the expected output and iteration count. | Write, trace, run, record. |
| Closure | 4 min | Check #4: given `for k in range(2, 9, 2): print(k)`, list the output and number of iterations (2, 4, 6, 8 — 4 iterations). | Complete check. |

**Checks for understanding:**
- Correct loop syntax and indentation.
- Traces show each iteration, not just the final output.
- Check #4: `2, 4, 6, 8` (4 iterations).

**Differentiation:**
- **Support:** Provide a `range` reference card and loop skeleton; highlight the body indentation; start with `range(3)` only.
- **Core:** Complete the three loops and trace tables.
- **Extension:** Write a loop that prints a pattern (e.g., `*` repeated, or squares using `**`) and predict the iteration count for a large `range` without running it.

**Teacher notes:**
- Students often confuse the loop variable with the count of iterations. Use two columns in the trace table: `step` and `iteration number`.
- If devices are unavailable, use the "human range" line: students hold number cards and step forward as the loop advances.

**Offline fallback:** Human `range` activity with number cards; paper trace table; no device needed.

---

### Day 12 — Accumulator Pattern, Strings, and a Light Introduction to Lists

**Learning targets:**
- I can use the accumulator pattern to sum, count, or build a result inside a loop.
- I can loop over the characters in a string.
- I can store multiple related values in a list and iterate over them.

**Standards addressed:** [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01); [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14).

**Materials:** `u1_count_vowels.py`; `u1_digit_sum.py`; `u1_list_basics.py`; list index cards; trace tables.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Ask: "Without Python, how would you count the vowels in 'Computer Science'?" Point out tally marks: you initialize a count, add one for each vowel, and read the total at the end — that is the accumulator pattern. | Count with tally marks; connect to accumulator. |
| Direct instruction | 12 min | Teach the accumulator pattern: initialize before the loop, update inside the loop, use after the loop. Run `u1_count_vowels.py` with `Computer Science` → `Vowels: 6`. Run `u1_digit_sum.py` with `472` → `The digit sum of 472 is 13.` Explain the `while` version (digit = remaining % 10; sum += digit; remaining //= 10). Introduce a **light-touch list**: an ordered collection in square brackets, 0-indexed, with `len()`, indexing, `append()`, and `for item in list`. Run `u1_list_basics.py` (outputs `[88, 92, 79]`, `3`, `88`, `79`, `[88, 92, 79, 95]`, then each score). Tell students lists will be explored in depth in Unit 3. | Take notes; trace both accumulator loops; note list basics. |
| Guided practice | 10 min | Trace `u1_count_vowels.py` for `"Computer Science"` one character at a time; trace `u1_digit_sum.py` for 472. Trace a list loop showing the index and item. | Complete trace tables; compare to actual outputs. |
| Independent / team work | 15 min | Students write a loop that sums the even numbers from 1 to 10 (expected 30), or counts uppercase letters in a word, or totals a list of fictional scores. They write the initialization, loop, and post-loop output, then test. | Write, trace, test, compare. |
| Closure | 4 min | Exit ticket: "What are the three parts of the accumulator pattern? What is the index of the first item in a list?" | Complete exit ticket. |

**Checks for understanding:**
- Trace tables show accumulator updates at each iteration.
- Program returns the correct total/count; accumulator is initialized before the loop and not reset inside.
- Exit ticket: initialize, update, use; first index is 0.

**Differentiation:**
- **Support:** Provide a trace table with the first row filled in and an accumulator frame (`total = 0` before loop; `total += ___` inside; `print(total)` after). Offer string or list version.
- **Core:** Complete one accumulator program plus trace.
- **Extension:** Compare counting vowels with one loop vs. two loops (one for lowercase, one for uppercase); explain which is clearer and more efficient. Or compute a list average and explain why `len()` matters.

**Teacher notes:**
- This is the only planned light-touch list introduction before Unit 3. Keep it concrete: store related values, iterate, index, `len`, `append`. Avoid list slicing tricks, nested lists, and dictionaries here.
- Emphasize that the accumulator must not be reset inside the loop; that is a common bug.

**Offline fallback:** Lay out letter cards or number cards; maintain a running total on paper; index cards represent list positions (label index 0, 1, 2...). Partner acts as the loop.

---

### Day 13 — `while` Loops, Sentinels, and Input Validation

**Learning targets:**
- I can write a `while` loop whose condition controls repetition.
- I can use a sentinel value or validation loop and avoid infinite loops.
- I can trace a `while` loop and explain when it stops.

**Standards addressed:** [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14).

**Materials:** `u1_while_sum.py`; `u1_input_validation.py`; `u1_digit_sum.py`; "human while loop" cards; debugging log.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Show: `number = 5; while number > 0: print(number)` and ask: "What happens when this runs? Why?" (It prints 5 forever because `number` never changes.) | Predict; identify the missing update. |
| Direct instruction | 12 min | Teach `while condition:` and the need to change the condition inside the loop. Cover three common patterns: sentinel (`number != 0`), validation (`while score < 0 or score > 100`), and digit processing (`while remaining > 0`). Run `u1_while_sum.py` with `5, 10, 0` → `Total: 15; Count: 2; Average: 7.50`; with `0` → `No numbers were entered.` Run `u1_input_validation.py` with `-5, 105, 82` → three prompts, then `Accepted score: 82`. Explain the infinite-loop debugging habit: trace the condition and find where it changes. | Take notes on the three patterns; predict exact prompt counts. |
| Guided practice | 10 min | Trace `u1_while_sum.py` and `u1_input_validation.py` with sample inputs. Ask: "How many times is the condition checked? Why are there three prompts for `-5, 105, 82`?" | Trace; count iterations; explain. |
| Independent / team work | 15 min | Students write a validation loop (e.g., keep asking for a number from 1 to 10) or a sentinel loop that sums positive numbers until 0. They test with invalid first (e.g., 0, -3, 12, 7) and record results. | Write, test, debug, log. |
| Closure | 4 min | Exit ticket: "What must change inside a `while` loop? Name one way to prevent an infinite loop." | Complete exit ticket. |

**Checks for understanding:**
- Program re-reads input or updates the loop variable inside the loop.
- Trace shows condition checks and exact number of iterations.
- Exit ticket: loop variable/condition update; trace or print debugging.

**Differentiation:**
- **Support:** Provide a `while` skeleton with the update line highlighted, plus a prompt-and-input frame; limit to one validation condition.
- **Core:** Complete one validation or sentinel loop with 2-3 test cases.
- **Extension:** Add a count and average to a sentinel loop, handling the zero-input case (`No numbers were entered.`) so division by zero cannot happen; see `u1_study_log_summary.py` for a preview.

**Teacher notes:**
- Do not let students run suspected infinite loops without a way to stop (close the program; in IDLE use the restart/kill shortcut). Teach them to trace on paper first.
- Keep validation assumptions clear: for now, assume integer input; non-numeric input will be handled later with try/except if the teacher chooses.

**Offline fallback:** "Human while loop": student holds cards showing the current value; class checks the condition, executes the body, and updates the card. Trace table on paper.

---

### Day 14 — Choosing `for` vs. `while`, Tracing Loops, Nested Loops (Extension), Lab 3 Launch

**Learning targets:**
- I can choose `for` or `while` for a task and justify my choice.
- I can trace a loop with conditions and accumulators accurately.
- I can read a nested loop (extension) and predict its output.

**Standards addressed:** [H-AP-06](../../../standards/standards_reference.md#std-h-ap-06) (exposure); [H-AP-13](../../../standards/standards_reference.md#std-h-ap-13) (exposure); [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23).

**Materials:** `u1_code_reading_sample.py`; `u1_multiplication_table.py`; loop-choice cards; Lab 3 sheet.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Show two ways to print 1-5: a `for` loop over `range(1, 6)` and a `while` loop with a counter. Ask: "Which is clearer? Which is less likely to become infinite? Why?" | Compare; discuss readability and safety. |
| Direct instruction | 12 min | Teach a decision heuristic: use `for` when iterating a known collection or a fixed number of times (`range`, string, list); use `while` when repetition depends on a condition or sentinel. Discuss tradeoffs (readability, implementation, safety, performance intuition) — note this is exposure to [H-AP-06](../../../standards/standards_reference.md#std-h-ap-06), not a mastery claim. Trace `u1_code_reading_sample.py` (outputs `12`): list `number`, `number % 2 == 0`, and `total` at each iteration. Introduce nested loops briefly with `u1_multiplication_table.py` for n=3; show the formatted output and trace the outer/inner variables. | Trace code; compare loop choices; observe nested-loop trace. |
| Guided practice | 10 min | Classify 6 tasks as best done with `for` or `while` (e.g., print 10 tickets; keep asking until valid; sum a list; process digits until 0; print a 5×5 table; replay a game while the user says yes). Require a one-sentence justification. | Classify and justify; compare with a partner. |
| Independent / team work | 16 min | Launch **Lab 3: Study Log Summary / Loop Patterns** (see handout). Support: complete a prewritten accumulator with one loop. Core: program that reads a count and that many session minutes, then reports total, average, and longest session with tests (including 0 sessions). Extension: nested order/practice table or a program that finds max/min without relying on built-in functions and compares to `max()`/`min()`. | Choose tier; plan; start building; write initial tests. |
| Closure | 3 min | Exit ticket: "For each task, `for` or `while`? (a) print the letters in a word; (b) keep asking until the user enters a valid score." | Complete exit ticket. |

**Checks for understanding:**
- Loop-choice cards with reasonable justification.
- Trace of `u1_code_reading_sample.py` shows output 12.
- Lab 3 draft has a plan and at least one test case.

**Differentiation:**
- **Support:** Provide a Loop Choice frame ("I chose ___ because the number of repetitions is ___ / the stopping condition is ___") and a Lab 3 starter.
- **Core:** Build Lab 3 as described with at least 3 tests including zero sessions.
- **Extension:** Add nested loops (multiplication table) or max/min without built-ins; compare clarity and efficiency.

**Teacher notes:**
- Nested loops are an extension, not a core requirement in Unit 1. If time is short, demonstrate the output and trace only the first outer iteration.
- Keep the "for vs. while" framing practical: safety (infinite loops) and clarity matter as much as performance at this stage.

**Offline fallback:** Loop-choice cards and printed code trace tables; Lab 3 can be designed and traced on paper with a partner acting as the computer.

---

### Day 15 — Lab 3 Completion and Week 3 Check

**Learning targets:**
- I can complete a loop program with a test table and explain how each loop stops.
- I can trace a `for` loop and a `while` loop and fix a loop bug.
- I can show what I know about loops and accumulators.

**Standards addressed:** [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01); [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02); [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03); [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14); [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23); [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03); [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17).

**Materials:** Lab 3 rubric; `u1_study_log_summary.py`; Week 3 Check; debugging log.

| Segment | Time | What the teacher does | What students do |
|---|---|---|---|
| Opening | 5 min | Retrieval: predict the output of three snippets — a loop with an off-by-one, a sentinel loop, and an accumulator. | Predict and explain. |
| Direct instruction | 8 min | Review common loop bugs: accumulator reset inside loop; loop variable never updated; wrong `range` stop; average divided by zero when count is 0; `while` condition inverted. Show how `u1_study_log_summary.py` handles 0 sessions (`No sessions recorded.`). | Take notes; check their own code for each bug. |
| Guided practice | 7 min | Review a flawed study-log program (e.g., `longest = 0` but country updates happen only if `minutes > 0`; average divides by sessions without checking 0) and fix it as a class. | Find and fix the flaws; test edge cases. |
| Independent / team work | 20 min | Complete Lab 3. Run at least 3 tests: normal (3 sessions), boundary (0 sessions), and one edge case (e.g., all equal minutes or a very large value). Complete a peer trace. Submit Lab 3 + test table + debugging log. | Finish Lab 3; test; peer trace; submit. |
| Closure | 10 min | **Week 3 Check** (10 points; see assessment file): trace a `for` loop, trace a `while` loop, predict output, and fix a loop bug. | Complete Week 3 Check. |

**Checks for understanding:**
- Lab 3 works for normal, zero-session, and edge cases; test table shows expected vs. actual.
- Peer trace confirms loop stopping conditions.
- Week 3 Check scored; use results to plan reteaching before the Mid-Unit Practical.

**Differentiation:**
- **Support:** Provide Lab 3 starter code (`u1_study_log_summary.py` with some lines blanked), a trace table with the first row completed, and a 2-case minimum test table (normal + zero sessions).
- **Core:** Complete Lab 3 with 3+ tests and peer trace.
- **Extension:** Add a second statistic (shortest session) or a nested table; compare your manual max/min loop to `max()`/`min()` and explain the tradeoff.

**Teacher notes:**
- Keep Lab 3 low-stakes and revisable. The goal is a correct loop with clear stopping conditions and test evidence.
- Record which students still confuse `for` and `while`; a 10-minute clinic before Day 20 will help.

**Offline fallback:** Design and trace Lab 3 on paper; partner acts as the computer for each test case; complete the Week 3 Check on paper.

# Introduction to Computer Science — Unit 1 Offline Fallback Kit

**Version:** v0.1 (2026-12-16)
**Purpose:** Unit 1 is designed around Python 3, but no student should be blocked by a missing device, failed network, or software-install restriction. This kit gives a paper fallback for every device activity and a complete paper-only path for the unit.

**Core principle:** A student can meet every Unit 1 priority anchor by designing, tracing, testing, and explaining algorithms on paper using the same code examples and trace tables. The teacher may accept a paper prototype/flowchart with pseudocode, trace evidence, and a walkthrough in place of a running program when devices are unavailable.

**Preparation tips:**
- Print one class set of Assets 1, 3, 4, 5, and 7 (reusable in envelopes).
- Print individual copies of Asset 2 (trace table) and Asset 10 (test table).
- Use large-print/high-contrast copies as needed; read instructions aloud when helpful.
- No accounts, paid tools, or home internet are required.

---

## Fallback map: every device activity

| Day(s) | Activity on devices | Paper/offline fallback (always available) |
|---|---|---|
| 1 | Run `u1_hello.py`; edit and run program | Printed code + Asset 1 IPO/trace card; partner acts as the Python interpreter; teacher demonstrates with printed output |
| 2 | Variables and `type()` | Asset 5 "variable boxes": index cards labeled with variable names, value slips moved between boxes; trace output on Asset 2 |
| 3 | `input()` and type conversion | Asset 3 input cards and conversion machine; partner reads the prompt, user selects an input card, tracer writes displayed text and stored value/type |
| 4 | Arithmetic, expressions, float precision | Asset 2 expression evaluation worksheet; order-of-operations card; teacher provides verified outputs (`14`, `20`, `3.75`, `3`, `3`, `16`; `0.30000000000000004`, `False`, `0.3`, `True`) for checking |
| 5 | String indexing/slicing and Lab 1 | Asset 6 letter cards for `COMPUTER` indexing; Lab 1 printed starter and paper trace table; partner acts as computer for 2 test inputs |
| 6 | Boolean expressions | Truth-table worksheet (handout) + logic cards; no device needed |
| 7 | `if`/`else` practice | Paper code blocks/indentation strips; decision-tree trace on Asset 2 |
| 8 | `elif` chains and boundary tests | Branch cards; students physically order branches and trace 4 test inputs on Asset 10 |
| 9 | Bug hunt and traceback reading | Asset 4 traceback cards + printed `u1_bug_hunt_buggy.py`; students annotate line numbers and write fixed code on paper |
| 10 | Lab 2 decision tool + code review | Printed Lab 2 starter; paper decision tree/trace; peer code review on printed or handwritten code; test table on Asset 10 |
| 11 | `for` loops and `range()` | Asset 6 "human range": students hold number cards 0-9 and step forward as the loop advances; trace table |
| 12 | Accumulators, string loops, lists | Letter/index cards; tally sheet; list as row of index cards labeled 0, 1, 2...; trace accumulator updates |
| 13 | `while` loops and validation | "Human while loop": class evaluates condition, executes body on paper, updates the variable card; trace table |
| 14 | Loop tracing, nested loops, Lab 3 launch | Printed `u1_code_reading_sample.py` and `u1_multiplication_table.py`; trace tables; Lab 3 paper design |
| 15 | Lab 3 and Week 3 Check | Paper Lab 3 design/trace with partner as computer; Week 3 Check on paper |
| 16 | Decomposition and planning | Paper decomposition tree / IPO chart; index cards for sub-steps; no device needed |
| 17 | Lists | Row of index cards labeled 0, 1, 2...; append a card; trace `u1_list_basics.py` and `u1_list_total.py` outputs provided |
| 18 | Built-ins, `random`, probability simulation | Asset 7 "function machine" cards; dice or playing cards + tally sheet; compare experimental to theoretical 1/6 ≈ 0.167 |
| 19 | Code reading stations | Printed station cards (Asset 8) + trace tables; no device needed |
| 20 | Mid-Unit Practical (Quiz 1) + proposal | Quiz 1 is paper-ready; paper proposal template; no device needed |
| 21 | Design spec and test plan | Paper templates; teacher approval on paper; no device needed |
| 22 | Build Sprint 1 | Paper prototype/flowchart/pseudocode; partner acts as computer during trace; record test results on Asset 10 |
| 23 | Build Sprint 2 + peer review | Printed/handwritten code exchange; annotation and review form on paper |
| 24 | Testing and debugging clinic | Paper test execution: partner acts as computer for each test case; trace failing cases on Asset 2; debugging log on paper |
| 25 | User test and responsible design | Paper prototype user test: user follows the flowchart while tester observes and records confusion; revise flow/pseudocode |
| 26 | Final v2 + README | Paper prototype + written README and test summary; teacher checks alignment with spec |
| 27 | Submission and conference | Paper packet accepted with complete checklist; conference uses printed code/pseudocode |
| 28 | Showcase and code walkthrough | Printed code/pseudocode walkthrough with trace table; same rubric criteria |
| 29 | Unit 1 Final Practical (Quiz 2) | Quiz 2 is paper-ready; no device needed |
| 30 | Reflection and portfolio | Paper reflection and portfolio; no device needed |

---

## Asset 1 — IPO and Trace Card

**Input → Process → Output**

| Program / task | Inputs (with types) | Process steps | Outputs |
|---|---|---|---|
| | | | |

**Trace table**

| Line / step | Code or instruction | Variable values after this step | Output displayed |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |
| | | | |

---

## Asset 2 — Trace Table Template (large)

| Step | Variable 1 | Variable 2 | Variable 3 | Condition / result | Output |
|---|---|---|---|---|---|
| Start | | | | | |
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |

---

## Asset 3 — Input Cards and Conversion Machine

**Input cards (cut out):**
`Ada` | `16` | `0` | `-40` | `100` | `2.5` | `82` | `yes` | `no` | `A` | `B` | `C` | `105` | `sixteen` | `472` | `Computer Science`

**Conversion machine:** Draw three boxes on the board or paper:

```
[ raw input ]  -->  input() returns str  -->  [ int() / float() ]  -->  [ number for math ]
```

**Partner protocol:**
1. The programmer reads the prompt aloud.
2. The user selects or writes an input card.
3. The recorder writes what the program displays and what value/type is stored.
4. If the code does math on a string without conversion, the recorder announces the real error: `TypeError: can only concatenate str (not "int") to str`.

---

## Asset 4 — Traceback Cards

Print and cut. Use with the debugging lesson (Day 9) and bug clinic (Day 24).

| Card | Real Python message | What it tells you |
|---|---|---|
| 4A | `SyntaxError: expected ':'` | A colon is missing at the end of an `if`, `elif`, `else`, `for`, or `while` line. |
| 4B | `TypeError: can only concatenate str (not "int") to str` | You tried to join a string and a number with `+`; convert with `int()`/`float()` or `str()`. |
| 4C | `ValueError: invalid literal for int() with base 10: 'sixteen'` | `int()` received text that is not a whole number. |
| 4D | `NameError: name 'score' is not defined` | The variable was used before it was assigned, or its name is misspelled. |
| 4E | `ZeroDivisionError: division by zero` | A division used 0 as the divisor (for example, count = 0 before averaging). |
| 4F | `IndexError: list index out of range` | You accessed an index that does not exist; check `len()` and remember indexing starts at 0. |

**Traceback reading checklist:**
- [ ] File name
- [ ] Line number
- [ ] Caret `^` pointing to the spot
- [ ] Error type and message
- [ ] What was the program trying to do on that line?

---

## Asset 5 — Variable Boxes and Function Machine Cards

### Variable boxes
Draw boxes on paper:
```
[ name = ______ ]   [ grade = ______ ]   [ loves_math = ______ ]
```
Use slips of paper for values. When a line assigns a new value, replace the slip. When a line reads a variable, copy the value onto the trace table.

### Function machine cards
```
+-----------------------+
| FUNCTION: len         |
| PARAMETER: sequence   |
| RETURNS: count        |
+-----------------------+

+-----------------------+
| FUNCTION: print       |
| PARAMETER: value(s)   |
| RETURNS: None         |
| SIDE EFFECT: displays |
+-----------------------+

+-----------------------+
| FUNCTION: input       |
| PARAMETER: question   |
| RETURNS: user text (str) |
+-----------------------+

+-----------------------+
| FUNCTION: int         |
| PARAMETER: text/number|
| RETURNS: int          |
+-----------------------+

+-----------------------+
| FUNCTION: random.randint |
| PARAMETERS: a, b      |
| RETURNS: int from a to b (inclusive) |
+-----------------------+
```

---

## Asset 6 — Letter/Number Cards for Strings, Range, and Lists

Print and cut numbers `0` through `9` (two sets if possible) and letters `C O M P U T E R`.

- **String indexing:** Lay out `C O M P U T E R`; label index cards `0` through `7` underneath; add `-1` under `R`. Ask: "What is at index 0? 3? -1? Slice 0:3?"
- **Human `for` loop with `range`:** Lay numbers `0 1 2 3 4` in a row for `range(5)`. A student points to each card in turn while the class executes the loop body. For `range(1, 6)`, lay `1 2 3 4 5` (no 6).
- **Human list:** Lay five index cards in a row labeled index `0 1 2 3 4`. Write values on slips. To `append`, place a new card at the next index. To iterate, point to each card in order.

---

## Asset 7 — Probability Tally Sheet

Use with dice or a deck of cards if no device is available.

**Experiment:** Roll one die 30 times (or draw a card from 6 labeled cards). Tally how often each outcome occurs.

| Outcome | Tally | Count | Experimental probability (count / 30) |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| **Total** | | **30** | **1.000** |

**Questions:**
1. Which outcome occurred most often? Least often?
2. What is the theoretical probability of rolling a 6? (1/6 ≈ 0.167)
3. How does your experimental probability compare with 0.167?
4. Would 300 trials or 30 trials likely be closer to the theoretical probability? Why?

**Verified computer simulation for comparison (Python 3, seed 2026, 6,000 trials):** 964 sixes; experimental probability 0.161; theoretical 0.167.

---

## Asset 8 — Code Reading Station Cards

Print and cut the four cards. At each station, complete a trace table, predict the output, and write a one-sentence plain-English explanation.

**Station 1**
```python
total = int("12") + 8
print(total)
print(round(total / 5, 1))
```

**Station 2**
```python
temp = 45
if temp >= 70:
    message = "Warm"
elif temp >= 50:
    message = "Mild"
elif temp >= 40:
    message = "Cool"
else:
    message = "Cold"
print(message)
```

**Station 3**
```python
total = 0
for n in range(1, 7):
    if n % 2 == 0:
        total += n
print(total)
```

**Station 4**
```python
scores = [6, 9, 4, 7]
count = 0
for score in scores:
    if score >= 7:
        count += 1
print(count, len(scores), max(scores))
```

*(Answer key: `06_unit1_assessments_and_answer_keys.md`, Section 11.)*

---

## Asset 9 — Paper Bug Clinic Packets

### Packet A — Average of three scores (from Day 9)
```python
score1 = input("Score 1: ")
score2 = input("Score 2: ")
score3 = input("Score 3: ")
average = score1 + score2 + score3 / 3
if average > 7
    print("PASS")
else:
    print("Try again")
```
**Task:** Identify four issues, write the fixed program on paper, and trace `score1 = 7, score2 = 7, score3 = 7` and `6, 7, 7`. (Expected: `PASS`; `Try again`.)

### Packet B — Validation loop (from Day 24 and Quiz 2)
```python
number = int(input("Enter a whole number from 1 to 100: "))
while number < 1 or number > 100:
    print("Invalid. Please try again.")
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```
**Task:** Trace what happens with input `0`. Why does it never finish? Write the corrected loop on paper and trace `0` then `7`, and `-5, 105, 82`.

### Packet C — Infinite counter (from Quiz 1 practice)
```python
number = 5
while number > 0:
    print(number)
```
**Task:** Trace the loop variable; write the minimal fix; compare with:
```python
for number in range(5, 0, -1):
    print(number)
```

---

## Asset 10 — Paper Test Table Template

| Test # | Type (normal / boundary / invalid) | Purpose | Input | Expected output (write before running) | Actual output | Pass? | Notes |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |
| 4 | | | | | | | |
| 5 | | | | | | | |
| 6 | | | | | | | |
| 7 | | | | | | | |
| 8 | | | | | | | |

**Paper test execution protocol:** One student is the **computer** and follows the pseudocode/printed code literally; the designer provides each input on a card or on paper; a recorder writes the exact output and marks pass/fail.

---

## Asset 11 — Paper Prototype / Storyboard Sheet

Use if no device is available for the Interactive Tool project.

**Screen 1 — Welcome / menu**
- Text shown:
- User choices:
- What happens next:

**Screen 2 — User input**
- Prompt text:
- Expected input type/range:
- What happens if input is invalid:

**Screen 3 — Result**
- Output text (with units/labels):
- Error/limitation message:

**Main logic (pseudocode or flowchart):**
```
START
  ...
END
```

**Paper computer protocol:**
1. The user reads the screen text and gives an input.
2. The "computer" follows the pseudocode exactly, updating a trace table for variables.
3. The recorder writes the output.
4. After each test, compare to expected; mark pass/fail.
5. For user testing, the user follows the storyboard while the tester observes silently and records confusion.

---

## Asset 12 — Paper Quiz/Practical Delivery Notes

- Both the Mid-Unit Practical (Quiz 1) and the Unit 1 Final Practical (Quiz 2) are designed to be completed on paper. No device is required.
- Provide the one-page operator/reference sheet (from `04_unit1_student_handouts_weeks1-3.md`, "Quick Reference — Operators and Functions").
- Provide trace-table templates (Asset 2) as needed; pre-fill the first row only for the Support version.
- Students may write code on paper; the teacher checks it against the verified keys in `06_unit1_assessments_and_answer_keys.md`.

---

## Running Unit 1 as a paper-only course

If devices are unavailable for the whole unit:
1. Teach every reading with printed code cards and trace tables.
2. For "running" programs, use the human-computer protocol: one student reads code line by line, another records variable values and screen output.
3. Labs 1-3 become paper programs + trace tables + test tables using the supplied verified outputs for checking.
4. The Mid-Unit and Final Practicals remain unchanged (paper-ready).
5. The Interactive Tool project becomes a complete paper prototype: design spec, pseudocode/flowchart, storyboard, test table, debugging log, user feedback, README, and walkthrough. The same rubric criteria apply.
6. Keep the debugging log and code-reading stations as the core evidence for [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) and [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17).

**Accessibility note:** Offer large-print code cards, read-aloud for prompts, and high-contrast printing. Never rely on color alone to show code blocks or trace steps; use labels, borders, and line numbers.

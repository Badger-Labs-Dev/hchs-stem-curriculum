# Introduction to Computer Science — Unit 1 Assessments, Answer Keys & Rubrics

**Version:** v0.1 (2026-12-16)
**Teacher use:** Contains answer keys and scoring guidance. Do not distribute Sections 2-11 without selecting the intended student pages.

---

## 1. Assessment overview

| Assessment | Type | Points | Priority anchors assessed |
|---|---|---|---|
| Lab 1: Profile Card / Mad Lib | Formative lab | 10 | [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17), [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01), [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) |
| Lab 2: Decision Tool | Formative lab | 15 | [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14), [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23), [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03), [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03), [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) |
| Lab 3: Study Log Summary | Formative lab | 15 | [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01), [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02), [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03), [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14), [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23), [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) |
| Weekly checks 1-3 | Formative checks | 10 each | Weekly targets (see Section 2) |
| Debugging log (min. 5 entries) | Process evidence | 10 | [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03), [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14), [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) |
| Mid-Unit Practical (Quiz 1) | Summative practical | 40 | [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17), [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01)/02/03, [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05), [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14), [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23), [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) |
| Unit 1 Final Practical (Quiz 2) | Summative practical | 40 | All Unit 1 priority anchors |
| Interactive Tool project | Summative performance task | 100 | All Unit 1 priority anchors (see `07_unit1_project_guide.md`) |

**Suggested grading weights:** Labs/checks/debugging log 25%, Quiz 1 15%, Quiz 2 15%, Interactive Tool project 40%, portfolio/self-assessment 5%. Confirm with the school grading policy.

**Assessment principles:**
- Grade against the standards, not compliance. Allow revision and re-demonstration.
- Use process evidence (design spec, drafts, test tables, debugging logs, conferences) along with the final program.
- Do not use AI-detection tools as proof of misconduct. Verify understanding through code walkthroughs and conferences.
- Provide accessible versions (read-aloud, chunked sections, large print, sentence frames, word banks, extra time, oral response per IEP/504). Supports do not lower the standard assessed.

---

## 2. Weekly checks and answer keys

### Week 1 Check (10 points; Day 5)

1. **(2 pts) Identify each data type:** `42`, `3.5`, `"hello"`, `True`.
   - Key: `int`, `float`, `str`, `bool`. (2 pts all four; 1 pt for two or three.)
2. **(2 pts) Predict the output:**
   ```python
   x = "5"
   y = int(x) + 2
   print(y * 3)
   print(x + "2")
   ```
   - Key: `21` then `52`. (1 pt each line.)
   - Explanation: `y = 7`, `7 * 3 = 21`; `"5" + "2"` concatenates to `"52"`.
3. **(2 pts) What does `input()` return? Why do we convert its result before doing math?**
   - Key: `input()` always returns a `str`. Convert with `int()` or `float()` so Python can do arithmetic; otherwise `"16" + 10` raises `TypeError`. (1 pt for "returns string"; 1 pt for conversion/reason.)
4. **(2 pts) `word = "Python"`. What are `word[0]`, `word[-1]`, `len(word)`, and `word[1:4]`?**
   - Key: `P`, `n`, `6`, `"yth"`. (0.5 each; award 2 if all correct, 1 if at least 2 correct.)
5. **(2 pts) Find and fix the error:**
   ```python
   age = input("Age: ")
   print(age + 5)
   ```
   - Key: `input()` returns a string, so `age + 5` raises `TypeError`. Fix: `age = int(input("Age: "))` and then `print(age + 5)` (or `int(age) + 5`). (1 pt identify; 1 pt fix.)

### Week 2 Check (10 points; Day 10)

1. **(2 pts) Evaluate:** `17 >= 17` and `10 > 10 or 5 < 3`.
   - Key: `True`, `False`. (1 pt each.)
2. **(2 pts) Predict the output:**
   ```python
   points = 4
   bonus = True
   if points >= 5:
       level = "Gold"
   elif points >= 3 and bonus:
       level = "Silver"
   elif points >= 3:
       level = "Bronze"
   else:
       level = "Starter"
   print(level)
   ```
   - Key: `Silver`. (2 pts; 1 pt partial if student identifies the second branch is true but misses output.)
3. **(2 pts) Why must `score >= 90` come before `score >= 80` in an `elif` chain?**
   - Key: Python runs only the first true branch. If `score >= 80` came first, a 95 would match it and never reach the 90 branch. (2 pts for first-match explanation; 1 pt for vague "order matters.")
4. **(2 pts) In the grade classifier, what is the output for `89.9`? Name one boundary pair you would test.**
   - Key: `B`; boundary pair e.g., `89.9` and `90` (or `79.9` and `80`, `59.9` and `60`). (1 pt output; 1 pt boundary pair.)
5. **(2 pts) Find and fix the error:**
   ```python
   if age = 18:
       print("Adult")
   ```
   - Key: two issues — `=` is assignment, not comparison; use `==`. Also the condition is `18` only, not "18 or older"; if the intent is 18+, use `age >= 18`. For syntax, `=` inside an `if` condition raises a `SyntaxError`. Sample fix: `if age >= 18:` (with a colon).
   - Award 1 pt for identifying `=` vs `==`/syntax; 1 pt for fixed code (accept `age == 18` if the stated intent is "exactly 18," or `age >= 18` if "adult" is the intent).

### Week 3 Check (10 points; Day 15)

1. **(2 pts) How many iterations does `for n in range(2, 9, 2): print(n)` run, and what does it print?**
   - Key: 4 iterations; prints `2`, `4`, `6`, `8`. (1 pt count; 1 pt values.)
2. **(2 pts) Predict the output:**
   ```python
   total = 0
   for k in range(1, 5):
       total += k
   print(total)
   ```
   - Key: `10` (1+2+3+4).
3. **(2 pts) Trace and give the output:**
   ```python
   x = 10
   steps = 0
   while x > 2:
       x -= 3
       steps += 1
   print(x, steps)
   ```
   - Key: `1 3`. Trace: 10 → 7 (1), 7 → 4 (2), 4 → 1 (3), condition `1 > 2` is False.
4. **(2 pts) Find and fix the bug:**
   ```python
   count = 0
   while count < 5:
       print(count)
   ```
   - Key: infinite loop because `count` never changes. Add `count += 1` inside the loop (or otherwise update the condition). (1 pt identify; 1 pt fix.)
5. **(2 pts) Why does `u1_study_log_summary.py` check `if sessions > 0:` before computing the average?**
   - Key: to avoid dividing by zero when `sessions == 0`, which would raise `ZeroDivisionError`; instead it prints "No sessions recorded."

### Week 4 Quick Checks (Days 17-19; formative)

These can be used as exit tickets rather than a separate quiz.
- **Day 17 Check #5:** `items = ["pencil", "paper", "eraser"]`; `items[1]` → `paper`; `len(items)` → `3`; `items[-1]` → `eraser`; after `items.append("ruler")`, list is `["pencil", "paper", "eraser", "ruler"]`.
- **Day 18 Exit Ticket:** `input()` returns a string; `print()` returns `None`; `random.randint(1, 6)` includes both 1 and 6.
- **Day 19 Check #6:** `round(10 / 4, 1)` → `2.5`; `len(["a", "b", "c"])` → `3`.

---

## 3. Lab 1 — Profile Card / Mad Lib (Sample Solutions & Rubric)

**Sample solutions (verified):**
- `verified_code/unit1/u1_profile_card.py` — variables and types.
- `verified_code/unit1/u1_initials.py` — string indexing and `.strip()`.
- `verified_code/unit1/u1_mad_lib.py` — multiple inputs and an f-string.
- `verified_code/unit1/u1_greeting_input.py` — simple input/output.

**Sample outputs (actual verified runs):**
- `u1_profile_card.py`:
  ```text
  Sam is in grade 11.
  Loves math: False
  <class 'str'> <class 'int'> <class 'bool'>
  ```
- `u1_initials.py` with `ada`, `lovelace`:
  ```text
  First name: Last name: Your initials are AL.
  ```
- `u1_mad_lib.py` with `curious`, `robot`, `build`:
  ```text
  Enter an adjective: Enter a noun: Enter a verb: The curious robot likes to build in computer science class.
  ```

**Lab 1 rubric (10 points):**

| Criterion | Points | Descriptor |
|---|---|---|
| Program runs and collects required inputs | 3 | 3 = runs cleanly, 3-5 clear inputs; 2 = runs with minor prompt issues; 1 = runs with help; 0 = does not run / not submitted |
| Correct type conversion and/or calculation/string operation | 2 | 2 = correct use of `int`/`float` conversion or string operation; 1 = partial/missing; 0 = no conversion/operation |
| Clear output and readability | 2 | 2 = labeled output, readable variable names, clean prompts; 1 = mostly clear; 0 = confusing output |
| Test evidence | 2 | 2 = 2+ tests with expected vs. actual; 1 = 1 test or no expected; 0 = none |
| Revision/reflection (or extension) | 1 | 1 = specific reflection on a bug/fix or completed extension; 0 = none |

---

## 4. Lab 2 — Decision Tool (Sample Solution & Rubric)

**Sample solution:** `verified_code/unit1/u1_shipping_cost.py` (verified runs: 0/no → error; 1/no → `$4`; 2.5/yes → `$12`; 6/no → `$9`). Other verified conditional examples: `u1_ticket_price.py`, `u1_grade_classifier.py`.

**Lab 2 rubric (15 points):**

| Criterion | Points | Descriptor |
|---|---|---|
| Correct branching logic and branch order | 5 | 5 = all rules correct, order correct, first-match safe; 4 = minor edge issue; 2-3 = one branch/rule wrong; 0-1 = major logic errors |
| Input conversion and safe handling of invalid input | 3 | 3 = converts correctly and handles invalid input with clear message; 2 = conversion but weak validation; 1 = partial; 0 = missing |
| Test table: normal, boundary, invalid with expected vs. actual | 4 | 4 = 4+ tests of all three types, accurate; 3 = 3 tests; 2 = partial; 0-1 = few/none |
| Readability and peer code review | 2 | 2 = clear names/prompts/indentation + specific peer review; 1 = partial; 0 = missing |
| Revision/debugging log | 1 | 1 = logged a bug/change and retested; 0 = none |

---

## 5. Lab 3 — Study Log Summary (Sample Solution & Rubric)

**Sample solution:** `verified_code/unit1/u1_study_log_summary.py`.
**Verified runs:**
- `3, 30, 45, 20` → `Total minutes: 95`, `Average minutes: 31.7`, `Longest session: 45 minutes`.
- `0` → `No sessions recorded.`

**Lab 3 rubric (15 points):**

| Criterion | Points | Descriptor |
|---|---|---|
| Loop correctness and stopping condition | 4 | 4 = correct `for`/`while` loop, no off-by-one, stops properly; 3 = minor issue; 2 = loop mostly works; 0-1 = broken/infinite |
| Accumulator logic (total, average, longest) | 4 | 4 = initialize before loop, update inside, use after; all three outputs correct; 3 = minor issue; 2 = one output wrong; 0-1 = accumulator misused |
| Zero-session / edge-case handling | 2 | 2 = handles 0 sessions safely (no divide-by-zero); 1 = partial; 0 = crashes |
| Test table (normal, boundary, edge) | 3 | 3 = 3+ tests including 0 sessions and one edge; 2 = 2 tests; 0-1 = minimal |
| Readability and debugging log | 2 | 2 = clear code/output + log entry; 1 = partial; 0 = missing |

---

## 6. Mid-Unit Practical (Quiz 1) — Student Version (40 points)

**Name / class ID:** ______________________  **Date:** ____________
**Time:** about 30 minutes (teacher may extend per IEP/504).

**Directions:** Answer all parts. You may use the one-page syntax/operator reference sheet, but not notes or answer keys. Show your trace work where asked. Use your own words.

### Part A — Trace and predict (12 points; 4 points each)

**A1.** Read this code:
```python
x = "7"
y = int(x) + 3
print(y * 2)
print(x + "3")
```
- **a. (2 pts)** Complete the trace: what are the final values of `x` and `y`?
- **b. (2 pts)** What is printed? Write the exact output (two lines).

**A2.** Read this code:
```python
points = 4
bonus = True
if points >= 5:
    level = "Gold"
elif points >= 3 and bonus:
    level = "Silver"
elif points >= 3:
    level = "Bronze"
else:
    level = "Starter"
print(level)
```
- **a. (2 pts)** Which branch runs? Explain why the earlier branch(es) did not run.
- **b. (2 pts)** What is the output?

**A3.** Read this code:
```python
total = 0
for n in range(1, 6):
    if n % 2 == 1:
        total += n
print(total)
```
- **a. (2 pts)** Complete the trace table:

| Iteration | `n` | `n % 2 == 1` | `total` after |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

- **b. (2 pts)** What is the output?

### Part B — Find and fix (8 points)

This program should compute the average of three scores (each out of 10) and print `PASS` when the average is 7 or higher.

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

- **a. (4 pts)** Identify four separate problems. Write one sentence for each.
- **b. (4 pts)** Write the corrected program.

### Part C — Write a short program (10 points)

Write a Python program that:
1. asks the user for a number of seconds (as a whole number),
2. if the number is negative, prints an error message,
3. otherwise converts the seconds to whole minutes and remaining seconds and prints a clear sentence with both values.

Include at least two test cases you would run (one normal and one invalid).

**Your program:**

```python
# Write your code here
```

**Your test cases:**

| Test | Input | Expected output |
|---|---|---|
| 1 | | |
| 2 | | |

### Part D — Algorithm design and data structures (5 points)

A student wants to store **five** practice quiz scores and compute their average.

- **a. (2 pts)** Would you use five separate variables or a list? Explain your choice.
- **b. (2 pts)** Write pseudocode for collecting the scores and computing the average.
- **c. (1 pt)** What should your algorithm do if there are zero scores (or an empty list) before dividing? Explain briefly.

### Part E — Evaluate and troubleshoot (5 points)

Read this code:
```python
number = 5
while number > 0:
    print(number)
```

- **a. (2 pts)** What will happen when this program runs? Explain why.
- **b. (2 pts)** Describe two steps from a systematic troubleshooting process you would use to find and fix the problem, and write the fixed loop.
- **c. (1 pt)** Compare your fixed `while` loop with this alternative:
  ```python
  for number in range(5, 0, -1):
      print(number)
  ```
  Which is clearer? Which is less likely to run forever? Which is more efficient? Explain briefly.

**End of Mid-Unit Practical (40 points).**

---

## 7. Mid-Unit Practical (Quiz 1) — Answer Key and Rubric

### Part A (12 points)

**A1 (4 pts).**
- a. (2 pts) `x = "7"` (stays a string); `y = 10` (because `int("7") + 3 = 7 + 3 = 10`). Award 1 pt each.
- b. (2 pts) Output:
  ```text
  20
  73
  ```
  (`y * 2 = 10 * 2 = 20`; `x + "3"` concatenates to `"73"`.) Award 1 pt per line.

**A2 (4 pts).**
- a. (2 pts) `points >= 5` is False (4 < 5). Then `points >= 3 and bonus` is `True and True`, so the `elif` branch sets `level = "Silver"`. (2 pts for correct branch + reason; 1 pt partial.)
- b. (2 pts) Output: `Silver`.

**A3 (4 pts).**
- a. (2 pts) Trace table:

| Iteration | `n` | `n % 2 == 1` | `total` after |
|---|---|---|---|
| 1 | 1 | True | 1 |
| 2 | 2 | False | 1 |
| 3 | 3 | True | 4 |
| 4 | 4 | False | 4 |
| 5 | 5 | True | 9 |

  (Award 2 pts for all rows correct; 1 pt for at least 3 rows correct.)
- b. (2 pts) Output: `9`.

### Part B (8 points)

**a. (4 pts; 1 point per issue, max 4):**
1. `input()` returns strings, so the three scores need `int()` (or `float()`) conversion.
2. `score1 + score2 + score3 / 3` divides only `score3` and would concatenate strings; it needs conversions and parentheses: `(score1 + score2 + score3) / 3`.
3. Missing colon after `if average > 7` (causes `SyntaxError: expected ':'`).
4. `>` should be `>=` because the requirement says the average must be 7 or higher (boundary error).

**b. (4 pts)**
```python
score1 = int(input("Score 1: "))
score2 = int(input("Score 2: "))
score3 = int(input("Score 3: "))
average = (score1 + score2 + score3) / 3
if average >= 7:
    print("PASS")
else:
    print("Try again")
```
Award 4 pts for a corrected program that runs and passes both `7, 7, 7` → `PASS` and `6, 7, 7` → `Try again`. Award partial if 2-3 issues fixed.

### Part C (10 points)

**Sample solution (verified):**
```python
seconds = int(input("Enter a number of seconds: "))
if seconds < 0:
    print("Error: seconds cannot be negative.")
else:
    minutes = seconds // 60
    remaining = seconds % 60
    minute_word = "minute" if minutes == 1 else "minutes"
    second_word = "second" if remaining == 1 else "seconds"
    print(f"{seconds} seconds = {minutes} {minute_word} and {remaining} {second_word}")
```

**Verified outputs:**
- Input `135` → `135 seconds = 2 minutes and 15 seconds`
- Input `60` → `60 seconds = 1 minute and 0 seconds`
- Input `61` → `61 seconds = 1 minute and 1 second`
- Input `-5` → `Error: seconds cannot be negative.`

**Rubric (10 points):**
- Correct `//` and `%` conversion logic and output: **4 pts** (2 pts for `minutes = seconds // 60`; 2 pts for `remaining = seconds % 60` and correct display).
- Negative-input check with clear error: **2 pts**.
- Clear prompt and labeled output (includes "minutes" and "seconds"): **2 pts**.
- Readability and two test cases (normal + invalid) with expected outputs: **2 pts** (1 pt each). Grammar polish (minute/minutes) is not required for full credit.

### Part D (5 points)

**Sample answer:**
- **a. (2 pts)** Use a list, e.g., `scores = []`. It stores all five related values in one place, works with a loop, and can easily handle a different number of scores later. Five separate variables would be repetitive and harder to extend. (2 pts for list + clear reason; 1 pt for list with weak reason.)
- **b. (2 pts)** Sample pseudocode:
  ```
  scores = empty list
  REPEAT 5 times:
      ask for a score
      add the score to scores
  total = 0
  FOR each score in scores:
      total = total + score
  average = total / length of scores
  PRINT average
  ```
  Accept equivalent pseudocode with a loop to collect/add and a loop to sum and divide by count.
- **c. (1 pt)** Check that the list is not empty (length > 0) before dividing; otherwise show a message or use 0 as the average, avoiding division by zero.

### Part E (5 points)

- **a. (2 pts)** The program prints `5` forever (infinite loop) because `number` never changes, so `number > 0` stays True on every check.
- **b. (2 pts)** Troubleshooting steps (1 pt for two sensible steps): trace the loop variable/condition; identify that the loop body never updates `number`; hypothesize the missing decrement; add one update; retest. Fixed loop (1 pt):
  ```python
  number = 5
  while number > 0:
      print(number)
      number -= 1
  ```
  (Output: 5, 4, 3, 2, 1.)
- **c. (1 pt)** Both produce the same output and run 5 times (similar efficiency for this small n). The `for` loop is clearer and less likely to run forever because `range` updates the loop variable automatically. The `while` loop is more flexible when the stopping condition is not a simple count. Accept a reasoned comparison that mentions clarity/safety and similar efficiency.

### Quiz 1 standards map

| Part | Priority anchors |
|---|---|
| A1-A3 | [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17), [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02), [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03) |
| B | [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03), [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14), [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) |
| C | [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02), [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03), [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) |
| D | [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05), [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01), [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02) |
| E | [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14), [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23), [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03), [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03) |

### Quiz 1 — Support modifications and Extension challenge

**Support modifications (same standards):**
- Read the quiz aloud; chunk into Parts A-B and C-E.
- Provide trace tables with the first row completed for A1/A3.
- Allow the one-page syntax/operator reference sheet.
- Provide sentence frames for Part D ("I would use a ___ because ___") and Part E ("The loop does not stop because ___").
- Allow oral explanation/scribing for Part D-E per IEP/504; extra time per IEP/504.

**Extension challenge (optional):**
Write a corrected version of `u1_grade_classifier.py` that also validates that the score is between 0 and 100 and keeps asking until a valid score is entered. Add three boundary tests and one invalid-input test. Explain how your validation loop stops. (Teacher may use this as enrichment evidence, not extra credit by default.)

---

## 8. Unit 1 Final Practical (Quiz 2) — Student Version (40 points)

**Name / class ID:** ______________________  **Date:** ____________
**Time:** about 35-40 minutes (teacher may extend per IEP/504).

**Directions:** Answer all parts. You may use the one-page syntax/operator reference sheet, but not notes or answer keys. Show trace work where asked. Use your own words.

### Part A — Code reading and trace (10 points)

**A1.** Read this code:
```python
scores = [4, 8, 6]
total = 0
for s in scores:
    if s >= 6:
        total += s
print(total, len(scores), round(total / len(scores), 1))
```
- **a. (2 pts)** Which scores are added to `total`, and what is the final value of `total`?
- **b. (1 pt)** What does `len(scores)` return?
- **c. (2 pts)** What does `round(total / len(scores), 1)` return, and what is the full printed output?

**A2.** Read this code:
```python
n = 29
steps = 0
while n > 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = n * 3 + 1
    steps += 1
print(n, steps)
```
- **a. (2 pts)** Complete the first five rows of the trace:

| Pass | `n` before | Even/odd? | Operation | `n` after | `steps` after |
|---|---|---|---|---|---|
| 1 | 29 | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |

- **b. (2 pts)** What is the printed output?
- **c. (1 pt)** How many times does the loop body run (how many iterations)?

### Part B — Predict and explain (6 points)

1. **(2 pts)** What values does `range(2, 8, 2)` produce? (List them.)
2. **(2 pts)** What does `input()` return? What does `print()` return?
3. **(2 pts)** Explain why `0.1 + 0.2 == 0.3` is `False` in Python, and state one way to display `0.3` for a user.

### Part C — Find, fix, and test (8 points)

This program should keep asking for a number from 1 to 100 until the user enters a valid value, then print whether it is even or odd.

```python
number = int(input("Enter a whole number from 1 to 100: "))
while number < 1 or number > 100:
    print("Invalid. Please try again.")
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

- **a. (2 pts)** What happens if the user enters `0` first? Explain why.
- **b. (3 pts)** Write the corrected program.
- **c. (3 pts)** Write three test cases: one normal, one boundary, and one invalid/recovery case. Include expected output.

### Part D — Algorithm evaluation (6 points)

Two algorithms compute the sum of the first `n` positive integers:

**Algorithm A (loop):**
```python
total = 0
for value in range(1, n + 1):
    total += value
```

**Algorithm B (formula):**
```python
total = n * (n + 1) // 2
```

- **a. (2 pts)** Check correctness: what should both algorithms produce for `n = 5` and `n = 10`?
- **b. (2 pts)** Compare efficiency: how does the number of steps grow as `n` gets very large?
- **c. (2 pts)** Which algorithm would you choose for `n = 1,000,000`? Which would you show a beginner? Justify your choices using correctness, efficiency, and clarity.

### Part E — Decomposition and responsible design (10 points)

**Scenario:** A school wants a lunch-menu lookup tool for students with food allergies. A student using a shared cafeteria computer types a menu item or day, and the tool shows the ingredients and allergens. Menu items and allergen information can change during the year.

- **a. (3 pts)** Decompose the problem: list the inputs, processes, outputs, and at least three sub-steps.
- **b. (2 pts)** Choose data structures for the menu and explain why.
- **c. (3 pts)** Identify two responsible-design concerns and a specific mitigation for each.
- **d. (2 pts)** Write two test cases: one normal and one edge or invalid case.

**End of Unit 1 Final Practical (40 points).**

---

## 9. Unit 1 Final Practical (Quiz 2) — Answer Key and Rubric

### Part A (10 points)

**A1 (5 pts).**
- a. (2 pts) `8` and `6` are added (`4 >= 6` is False); final `total = 14`. (1 pt per correct part.)
- b. (1 pt) `len(scores)` returns `3`.
- c. (2 pts) `14 / 3 = 4.666...`; `round(..., 1)` returns `4.7`; full output: `14 3 4.7` (1 pt return value; 1 pt full output).

**A2 (5 pts).**
- a. (2 pts) First five rows:

| Pass | `n` before | Even/odd? | Operation | `n` after | `steps` after |
|---|---|---|---|---|---|
| 1 | 29 | odd | `29 * 3 + 1` | 88 | 1 |
| 2 | 88 | even | `88 // 2` | 44 | 2 |
| 3 | 44 | even | `44 // 2` | 22 | 3 |
| 4 | 22 | even | `22 // 2` | 11 | 4 |
| 5 | 11 | odd | `11 * 3 + 1` | 34 | 5 |

  (2 pts all rows correct; 1 pt for 3-4 correct rows.)
- b. (2 pts) Output: `1 18`. (The full sequence reaches 1 after 18 steps.)
- c. (1 pt) 18 iterations.

### Part B (6 points)

1. (2 pts) `2, 4, 6`. `8` is not included because the stop value is exclusive. (2 pts correct; 1 pt if includes 8 or misses one value.)
2. (2 pts) `input()` returns a string (`str`); `print()` returns `None`. (1 pt each.)
3. (2 pts) Python uses binary floating-point, which cannot represent 0.1, 0.2, and 0.3 exactly; `0.1 + 0.2` evaluates to `0.30000000000000004`, so it is not equal to `0.3`. (1 pt for precision/representation explanation; 1 pt for a display fix such as `round(0.1 + 0.2, 2)` or `f"{0.1 + 0.2:.1f}"`.)

### Part C (8 points)

- **a. (2 pts)** If the user enters `0`, the condition `number < 1 or number > 100` is True. The loop prints "Invalid. Please try again." but never asks for a new number or changes `number`, so it repeats forever (infinite loop).
- **b. (3 pts) Corrected program:**
  ```python
  number = int(input("Enter a whole number from 1 to 100: "))
  while number < 1 or number > 100:
      print("Invalid. Please try again.")
      number = int(input("Enter a whole number from 1 to 100: "))
  if number % 2 == 0:
      print("Even")
  else:
      print("Odd")
  ```
  Award 3 pts for re-reading input inside the loop. (Note: non-numeric text still raises `ValueError`; handling that is a later extension, not required here.)
- **c. (3 pts; 1 pt each)** Sample test cases:
  - Normal: `82` → `Even`.
  - Boundary: `1` → `Odd`, or `100` → `Even` (both boundaries valid; also `0`/`101` are invalid).
  - Invalid/recovery: `0` then `7` → `Invalid. Please try again.` then `Odd`; or `-5`, `105`, `82` → two invalid messages then `Even`.
  Accept any three valid cases that cover the three categories with correct expected outputs.

### Part D (6 points)

- **a. (2 pts)** Both give `15` for `n = 5` (1+2+3+4+5) and `55` for `n = 10`. (1 pt each; verified with `u1_sum_formula_compare.py` for n = 0, 1, 5, 10, 100.)
- **b. (2 pts)** Algorithm A performs roughly `n` loop iterations (linear growth: doubling n roughly doubles the work). Algorithm B performs a fixed number of arithmetic operations (one multiplication, one addition, one floor division) regardless of n (constant time). (1 pt for loop linear; 1 pt for formula constant.)
- **c. (2 pts)** For large `n` (1,000,000), Algorithm B is much more efficient and still correct, though it should have a comment explaining the formula. For a beginner, Algorithm A is clearer because it directly matches the definition, unless the teacher explains the formula. Accept a justified choice that addresses correctness, efficiency, and clarity. (2 pts for clear justified choice; 1 pt for partial reasoning.)

### Part E (10 points)

**a. (3 pts) Decomposition**
- Inputs: menu item name or day of week; the student's allergen(s). (1 pt for clear inputs; accept a menu/day plus an allergen.)

- Processes/Outputs: validate the item/day; find matching menu item(s); compare listed allergens with the student's allergens; produce a plain-language result (ingredients, allergy warning if matched, and a reminder to verify with cafeteria staff). (1 pt)
- At least three sub-steps, e.g.: (1) show menu/day options; (2) get and validate selection; (3) look up item; (4) check each allergen; (5) display ingredients, warning/no-warning, and reminder; (6) allow another lookup or quit. (1 pt)

**b. (2 pts) Data structures**
- Use a list of menu items and a corresponding list (or list of records) for ingredients/allergens, or a list of days each containing a list of items. A list lets one loop check every item and update when the menu changes; separate variables would be unwieldy. Dictionaries are acceptable if a student already knows them (introduced in Unit 3), but Unit 1 expectation is a justified list.
- Award 2 pts for an appropriate structure with a clear reason; 1 pt for an appropriate structure with weak reason; 0 for inappropriate.

**c. (3 pts) Responsible-design concerns and mitigations (choose two; 1.5 pts each, or 1-2 pts per concern)**
Accept any two with specific mitigations:
1. **Accuracy / changing data:** allergen information can change; stale data could harm a student. Mitigation: display a "last updated" date; show "Always verify with cafeteria staff before eating"; make updating the list simple; include an explicit limitation/warning screen.
2. **Privacy:** avoid storing students' health information or names. Mitigation: ask for allergens each session without saving; no login/name; do not log inputs.
3. **Accessibility:** plain language, large/high-contrast text, keyboard-only operation, screen-reader-friendly labels, do not rely on color alone (use words like "WARNING" plus text).
4. **Equity/access:** shared cafeteria computer may have a line or no device; provide a short time per lookup, printable menu/allergen list, or paper backup.
5. **Human oversight:** the tool must not replace staff; show a clear disclaimer and describe what to do if an item is missing.
Award 3 pts for two specific concerns + mitigations; 2 pts for two concerns with one clear mitigation; 1 pt for one concern/general statement.

**d. (2 pts) Test cases**
- 1 pt for a normal case with expected output: e.g., "Menu item: Peanut Butter Sandwich; allergen: peanut → WARNING: contains peanut. Verify with cafeteria staff." or "No allergen match → no listed allergen, still verify."
- 1 pt for an edge/invalid case: e.g., "Unknown item 'pizza' not on menu → 'Item not found. Check the menu or ask staff.'"; or "item with no allergens listed → show 'No allergens listed; verify with staff'"; or "capitalization/extra spaces handled."
Award 2 pts for both cases clear with expected results.

### Quiz 2 standards map

| Part | Priority anchors |
|---|---|
| A1-A2, B | [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17), [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03), [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) |
| C | [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03), [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03), [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) |
| D | [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14), [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23), [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03), [H-AP-06](../../../standards/standards_reference.md#std-h-ap-06) (exposure) |
| E | [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05), [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01), [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02), [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19), [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) |

### Quiz 2 — Support modifications and Extension challenge

**Support modifications (same standards):**
- Read aloud; chunk into Part A-B and C-E.
- Provide trace tables with the first row completed; provide the `range` reference card and operator card.
- Provide sentence frames:
  - B3: "The computer cannot represent ___ exactly, so ___."
  - D(c): "I would choose ___ for large n because ___."
  - E(a): "Inputs: ___. Processes: ___. Outputs: ___."
- Allow oral response/scribing per IEP/504 and extra time.

**Extension challenge (optional):**
Add a test-plan section that identifies two inputs your test suite does not cover and explains why they could reveal a bug. Or write a version of the Collatz trace program that stops safely after 200 iterations and reports if it has not reached 1. (Teacher may use as enrichment evidence.)

---

## 10. Debugging Log Template, Rubric, and Troubleshooting Guide

### Debugging log requirement
Students keep a debugging log throughout Unit 1 with **at least 5 entries** (Days 1-30). Entries may come from labs, checks, or project work. Every entry includes:

| Field | Student entry |
|---|---|
| Entry # / Date | |
| What I wanted the program to do | |
| Test input | |
| What happened (error message or wrong output) | |
| My hypothesis | |
| What I changed (one thing) | |
| Retest result | |
| What I learned / what to check next time | |

### Debugging log rubric (10 points; supports [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03), [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14), [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23))

| Criterion | Points | Descriptor |
|---|---|---|
| Completeness | 3 | 3 = 5+ entries with all fields; 2 = 4 entries/one missing field; 1 = 2-3 entries; 0 = 0-1 |
| Hypothesis and single-change discipline | 3 | 3 = specific hypothesis + one change per attempt in entries; 2 = mostly specific; 1 = vague "I changed things"; 0 = no hypotheses |
| Retest evidence | 2 | 2 = retest results recorded and compared to expected; 1 = partial; 0 = no retest |
| Reflection/tip for others | 2 | 2 = clear "what I learned / what to check next time" that a classmate could use; 1 = general; 0 = none |

### Troubleshooting Guide (one-page assignment; direct evidence for [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03))
Students write a one-page guide that another student could follow to fix an error. Include:
1. The 7-step process in student-friendly language.
2. One common error example and its message (for example, `TypeError` from adding a string and an int, or `ValueError` from `int("sixteen")`).
3. A short checklist for reading a traceback (file, line, caret, error type).
4. One loop-specific check (does the loop variable/condition change?).
5. One tip for avoiding the error next time (e.g., convert input immediately; trace on paper).
Rubric (can be folded into the debugging log or project process grade): clear steps (2), accurate example (1), traceback checklist (1), next-time tip (1).

---

## 11. Code Reading Station Answer Key (from Weeks 1-3 Handout, Reading 12)

**Station 1**
```python
total = int("12") + 8
print(total)
print(round(total / 5, 1))
```
- `int("12")` returns 12; `12 + 8 = 20`; first print: `20`.
- `20 / 5 = 4.0`; `round(4.0, 1)` returns `4.0`; second print: `4.0` (a float displays with `.0`).
- Verified output: `20` then `4.0`.
- Plain-English explanation: converts the text `"12"` to an integer, adds 8, prints the total, then prints the total divided by 5 rounded to one decimal place.

**Station 2**
```python
temp = 45
...
```
- `45 >= 70` False; `45 >= 50` False; `45 >= 40` True → `message = "Cool"`.
- Verified output: `Cool`.

**Station 3**
```python
total = 0
for n in range(1, 7):
    if n % 2 == 0:
        total += n
print(total)
```
- `range(1, 7)` → 1, 2, 3, 4, 5, 6; even values 2, 4, 6; total = 12.
- Verified output: `12`.

**Station 4**
```python
scores = [6, 9, 4, 7]
count = 0
for score in scores:
    if score >= 7:
        count += 1
print(count, len(scores), max(scores))
```
- Scores ≥ 7: 9 and 7 → `count = 2`; `len(scores) = 4`; `max(scores) = 9`.
- Verified output: `2 4 9`.
- Plain-English explanation: counts how many scores are at least 7, then prints that count, the number of scores, and the highest score.

---

## 12. Portfolio completion checklist and academic integrity note

**Portfolio contents by the end of Unit 1:**
- [ ] Design specification and test plan for the Interactive Tool
- [ ] Program code (or paper prototype + pseudocode) with final version
- [ ] Test table with expected vs. actual for normal, boundary, and invalid cases
- [ ] Debugging log (minimum 5 entries)
- [ ] User feedback record and refinement notes
- [ ] README (purpose, how to run/use, sample run, limitations, credits)
- [ ] Reflection and Unit 1 self-assessment
- [ ] Weekly checks and practicals with feedback
- [ ] Lab 1-3 evidence (or teacher-verified equivalents)

**Academic integrity and AI use (draft — school approval required):**
- Default: students write their own code and can explain every part of it in a short code walkthrough.
- Students may use teacher-approved resources; any external code, library, or AI assistance must be cited in comments/README per school policy.
- Teachers verify understanding through conferences, code walkthroughs, and process artifacts (design spec, drafts, test tables, debugging log). AI-detection tools are not used as proof of misconduct.
- No paid platforms or student accounts are required for any Unit 1 assessment.

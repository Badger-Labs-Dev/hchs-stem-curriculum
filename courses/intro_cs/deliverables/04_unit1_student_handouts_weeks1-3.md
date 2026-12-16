# Introduction to Computer Science — Unit 1 Student Handouts, Weeks 1-3
## Algorithms & Programming Foundations in Python

**Version:** v0.1 (2026-12-16)
**How to use this packet:** Your teacher will tell you which pages to use each day. Keep this packet in your course folder. You may write in it, highlight key ideas, and use the trace-table templates for practice.

**Learning targets for Unit 1 — I can:**
- Explain how a program is an algorithm a computer can run.
- Store information in variables and use `int`, `float`, `str`, and `bool`.
- Read input, convert it when needed, and display clear output.
- Write expressions, conditionals, and loops to solve problems.
- Trace code, find bugs, test my programs, and explain how they work.
- Break a problem into smaller parts and choose variables or a list to store data.
- Evaluate a program for correctness, clarity, efficiency, and usability.

---

## Reading 1 — Programs and Python

A **program** is an algorithm written in a language a computer can run. You already know how to design algorithms: you break a problem into steps, add decisions, and repeat steps when needed. A programming language lets you write those steps so a computer can execute them exactly.

### Input → Process → Output
Most programs follow the same pattern:

- **Input:** information the program gets (from a user, a file, or code).
- **Process:** the work the program does (calculations, decisions, loops).
- **Output:** the result the program displays or returns.

### Your first program
```python
print("Hello, world!")
print("I am learning Python.")
```

When you run this program in Python 3, it displays:
```text
Hello, world!
I am learning Python.
```

**What each piece means:**
- `print(...)` is a **function**: a named block of code that does a job. This one displays text.
- The text inside the quotation marks is a **string**.
- Each `print` call runs in order, from top to bottom.

### Three kinds of errors (they are normal)
- **Syntax error:** Python cannot understand the code (for example, a missing quotation mark or colon).
- **Runtime error:** Python starts running but crashes (for example, dividing by zero or adding text to a number).
- **Logic error:** The program runs, but the result is wrong (for example, using the wrong formula).

You will learn a systematic debugging process in Reading 7. For now, remember: an error is information, not failure.

### Stop and think
1. What are the three parts of input → process → output?
2. What does `print()` display in the program above?
3. Which type of error happens when the code runs but gives the wrong answer?

---

## Reading 2 — Variables and Data Types

A **variable** is a labeled storage box. You give it a name and put a value inside:

```python
name = "Sam"
grade = 11
```

- `=` means **assign**: put the value on the right into the variable on the left. (It is not the same as `==`, which compares two values.)
- Variable names should be clear and lowercase, using underscores if needed: `study_minutes`, `quiz_score`, `is_ready`.
- Names cannot contain spaces or start with a digit, and they are case-sensitive (`Score` and `score` are different).

### Four common data types

| Type | Meaning | Examples |
|---|---|---|
| `int` | Whole number | `0`, `11`, `-5`, `2026` |
| `float` | Number with a decimal | `3.14`, `72.5`, `-40.0` |
| `str` | Text inside quotes | `"Sam"`, `"Hello"`, `"104"` |
| `bool` | True or false | `True`, `False` |

### Inspecting and displaying values
`type()` tells you a value's type. An **f-string** lets you insert values into text. Put `f` before the opening quotation mark and wrap variables in curly braces:

```python
name = "Sam"
grade = 11
loves_math = False
print(f"{name} is in grade {grade}.")
print("Loves math:", loves_math)
print(type(name), type(grade), type(loves_math))
```

Output in Python 3:
```text
Sam is in grade 11.
Loves math: False
<class 'str'> <class 'int'> <class 'bool'>
```

### Watch out
- `"16"` is a **string**, not a number. `"16" + 10` causes a `TypeError` because Python cannot add text and a number directly.
- `16` (no quotes) is an **int** and can be used in math.

### Stop and think
1. What are the four data types? Give one example of each.
2. What does `type("5")` show? What does `type(5)` show?
3. Why is `score` a better variable name than `s`?

---

## Reading 3 — Input and Type Conversion

Programs often need information from a person. The `input()` function displays a question and waits for the user to type an answer:

```python
name = input("What is your name? ")
print(f"Hello, {name}! Welcome to Python.")
```

If the user types `Ada`, the program displays:
```text
What is your name? Hello, Ada! Welcome to Python.
```
*(In a terminal, the user types `Ada` right after the question; it appears on the same line as the question.)*

### Important: `input()` always returns a string
Even if the user types `16`, `input()` stores the text `"16"`. To do math, convert it:

| Function | What it does | Example | Result |
|---|---|---|---|
| `int()` | Converts whole-number text to an `int` | `int("16")` | `16` |
| `float()` | Converts decimal text to a `float` | `float("2.5")` | `2.5` |
| `str()` | Converts a value to text | `str(16)` | `"16"` |

```python
age_text = input("How old are you? ")
age = int(age_text)
future_age = age + 10
print(f"In 10 years, you will be {future_age} years old.")
```

With input `16`:
```text
How old are you? In 10 years, you will be 26 years old.
```

### What happens if you forget to convert?
```python
age_text = input("How old are you? ")
print(age_text + 10)
```
With input `16`, Python stops with:
```text
TypeError: can only concatenate str (not "int") to str
```
That means Python tried to join (concatenate) text and a number. Convert with `int()` or `float()` first.

If the user types `sixteen`, `int("sixteen")` stops with:
```text
ValueError: invalid literal for int() with base 10: 'sixteen'
```
The text is not a whole-number literal. (Later, you will learn how to handle invalid input safely with loops and other tools.)

### Stop and think
1. Why do we need `int()` after `input()` when we want to do math?
2. What does `float("3.5") * 2` give? (Try it on paper: `7.0`.)
3. Write one clear input question for a program that asks for minutes of exercise.

---

## Reading 4 — Expressions, Arithmetic, and Unit Conversion

An **expression** combines values and operators to produce a new value.

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | Addition | `7 + 3` | `10` |
| `-` | Subtraction | `7 - 3` | `4` |
| `*` | Multiplication | `7 * 3` | `21` |
| `/` | Division (float result) | `15 / 4` | `3.75` |
| `//` | Floor division (whole-number quotient) | `15 // 4` | `3` |
| `%` | Remainder (modulo) | `15 % 4` | `3` |
| `**` | Exponent (power) | `2 ** 4` | `16` |

### Order of operations
Python follows standard order: parentheses first, then exponents, then multiplication/division (`*`, `/`, `//`, `%`), then addition/subtraction (`+`, `-`). Multiplication and division are evaluated left to right.

```python
print(2 + 3 * 4)      # 14
print((2 + 3) * 4)    # 20
```

**Tip:** Use parentheses to make your intention clear, even when Python does not require them.

### Worked example: Celsius to Fahrenheit
Formula: **F = C × 9 / 5 + 32**

```python
celsius = float(input("Enter a temperature in Celsius: "))
fahrenheit = celsius * 9 / 5 + 32
print(f"{celsius}°C = {fahrenheit:.1f}°F")
```

Verified runs:
- Input `0` → `0.0°C = 32.0°F`
- Input `100` → `100.0°C = 212.0°F`
- Input `-40` → `-40.0°C = -40.0°F`

`.1f` means "display with one digit after the decimal point." Always label units in output so the user knows what the number means.

### Floating-point precision
Computers store decimals in binary, which cannot represent every decimal exactly. In Python:

```python
print(0.1 + 0.2)        # 0.30000000000000004
print(0.1 + 0.2 == 0.3) # False
print(round(0.1 + 0.2, 2)) # 0.3
```

For most classroom programs, round when displaying (for example, `round(value, 2)` or `f"{value:.2f}"`). Do not assume a decimal calculation is exact; test boundary values.

### Stop and think
1. What is the difference between `15 / 4` and `15 // 4`?
2. What is `17 % 5`? Why might `%` be useful when converting seconds to minutes?
3. Why should output say `°F` or `miles` instead of just a number?

---

## Reading 5 — Strings: Indexing, Slicing, and Methods

A **string** is a sequence of characters. Each character has a position called an **index**, starting at **0**.

```
String:  C  o  m  p  u  t  e  r
Index:   0  1  2  3  4  5  6  7
```

```python
word = "Computer"
print(len(word))        # 8
print(word[0])          # C
print(word[-1])         # r
print(word[0:3])        # Com
print(word.upper())     # COMPUTER
print(word.lower())     # computer
print("  space  ".strip())  # space
print("Holy" + " " + "Cross")  # Holy Cross
```

### Useful string operations

| Operation | What it does | Example | Result |
|---|---|---|---|
| `len(s)` | Number of characters | `len("Computer")` | `8` |
| `s[i]` | Character at index `i` | `"Computer"[1]` | `o` |
| `s[-1]` | Last character | `"Computer"[-1]` | `r` |
| `s[start:end]` | Slice from `start` up to (not including) `end` | `"Computer"[0:3]` | `Com` |
| `s.upper()` | Uppercase copy | `"Ada".upper()` | `"ADA"` |
| `s.lower()` | Lowercase copy | `"ADA".lower()` | `"ada"` |
| `s.strip()` | Remove leading/trailing spaces | `"  hi  ".strip()` | `"hi"` |
| `s1 + s2` | Join strings | `"Holy" + "Cross"` | `"HolyCross"` |
| `s1 in s2` | Check whether `s1` appears in `s2` | `"put" in "Computer"` | `True` |

**Strings are immutable.** Methods like `.upper()` return a *new* string; they do not change the original variable unless you assign the result: `word = word.upper()`.

### Why `.strip()` matters
Users sometimes type extra spaces by accident. `"yes"` and `"yes "` are different strings. Using `.strip()` removes accidental spaces at the ends: `answer = input("Continue? ").strip().lower()` gives a clean, lowercase answer.

### Worked example: Initials
```python
first_name = input("First name: ").strip()
last_name = input("Last name: ").strip()
initials = first_name[0].upper() + last_name[0].upper()
print(f"Your initials are {initials}.")
```

With inputs `ada` and `lovelace`:
```text
First name: Last name: Your initials are AL.
```

### Stop and think
1. What is `"Computer"[0:3]`? Why is the `t` not included?
2. If `word = "python"`, what does `word.upper()` return? Does `word` change?
3. Why might `.strip()` help when reading input?

---

## Lab 1 — Profile Card / Mad Lib (Week 1)

**Goal:** Build a short interactive Python program that uses variables, input, type conversion, arithmetic or strings, and clear output.

**Choose one version (or teacher-approved variation):**
- **Profile Card:** Ask for a fictional character's name, grade, favorite subject, and a number (e.g., study minutes per day). Display a formatted profile card and a computed total (e.g., minutes per school week).
- **Mad Lib:** Ask for an adjective, noun, verb, and a number. Display a silly sentence using f-strings.
- **Initials & Greeting:** Ask for first and last name, clean extra spaces, display initials and a personalized greeting.

### Tiered requirements

| Tier | Requirements |
|---|---|
| **Support** | 3 inputs, at least 2 variables displayed with `print` or an f-string, 1 type conversion, 1 clear output. Use the starter if provided. |
| **Core** | 4-5 inputs/variables, at least one `int` or `float` conversion, at least one calculation or string operation, clear prompts and labels, 2 test cases recorded. |
| **Extension** | Everything in Core plus an initials feature using `[0].upper()`, handling spaces with `.strip()`, 3+ test cases (normal, lowercase/extra spaces, unusual name), and a short reflection on one thing that went wrong and how you fixed it. |

### Materials and roles
- Computer with Python 3 (or paper starter + partner as computer).
- If working in pairs: **driver** types; **navigator** predicts output, checks syntax, and reads the test cases; switch halfway.
- No accounts, no home internet, no personal data.

### Steps
1. Write your prompts and variable names on paper first.
2. Type the program. Add `#` comments for the purpose of each section if helpful.
3. Before running, write your prediction for one test input.
4. Run with 2+ test inputs and record expected vs. actual in the test table.
5. Fix any mismatch and rerun.
6. Save your file in your portfolio folder.

### Test table

| Test # | Input(s) | Expected output | Actual output | Pass? | Notes |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |

### Checklist
- [ ] Every `input()` has a clear question.
- [ ] Numeric input is converted before math.
- [ ] Output labels are clear (for example, "minutes per week: 150").
- [ ] At least 2 tests recorded with expected vs. actual.
- [ ] Code runs without errors (or I know the exact remaining error).

### Offline/paper version
If no device is available, complete the printed starter on paper. For each test input, trace the program line by line with a partner acting as the computer; write exactly what appears on the screen and what value each variable holds.

---

## Reading 6 — Boolean Logic and Conditionals

Programs make decisions using **Boolean** values (`True` or `False`).

### Comparison operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `==` | Equal to | `5 == 5` | `True` |
| `!=` | Not equal to | `5 != 3` | `True` |
| `<` | Less than | `3 < 5` | `True` |
| `<=` | Less than or equal to | `5 <= 5` | `True` |
| `>` | Greater than | `7 > 5` | `True` |
| `>=` | Greater than or equal to | `5 >= 7` | `False` |

**Important:** `=` assigns a value; `==` compares two values.

### Logical operators
- `and`: true only when both parts are true.
- `or`: true when at least one part is true.
- `not`: reverses true/false.

### Truth table
Fill in the empty cells and compare with the completed table below.

| a | b | a and b | a or b | not a |
|---|---|---|---|---|
| False | False | | | |
| False | True | | | |
| True | False | | | |
| True | True | | | |

Completed table:

| a | b | a and b | a or b | not a |
|---|---|---|---|---|
| False | False | False | False | True |
| False | True | False | True | True |
| True | False | False | True | False |
| True | True | True | True | False |

### `if` / `else`
```python
temperature = 68
if temperature >= 70:
    print("It is warm enough for outdoor practice.")
else:
    print("It is cool today. Bring a jacket.")
```
Output:
```text
It is cool today. Bring a jacket.
```

Rules:
1. The condition is followed by a colon `:`.
2. The lines inside each branch are indented (4 spaces is standard).
3. Python checks the condition once and runs only one branch.

### `elif` chains
Use `elif` ("else if") for more than two cases. Python checks from top to bottom and runs only the **first** true branch.

```python
score = float(input("Enter a score from 0 to 100: "))
if score >= 90:
    letter = "A"
elif score >= 80:
    letter = "B"
elif score >= 70:
    letter = "C"
elif score >= 60:
    letter = "D"
else:
    letter = "F"
print(f"Score: {score} -> Letter grade: {letter}")
```

Verified runs:
- `90` → `A`
- `89.9` → `B`
- `60.0` → `D`
- `59.9` → `F`

**Order matters.** If you checked `score >= 60` first, a 95 would match that branch and never reach `score >= 90`. Put the most specific or highest threshold first.

### Boundary cases
A **boundary case** is an input exactly at a cutoff: 90, 80, 70, 60, age 12/13, weight exactly 1 lb. Always test both sides of a boundary (89.9 and 90; 12 and 13).

### Example with combined conditions
```python
age = int(input("Enter age: "))
is_student = input("Are you a student? (yes/no): ").strip().lower()
if age < 5:
    price = 0
elif age <= 12:
    price = 8
elif is_student == "yes" and age < 18:
    price = 10
elif age >= 65:
    price = 9
else:
    price = 12
print(f"Ticket price: ${price}")
```

Verified runs: 3/no → `$0`; 12/yes → `$8`; 16/yes → `$10`; 16/no → `$12`; 65/no → `$9`.

### Stop and think
1. What is the difference between `=` and `==`?
2. For `score = 85`, which branch of the grade classifier runs? Why?
3. What boundary values would you test for a rule that says "age 12 or younger pays $8"?

---

## Reading 7 — Debugging: Finding and Fixing Errors

Every programmer encounters errors. A **systematic** debugger diagnoses the problem instead of changing code randomly.

### Three error types

| Type | What it means | Example message |
|---|---|---|
| Syntax error | Python cannot parse the code | `SyntaxError: expected ':'` |
| Runtime error | Code starts but crashes while running | `TypeError: can only concatenate str (not "int") to str`; `ValueError: invalid literal for int() with base 10: 'sixteen'`; `NameError: name 'score' is not defined`; `ZeroDivisionError: division by zero` |
| Logic error | Code runs but produces the wrong result | No message: e.g., using `>` instead of `>=`, wrong formula, wrong loop stop |

### Reading a traceback
A traceback tells you:
- the **file**,
- the **line number**,
- a **caret** (`^`) pointing to the location,
- the **error type** and message.

Example:
```text
  File "u1_bug_hunt_buggy.py", line 7
    if average > 7
                  ^
SyntaxError: expected ':'
```
This means the `if` line is missing its colon.

### The 7-step troubleshooting process
1. **Reproduce** the problem with a specific input.
2. **Read** the error message or traceback carefully.
3. **Isolate** the smallest part of the code that causes it.
4. **Hypothesize** what you think is wrong (write it down).
5. **Change one thing.**
6. **Retest** with the same input and with other cases.
7. **Record** what happened in the debugging log.

### Worked example: Bug hunt
Buggy starter:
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

Find the four issues:
1. `input()` returns strings; each score needs `int()` (or `float()`).
2. `score1 + score2 + score3 / 3` divides only `score3` and concatenates strings; use `(score1 + score2 + score3) / 3` after conversion.
3. Missing colon after `if average > 7`.
4. `>` excludes exactly 7; the requirement says 7 or higher, so use `>=`.

Fixed:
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

Verified tests: `7, 7, 7` → `PASS`; `6, 7, 7` → `Try again` (average 6.67).

### Debugging log template
Copy this format for each entry (minimum 5 entries in Unit 1).

| Field | Your notes |
|---|---|
| Entry # / Date | |
| What I wanted the program to do | |
| Input / test case | |
| What happened (error message or wrong output) | |
| My hypothesis | |
| What I changed (one thing) | |
| Retest result | |
| What I learned / what to check next time | |

### Stop and think
1. Which error type produces a message like `ValueError: invalid literal for int()...`?
2. Why change only one thing at a time when debugging?
3. What should you record in a debugging log after fixing a bug?

---

## Lab 2 — Decision Tool (Week 2)

**Goal:** Build a program that uses input, type conversion, Boolean conditions, and an `if`/`elif`/`else` chain to give an accurate result.

**Choose one scenario (or teacher-approved alternative):**
- **Shipping cost calculator:** Fictional school store. Input weight in pounds and whether shipping is expedited. Rules: weight ≤ 0 → error; ≤ 1 lb → $4 standard / $9 expedited; ≤ 5 lb → $6 standard / $12 expedited; over 5 lb → $9 standard / $16 expedited.
- **Ticket pricing:** Input age and student status; apply child, student, senior, and adult prices.
- **Event eligibility or study-plan advisor:** Your teacher must approve the rules; include at least three branches and boundary values.

### Starter reference (Shipping Cost)
```python
weight = float(input("Enter package weight in pounds: "))
expedited = input("Expedited shipping? (yes/no): ").strip().lower()

if weight <= 0:
    print("Error: weight must be greater than 0.")
elif weight <= 1:
    cost = 9 if expedited == "yes" else 4
    print(f"Shipping cost: ${cost}")
elif weight <= 5:
    cost = 12 if expedited == "yes" else 6
    print(f"Shipping cost: ${cost}")
else:
    cost = 16 if expedited == "yes" else 9
    print(f"Shipping cost: ${cost}")
```

Verified runs: 0/no → error; 1/no → `$4`; 2.5/yes → `$12`; 6/no → `$9`.

### Tiered requirements

| Tier | Requirements |
|---|---|
| **Support** | Use the starter with 2 branches filled and add the remaining branch; test 3 cases (normal, boundary, invalid). |
| **Core** | Build or adapt a decision tool with at least 3 branches, input conversion, clear prompts, and 4+ tests (including at least 1 boundary and 1 invalid). |
| **Extension** | Add a third rule (for example, membership or distance), test every branch and boundary, and evaluate whether the extra rule improves or complicates the tool. |

### Test table

| Test # | Type (normal/boundary/invalid) | Input(s) | Expected output | Actual output | Pass? |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |

### Peer code review checklist
- [ ] Prompts are clear and tell the user what input is expected.
- [ ] Numeric input is converted before comparisons/arithmetic.
- [ ] Conditions are ordered correctly (first-match rule).
- [ ] Boundary values (`>=` vs `>`) match the requirements.
- [ ] Invalid input gets a safe, helpful response.
- [ ] Variable names and indentation are readable.
- [ ] Test table shows expected vs. actual for normal, boundary, and invalid cases.

### Offline/paper version
Write the decision rules as a decision tree or pseudocode. For each test case, trace the branches on paper with a partner acting as the computer and record the exact output.

---

## Reading 8 — Loops, Accumulators, and Tracing

Loops let you repeat steps without copying code. Python has two main loop types: **`for`** (usually when you know how many times or have a collection) and **`while`** (when repetition depends on a condition).

### `for` loops and `range()`
`range()` produces a sequence of numbers. The stop value is **not included**.

| Call | Values | Count |
|---|---|---|
| `range(5)` | `0, 1, 2, 3, 4` | 5 |
| `range(2, 6)` | `2, 3, 4, 5` | 4 |
| `range(1, 10, 2)` | `1, 3, 5, 7, 9` | 5 |
| `range(5, 0, -1)` | `5, 4, 3, 2, 1` | 5 |

```python
for step in range(3):
    print("Step", step)
```

Output:
```text
Step 0
Step 1
Step 2
```

- The loop variable (`step`) takes each value in turn.
- The indented body runs once for each value.
- **Off-by-one alert:** `range(5)` ends at 4, not 5. To include 5, use `range(1, 6)`.

### The accumulator pattern
An **accumulator** builds up a result across loop iterations. Three parts:
1. **Initialize** before the loop: `total = 0` or `count = 0`.
2. **Update** inside the loop: `total += value` or `count += 1`.
3. **Use** after the loop: print the total or compute an average.

**Worked example: count vowels**
```python
text = input("Enter a word or phrase: ")
vowels = "aeiouAEIOU"
count = 0
for character in text:
    if character in vowels:
        count += 1
print(f"Vowels: {count}")
```

With input `Computer Science`, the verified output is:
```text
Vowels: 6
```

Trace:

| Iteration | `character` | `character in vowels` | `count` after |
|---|---|---|---|
| 1 | `C` | False | 0 |
| 2 | `o` | True | 1 |
| 3 | `m` | False | 1 |
| 4 | `p` | False | 1 |
| 5 | `u` | True | 2 |
| 6 | `t` | False | 2 |
| 7 | `e` | True | 3 |
| 8 | `r` | False | 3 |
| 9 | ` ` | False | 3 |
| 10 | `S` | False | 3 |
| 11 | `c` | False | 3 |
| 12 | `i` | True | 4 |
| 13 | `e` | True | 5 |
| 14 | `n` | False | 5 |
| 15 | `c` | False | 5 |
| 16 | `e` | True | 6 |

**Worked example: digit sum with `%` and `//`**
```python
number = int(input("Enter a positive whole number: "))
remaining = number
digit_sum = 0
while remaining > 0:
    digit = remaining % 10
    digit_sum += digit
    remaining //= 10
print(f"The digit sum of {number} is {digit_sum}.")
```

With input `472`, the verified output is:
```text
The digit sum of 472 is 13.
```

Trace:

| Pass | `remaining` before | `digit = remaining % 10` | `digit_sum` after | `remaining` after `//= 10` |
|---|---|---|---|---|
| 1 | 472 | 2 | 2 | 47 |
| 2 | 47 | 7 | 9 | 4 |
| 3 | 4 | 4 | 13 | 0 |
| Loop ends | 0 | — | 13 | — |

### `while` loops and input validation
A `while` loop repeats as long as its condition is true. Something inside the loop must change the condition, or the loop will run forever.

**Sentinel loop**
```python
total = 0
count = 0
number = int(input("Enter a positive number (0 to stop): "))
while number != 0:
    total += number
    count += 1
    number = int(input("Enter a positive number (0 to stop): "))
if count > 0:
    print(f"Total: {total}; Count: {count}; Average: {total / count:.2f}")
else:
    print("No numbers were entered.")
```

Verified runs:
- Inputs `5, 10, 0` → `Total: 15; Count: 2; Average: 7.50`
- Input `0` → `No numbers were entered.`

**Validation loop**
```python
score = -1
while score < 0 or score > 100:
    score = int(input("Enter a score from 0 to 100: "))
print(f"Accepted score: {score}")
```

Verified run with inputs `-5, 105, 82` displays the question three times, then:
```text
Accepted score: 82
```

### Choosing `for` vs. `while`
- Use **`for`** when you are iterating over a known collection (a string, a list) or repeating a known number of times (`range`).
- Use **`while`** when stopping depends on input or a condition (sentinel, validation, "until the user says no").
- `for` loops avoid an entire class of bugs because Python updates the loop variable automatically. `while` loops are flexible but require you to update the variable or re-read input yourself.

### Nested loops (extension)
A loop inside another loop runs the inner loop fully for each outer-loop value.

```python
n = int(input("Enter a whole number from 1 to 12: "))
for row in range(1, n + 1):
    line = ""
    for col in range(1, n + 1):
        line += f"{row * col:4}"
    print(line)
```

With input `3`, the verified output is:
```text
   1   2   3
   2   4   6
   3   6   9
```

### A light introduction to lists
A **list** stores multiple values in order, inside square brackets:

```python
scores = [88, 92, 79]
print(scores)          # [88, 92, 79]
print(len(scores))     # 3
print(scores[0])       # 88
print(scores[-1])      # 79
scores.append(95)
print(scores)          # [88, 92, 79, 95]
for score in scores:
    print("Score:", score)
```

Verified output:
```text
[88, 92, 79]
3
88
79
[88, 92, 79, 95]
Score: 88
Score: 92
Score: 79
Score: 95
```

Lists are **0-indexed** just like strings. Use a list when you have multiple related values (for example, five quiz scores or a set of questions). Unit 3 will go deeper into lists, tuples, and dictionaries.

### Stop and think
1. How many numbers does `range(2, 9, 2)` produce, and what are they? (`2, 4, 6, 8` — four.)
2. What are the three parts of the accumulator pattern?
3. Why might a `while` loop run forever? Give one fix.
4. When would you use a list instead of five separate variables?

---

## Lab 3 — Study Log Summary / Loop Patterns (Week 3)

**Goal:** Use loops and the accumulator pattern to summarize a set of numbers entered by a user.

### Scenario
A student wants a simple study-log summary. The program asks how many study sessions were recorded, then asks for the minutes of each session and prints the total, average, and longest session.

### Sample solution (Core)
```python
sessions = int(input("How many study sessions? "))
total_minutes = 0
longest = 0
for i in range(1, sessions + 1):
    minutes = int(input(f"Minutes for session {i}: "))
    total_minutes += minutes
    if minutes > longest:
        longest = minutes
if sessions > 0:
    print(f"Total minutes: {total_minutes}")
    print(f"Average minutes: {total_minutes / sessions:.1f}")
    print(f"Longest session: {longest} minutes")
else:
    print("No sessions recorded.")
```

Verified runs:
- Inputs `3, 30, 45, 20`:
```text
Total minutes: 95
Average minutes: 31.7
Longest session: 45 minutes
```
- Input `0`:
```text
No sessions recorded.
```

### Tiered requirements

| Tier | Requirements |
|---|---|
| **Support** | Complete a starter with the loop and accumulator lines partly filled in. Compute the total and average for a normal case; test 2 cases (normal + 0 sessions). |
| **Core** | Complete the program with a `for` loop and accumulator. Include total, average, and longest session, plus tests for normal (3 sessions), zero sessions, and one edge case. |
| **Extension** | Add shortest session (initialize `shortest` carefully, or use `min` only after collecting values) and a loop variant that handles an unknown number of sessions until the user enters `-1` (a `while` loop). Explain how you ensure the loop stops. |

### Test table

| Test # | Type (normal/boundary/edge) | Input(s) | Expected output | Actual output | Pass? |
|---|---|---|---|---|---|
| 1 | Normal | 3, 30, 45, 20 | Total 95; Average 31.7; Longest 45 | | |
| 2 | Boundary | 0 | No sessions recorded. | | |
| 3 | Edge | | | | |

### Checklist
- [ ] Loop variable/counter updates correctly and the loop stops.
- [ ] Accumulator is initialized before the loop, updated inside, and used after.
- [ ] Zero-session case does not divide by zero.
- [ ] Outputs are labeled and rounded appropriately.
- [ ] At least 3 tests recorded with expected vs. actual.

### Offline/paper version
Trace the program on paper for the normal and zero-session cases. Use a partner as the computer: read the prompt, provide the next input, and let the designer update the trace table. Complete the test table on paper.

---

## Quick Reference — Operators and Functions

### Operators
| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | Add / concatenate strings | `2 + 3`; `"a" + "b"` | `5`; `"ab"` |
| `-` | Subtract | `5 - 2` | `3` |
| `*` | Multiply | `4 * 3` | `12` |
| `/` | Divide (float) | `7 / 2` | `3.5` |
| `//` | Floor divide (whole quotient) | `7 // 2` | `3` |
| `%` | Remainder | `7 % 2` | `1` |
| `**` | Exponent | `3 ** 2` | `9` |
| `==` | Equal? | `5 == 5` | `True` |
| `!=` | Not equal? | `5 != 4` | `True` |
| `<`, `<=`, `>`, `>=` | Comparisons | `4 >= 4` | `True` |
| `and`, `or`, `not` | Logical operators | `True and False` | `False` |

### Built-in functions used in Unit 1
| Function | What it takes (argument/parameter) | What it returns | Example |
|---|---|---|---|
| `print(x)` | One or more values | `None` (it displays output) | `print("Hi")` |
| `input(question)` | A text question (optional) | The user's answer as a `str` | `input("Name? ")` |
| `int(x)` | Text or number | An `int` | `int("16")` → `16` |
| `float(x)` | Text or number | A `float` | `float("2.5")` → `2.5` |
| `str(x)` | Any value | A `str` | `str(16)` → `"16"` |
| `len(x)` | A string or list | Number of characters/items (`int`) | `len("cat")` → `3` |
| `round(x, n)` | Number; optional decimal places | Rounded number | `round(3.14159, 2)` → `3.14` |
| `range(...)` | Stop, or start/stop/step | A sequence of numbers | `list(range(3))` → `[0, 1, 2]` |
| `type(x)` | Any value | The value's type | `type(5)` → `<class 'int'>` |
| `random.randint(a, b)` | Two integers | Random int from `a` to `b` (inclusive) | `random.randint(1, 6)` |
| `random.choice(seq)` | A sequence (e.g., list, string) | One random item | `random.choice(["A", "B"])` |
| `random.seed(n)` | An integer | `None`; makes later random results repeatable | `random.seed(7)` |

**Remember:** `print()` shows something on the screen; a **return value** is a value the program can store or use. For example, `print(len("cat"))` first gets `3` from `len` and then displays it.

---

## Unit 1 Glossary (Weeks 1-3)

| Term | Plain-language definition |
|---|---|
| Argument | A value passed into a function call, like `"cat"` in `len("cat")`. |
| Assignment (`=`) | Storing a value in a variable. |
| Boolean (`bool`) | A value that is either `True` or `False`. |
| Boundary case | A test input exactly at a cutoff (for example, 90 or 12). |
| Bug | An error or flaw in a program. |
| Concatenate | Join two strings end to end with `+`. |
| Conditional | A statement that chooses which code runs based on a condition (`if`/`elif`/`else`). |
| Data type | The kind of value, such as `int`, `float`, `str`, or `bool`. |
| Debugging | Finding and fixing errors systematically. |
| Expression | A combination of values and operators that produces a value. |
| f-string | A string starting with `f` that inserts variable values inside `{}`. |
| Float | A number with a decimal point. |
| Function | A named block of code that performs a task and may return a value. |
| Immutable | Cannot be changed in place; strings are immutable (methods return new strings). |
| Index | A position in a string or list, starting at 0. |
| Input | Information a program receives from a user or another source. |
| Int | A whole number. |
| Iteration | One pass through a loop. |
| List | An ordered, mutable collection of values in square brackets. |
| Logic error | The program runs but produces the wrong result. |
| Loop | Code that repeats while a condition holds (`while`) or for a set of values (`for`). |
| Output | Information a program displays or returns. |
| Parameter | A named input in a function's definition (for built-ins, the value that the function uses). |
| Program | An algorithm written in a language a computer can execute. |
| Pseudocode | Structured plain-language steps that describe an algorithm. |
| Range | The values produced by `range()`, which stops before the stop value. |
| Return value | The value a function gives back to the code that called it. |
| Runtime error | An error that occurs while the program is running and causes it to stop. |
| Sentinel | A special value that signals a loop to stop (for example, 0 or -1). |
| String (`str`) | Text enclosed in quotation marks. |
| Syntax error | An error in the grammar of the code that prevents Python from running it. |
| Trace table | A table that tracks variable values step by step through a program. |
| Variable | A named storage location for a value. |
| ValueError | An error when a value cannot be converted or used as expected. |

---

## Unit 1 Self-Assessment (end of Weeks 1-3 / check-in)

Rate yourself: **4 = I can teach it**, **3 = I can do it alone**, **2 = I need a hint**, **1 = I need help**.

| I can... | Before | Now | Evidence (file, lab, or check) |
|---|---|---|---|
| Use variables and the four main data types | | | |
| Read input and convert it to the right type | | | |
| Write arithmetic expressions and use `//`, `%`, and `round` | | | |
| Use string indexing, slicing, and methods | | | |
| Write Boolean expressions and trace a truth table | | | |
| Write `if`/`elif`/`else` with correct order and boundaries | | | |
| Read a traceback and use a debugging process | | | |
| Write and trace a `for` loop and a `while` loop | | | |
| Use the accumulator pattern | | | |
| Test normal, boundary, and invalid cases | | | |

**One thing I am proud of so far:**
__________________________________________________________________

**One skill I want to strengthen before the project:**
__________________________________________________________________

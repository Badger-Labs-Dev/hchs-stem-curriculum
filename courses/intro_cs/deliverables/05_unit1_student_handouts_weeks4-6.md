# Introduction to Computer Science — Unit 1 Student Handouts, Weeks 4-6
## Decomposition, Data, Code Reading, Testing & Project Work

**Version:** v0.1 (2026-12-16)
**How to use this packet:** Use the reading pages for Days 16-19 and the templates during project work. The full project guide is in `07_unit1_project_guide.md`.

**Learning targets for Weeks 4-6 — I can:**
- Break a problem into inputs, processes, outputs, and sub-steps.
- Choose variables or lists to store data, and explain why.
- Use built-in functions and `random`, explaining arguments and return values.
- Read code line by line, trace it, and explain what it does in plain English.
- Build a test table with normal, boundary, and invalid cases.
- Evaluate a program for correctness, clarity, efficiency, and usability.
- Collect user feedback and refine my tool responsibly.

---

## Reading 9 — Decomposition and Stepwise Refinement

Big problems are hard to solve all at once. **Decomposition** breaks a problem into smaller parts that are easier to plan, build, and test.

### Step 1: Inputs, processes, and outputs
Start with three questions:
- **Inputs:** What information does the program need? From whom? What type is it?
- **Processes:** What calculations, decisions, or repetitions must happen?
- **Outputs:** What does the user see or receive?

### Step 2: Break into sub-steps
List 4-6 sub-steps in plain language. Example for a **Quiz Game**:
1. Show a welcome message and explain the rules.
2. Repeat for each question:
   - show the question and choices,
   - get the user's answer,
   - check whether the answer is valid,
   - compare it with the correct answer and update the score.
3. Show the final score and a feedback message.
4. Ask whether to play again.

### Step 3: Refine one sub-step into pseudocode
```
SET score = 0
FOR each question in the question list:
    SHOW question
    ASK answer, repeat until answer is A, B, or C
    IF answer equals correct answer THEN
        ADD 1 to score
        SHOW "Correct!"
    ELSE
        SHOW correct answer
SHOW score
```

**Procedural abstraction in planning:** Notice the named step "ASK answer, repeat until valid." Good designers name a reusable step instead of repeating details everywhere. In Unit 2 you will turn named steps like this into Python functions. In Unit 1, we name them in pseudocode and design.

### Step 4: Choose a data structure
- **One value** (a name, a score, a temperature) → a **variable**.
- **Multiple related values** (a list of quiz questions, a list of scores) → a **list**.
Choosing wisely reduces repetition and makes the program easier to change. For example, storing 5 scores in a list lets one loop process all of them; 30 scores would still work with the same loop.

### Worked decomposition: Unit Converter
**Inputs:** menu choice (1, 2, or 3), numeric value (`float`).
**Processes:** validate choice with a `while` loop; choose the right formula with `if`/`elif`/`else`; compute and format the result.
**Outputs:** converted value with units (for example, `100 converts to 212.00 °F.`).
**Data structure:** variables for the choice, value, result, and unit (one value each).
**Test ideas:** 100°C → 212.00°F (normal); 32°F → 0.00°C (boundary); invalid choice 9 then 1 (invalid input).

### Stop and think
1. What are the three parts of input-process-output?
2. Why is a list better than five separate variables for quiz questions?
3. Name one sub-step from your project that could become a reusable function in Unit 2.

---

## Reading 10 — Lists: Storing Multiple Values

A **list** stores multiple values in order inside square brackets:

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

### Worked example: totals from a list
```python
scores = [88, 92, 79, 95]
total = 0
for score in scores:
    total += score
average = total / len(scores)
print(f"Total: {total}")
print(f"Average: {average:.1f}")
print(f"Highest: {max(scores)}")
print(f"Lowest: {min(scores)}")
```

Verified output:
```text
Total: 354
Average: 88.5
Highest: 95
Lowest: 79
```

### Key facts about lists
- Lists are **0-indexed**, just like strings: `scores[0]` is the first item; `scores[-1]` is the last.
- `len(scores)` returns the number of items. The last valid index is `len(scores) - 1`.
- `.append(value)` adds one item to the end and changes the list in place.
- `for item in scores:` visits each item in order without needing an index.
- Accessing an index that does not exist raises an `IndexError`. Always check `len()` or iterate over the list.
- `max()`, `min()`, and `sum()` are built-ins that work on lists of numbers.

**Scope note:** Unit 3 will go deeper into lists (more methods, slicing), tuples, dictionaries, and file data. In Unit 1, keep to: create a list, index, `len`, `append`, and iterate.

### Stop and think
1. If `items = ["pencil", "paper", "eraser"]`, what is `items[1]`? What is `len(items)`?
2. Why is the last index `len(list) - 1` instead of `len(list)`?
3. How is `for score in scores:` different from writing `print(scores[0])`, `print(scores[1])`, ...?

---

## Reading 11 — Built-in Functions, Parameters/Return Values, and `random`

### Function calls: arguments and return values
A **function** is a named block of code that does a job. When you call a function, you give it **arguments** (values) and it may give back a **return value**.

```python
length = len("cat")        # argument: "cat"; return value: 3
rounded = round(3.14159, 2)  # arguments: 3.14159 and 2; return value: 3.14
```

**Printing is not returning.** `print()` displays something and returns `None`:

```python
print("Length of 'cat':", len("cat"))
print("Integer value of '42':", int("42"))
print("Float value of '3.5':", float("3.5"))
print("Rounded 3.14159 to 2 places:", round(3.14159, 2))
result = print("This print returns None.")
print("Return value stored in result:", result)
```

Verified output:
```text
Length of 'cat': 3
Integer value of '42': 42
Float value of '3.5': 3.5
Rounded 3.14159 to 2 places: 3.14
This print returns None.
Return value stored in result: None
```

| Call | Argument(s) | Return value | What it does |
|---|---|---|---|
| `len("cat")` | `"cat"` | `3` | Counts characters/items |
| `int("42")` | `"42"` | `42` | Converts text to whole number |
| `float("3.5")` | `"3.5"` | `3.5` | Converts text to decimal number |
| `round(3.14159, 2)` | `3.14159`, `2` | `3.14` | Rounds to 2 decimal places |
| `input("Name? ")` | `"Name? "` | user's text (`str`) | Shows a question and reads a line of text |
| `print("Hi")` | `"Hi"` | `None` | Displays text |
| `range(1, 5)` | `1`, `5` | sequence `1, 2, 3, 4` | Produces numbers for loops |

### The `random` library
A **library** (or module) is a collection of code someone else wrote that you can use after importing it. Python's standard library includes `random`.

```python
import random

random.seed(7)
roll1 = random.randint(1, 6)
roll2 = random.randint(1, 6)
print(f"You rolled {roll1} and {roll2}. Total: {roll1 + roll2}")
```

Verified output with `random.seed(7)`:
```text
You rolled 3 and 2. Total: 5
```

- `random.randint(1, 6)` returns an integer from 1 through 6, **including both 1 and 6**.
- `random.choice(["A", "B", "C"])` returns one randomly selected item.
- `random.seed(n)` makes the random sequence repeatable, which is useful for testing. Without a fixed seed, results vary each run.

### Probability simulation
```python
import random

random.seed(2026)
trials = 6000
sixes = 0
for _ in range(trials):
    if random.randint(1, 6) == 6:
        sixes += 1
print(f"Sixes in {trials} rolls: {sixes}")
print(f"Experimental probability: {sixes / trials:.3f}")
print("Theoretical probability: 0.167")
```

Verified output:
```text
Sixes in 6000 rolls: 964
Experimental probability: 0.161
Theoretical probability: 0.167
```

The theoretical probability of rolling a 6 is 1/6 ≈ 0.167. A simulation gives an **experimental** probability that varies around the theoretical value. More trials usually produce a result closer to the theoretical value, but random variation never disappears completely.

### Stop and think
1. Which function displays output and which function returns a value you can store?
2. What are the possible values of `random.randint(1, 6)`? Does it include 6?
3. Why might a programmer use `random.seed()` when testing?

---

## Reading 12 — Reading Code: Read → Predict → Trace → Explain

Strong programmers read code carefully before changing it. Use this routine:
1. **Read:** Look at the whole segment. What are the inputs and outputs? What structures (variables, lists, loops, conditions) appear?
2. **Predict:** What do you think it will do? Write your prediction before running.
3. **Trace:** Make a table of variables and values at each step.
4. **Explain:** Say what the code does for a user in one or two plain-English sentences.

### Worked example
```python
start = 2
total = 0
for number in range(1, 5):
    if number % 2 == 0:
        total += number * start
print(total)
```

Trace:

| Iteration | `number` | `number % 2 == 0` | Change to `total` | `total` after |
|---|---|---|---|---|
| 1 | 1 | False | none | 0 |
| 2 | 2 | True | `+ 2 * 2 = 4` | 4 |
| 3 | 3 | False | none | 4 |
| 4 | 4 | True | `+ 4 * 2 = 8` | 12 |

Verified output: `12`.

**Plain-English explanation:** "The program adds `number * 2` for each even number from 1 to 4, then prints the total (12)."

### Code Reading Stations
At each station: predict the output, complete a trace table, and write a one-sentence explanation.

**Station 1 — Types and arithmetic**
```python
total = int("12") + 8
print(total)
print(round(total / 5, 1))
```

**Station 2 — Conditionals**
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

**Station 3 — Loop accumulator**
```python
total = 0
for n in range(1, 7):
    if n % 2 == 0:
        total += n
print(total)
```

**Station 4 — List iteration**
```python
scores = [6, 9, 4, 7]
count = 0
for score in scores:
    if score >= 7:
        count += 1
print(count, len(scores), max(scores))
```

*(Answer key is in `06_unit1_assessments_and_answer_keys.md`, Section 11 — check after you finish.)*

### Stop and think
1. Why should you predict the output before running the code?
2. Which station uses a function call with an argument and a return value? Name the function.
3. How would you explain Station 4 to someone who has never programmed?

---

## Reading 13 — Testing and Evaluating Programs

A program is not finished when it runs without errors. It is finished when it meets the requirements and works for normal, boundary, and invalid inputs.

### Three kinds of test cases
| Type | What it tests | Example (score 0-100) |
|---|---|---|
| **Normal** | Typical valid input | 82 |
| **Boundary** | Exactly at a limit or cutoff | 0, 100, 90, 89.9 |
| **Invalid** | Input the program should reject or handle safely | -5, 105, blank, "abc" |

### Test table format
| Test # | Type | Input | Expected output | Actual output | Pass? | Notes |
|---|---|---|---|---|---|---|
| 1 | Normal | 82 | Accepted | Accepted | Yes | |
| 2 | Boundary | 100 | Accepted | Accepted | Yes | High limit |
| 3 | Invalid | 105 | Error message | Error message | Yes | Re-prompts |

- Always write the **expected** output before running.
- After fixing a bug, rerun earlier tests to make sure you did not break anything (a **regression test**).

### Evaluating a program: four qualities
1. **Correctness:** Does it produce the right output for all requirements and tests?
2. **Clarity / readability:** Can another person understand the code? Are names, indentation, prompts, and comments clear?
3. **Efficiency:** Does it avoid unnecessary work? For small programs, clarity usually matters most, but you should notice when an approach scales poorly.
4. **Usability:** Can a real user understand the prompts, recover from mistakes, and interpret the output? Are units and messages clear and accessible?

### Worked example: evaluating two algorithms
Problem: compute the sum of the first `n` positive integers.

**Algorithm A — loop**
```python
total = 0
for value in range(1, n + 1):
    total += value
```
- Requires `n` loop iterations (more steps as `n` grows).
- Very clear: it directly matches the definition "add 1 through n."
- Risk: slower for very large `n`.

**Algorithm B — formula**
```python
total = n * (n + 1) // 2
```
- Uses a fixed number of arithmetic operations no matter how large `n` is.
- Very efficient for large `n`.
- Less obvious why it works; needs a comment or explanation, so clarity depends on the audience.

Verified check: both algorithms produce the same result for `n = 0, 1, 5, 10, 100` (`0, 1, 15, 55, 5050`).

**Good evaluation:** "Both are correct in our tests. Algorithm A is clearer and easier to check by hand. Algorithm B is more efficient for large n. I would use A when teaching or when n is small, and B when performance matters and the formula is explained."

### Stop and think
1. Why is testing only one normal case not enough?
2. Name one boundary case for a rule that says "under 13" (hint: think about 12 and 13).
3. Which quality does a clear variable name improve? Which quality does a large `n` test reveal?

---

## Reading 14 — Responsible Design, Accessibility, and User Feedback

A program that works for you might fail for someone else. **Responsible design** means thinking about the people who will use your tool, including people with different abilities, devices, languages, and needs.

### Responsible design checklist for a text-based tool
- [ ] **Plain language:** Prompts and messages are short and clear; jargon is explained.
- [ ] **Clear errors:** Invalid input gets a helpful message that says what to do next, not a crash or a freeze.
- [ ] **Accurate output:** Units and labels are shown; calculations are tested; probability/random results are described honestly.
- [ ] **Privacy:** The tool does not ask for or store real personal information. Use fictional data in class.
- [ ] **Accessibility:** Text can be enlarged or read aloud; meaning is not conveyed by color alone; keyboard-only use works; output does not rely on visual layout alone.
- [ ] **No unnecessary barriers:** No account, no paid tool, no home internet, and no hidden assumptions about the user's device.
- [ ] **Clear limitations:** The tool says what it cannot do (for example, "This is a simulation; results vary").

### Catholic Social Teaching as a design lens
- **Human dignity:** Each user deserves a tool that is understandable and respectful.
- **Common good:** A tool should serve the community, not only the most tech-comfortable members.
- **Option for the poor and vulnerable:** Consider users with the least access, time, or support.
- **Rights and responsibilities:** Designers have a responsibility to protect privacy and report limitations honestly.
These are reflection lenses, not extra computer science standards.

### Conducting a short user test
1. Give the user a task: "Use this tool to convert 100°C to Fahrenheit" or "Take this 2-question quiz."
2. Ask the user to **think aloud** as they go.
3. **Observe silently.** Do not explain or defend the tool while they work.
4. Write down where they hesitate, look confused, or expect something different.
5. Ask: "What did you expect to happen there?"
6. Thank the user and look for patterns in the feedback.

**Good feedback notes:** "When I typed `yes` with a space, the program treated it as no." "I did not know whether to type 1, 2, or 3." "The output said 212 but did not tell me the unit."
**Weak feedback notes:** "It was good." "It was confusing."

### Triage: must-fix vs. nice-to-have
- **Must-fix:** wrong output, confusing prompt that blocks a task, crash, inaccessible text, privacy problem.
- **Nice-to-have:** extra feature, cosmetic change, optional shortcut.

Fix must-have issues first. Record what you changed in the refinement log.

### Stop and think
1. Why should the tester not explain the tool while the user is testing it?
2. Give one example of a must-fix usability issue and one nice-to-have feature for a quiz tool.
3. How could a tool unintentionally exclude a user? Name one barrier and one fix.

---

## Project Templates (use with `07_unit1_project_guide.md`)

### One-Page Design Specification
- **Tool title:**
- **User:** Who is it for? What do they already know or have access to?
- **Purpose:** What problem does it solve in one or two sentences?
- **Inputs:** List each input, its type, and valid range.
- **Outputs:** List each output and its units/labels.
- **Rules:** List the decisions and calculations.
- **Data structure(s):** Variables and/or a list; why this choice?
- **Constraints:** Time, device, plain language, no personal data, no account, etc.
- **Responsible design values:** At least two (clarity, accuracy, accessibility, privacy, honesty).
- **Milestones:** What will be working by the end of Day 22, Day 24, and Day 26?

### Test Plan
| Test # | Type (normal/boundary/invalid) | Purpose | Input | Expected output | Actual output | Pass? |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |
| 6 | | | | | | |

Minimum: 6 tests (2 normal, 2 boundary, 2 invalid). At least 8 for Core project submission if time allows.

### User Feedback Record
| What the user did | Where they hesitated or were confused | What they expected | Must-fix or nice-to-have? | My planned change |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

### README Template
```text
Title:

What this tool does:

How to run/use it:

Sample run (input -> output):

Test summary (how many tests, what passed):

Known limitations:

Credits / outside help (if any):
```

### Reflection Frame (3-5 sentences minimum)
- "My tool helps ___ by ___."
- "The most important bug I fixed was ___. I found it by ___."
- "A user changed my design when they ___; I revised ___ because ___."
- "One thing I would improve next is ___."
- "One thing I learned about testing/debugging is ___."

### Submission Checklist
- [ ] Design specification (user, purpose, inputs, outputs, rules, data structures, constraints)
- [ ] Program code (or paper prototype/flowchart if no device is available)
- [ ] Test table with normal, boundary, and invalid cases + expected vs. actual
- [ ] Debugging log (minimum 5 entries across Unit 1)
- [ ] User feedback record and refinement notes
- [ ] README with limitations and credits
- [ ] Reflection
- [ ] No real personal data; prompts are clear and accessible

---

## Unit 1 Glossary (Weeks 4-6)

| Term | Plain-language definition |
|---|---|
| `append()` | A list method that adds one item to the end of a list. |
| Boundary case | A test input exactly at a cutoff or limit. |
| Code review | Carefully reading code to check correctness, clarity, and possible problems. |
| Data structure | A way of organizing values, such as a variable or a list. |
| Decomposition | Breaking a big problem into smaller parts. |
| Efficiency | How much work or time an algorithm needs as the input grows. |
| `IndexError` | A runtime error when a program tries to access an index that does not exist. |
| Input validation | Checking that input is acceptable and asking again if it is not. |
| `import` | A statement that brings a library (such as `random`) into a program. |
| Library / module | A collection of prewritten code that can be imported and used. |
| List | An ordered, mutable collection of values in square brackets. |
| Normal case | A typical valid test input. |
| Parameter | A named input that a function uses; at call time, arguments supply its value. |
| Procedural abstraction | Naming a reusable step or group of steps so the main plan stays clear. |
| `random.choice()` | Returns one randomly chosen item from a sequence. |
| `random.randint(a, b)` | Returns a random integer from `a` through `b`, including both endpoints. |
| `random.seed()` | Sets the starting point for random numbers so results are repeatable. |
| Regression test | Re-running earlier tests after a change to make sure nothing broke. |
| Responsible design | Designing for real users' needs, fairness, accessibility, privacy, and honesty. |
| Return value | The value a function gives back after it runs. |
| Simulation | Running a model many times to estimate a result (for example, rolling a die 6,000 times). |
| Stepwise refinement | Starting with a broad plan and breaking steps into more detail. |
| Test case | A specific input with an expected output used to check a program. |
| Usability | How easy and pleasant a tool is for a real user to understand and use. |
| User test | Watching a real or fictional user try a tool to discover confusion and improvements. |

---

## Unit 1 Self-Assessment (end of unit)

Rate yourself: **4 = I can teach it**, **3 = I can do it alone**, **2 = I need a hint**, **1 = I need help**.

| I can... | Before | Now | Evidence (project/lab/quiz) |
|---|---|---|---|
| Decompose a problem into inputs, processes, outputs, and sub-steps | | | |
| Choose a variable or a list and explain why | | | |
| Use lists to store, access, and loop over values | | | |
| Explain arguments/parameters and return values of functions | | | |
| Use `random` and describe what a simulation shows | | | |
| Read code, trace it, and explain it in plain English | | | |
| Write a test plan with normal, boundary, and invalid cases | | | |
| Debug systematically and document the process | | | |
| Evaluate correctness, clarity, efficiency, and usability | | | |
| Collect user feedback and refine my tool responsibly | | | |
| Explain my code in a walkthrough | | | |

**One bug I am proud of fixing:**
__________________________________________________________________

**One thing I would improve in my project if I had another week:**
__________________________________________________________________

**Two sub-steps in my project that could become reusable functions in Unit 2:**
1. ______________________________________________________________
2. ______________________________________________________________

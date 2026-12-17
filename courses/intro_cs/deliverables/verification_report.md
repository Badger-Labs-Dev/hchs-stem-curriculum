# Introduction to Computer Science — Verification Report

**Version:** v0.1 (2026-12-16)
**Scope:** Introduction to Computer Science Unit 0 and Unit 1 packets, proposed traceability v0.2, and all Python files in `verified_code/`.

**How to reproduce:** From the workspace root, run `python3 verification/verify_code.py`. The script executes every mapped Python case, checks standards against the reference anchor files, audits Markdown tables and internal file references, and writes `verification/verification_results.json` plus this report.

## 1. Environment and source fingerprints

- **Run timestamp (UTC):** `2026-12-16T16:10:14+00:00`
- **Python:** `3.13.5` (`/usr/bin/python3`)
- **Platform:** `Linux-7.3.6-17-omarchy-x86_64-with-glibc2.41`
- **Reference files used:** `standards/cs_anchor_pack.md` and `course-artifacts/intro_cs/standards_traceability.csv` from the provided Paperclip reference bundle (local bundle path recorded in `verification/verification_results.json`).
- **Anchor pack SHA-256:** `6b1de0e9ca5440876fcd71b9d3f41505672fd11496272b7dfcb25a3fa947f6e9`
- **v0.1 traceability CSV SHA-256:** `4433b4a4163034626f79cfb98dd65a6f01a928eaf54dc852240da0c00fa7d2b0`

## 2. Summary

- **Python files checked:** 50 files, 78 test cases; **78 passed**, **0 failed**.
- **Intentional error/timeout behavior confirmed:** 1 timeout case and 1 expected syntax-error example, both safely verified.
- **Traceability rows preserved from v0.1:** 97 rows; immutable columns preserved: **yes**.
- **U0/U1 mapped rows with proposed evidence:** 19 rows, plus 1 Unit 1 preview note ([`HS-PRO-VD-16`](../../../standards/standards_reference.md#std-hs-pro-vd-16)).
- **Exact standard statement checks:** 13/13 priority statements match `cs_anchor_pack.md`; 6/6 exposure statements match the v0.1 traceability CSV.
- **Cited standard codes:** 21 distinct codes cited in `units/`; 0 unknown codes.
- **Lesson plans checked:** 40 periods; required-segment/format errors: 0; periods within 45-50 minutes: 40/40.
- **Markdown tables checked:** 160; formatting errors: 0.
- **Internal file references resolved:** 268; missing: 0.
- **Placeholder scan matches:** 0.
- **Overall automated result:** **PASS**

## 3. Python execution results

All mapped examples, labs, answer keys, and sample solutions were executed with Python 3. This table shows the first observed output for each file; full outputs and every case result are in `verification/verification_results.json`.

| File | Cases passed | First observed output (abbreviated) |
|---|---:|---|
| `unit0/u0_hello.py` | 1/1 | `Hello, Holy Cross! \| Computer science is for everyone.` |
| `unit0/u0_input_preview.py` | 1/1 | `What is your name? Welcome to computer science, Ada!` |
| `unit1/u1_age_in_ten.py` | 2/2 | `How old are you? In 10 years, you will be 26 years old.` |
| `unit1/u1_boolean_demo.py` | 1/1 | `True \| True \| False \| True \| True \| True` |
| `unit1/u1_bug_hunt_buggy.py` | 1/1 | `SyntaxError: expected ':'` |
| `unit1/u1_bug_hunt_fixed.py` | 2/2 | `Score 1: Score 2: Score 3: PASS` |
| `unit1/u1_builtin_functions.py` | 1/1 | `Length of 'cat': 3 \| Integer value of '42': 42 \| Float value of '3.5': 3.5 \| Rounded 3.14...` |
| `unit1/u1_code_reading_sample.py` | 1/1 | `12` |
| `unit1/u1_count_vowels.py` | 2/2 | `Enter a word or phrase: Vowels: 6` |
| `unit1/u1_dice_roll.py` | 1/1 | `You rolled 3 and 2. Total: 5` |
| `unit1/u1_digit_sum.py` | 2/2 | `Enter a positive whole number: The digit sum of 472 is 13.` |
| `unit1/u1_expressions.py` | 1/1 | `14 \| 20 \| 3.75 \| 3 \| 3 \| 16` |
| `unit1/u1_float_precision.py` | 1/1 | `0.30000000000000004 \| False \| 0.3 \| True` |
| `unit1/u1_for_range_demo.py` | 1/1 | `range(5): [0, 1, 2, 3, 4] \| range(2, 6): [2, 3, 4, 5] \| range(1, 10, 2): [1, 3, 5, 7, 9] \...` |
| `unit1/u1_grade_classifier.py` | 4/4 | `Enter a score from 0 to 100: Score: 90.0 -> Letter grade: A` |
| `unit1/u1_greeting_input.py` | 1/1 | `What is your name? Hello, Jordan! Welcome to Python.` |
| `unit1/u1_hello.py` | 1/1 | `Hello, world! \| I am learning Python.` |
| `unit1/u1_if_else_demo.py` | 1/1 | `It is cool today. Bring a jacket.` |
| `unit1/u1_initials.py` | 1/1 | `First name: Last name: Your initials are GH.` |
| `unit1/u1_input_validation.py` | 1/1 | `Enter a score from 0 to 100: Enter a score from 0 to 100: Enter a score from 0 to 100: Accep...` |
| `unit1/u1_interactive_tool_sample.py` | 4/4 | `Question 1: Which part of a computer performs calculations? A) Monitor B) CPU C) Keyboard \|...` |
| `unit1/u1_list_basics.py` | 1/1 | `[88, 92, 79] \| 3 \| 88 \| 79 \| [88, 92, 79, 95] \| Score: 88 \| Score: 92 \| Score: 79 \| ...` |
| `unit1/u1_list_total.py` | 1/1 | `Total: 354 \| Average: 88.5 \| Highest: 95 \| Lowest: 79` |
| `unit1/u1_mad_lib.py` | 1/1 | `Enter an adjective: Enter a noun: Enter a verb: The silly cat likes to code in computer scie...` |
| `unit1/u1_multiplication_table.py` | 1/1 | `Enter a whole number from 1 to 12:    1   2   3 \|    2   4   6 \|    3   6   9` |
| `unit1/u1_probability_sim.py` | 1/1 | `Sixes in 6000 rolls: 964 \| Experimental probability: 0.161 \| Theoretical probability: 0.167` |
| `unit1/u1_profile_card.py` | 1/1 | `Sam is in grade 11. \| Loves math: False \| <class 'str'> <class 'int'> <class 'bool'>` |
| `unit1/u1_quiz1_a1.py` | 1/1 | `20 \| 73` |
| `unit1/u1_quiz1_a2.py` | 1/1 | `Silver` |
| `unit1/u1_quiz1_a3.py` | 1/1 | `9` |
| `unit1/u1_quiz1_part_c_solution.py` | 4/4 | `Enter a number of seconds: 135 seconds = 2 minutes and 15 seconds` |
| `unit1/u1_quiz2_part_a1.py` | 1/1 | `14 3 4.7` |
| `unit1/u1_quiz2_part_a2.py` | 1/1 | `1 18` |
| `unit1/u1_quiz2_part_c_buggy.py` | 2/2 | `Enter a whole number from 1 to 100: Even` |
| `unit1/u1_quiz2_part_c_fixed.py` | 1/1 | `Enter a whole number from 1 to 100: Invalid. Please try again. \| Enter a whole number from ...` |
| `unit1/u1_quiz_support_starter.py` | 1/1 | `What does CPU stand for? A) Central Processing Unit B) Computer Power Unit \| Answer A or B:...` |
| `unit1/u1_reading_station1.py` | 1/1 | `20 \| 4.0` |
| `unit1/u1_reading_station2.py` | 1/1 | `Cool` |
| `unit1/u1_reading_station3.py` | 1/1 | `12` |
| `unit1/u1_reading_station4.py` | 1/1 | `2 4 9` |
| `unit1/u1_shipping_cost.py` | 4/4 | `Enter package weight in pounds: Expedited shipping? (yes/no): Error: weight must be greater ...` |
| `unit1/u1_string_basics.py` | 1/1 | `8 \| C \| r \| Com \| COMPUTER \| computer \| space \| Holy Cross` |
| `unit1/u1_study_log_summary.py` | 2/2 | `How many study sessions? Minutes for session 1: Minutes for session 2: Minutes for session 3...` |
| `unit1/u1_sum_formula_compare.py` | 1/1 | `n=  0: loop=    0 formula=    0 match=True \| n=  1: loop=    1 formula=    1 match=True \| ...` |
| `unit1/u1_temperature_converter.py` | 3/3 | `Enter a temperature in Celsius: 0.0°C = 32.0°F` |
| `unit1/u1_ticket_price.py` | 5/5 | `Enter age: Are you a student? (yes/no): Ticket price: $0` |
| `unit1/u1_trace_conditionals.py` | 1/1 | `Silver` |
| `unit1/u1_type_conversion_demo.py` | 1/1 | `26 \| 5.0 \| 16 years` |
| `unit1/u1_unit_converter_sample.py` | 4/4 | `Unit Converter: 1) Celsius to Fahrenheit  2) Fahrenheit to Celsius  3) kilometers to miles \...` |
| `unit1/u1_while_sum.py` | 2/2 | `Enter a positive number (0 to stop): Enter a positive number (0 to stop): Enter a positive n...` |

### Documented error-message checks

The unit handouts quote Python error messages. The verification script ran minimal snippets to confirm those examples on the recorded Python version. Exact wording can vary slightly across Python versions.

| Error type | Observed stderr | Status |
|---|---|---|
| SyntaxError | `File "<string>", line 1     if True            ^ SyntaxError: expected ':'` | pass |
| TypeError | `Traceback (most recent call last):   File "<string>", line 1, in <module>     print('Score: ' + 5)           ~~~~~~~~~~^~~ TypeError: can only concatenate str (not "int") to str` | pass |
| ValueError | `Traceback (most recent call last):   File "<string>", line 1, in <module>     int('sixteen')     ~~~^^^^^^^^^^^ ValueError: invalid literal for int() with base 10: 'sixteen'` | pass |
| NameError | `Traceback (most recent call last):   File "<string>", line 1, in <module>     print(score)           ^^^^^ NameError: name 'score' is not defined` | pass |
| ZeroDivisionError | `Traceback (most recent call last):   File "<string>", line 1, in <module>     print(10 / 0)           ~~~^~~ ZeroDivisionError: division by zero` | pass |

### Intentionally broken examples

- `verified_code/unit1/u1_bug_hunt_buggy.py` raises `SyntaxError: expected ':'` before running; this is the intended debugging stimulus.
- `verified_code/unit1/u1_quiz2_part_c_buggy.py` prints `Even` for valid input `6`, but times out on invalid input `0` because the loop never re-reads input. The timeout was expected and treated as a confirmed bug, not a passing program.

## 4. Standards verification

- **U0:** 4 priority anchors and 4 exposure anchors in the overview standards tables.
- **U1:** 9 priority anchors and 2 exposure anchors in the overview standards tables.

The CS anchor pack contains priority anchor tables; exposure anchor statements were therefore checked against the exact statements in the v0.1 `standards_traceability.csv`. Both sources are fingerprinted above.

| Unit | Table | Code | Source checked | Exact match |
|---|---|---|---|---|
| U0 | priority | [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02) | `cs_anchor_pack.md` | yes |
| U0 | priority | [H-IC-02](../../../standards/standards_reference.md#std-h-ic-02) | `cs_anchor_pack.md` | yes |
| U0 | priority | [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09) | `cs_anchor_pack.md` | yes |
| U0 | priority | [HS-SOC-CE-46](../../../standards/standards_reference.md#std-hs-soc-ce-46) | `cs_anchor_pack.md` | yes |
| U1 | priority | [H-AP-05](../../../standards/standards_reference.md#std-h-ap-05) | `cs_anchor_pack.md` | yes |
| U1 | priority | [H-AP-14](../../../standards/standards_reference.md#std-h-ap-14) | `cs_anchor_pack.md` | yes |
| U1 | priority | [H-AP-23](../../../standards/standards_reference.md#std-h-ap-23) | `cs_anchor_pack.md` | yes |
| U1 | priority | [H-CS-03](../../../standards/standards_reference.md#std-h-cs-03) | `cs_anchor_pack.md` | yes |
| U1 | priority | [HS-ALG-PS-01](../../../standards/standards_reference.md#std-hs-alg-ps-01) | `cs_anchor_pack.md` | yes |
| U1 | priority | [HS-ALG-PS-02](../../../standards/standards_reference.md#std-hs-alg-ps-02) | `cs_anchor_pack.md` | yes |
| U1 | priority | [HS-ALG-PS-03](../../../standards/standards_reference.md#std-hs-alg-ps-03) | `cs_anchor_pack.md` | yes |
| U1 | priority | [HS-PRO-RD-17](../../../standards/standards_reference.md#std-hs-pro-rd-17) | `cs_anchor_pack.md` | yes |
| U1 | priority | [HS-PRO-TR-19](../../../standards/standards_reference.md#std-hs-pro-tr-19) | `cs_anchor_pack.md` | yes |
| U0 | exposure | [H-AP-07](../../../standards/standards_reference.md#std-h-ap-07) | `v0.1 standards_traceability.csv` | yes |
| U0 | exposure | [H-CS-01](../../../standards/standards_reference.md#std-h-cs-01) | `v0.1 standards_traceability.csv` | yes |
| U0 | exposure | [H-IC-03](../../../standards/standards_reference.md#std-h-ic-03) | `v0.1 standards_traceability.csv` | yes |
| U0 | exposure | [HS-SOC-HI-38](../../../standards/standards_reference.md#std-hs-soc-hi-38) | `v0.1 standards_traceability.csv` | yes |
| U1 | exposure | [H-AP-06](../../../standards/standards_reference.md#std-h-ap-06) | `v0.1 standards_traceability.csv` | yes |
| U1 | exposure | [H-AP-13](../../../standards/standards_reference.md#std-h-ap-13) | `v0.1 standards_traceability.csv` | yes |

**Scope flags recorded in proposed traceability:** [`HS-ALG-PS-01`](../../../standards/standards_reference.md#std-hs-alg-ps-01), [`HS-ALG-PS-02`](../../../standards/standards_reference.md#std-hs-alg-ps-02), and [`HS-PRO-RD-17`](../../../standards/standards_reference.md#std-hs-pro-rd-17) include a `SCOPE SIGN-OFF NEEDED` note because Unit 1 treats them at an initial foundational level, with deeper coverage in Units 2-3. [`HS-PRO-VD-16`](../../../standards/standards_reference.md#std-hs-pro-vd-16) is marked `preview_only`; its mastery unit remains U3.

## 5. Document QA checks

- **Lesson plans:** 40 periods checked; 40 within 45-50 minutes; 0 segment/format errors.
- **Markdown tables:** 160 checked, 0 errors.
- **Internal file references:** 268 resolved; 7 recognized source labels; 0 missing.
- **Placeholder scan:** 0 matches for TODO/TBD/FIXME/placeholder tokens.

## 6. Manual QA review

The following items were reviewed directly in the packet text in addition to the automated checks:

- [x] Confirmed constraints respected: full-year elective, grades 11-12, no AP, Kentucky private Catholic school, no prior CS assumed.
- [x] Unconfirmed items are labeled with working defaults and questions for the teacher/principal.
- [x] Priority anchors have named assessment evidence in the packets and proposed traceability rows.
- [x] Student materials use fictional people and data; no real student PII is included.
- [x] No paid platform, required student account, or required home internet is assumed; device activities have paper fallbacks.
- [x] No AP authorization, PLTW branding, CTE program approval, or dual-credit promise is claimed.
- [x] All student-facing content is original; standards attribution and licensing notes are included where needed.
- [x] Catholic Social Teaching is used as an ethics lens without adding religion standards; service linkage is optional and requires approval.
- [x] Safety notes cover classroom movement, device ergonomics, defensive digital citizenship, and no exploit/malware content.
- [x] Unit packets include Support/Core/Extension versions, reading/math scaffolds, and accessibility notes.

## 7. What is verified vs. still open

**Verified in this run**

- Actual Python 3 execution of 50 files and 78 cases, including all published sample solutions and quiz answer keys.
- Exact statements for every U0/U1 priority anchor against `cs_anchor_pack.md` and every exposure anchor against the v0.1 traceability CSV.
- v0.2 traceability preserves all 97 v0.1 rows and their immutable fields.
- Markdown table structure and internal file references in the packets.

**Still needs teacher/principal review or confirmation**

- Credit value/elective category, schedule slot, period length, and school calendar.
- Device availability, OS, Python installation/editor policy, and whether optional Python previews are offered.
- The Unit 1 scope interpretation for [`HS-ALG-PS-01`](../../../standards/standards_reference.md#std-hs-alg-ps-01), [`HS-ALG-PS-02`](../../../standards/standards_reference.md#std-hs-alg-ps-02), and [`HS-PRO-RD-17`](../../../standards/standards_reference.md#std-hs-pro-rd-17) (initial mastery in U1, deeper mastery in U2-3).
- School AUP, AI-use policy, grading weights, retake policy, and confidentiality process for IEP/504 accommodations.
- Any locally specific examples or statistics added later; KDE's reported December 2026 KAS CS update should be re-checked before printing a final syllabus.

## 8. Version log

- **v0.1 (2026-12-16):** Initial verification report for the v0.1 Unit 0/1 packets, proposed v0.2 traceability, and Python 3.13.5 execution results.

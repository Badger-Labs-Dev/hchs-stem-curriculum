# Introduction to Computer Science — Unit 0 Assessments, Answer Keys & Rubrics

**Version:** v0.1 (2026-12-16)
**Teacher use:** Contains answer keys and scoring guidance. Do not distribute Sections 3, 5, 6, or 8 to students without selecting the intended pages first.

---

## 1. Assessment overview

| Assessment | Type | Points | Priority anchors assessed |
|---|---|---|---|
| Ungraded baseline survey | Diagnostic (not graded) | — | Planning only |
| Daily exit tickets / checks (Days 1-9) | Formative | Completion/feedback | [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02), [H-IC-02](../../../standards/standards_reference.md#std-h-ic-02), [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09), [HS-SOC-CE-46](../../../standards/standards_reference.md#std-hs-soc-ce-46) plus exposure anchors |
| Classroom Robot v1 → v2 | Formative | Feedback only | [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02), [H-AP-07](../../../standards/standards_reference.md#std-h-ap-07), [H-CS-01](../../../standards/standards_reference.md#std-h-cs-01) |
| Everyday Algorithm Mini-Design | Summative performance task (revisable) | 20 | [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02), [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09), [H-AP-07](../../../standards/standards_reference.md#std-h-ap-07); Responsible Design Check supports [H-IC-02](../../../standards/standards_reference.md#std-h-ic-02) |
| Unit 0 Quiz | Summative (with retake option) | 30 | [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02), [H-IC-02](../../../standards/standards_reference.md#std-h-ic-02), [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09), [HS-SOC-CE-46](../../../standards/standards_reference.md#std-hs-soc-ce-46); exposure [H-CS-01](../../../standards/standards_reference.md#std-h-cs-01), [H-AP-07](../../../standards/standards_reference.md#std-h-ap-07), [HS-SOC-HI-38](../../../standards/standards_reference.md#std-hs-soc-hi-38) |

**Suggested unit weighting:** Quiz 40%, Mini-Design 40%, daily checks/portfolio 20%. Confirm against school grading policy.

**Assessment principles:**
- Give feedback against the standards, not just points. Report what is secure, developing, or not yet evidenced.
- Allow revision on the Mini-Design after peer/teacher feedback.
- Keep the baseline ungraded and anonymous if preferred. Do not require students to disclose prior experience publicly.
- Provide accessible formats (read-aloud, chunked sections, large print, word bank, sentence frames, extra time) per IEP/504 and school practice. Supports do not change the standard assessed.
- Do not use AI-detection tools as proof of misconduct. Use process artifacts (v1/v2, trace records, reflections) and short oral check-ins.

---

## 2. Daily checks, exit tickets, and sample answers

Teacher note: Accept equivalent wording when the reasoning is accurate. These are quick checks, not full essays.

### Day 1 — Exit ticket
1. **Name one part of computer science that is not coding.**
   - Sample: data analysis; networks and the internet; computing systems; impacts of computing; designing algorithms; cybersecurity; human-centered design.
2. **Name one skill you want to build this year.**
   - Sample: "I want to learn to write Python programs," "I want to get better at breaking big problems into steps," "I want to understand how to protect my accounts."
   - Look for: a specific, personal response (any interest is valid).

### Day 2 — Classroom Robot sample trace and exit ticket

**Sample task:** Move one sheet of paper from the front desk to the bookshelf.

**Sample v1 (intentionally flawed):**
```
1. Walk to the desk.
2. Pick up the paper.
3. Walk to the shelf.
4. Put the paper down.
5. Return.
```

**What a literal robot might do / issues to notice:**
- Step 1: Which desk? The robot might walk to its own desk.
- Step 2: Which paper? Which hand?
- Step 3: Which shelf? How does the robot know it arrived?
- Step 4: Where on the shelf? Flat or upright?
- Step 5: Return to where? Does it sit down?

**Sample v2 (improved):**
```
1. Start at your own desk.
2. Stand up.
3. Walk to the front desk on the left side of the room.
4. Pick up the single sheet of paper with your right hand.
5. Walk to the bookshelf on the right wall.
6. Place the paper flat on the top shelf.
7. Walk back to your own desk and sit down.
8. End.
```
Extension additions: "If the top shelf is full, then place the paper in the blue bin" (decision); "Repeat steps 3-6 for each sheet" (repetition with a stopping condition).

**Day 2 exit ticket:** "Define one computational thinking practice and give an example not used in class."
- Sample: "Decomposition: breaking 'organize a club fundraiser' into choosing a date, making a budget, advertising, and tracking orders."
- Look for: accurate definition + a new, concrete example.

### Day 3 — Exit ticket
**Prompt:** "Write one precise step that includes an if/then decision."
- Sample: "If the classroom door is locked, then knock on the door; otherwise, open it."
- Look for: a clear yes/no condition and an action for each path. Accept any safe everyday example.

### Day 4 — Exit ticket
**Prompt:** "What is one question you should ask your user before finalizing your design?"
- Sample: "What device do you have available?" "What reading level is comfortable for you?" "When and where will you use this?" "What could make this hard for you to use?" "What does success look like for you?"
- Look for: a question about the user's needs, constraints, or context (human-centered design), not just "Do you like it?"

### Day 5 — Exit ticket
**Prompt:** "Name one change you made from v1 to v2 and why."
- Sample: "My tester noticed my algorithm did not say which shelf to use, so I added 'the top shelf on the right wall.'"
- Look for: a specific change connected to the peer trace or test, not a vague "I made it better."

### Day 6 — Exit ticket
**Prompt:** "Explain abstraction in one sentence and give an everyday example."
- Sample: "Abstraction hides complicated details so you can focus on what you need. When I press 'start' on the microwave, I don't need to know how the circuits heat the food."
- Look for: focuses on hiding unnecessary details / simplifying a system, plus a concrete example.

### Day 7 — Exit ticket
**Prompt:** "Name one benefit and one concern (equity, privacy, or environment) of a computing technology."
- Sample: "Map apps help people find unfamiliar places quickly, but people without a smartphone or data plan may be left out."
- Look for: specific benefit and specific concern. Do not require a particular technology.

### Day 8 — Scenario card answers (formative)

| Scenario | Risk | Safe response | Who to tell |
|---|---|---|---|
| Email says account will be locked unless you enter your password today | Phishing; credential theft; account takeover | Do not click or reply. Open the official site/app separately or contact school IT directly. | Teacher, school IT/office, trusted adult |
| Friend posts your photo without asking | Privacy/digital footprint; loss of control over image | Ask the friend privately to remove it. If it continues or is harmful, get help. | Trusted adult, teacher, or counselor |
| Group chat pressures you to share a private screenshot | Privacy breach; harassment; spreading harm | Refuse; do not share; support the person targeted; keep evidence if needed | Teacher, counselor, trusted adult |
| Free game asks for contacts and location | Unnecessary data collection; privacy risk | Deny permissions; do not install if the permissions do not match the purpose; check with a trusted adult | Parent/guardian or teacher |
| Message asks for a six-digit code sent to your phone | Account takeover; social engineering | Never share the code. Verify through an official channel. | Trusted adult, school IT, or the service's official support |

**Day 8 exit ticket:** "Name two phishing red flags and one privacy habit."
- Sample red flags: urgency/threats; unusual sender; request for password/code; suspicious link; too-good offer.
- Sample privacy habits: strong unique passphrase; review app permissions; never share codes; log out of shared devices; check privacy settings.
- Look for: two accurate red flags and one concrete habit.

### Day 9 — Exit ticket
**Prompt:** "Who might be left out by a tool you use? Name one design fix and one CST theme that applies."
- Sample: "A school portal that only works on smartphones could leave out students without phones or reliable internet. Fix: add a paper form or a shared kiosk. CST theme: option for the poor and vulnerable (or common good / human dignity)."
- Look for: a plausible user group, a concrete design fix, and a correctly named CST theme with a sensible connection.

### Day 9 — AI-style summary check (Reading 7)
Source: Food drive is **Saturday, November 14, 9:00 a.m.-1:00 p.m., Parish Hall; bring canned fruit, pasta, rice; do not bring glass containers; call the parish office by Thursday if you need a ride.**
Errors in the AI-style summary (any three):
1. Wrong day: "Sunday" instead of Saturday.
2. Wrong time: "10:00 a.m.-2:00 p.m." instead of 9:00 a.m.-1:00 p.m.
3. Wrong glass instruction: says "bring glass containers" instead of "do not bring glass containers."
4. Wrong ride instruction: says "no need to contact anyone" instead of "contact the parish office by Thursday."
5. Omits the location (Parish Hall).
Why it matters: a reader could arrive on the wrong day, bring unsafe items, or miss the ride deadline. The summary is fluent but inaccurate; verify against the source.

### Day 9 — Classroom Robot / Mini-Design Responsible Design Check
- Look for: a specific user barrier (reading level, vision, language, time, device access, etc.) and a concrete change (read-aloud, large print, icons + text, paper option, simpler wording, extra time). The CST theme should be named accurately and connected to the change.

### Day 10 — Exit ticket
**Prompt:** "One question I still have about computing."
- Use responses to plan Unit 1 mini-lessons and check for misconceptions (for example, "How does the computer know what `input` means?").

---

## 3. Everyday Algorithm Mini-Design — Rubric, Exemplars & Revision Policy

### 3.1 Project requirements (summary; full brief in `03_unit0_student_handouts.md`)

Students design an algorithm for a specific user and everyday task, produce v1, have a peer trace it literally, revise to v2, write a reflection, and complete a Responsible Design Check.

Required evidence:
1. Planning page (user, problem, constraints, named abstraction, decision, repetition).
2. Algorithm v1 (flowchart or structured pseudocode).
3. Peer Trace and Feedback Record (tester-completed).
4. Algorithm v2 with changes.
5. Reflection (3-5 sentences).
6. Responsible Design Check.

### 3.2 Teacher rubric (20 points)

| Criterion | Weight | 4 = Exemplary | 3 = Proficient | 2 = Developing | 1 = Beginning | 0 = Missing |
|---|---|---|---|---|---|---|
| **1. Human-centered design: user, problem, constraints** ([HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09)) | 4 | Specific user, clear need, 2+ meaningful constraints; constraints visibly shape the design | Clear user, problem, and 2 constraints | User or problem is general; constraints are thin | Vague user/problem; 0-1 weak constraint | No user/problem/constraints |
| **2. Algorithm precision and structure** ([H-AP-02](../../../standards/standards_reference.md#std-h-ap-02), [H-AP-07](../../../standards/standards_reference.md#std-h-ap-07)) | 6 (scale: 6/4-5/2-3/0-1) | 8+ precise steps; clear decision, repetition with stopping point, and named abstraction; flowchart/pseudocode is unambiguous and readable | Meets all required elements; minor ambiguities | Missing one required element or several ambiguous steps | Missing 2+ elements; hard to follow | No usable algorithm |
| **3. Testing, feedback, and revision (MVP cycle)** ([H-AP-02](../../../standards/standards_reference.md#std-h-ap-02), [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09)) | 6 (scale: 6/4-5/2-3/0-1) | Peer trace is specific and thorough; v2 clearly fixes issues; reflection explains what changed and why with evidence | Peer trace has specific observations; v2 improves; reflection explains changes | Trace is general; v2 shows limited change; reflection is brief | Trace is missing or only praise; v2 barely changes | No trace or revision |
| **4. Responsible design and reflection quality** ([HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09); supports [H-IC-02](../../../standards/standards_reference.md#std-h-ic-02)) | 4 | Identifies a specific user barrier and a concrete, thoughtful accessibility/fairness improvement; connects to a CST theme accurately | Identifies a plausible barrier and a concrete improvement | Barrier or improvement is general | Minimal or inaccurate | Missing |

**Total: 20 points.**
Suggested bands (teacher confirms): 18-20 Exemplary; 15-17 Proficient; 11-14 Developing; 0-10 Beginning/needs reteach.

### 3.3 Exemplar analysis (teacher reference)

**Strong response — "Library Book Return for a New Student"**
- **User:** A new ninth-grader who does not know where the library return bin is and has never used the school library.
- **Problem:** Return a borrowed book on time without interrupting a class.
- **Constraints:** Must be doable in under 5 minutes; must use plain language; must not require a phone; must be safe in a hallway.
- **Decision:** "If the library door is closed, then place the book in the blue return slot beside the door. Otherwise, walk inside to the front desk."
- **Repetition:** "Check the due-date slip. Repeat checking until you have found the due date or reached the end of the slip."
- **Named abstraction:** `FIND_RETURN_SPOT` (steps 3-5).
- **v1 → v2 change:** The tester asked, "What if the door is closed?" The designer added the return-slot decision and specified that the slot is blue and beside the door. The tester also noted that "go to the library" did not say which hallway; the designer added "take the main hallway past the office."
- **Responsible Design Check:** "A student using a wheelchair could have trouble if the slot is high. Fix: ask the librarian for a lower shelf or hand the book to staff. CST theme: human dignity (every student should be able to return a book independently) and option for the poor and vulnerable."
- **Why it is strong:** It shows a real user, specific constraints, a literal trace that changed the design, and a concrete accessibility improvement rather than a generic "make it accessible."

**Developing response (common pattern):**
- User: "Students." Problem: "Return books." Algorithm: "1. Go to library. 2. Put book away. 3. Leave." No decision, loop, or abstraction; peer trace says "Looks good." Reflection says "I fixed some steps."
- **Teacher feedback:** Ask the student to name one specific user, add a decision (e.g., door closed vs. open), add a repetition with a stopping point, and have the tester write one question or one unclear step. Revise and resubmit.

### 3.4 Revision and regrade policy (suggested)

- Students may revise after peer or teacher feedback before the final grade is recorded.
- If a student revises after grading, use the rubric to rescore only the revised criteria and record the new evidence. Confirm the school's regrade policy.
- Keep all versions in the portfolio; revision is evidence of the MVP cycle, not a penalty.

---

## 4. Unit 0 Quiz — Student Version (30 points)

**Name / class ID:** ______________________  **Date:** ____________

**Directions:** Answer all items. Use your own words. You may use a word bank or read-aloud support if provided by your teacher. Write clearly; spelling does not affect your score unless an idea is unclear.

### Part A — Vocabulary (6 points, 1 point each)
Match each term to its definition. Write the letter on the line.

| Term | Definition |
|---|---|
| 1. Computer science | A. A step that can be understood in more than one way |
| 2. Algorithm | B. Focusing on the details that matter while hiding unnecessary details |
| 3. Decomposition | C. The study of computing: algorithms, programming, systems, data, networks, and impacts |
| 4. Pattern recognition | D. Structured plain-language steps that describe an algorithm without a specific programming language |
| 5. Abstraction | E. A finite, ordered, precise set of steps for solving a problem or completing a task |
| 6. Pseudocode | F. Noticing similarities or repeated structures that help solve a problem |
| | G. Breaking a large problem into smaller, manageable parts |

1. ___  2. ___  3. ___  4. ___  5. ___  6. ___

### Part B — Multiple choice (8 points, 2 points each)
Circle the best answer.

**1. Which option is the best example of an algorithm?**
A. "Make breakfast."
B. "Use a computer to cook."
C. "1) Crack two eggs into a bowl. 2) Whisk until mixed. 3) Pour into a warm pan. 4) Cook until set."
D. "Breakfast is good."

**2. A student writes, "Click the button to submit your assignment." The student does not need to know how the button sends data across the network. Which computational thinking practice does this best illustrate?**
A. Pattern recognition
B. Decomposition
C. Debugging
D. Abstraction

**3. A school moves all homework submissions to an online portal. Which question most directly evaluates the portal's social and equity impact?**
A. What color is the portal?
B. How many buttons are on the home page?
C. Which students lack reliable home internet and might be disadvantaged?
D. What font does the school prefer?

**4. You are designing a classroom reminder tool for a specific user who has low vision. Which action best reflects human-centered design?**
A. Build it the fastest way possible and never show anyone.
B. Copy the most popular app without testing it.
C. Assume everyone uses the tool the same way.
D. Ask the user what helps them, design an accessible prototype, get feedback, and revise it.

### Part C — Precision and revision (6 points)

A student writes these steps for a "Study Reminder" algorithm:

```
1. Ask what to study.
2. Set a reminder.
3. Study.
```

**a. (2 points)** Identify two places where these steps are ambiguous or missing information that a computer would need.

__________________________________________________________________

__________________________________________________________________

**b. (2 points)** Rewrite step 3 as precise steps that include a decision and a repetition (loop) with a stopping point.

__________________________________________________________________

__________________________________________________________________

**c. (2 points)** Why is testing an algorithm with a peer trace useful before writing code? Give one specific reason.

__________________________________________________________________

__________________________________________________________________

### Part D — Computing impacts and digital citizenship scenario (6 points)

A small parish wants to share event updates and sign-up sheets online. The volunteer team proposes a public social-media page where anyone can comment, plus a requirement that every family sign up through that page. Some parishioners do not use social media or have limited internet access.

**a. (2 points)** Identify one benefit and one risk or equity concern with this plan.

Benefit: _________________________________________________________

Risk/equity concern: _____________________________________________

**b. (2 points)** Recommend two specific actions the team could take to make the plan more responsible and accessible.

1. ______________________________________________________________

2. ______________________________________________________________

**c. (2 points)** Explain how one Catholic Social Teaching theme applies to your recommendation. Name the theme and connect it to the plan.

__________________________________________________________________

__________________________________________________________________

### Part E — Personal goals and career connection (4 points)

Name one computing skill or concept from this unit that connects to your personal goals, interests, or a career you might explore. Explain the connection in 2-3 complete sentences.

__________________________________________________________________

__________________________________________________________________

__________________________________________________________________

**End of Unit 0 Quiz (30 points).**

---

## 5. Unit 0 Quiz — Answer Key and Scoring Guide

### Part A — Vocabulary (6 points, 1 each)
1. **C** — Computer science
2. **E** — Algorithm
3. **G** — Decomposition
4. **F** — Pattern recognition
5. **B** — Abstraction
6. **D** — Pseudocode

*(Distractor A = ambiguity; not matched.)*

### Part B — Multiple choice (8 points, 2 each)
1. **C** — precise, ordered steps
2. **D** — abstraction
3. **C** — equity/digital divide analysis ([H-IC-02](../../../standards/standards_reference.md#std-h-ic-02))
4. **D** — human-centered design with user input, accessible prototype, feedback, iteration ([HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09))

### Part C — Precision and revision (6 points)

**a. (2 points) — 1 point per reasonable ambiguity, max 2.**
Accept any two of:
- "Set a reminder" does not say when, how, or on what device.
- "Study" does not say what to study, for how long, or when to stop/take a break.
- "Ask what to study" does not say what format the answer should be or what happens if the user does not answer.
- No starting/ending point or order details.

**b. (2 points) — 2 points for precise steps with both a decision and a repetition with a stopping point; 1 point if one element is missing or vague.**
Sample response:
```
1. Ask the user for the number of study rounds.
2. Set rounds_done = 0.
3. REPEAT until rounds_done equals the number of rounds:
   a. Start a 20-minute timer and study one topic.
   b. IF the topic is unclear, THEN write one question to ask the teacher.
   c. Take a 5-minute break.
   d. Add 1 to rounds_done.
4. Show "Study session complete."
```
Accept any safe, precise routine with a clear condition and stopping point.

**c. (2 points) — 2 points for a specific, logical reason; 1 point for a vague reason.**
Sample responses:
- A peer acting like a computer finds missing or ambiguous steps before time is spent coding.
- Testing reveals loops without stopping points or decisions without both paths.
- Feedback on the MVP leads to a clearer v2 (reflection and iteration, [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02)).
Vague (1 pt): "So you know it works." Ask for a specific example or explanation.

### Part D — Computing impacts and digital citizenship scenario (6 points)

**a. (2 points: 1 for benefit, 1 for risk/equity concern)**
- Benefit: faster updates, wider reach, easier sign-ups, less paper.
- Risk/equity: families without social media or internet access are excluded; public comments raise privacy/moderation concerns; people may not want their names or contact information public; requiring an account adds a barrier.

**b. (2 points: 1 per specific action)**
Accept any two specific, feasible actions, such as:
- Offer a paper or phone sign-up option and a printed update sheet.
- Use a privacy-respecting parish/school website or a simple form that collects only necessary information.
- Make posts accessible: plain language, alt text, high contrast, captions, translated versions as needed.
- Ask parishioners what access they have before choosing a platform.
- Do not require a social-media account; allow anonymous or family sign-up.
- Train volunteers on privacy and respectful moderation.
- Avoid public comment sections or moderate them consistently.

**c. (2 points)**
- 2 points: accurately names a Catholic Social Teaching theme and connects it clearly to the recommendation.
- 1 point: names a theme but the connection is vague or inaccurate.
- 0 points: no theme or an unrelated theme.
Sample: "Option for the poor and vulnerable: the team should make sure families with the least internet access can still sign up and receive updates, so the plan serves everyone."
Accept: human dignity; call to family, community, and participation; rights and responsibilities; option for the poor and vulnerable; dignity of work; solidarity; care for creation — when clearly and respectfully connected.

### Part E — Personal goals and career connection (4 points)
- **4:** Names a specific computing skill/concept from the unit and gives a clear, specific connection to a personal goal, interest, or career (2-3 complete sentences).
- **3:** Names a skill/concept and a connection with some detail.
- **2:** General or vague connection (e.g., "computers are useful for jobs").
- **1:** Minimal response, or skill/concept not connected to a goal.
- **0:** No response or off-topic.
This item is not a "right answer" item; coaches/growth mindset language is appropriate. It provides evidence for [HS-SOC-CE-46](../../../standards/standards_reference.md#std-hs-soc-ce-46).

### Quiz standards map

| Item(s) | Priority / exposure anchors |
|---|---|
| Part A (1-6) | [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02), [H-CS-01](../../../standards/standards_reference.md#std-h-cs-01), [H-AP-07](../../../standards/standards_reference.md#std-h-ap-07) (foundational vocabulary) |
| Part B (1-4) | [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02), [H-CS-01](../../../standards/standards_reference.md#std-h-cs-01), [H-IC-02](../../../standards/standards_reference.md#std-h-ic-02), [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09) |
| Part C (a-c) | [H-AP-02](../../../standards/standards_reference.md#std-h-ap-02), [H-AP-07](../../../standards/standards_reference.md#std-h-ap-07) |
| Part D (a-c) | [H-IC-02](../../../standards/standards_reference.md#std-h-ic-02), [HS-SOC-HI-38](../../../standards/standards_reference.md#std-hs-soc-hi-38) (context), [HS-ALG-IM-09](../../../standards/standards_reference.md#std-hs-alg-im-09) (accessibility) |
| Part E | [HS-SOC-CE-46](../../../standards/standards_reference.md#std-hs-soc-ce-46) |

### Suggested score bands (teacher confirms with school grading scale)
- 27-30: Mastery
- 23-26: Proficient
- 18-22: Developing — reteach and allow revision/retake
- 0-17: Needs targeted reteaching before retake

### Retake and revision policy (suggested)
After reteaching, students may retake the full quiz or targeted sections (Parts C-E) within a teacher-set window. Record the new evidence per school policy. A retake should use fresh examples or revised prompts where possible.

---

## 6. Support and Extension Versions of the Quiz

### Support modifications (same standards, reduced barriers)
- Read the quiz aloud or provide an audio version per school practice.
- Chunk into Parts A-B and Parts C-E with a short break if needed.
- Provide a word bank for Part A (terms only, no definitions).
- Allow oral responses or scribing for Parts C-E per IEP/504.
- Provide sentence frames:
  - Part C(b): "Repeat ___ until ___. If ___, then ___."
  - Part D(c): "The theme of ___ applies because ___."
  - Part E: "The skill of ___ connects to my interest in ___ because ___."
- Provide the impact-analysis graphic organizer from the offline kit for Part D.
- Extra time per IEP/504.

### Extension challenge (optional; teacher decides whether/how to credit)
Design a 5-step algorithm for a user who needs large text, works best with pictures as well as words, and has no phone. Label the user, two constraints, one decision, one repetition, and one accessibility feature. Explain how your design addresses one Catholic Social Teaching theme. Teacher scores with the Mini-Design rubric criteria 1, 2, and 4 (not extra credit by default; use as enrichment evidence).

---

## 7. Portfolio completion checklist

By the end of Unit 0, the portfolio contains:
- [ ] "My CS Connection" card (Day 1) and final "My CS Goal" card (Day 10)
- [ ] Classroom Robot v1 and v2 (Day 2)
- [ ] Everyday Algorithm Mini-Design: planning page, v1, Peer Trace and Feedback Record, v2, reflection, Responsible Design Check
- [ ] Everyday Abstractions worksheet (Day 6)
- [ ] Technology Trajectory response (Day 7)
- [ ] Digital Citizenship Plan (Day 8)
- [ ] Impact analysis / AI summary check (Day 9)
- [ ] Unit 0 Quiz with feedback
- [ ] Unit 0 Self-Assessment

---

## 8. Academic integrity and AI-use note (draft — school approval required)

Unit 0 asks students to explain their own thinking in their own words. Students may use teacher-approved resources for research if the teacher assigns them. If the school permits AI tools, students must follow the school AI policy, verify facts, and cite any AI assistance. Teachers should verify understanding through short conferences, the peer trace, and oral follow-up questions rather than relying on AI-detection tools.

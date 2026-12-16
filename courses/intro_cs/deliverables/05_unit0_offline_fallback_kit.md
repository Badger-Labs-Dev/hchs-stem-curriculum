# Introduction to Computer Science — Unit 0 Offline Fallback Kit

**Version:** v0.1 (2026-12-16)
**Purpose:** Unit 0 is designed to run completely without devices or internet. This kit provides the paper assets referenced in the lesson plans and a fallback map for every optional device activity.

**Preparation tips:**
- Print card sets on regular paper or cardstock; cut along lines. Laminating is optional.
- Store each asset in a labeled envelope or folder for reuse each year.
- Provide a large-print or high-contrast copy for students who need it. Read instructions aloud when helpful.
- No student accounts, paid platforms, or home internet are required.

---

## Fallback map: every activity, device or no device

| Day / activity | Device-based option (optional) | Paper/offline fallback (always available) |
|---|---|---|
| Day 1: baseline survey | Online form if school-approved and anonymous | Printed anonymous slip or hand-raising tally; no names required |
| Day 2: Classroom Robot | None needed | Command cards (Asset 3) and floor/desk task |
| Day 3: flowchart practice | Optional drawing tool | Paper flowchart symbols (Asset 1) and markers |
| Day 4-5: Everyday Algorithm | Optional digital flowchart tool if approved | Planner, v1/v2 templates, Peer Trace Record in student handouts |
| Day 6: inspect hidden layers of a device | Teacher-led "About" screen tour (no accounts/network) | Printed "Layers of a Device" diagrams (Asset 6) |
| Day 7: timeline research | Teacher-approved official sources with citations | Timeline card sort (Asset 7) and trajectory response |
| Day 8: digital citizenship scenarios | Optional school-approved discussion board | Scenario cards (Asset 8) and paper Digital Citizenship Plan |
| Day 9: AI-style output check | None needed; use teacher-created printed sample | Printed source and summary in Reading 7; paper organizer (Asset 9) |
| Day 10: Python preview | Run `verified_code/unit0/u0_hello.py` and `u0_input_preview.py` | Paper IPO strip and human-interpreter trace (Asset 10) |
| Day 10: portfolio | Optional digital portfolio if school-approved | Paper folder with cover, checklist, and goal card |

---

## Asset 1 — Flowchart Symbol Reference Card

Copy and cut along the dotted lines. Keep one set per pair.

```
+-------------------------------------------------------------+
| FLOWCHART SYMBOLS                                           |
|                                                             |
|   ( Start / End )        Oval = begin or finish             |
|                                                             |
|   [ Step / Action ]      Rectangle = do something           |
|                                                             |
|   < Yes/No Question? >   Diamond = decision; label arrows   |
|                                                             |
|   / Input or Output /    Parallelogram = data in or out     |
|                                                             |
|   -------->              Arrow = direction of flow          |
+-------------------------------------------------------------+
```

**Text description (screen-reader friendly):** The card labels five flowchart symbols: oval for start/end; rectangle for a step or action; diamond for a decision with labeled outgoing arrows; parallelogram for input or output; arrow for the direction of flow.

---

## Asset 2 — "CS in Your Day" Card Sort

Cut out the cards. In pairs, place each card under one of the five concept-area headings: **Algorithms & Programming, Computing Systems, Data & Analysis, Impacts of Computing, Networks & Internet**. Some cards can fit more than one area; be ready to justify your choice.

| Card | Everyday item or situation |
|---|---|
| 2A | A traffic light changes based on a timer and sensors |
| 2B | A map app calculates the fastest route to school |
| 2C | A streaming service recommends a show based on what you watched |
| 2D | A school portal shares grades with families over the internet |
| 2E | A fitness tracker counts steps and shows a weekly chart |
| 2F | A school debates whether to collect student phone numbers for an app |
| 2G | A calculator computes a tip at a restaurant |
| 2H | A thermostat turns the heat on when the room is cold |
| 2I | A messaging app delivers a text from Covington to a relative in another state |
| 2J | A game ranks players on a leaderboard |

**Teacher note:** Accept reasoned placements. Sample placements: 2A Computing Systems or Algorithms; 2B Algorithms & Programming / Data; 2C Data & Analysis / Impacts; 2D Networks & Internet; 2E Computing Systems / Data & Analysis; 2F Impacts of Computing; 2G Algorithms & Programming / Computing Systems; 2H Computing Systems; 2I Networks & Internet; 2J Algorithms & Programming / Data.

---

## Asset 3 — Classroom Robot Command Cards

Print and cut. Teams may use these cards or write their own commands.

| Command card | Meaning |
|---|---|
| `START` | Begin at your assigned starting spot |
| `MOVE FORWARD ___ STEPS` | Walk forward the stated number of steps |
| `TURN LEFT` / `TURN RIGHT` | Turn 90 degrees in place |
| `PICK UP <object>` | Pick up the named object with a stated hand |
| `PUT DOWN <object> AT <place>` | Place the object at the named place |
| `IF <condition> THEN <action>` | Do the action only when the condition is true |
| `REPEAT ___ TIMES: <steps>` | Repeat the listed steps the stated number of times |
| `STOP` | End the task |

**Safety rules for the robot:** Walk only, stay inside the classroom, keep aisles clear, no touching the robot, no blindfolds, no climbing. Any student may decline to be the robot.

---

## Asset 4 — Peer Trace Checklist (cut-out card)

**Tester:** Do not help the designer by guessing. Act like a computer.
- [ ] I started at the beginning and followed each step in order.
- [ ] For each step, I asked: Does it say **what** to do? **Where/when/how much**?
- [ ] For each decision, I checked that the question has a clear yes/no answer and both paths are described.
- [ ] For each loop, I checked that there is a clear stopping point.
- [ ] I wrote at least one specific comment ("Step 4 does not say where to put the paper") rather than "it's confusing."
- [ ] I wrote one clarifying question for the designer.

---

## Asset 6 — "Layers of a Device" Diagrams

Use these if a device tour is not possible. Label the four layers for each object, then write what is hidden from the user.

### A. Microwave oven
| Layer | What happens |
|---|---|
| User action (input) | Press start after entering time |
| Interface | Keypad and display |
| Software / logic | Controller counts down and controls the power |
| Hardware / output | Magnetron heats the food; turntable rotates |
| Hidden from user | Electrical circuits, sensors, safety interlocks |

**Text description:** Four stacked layers for a microwave: input (keypad), interface (display/keypad), software logic (timer and power control), hardware/output (magnetron and turntable). Circuits and sensors are hidden.

### B. Traffic light
| Layer | What happens |
|---|---|
| User action (input) | Drivers and pedestrians respond to the lights; sensors detect cars |
| Interface | Red, yellow, and green lights; pedestrian signal |
| Software / logic | Controller runs a timing program and responds to sensors |
| Hardware / output | Bulbs/LEDs and signal circuits |
| Hidden from user | Controller box, wiring, sensor logic |

**Text description:** Four stacked layers for a traffic light: input (sensors and road users), interface (lights), software logic (timing and sensor decisions), hardware/output (LEDs and circuits). The controller box and wiring are hidden.

### C. ATM
| Layer | What happens |
|---|---|
| User action (input) | Insert card, enter PIN, choose amount |
| Interface | Screen, keypad, card slot |
| Software / logic | Verifies account and checks balance; communicates with bank system |
| Hardware / output | Dispenses cash, prints receipt |
| Hidden from user | Bank network, encryption, database checks, security cameras |

**Text description:** Four stacked layers for an ATM: input (card, PIN, amount), interface (screen/keypad/slot), software logic (account verification and bank communication), hardware/output (cash dispenser and receipt printer). Bank networks and encryption are hidden.

---

## Asset 7 — Timeline Card Sort

Cut out the technology cards. For each, discuss: (1) what problem it helped solve, (2) one benefit, (3) one possible cost, privacy concern, or equity concern.

| Technology card | Quick description |
|---|---|
| Calculator | Performs arithmetic quickly and accurately |
| Email | Sends written messages across distances |
| GPS / map app | Finds routes and estimates travel time |
| Smartphone | Combines phone, camera, internet, and apps in one device |
| Streaming video | Delivers video over the internet instead of physical media |
| Online banking | Lets people check accounts and transfer money over the internet |

**Extension cards (optional):**

| Technology card | Quick description |
|---|---|
| AI assistant / chatbot | Generates text or answers questions using patterns learned from data |
| 3D printer | Builds objects layer by layer from a digital design |
| E-reader | Stores and displays many books on one device |

**Teacher note:** These cards are deliberately general and do not include statistics that would need verification. If students research dates or local broadband data, require an official source, a retrieval date, and a citation; mark unverified claims `[UNVERIFIED]`.

---

## Asset 8 — Digital Citizenship Scenario Cards

Cut out the six cards. For each scenario, teams record: (1) the risk, (2) the safest action, (3) who to tell.

| Card | Scenario |
|---|---|
| 8A | You get an email: "Your school account will be locked in 1 hour unless you click this link and enter your password." |
| 8B | A friend posts a photo of you without asking. |
| 8C | A group chat pressures you to share a screenshot of another student's private message. |
| 8D | A free game asks for access to your contacts and location before you can play. |
| 8E | Someone messages you asking for the six-digit code that was just sent to your phone. |
| 8F | A stranger comments on a classmate's photo with an insult and encourages others to join in. |

**Teacher key (summarized):**
- **8A:** Phishing/credential theft → don't click or reply; go to the official site or contact school IT; tell a teacher/trusted adult.
- **8B:** Privacy/digital footprint → ask the friend privately to remove it; get help if it continues.
- **8C:** Privacy breach/harassment → refuse, don't share, support the targeted person, tell a trusted adult.
- **8D:** Unnecessary data collection → deny permissions, don't install, verify with a trusted adult.
- **8E:** Social engineering/account takeover → never share the code; verify via official support/trusted adult.
- **8F:** Cyberbullying → don't join in; support the classmate; report to a teacher/trusted adult; save evidence if needed.

---

## Asset 9 — Impact Analysis Graphic Organizer

Use with Day 7 and Day 9 cases.

**Scenario or technology:** _______________________________________

| Question | Notes |
|---|---|
| Who benefits? How? | |
| Who may be harmed or left out? How? | |
| What accessibility barriers might exist? (visual, hearing, motor, cognitive, language, economic) | |
| What is one specific design fix? | |
| What evidence would help us decide? | |
| Which Catholic Social Teaching theme applies? Why? | |

**Sentence frames for support:**
- "___ benefits because ___."
- "___ may be left out because ___."
- "One fix is ___."
- "The theme of ___ applies because ___."

---

## Asset 10 — Paper Python Trace Card (Day 10 preview)

Use this when no device is available for the optional Python preview.

**Program card A**
```python
print("Hello, Holy Cross!")
print("Computer science is for everyone.")
```

| Line | What the computer does | What the user sees | Stored values |
|---|---|---|---|
| 1 | Run `print` with the text "Hello, Holy Cross!" | Hello, Holy Cross! | — |
| 2 | Run `print` with the text "Computer science is for everyone." | Computer science is for everyone. | — |

**Program card B**
```python
name = input("What is your name? ")
print(f"Welcome to computer science, {name}!")
```

| Line | What the computer does | What the user sees | Stored values |
|---|---|---|---|
| 1 | Display "What is your name?" and wait for input | What is your name? | |
| 1 (cont.) | User types `Maria`; store the text | | `name = "Maria"` |
| 2 | Replace `{name}` with Maria and print | Welcome to computer science, Maria! | `name = "Maria"` |

**Discussion questions:**
1. Which line stores information?
2. What would be stored if the user typed `Jordan`?
3. Why do you think `input()` gives you text instead of a number? (Preview of Unit 1 Day 3.)

**Verified expected outputs:** See `verified_code/unit0/u0_hello.py` and `verified_code/unit0/u0_input_preview.py`; actual outputs are recorded in `verification/verification_report.md`.

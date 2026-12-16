# Introduction to Computer Science — Unit 0 Student Handouts
## Launch: Computational Thinking, Design & Digital Citizenship

**Version:** v0.1 (2026-12-16)
**How to use this packet:** Your teacher will tell you which pages to use each day. You do not need a computer for Unit 0. Keep this packet in your course folder or portfolio.

**Learning targets for Unit 0 — I can:**
- Explain what computer science is and is not.
- Break a problem into smaller steps, spot patterns, and focus on what matters (abstraction).
- Write precise instructions using sequence, decisions, and repetition.
- Test an algorithm with a partner, revise it, and explain what changed.
- Explain how everyday technology hides complicated details.
- Describe how computing affects people and society, and propose fairer, more accessible designs.
- Practice safe, respectful digital citizenship.
- Connect computer science to my own goals and interests.

---

## Reading 1 — What Is Computer Science?

Computer science is the study of how we use computers to solve problems. It is **not just coding**. Coding—writing instructions in a programming language—is one important tool in computer science. Computer science also asks:

- **How do we design steps to solve a problem?** (Algorithms and programming)
- **How do computers and other devices work?** (Computing systems)
- **How do we collect, store, and understand information?** (Data and analysis)
- **How does computing change people and society?** (Impacts of computing)
- **How do computers communicate and stay secure?** (Networks and the internet)

These five areas are connected. A school scheduling app needs an algorithm, a device, data, a network, and careful thinking about privacy and fairness.

### Computer science is for everyone

Computer science is not only for people who started coding young or who love math. People use computer science in art, health care, sports, music, business, engineering, education, public service, and everyday problem-solving. You do not need prior coding experience to succeed in this course. You will build skills step by step, and mistakes are part of learning.

### Stop and think
1. Name one thing computer science includes besides coding.
2. Think of a technology you use or see every day. Which of the five areas does it involve?
3. What is one skill you hope to build this year?

---

## Reading 2 — Think Like a Computer Scientist

Computer scientists use a set of thinking practices to turn messy problems into clear plans. You already use these practices in everyday life.

### 1. Decomposition
**Decomposition** means breaking a big problem into smaller, easier parts. Instead of "Get ready for school," you break it into: check the schedule, pack your bag, make lunch, put on your shoes. Each smaller part is easier to plan and check.

### 2. Pattern recognition
**Pattern recognition** means noticing what repeats or what is similar. If three homework problems all use the same formula, you have found a pattern. If you notice that your alarm fails whenever your phone is on silent, you have found a pattern too.

### 3. Abstraction
**Abstraction** means focusing on the details that matter for the task and hiding the rest. When you press "send" on a message, you do not need to know how the signal travels through wires, towers, and servers. The button hides those details. Good abstraction makes a complex system easier to use. It can also hide problems, so designers have to choose carefully what to show and what to hide.

### 4. Algorithm design
An **algorithm** is a finite, ordered, precise set of steps for solving a problem or completing a task. "Follow the hall to the library" is vague. "Walk 20 steps forward. Turn right at the water fountain. Walk 10 steps forward. Stop at the blue door" is more precise. A computer will follow your instructions exactly, so precision matters.

### Stop and think
1. Give an example of decomposition for a task you do every week.
2. What is one detail a map app hides from you when it gives directions?
3. What is one thing that could go wrong if an instruction is too vague?

---

## Handout: Classroom Robot Challenge

**Goal:** Write a set of instructions that a "robot" can follow to complete a safe classroom task.

**Roles (switch after each round):**
- **Writers (2-3):** Write the instructions.
- **Robot (1 volunteer or teacher):** Follows the instructions *exactly* and does nothing that is not written.
- **Recorder (1):** Writes down where the robot did something unexpected.

**Task examples (teacher chooses):**
- Move one sheet of paper from a desk to a shelf.
- Walk from your desk to the board and draw a square on the board.
- Pick up a marker and place it next to the whiteboard.

**Rules:**
- Keep the task inside the classroom.
- Do not touch the robot; no blindfolds.
- No running or climbing.
- The robot follows instructions literally.

**Round 1 (v1):** Write your steps. Use sequence, and try to include at least one decision ("If ..., then ...") and one repetition ("Repeat ... times").

**Record what happened:**

| Step that caused a problem | What the robot did | Why it was unclear or missing |
|---|---|---|
| | | |
| | | |

**Round 2 (v2):** Rewrite the instructions to fix at least two problems. Underline each change.

**Exit question:** What is one computational thinking practice your team used? Give an example from your instructions.

---

## Reading 3 — Precise Instructions, Flowcharts & Pseudocode

### Three building blocks of algorithms
- **Sequence:** Do steps in order. Example: unlock the door, open it, walk in.
- **Decision:** Choose between paths based on a condition. Example: "If it is raining, take an umbrella. Otherwise, wear a cap."
- **Repetition (loop):** Repeat steps until a condition is met or a number of times is reached. Example: "Repeat 4 times: draw a line and turn right."

### Why ambiguity is a problem
An **ambiguous** instruction can be understood in more than one way. "Put the dishes away" does not say where each dish goes. A computer cannot guess. A person might guess, but two people may guess differently. Precise instructions say **what**, **how much**, **where**, and **when to stop**.

### Flowchart symbols

| Symbol | Shape | Meaning |
|---|---|---|
| Start / End | Oval | Where the algorithm begins or ends |
| Step | Rectangle | An action or process |
| Decision | Diamond | A yes/no or true/false question; arrows leave from each answer |
| Input / Output | Parallelogram | Information coming in or going out |
| Arrow | Line with arrowhead | The direction of flow |

```
[Start] -> [Get a number] -> <Is the number > 10?>
                                 | Yes                         | No
                                 v                             v
                          [Say "Big number"]             [Say "Small number"]
                                 |                             |
                                 +----------> [End] <----------+
```

**Text description of the flowchart above:** Start. Get a number. If the number is greater than 10, say "Big number"; otherwise, say "Small number." End.

### Pseudocode
**Pseudocode** uses plain language and structure to describe an algorithm without worrying about a specific programming language. It can include numbered steps, `IF`, `ELSE`, `WHILE`, and `REPEAT`.

Example:
```
START
  ASK the user for a number
  IF the number is greater than 10 THEN
      PRINT "Big number"
  ELSE
      PRINT "Small number"
  END IF
END
```

### Stop and think
1. Write one precise step that includes a decision.
2. What is the difference between an input/output shape and a step shape in a flowchart?
3. Why might a team use pseudocode before writing code?

---

## Handout 1 — Everyday Algorithm Mini-Design

### The challenge
Choose an everyday task that a specific person needs to complete. Design an algorithm that helps that person complete the task safely and accurately. You are creating a **minimum viable product (MVP)**: a first version that is good enough to test, so you can improve it with feedback.

### Your project must include
- [ ] A **specific user** (fictional is fine; do not use private personal details).
- [ ] A **problem statement** in one or two sentences: what the user needs and why.
- [ ] At least **two constraints** (for example: time, reading level, cost, no phone needed, safety, accessibility).
- [ ] At least **8 precise steps** in order.
- [ ] At least **one decision** (if/then) with a clear yes/no condition.
- [ ] At least **one repetition** (loop) with a clear stopping point.
- [ ] At least **one named abstraction** (a group of steps with a name, such as `CHECK_BAG`, `SET_TIMER`, or `FIND_ROOM`).
- [ ] A **flowchart** or **structured pseudocode**.
- [ ] A **version 1**, a **peer trace record**, a **version 2**, and a **reflection** (3-5 sentences).
- [ ] A **Responsible Design Check**: one group that might have trouble using your algorithm and one improvement.

### Good topics (safe, everyday, non-sensitive)
- A morning routine for a new student.
- Packing a school lunch with a dietary restriction (general, not medical advice).
- Finding a classroom in an unfamiliar building.
- Returning a library book.
- Setting up a quiet study space.
- A turn-taking routine for a card or board game.
- A checklist for a club meeting.

**Do not choose:** medical instructions, emergency procedures, anything involving real personal data, money decisions, or anything unsafe.

### Planning page

**Project title:** ____________________________________________________

**User:** Who is this for? What do they already know or have access to?
__________________________________________________________________

**Problem statement:** What does the user need to do, and what gets in the way?
__________________________________________________________________

**Constraints (at least 2):**
1. ______________________________________________________________
2. ______________________________________________________________

**Named abstraction(s):** What group of steps will you name?
__________________________________________________________________

**Decision(s):** What question will the algorithm ask? What happens for yes and no?
__________________________________________________________________

**Repetition:** What repeats, and when does it stop?
__________________________________________________________________

### Version 1 template (use a separate page for your flowchart or pseudocode)

```
START
  1. ...
  2. ...
  3. IF ... THEN
         ...
     ELSE
         ...
  4. REPEAT ... UNTIL ...
  5. CALL <named step>
END
```

### Checklist before peer trace
- [ ] Every step says what to do, and includes where/when/how much if needed.
- [ ] Every decision has a clear yes/no question.
- [ ] Every loop has a stopping point.
- [ ] The user, problem, and constraints are written at the top.
- [ ] Steps are numbered or connected with arrows.

### Peer Trace and Feedback Record

**Designer:** ______________________  **Tester:** ______________________

**Instructions for the tester:** Act like a computer. Read each step literally. Do not fill in missing details. Mark anything unclear or impossible with a `?`.

| Step number | What I did or expected | Was it clear? (yes / ?) | Specific suggestion |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |
| | | | |

**One question I want to ask the designer:**
__________________________________________________________________

**What I liked (specific):**
__________________________________________________________________

**What could be clearer (specific):**
__________________________________________________________________

### Version 2 revision notes
What did I change from v1 to v2?

| Change | Why I made it (which feedback or test caused it) |
|---|---|
| | |
| | |

### Reflection (3-5 sentences)
Use these sentence frames if they help:
- "In version 1, my algorithm ___."
- "My tester noticed that ___."
- "In version 2, I changed ___ because ___."
- "One thing I would test next is ___."

### Responsible Design Check

Who might have trouble using my algorithm? Think about reading level, vision, hearing, language, time, technology access, or physical ability.
__________________________________________________________________

What is one change that would make my algorithm easier or fairer to use?
__________________________________________________________________

### Rubric we will use (student-friendly version)
- **User and problem:** I described a specific user, what they need, and real constraints.
- **Algorithm precision:** My steps are clear, complete, and easy to follow. They include a decision, a repetition, and a named abstraction.
- **Testing and revision:** I tested v1 with a partner, recorded specific feedback, and made clear improvements in v2.
- **Reflection and responsible design:** I explained what changed and why, and identified one way to make the design more accessible or fair.

---

## Reading 4 — How Computing Works: Input, Process, Output & Abstraction

Computers seem complicated, but many systems follow a simple pattern:

**Input → Process → Output**

| System | Input | Process | Output |
|---|---|---|---|
| Calculator | Buttons you press | Computes the result | Number on the screen |
| Microwave | Time and power setting | Controller runs a program | Heat produced |
| Traffic light | Timer + car sensor | Decides which light to show | Red, yellow, or green light |
| Map app | Start and destination | Calculates a route | Directions on a screen |

### Layers and abstraction
Most computing systems are built in layers. A user touches the **interface** (buttons, screen, voice). The interface sends information to **software**, which may talk to an **operating system**, which controls **hardware** (chips, sensors, motors, radios).

Each layer hides details from the layer above it. That is **abstraction**. Abstraction makes systems easier to use and lets people build on parts they did not create. It also means a problem can be hidden: if an app shows "something went wrong" without explaining what to do, the user cannot fix it.

### Everyday Abstractions worksheet
Choose one object: traffic light, ATM, e-reader, car dashboard, vending machine, or digital watch.

Draw 3-4 layers for your object. Label which parts are visible to the user and which are hidden.

1. **User action (input):** ______________________________
2. **Interface:** ______________________________
3. **Software / logic (process):** ______________________________
4. **Hardware / output:** ______________________________

Complete the sentence: "When you ________________, the system hides ________________ so that ________________."

What could go wrong if the system hides something the user needs to know?
__________________________________________________________________

---

## Reading 5 — Computing Changes Society

People create computing technologies to solve problems. But every technology also changes how people live, work, learn, and communicate. Those changes can be helpful, harmful, or uneven.

### A problem → technology → impact pattern
- People needed faster, more accurate calculations, so they built calculators and early computers.
- People needed to send messages across long distances, so they developed email and messaging.
- People needed to find their way in new places, so they used GPS and map apps.
- People needed to store and share large amounts of information, so cloud services and streaming developed.
- People are now building AI tools to summarize, generate, and predict, which raises new questions about accuracy, bias, and responsibility.

Technology does not develop in a vacuum. **Society shapes technology**: who can afford it, what infrastructure exists, what laws and school rules apply, and what people value. **Technology also shapes society**: it changes jobs, communication, privacy, and access to services.

### The digital divide
The **digital divide** is the gap between people who have comfortable access to computing and people who do not. Access is not just about owning a phone. It includes:
- reliable internet and enough data,
- a usable device,
- skills and confidence,
- time and a quiet place to work,
- language and accessibility support,
- help when something breaks.

A tool that works only on a fast phone with a paid data plan can exclude people who do not have those things. Good design considers who might be left out.

### Environmental impacts
Computing uses energy and natural resources. Making devices requires materials and manufacturing; using devices uses electricity; discarding devices creates electronic waste. Designers and users can reduce harm through longer-lasting devices, repair, recycling, and using tools only when they help.

### Stop and think
1. Pick one technology from the list above. What problem did it solve?
2. Name one group that might have benefited more than another. Why?
3. What is one question you would ask before saying a technology is "good for everyone"?

---

## Reading 6 — Digital Citizenship, Privacy & Online Safety

**Digital citizenship** means using technology safely, respectfully, and responsibly. Your online choices affect you, other people, and your community.

### Your digital footprint
Your **digital footprint** is the trail of information you leave online: posts, comments, photos, messages, searches, and information others share about you. Digital information can be copied, shared, and stored for a long time. Before posting, ask:
- Would I be comfortable if a teacher, coach, or future employer saw this?
- Does this share someone else's private information or photo without permission?
- Is this accurate, kind, and necessary?

### Privacy habits
- Check what information an app or website asks for before signing up. Does a game really need your contacts or location?
- Use strong, unique **passphrases**: long (for example, four unrelated words), not based on personal details, and different for important accounts.
- Never share passwords or verification codes. School staff and legitimate companies will not ask for your password.
- Review privacy settings. "Private browsing" reduces local history; it does not make you invisible to websites or networks.
- Log out of shared devices.

### Phishing and social engineering
**Phishing** is when someone tries to trick you into sharing information or clicking a harmful link. **Social engineering** is when someone manipulates you into doing something unsafe by using trust, fear, urgency, or a fake story.

**Red flags:**
- Extreme urgency or threats ("Your account will be closed in 1 hour!").
- Unusual sender address or a message that does not match how the person normally communicates.
- Requests for passwords, verification codes, payment, or personal information.
- Links that do not match the real website, or unexpected attachments.
- Offers that are too good to be true.

**Safe response:** Do not click, reply, or share information. Verify through a separate, trusted channel (for example, go to the official website or call the school office). Tell a trusted adult or school staff member. Report the message if possible.

### Respectful communication
Treat people with dignity online. Do not spread rumors, harass, or share someone's private information. If you see cyberbullying, do not join in; support the person and tell a trusted adult. **Rights and responsibilities** go together: you have the right to be safe online and the responsibility to help keep others safe.

### School acceptable-use expectations
Follow the school's acceptable-use policy whenever you use school devices or networks. This includes using devices for learning, protecting your accounts, respecting other people's files and privacy, and reporting problems to a teacher or school office. Your teacher will share the current policy.

### Scenario practice
For each scenario, write: (1) the risk, (2) the safest action, and (3) who to tell.

1. You get an email saying your school account will be locked unless you click a link and enter your password today.
2. A friend posts a photo of you without asking.
3. A group chat pressures you to share a screenshot of another student's private message.
4. A free game asks for access to your contacts and location.
5. Someone messages you asking for the six-digit code sent to your phone.

### Digital Citizenship Plan
- Three habits I will use:
  1. ____________________________________________________________
  2. ____________________________________________________________
  3. ____________________________________________________________
- One way I can help a friend or family member stay safer online:
  ______________________________________________________________
- One way I can be a respectful upstander online:
  ______________________________________________________________

---

## Reading 7 — Computing Impacts, Accessibility, AI & Catholic Social Teaching

### An impact lens
When we evaluate a computing design or decision, we can ask four questions:
1. **Who benefits?** Who gains time, money, safety, access, or opportunity?
2. **Who is harmed or left out?** Consider privacy, cost, accessibility, skills, and access to the internet.
3. **What could be improved?** What specific design change would reduce harm or widen access?
4. **Who decides?** Who has a voice in the design, and whose voice is missing?

### Accessibility and inclusive design
**Accessibility** means making sure people with different abilities, languages, and situations can use a tool. Barriers can be:
- **Visual:** small text, low contrast, images with no text description.
- **Hearing:** audio with no captions or transcript.
- **Motor:** tiny buttons, mouse-only controls, timed tasks that cannot be extended.
- **Cognitive:** confusing instructions, too much information at once, unclear errors.
- **Language:** jargon, idioms, or text above the reader's level.
- **Economic:** requiring a paid device, data plan, or software.

**Inclusive design** builds solutions for varied users from the start. Examples: captions, alt text, high-contrast colors, keyboard navigation, plain language, multiple ways to get help, and a paper or phone option. Accessibility is both an ethical commitment to **human dignity** and a practical way to make tools work better for everyone.

### What AI is—and is not
Artificial intelligence (AI) systems are computer programs that perform tasks that usually require human-like judgment, such as recognizing patterns, translating text, recommending content, or generating text and images.

Most modern AI systems **learn from data**:
1. They are given many examples (training data).
2. They find patterns in the data.
3. They use those patterns to make a prediction or produce an output.

AI is not magic, and it does not "know" truth the way a careful researcher does. An AI system can be **wrong**, **outdated**, or **biased** if its data is limited or unfair. A fluent answer can still contain errors. People remain responsible for checking facts, protecting privacy, and treating others fairly. When you use AI-generated text, code, or images, verify them against reliable sources and follow your school's rules for citing help.

### Practice: evaluate an AI-style summary
**Source text (teacher-created):**
> "The Parish Food Drive runs Saturday, November 14, from 9:00 a.m. to 1:00 p.m. in the Parish Hall. Please bring canned fruit, pasta, and rice. Do not bring glass containers. Contact the parish office by Thursday if you need a ride."

**AI-style summary (teacher-created):**
> "The Parish Food Drive is this Sunday from 10:00 a.m. to 2:00 p.m. Bring canned fruit, pasta, rice, and glass containers. No need to contact anyone for a ride."

**Your job:** Circle or list at least three errors in the summary. Explain why a reader who trusted the summary could be harmed or inconvenienced.

1. ______________________________________________________________
2. ______________________________________________________________
3. ______________________________________________________________

### Catholic Social Teaching as an ethics lens
Catholic Social Teaching offers themes that help us reason about technology and its effects on people. These are not extra computer science standards; they are a lens for asking better questions.

| Theme | Question it raises about computing |
|---|---|
| Life and Dignity of the Human Person | Does this design respect each person's dignity and safety? |
| Call to Family, Community, and Participation | Does this tool help people participate in community life, or does it exclude them? |
| Rights and Responsibilities | Who has the right to access, privacy, and safety? Who has the responsibility to protect others? |
| Option for the Poor and Vulnerable | Does the design work for people with the least access or the greatest needs? |
| Dignity of Work and Rights of Workers | How does automation affect workers and the quality of their work? |
| Solidarity | Does the tool strengthen care across differences, or divide people? |
| Care for God's Creation | What are the environmental costs of this technology, and how can we reduce them? |

### My Responsible Design Check (for my Everyday Algorithm)
Who might have difficulty using my algorithm? Why?
__________________________________________________________________

What is one change that would make it easier or fairer to use?
__________________________________________________________________

Which Catholic Social Teaching theme connects to my change? How?
__________________________________________________________________

---

## Unit 0 Glossary

| Term | Plain-language definition |
|---|---|
| Abstraction | Focusing on the details that matter and hiding unnecessary details. |
| Algorithm | A finite, ordered, precise set of steps for solving a problem or completing a task. |
| Ambiguity | A step that can be understood in more than one way. |
| Computer science | The study of computing: algorithms, programming, systems, data, networks, and impacts. |
| Constraint | A limit on a design, such as time, cost, reading level, safety, or available tools. |
| Decision | A step that chooses between paths using a condition ("if/then"). |
| Decomposition | Breaking a large problem into smaller, manageable parts. |
| Digital citizenship | Using technology safely, respectfully, and responsibly. |
| Digital divide | Unequal access to devices, internet, skills, time, and support for using technology. |
| Digital footprint | The trail of information you leave online. |
| Flowchart | A diagram that shows the steps and paths in an algorithm using standard symbols. |
| Human-centered design | Designing a tool by understanding the people who will use it, testing with them, and improving it. |
| Input | Information that goes into a system. |
| Minimum viable product (MVP) | A first, testable version of a product that is good enough to get feedback and improve. |
| Output | Information or action that comes out of a system. |
| Pattern recognition | Noticing repeated or similar structures that help solve a problem. |
| Phishing | A scam that tries to trick you into sharing information or clicking a harmful link. |
| Process | The work a system does between input and output. |
| Pseudocode | Structured plain-language steps that describe an algorithm without a specific programming language. |
| Repetition (loop) | Repeating steps until a condition is met or a set number of times. |
| Sequence | Doing steps in order. |
| Social engineering | Manipulating a person into unsafe actions using trust, fear, or urgency. |

---

## Unit 0 Self-Assessment

Rate yourself: **4 = I can teach it**, **3 = I can do it alone**, **2 = I need a hint**, **1 = I need help**.

| I can... | Before | After | Evidence I can point to |
|---|---|---|---|
| Explain what computer science includes beyond coding | | | |
| Use decomposition, pattern recognition, abstraction, and algorithm design | | | |
| Write a precise algorithm with a decision and a loop | | | |
| Trace a partner's algorithm and give useful feedback | | | |
| Revise an algorithm from v1 to v2 and explain why | | | |
| Explain abstraction using an everyday example | | | |
| Describe how a computing technology affected society | | | |
| Practice safe digital citizenship and identify phishing red flags | | | |
| Evaluate a design for accessibility, fairness, and CST themes | | | |
| Connect computer science to my goals or interests | | | |

**One thing I am proud of from Unit 0:**
__________________________________________________________________

**One question I still have:**
__________________________________________________________________

---

## Optional Preview — What a Program Looks Like

A **program** is an algorithm written in a language a computer can run. Python is a popular programming language. You will learn much more in Unit 1.

This two-line program displays two messages:
```python
print("Hello, Holy Cross!")
print("Computer science is for everyone.")
```

When run in Python 3, it displays:
```text
Hello, Holy Cross!
Computer science is for everyone.
```

This program asks for a name and uses it in a message:
```python
name = input("What is your name? ")
print(f"Welcome to computer science, {name}!")
```

If the user types `Maria`, the program displays:
```text
What is your name? Welcome to computer science, Maria!
```

**Paper trace fallback (no device needed):**

| Step | What happens | Stored values |
|---|---|---|
| 1 | Run `print("Hello, Holy Cross!")` | — |
| 2 | Display: Hello, Holy Cross! | — |
| 3 | Run `input("What is your name? ")`; user types Maria | `name = "Maria"` |
| 4 | Display: Welcome to computer science, Maria! | `name = "Maria"` |

**Look closely:** `input()` returns the text the user typed. In Unit 1 you will learn why that matters when you do math with a number the user enters.

**Exit question:** What is one question you still have about computing?
__________________________________________________________________

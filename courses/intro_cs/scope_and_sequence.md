# Introduction to Computer Science - Draft Scope and Sequence

Draft v0.1 (2026-12-16). 36 instructional weeks, 5 class meetings per week assumed.
Working assumptions: full-year elective, 1.0 credit, grades 11-12, no prior CS, 45-50 minute periods.
Confirm schedule slot, period length, credit classification, device/OS and software-install policy
before finalizing. Week counts include built-in buffer; if periods are shorter or days are lost,
protect Units 1, 3, 4 and 7 first and compress Unit 6 activities (not its standards coverage).

Anchor pack: `../../standards/cs_anchor_pack.md`. Priority standards have mastery assessments;
every KAS CS high school standard (51) and every 2026 CSTA high school foundational standard (46)
is referenced at least once across the units. Per-unit detailed evidence is in
`standards_traceability.csv` (to be completed with lesson-level evidence as units are built).

| Unit | Weeks | Title | Essential question | Project / major assessment |
|---|---|---|---|---|
| U0 | 2 | Launch: Computational Thinking, Design & Digital Citizenship | What is computer science, and how do we turn a problem into a plan a computer can follow? | Everyday Algorithm mini-design + peer trace (formative). |
| U1 | 6 | Algorithms & Programming Foundations in Python | How do we express logic precisely so a computer can execute it? | Interactive Tool (quiz, converter, probability game, or similar) with a one-page design plan, code, and test evidence. |
| U2 | 4 | Functions, Modular Design & Teamwork | How do we break big problems into reusable, testable parts, and how do teams do that well? | Modular App Sprint: a small team-built tool (may feed the capstone or later projects). |
| U3 | 5 | Data Structures, Files & Data Collection | How do we store, organize, and ethically collect data so it can be used and trusted? | Data Collection & Cleaning: a team dataset (synthetic or locally collected; no personal data). |
| U4 | 4 | Data Analysis, Modeling & Visualization | How do we turn data into evidence and communicate it honestly? | Data Investigation & Interactive Visualization: a community-relevant or school-approved dataset, with citations and a one-page data story. |
| U5 | 5 | Computing Systems, Networks & Cybersecurity | How do computers and networks work, and how do we protect them and ourselves? | Security & Network Community Brief: recommendations for a fictional school or parish organization, weighing usability, cost, feasibility, privacy and ethics. |
| U6 | 5 | Impacts of Computing, AI Literacy & Responsible Design | Who benefits, who is harmed, and how should we design and use software and AI responsibly? | Responsible Design Brief: propose a human-centered computing solution (with AI/data components) for a local need, with benefits/harms analysis and accessibility plan. |
| U7 | 4 | Capstone: Build, Test & Communicate | How can we design, build, and improve a computing artifact that serves a real need? | Capstone: individual or team artifact (tool, data story, AI-literacy resource, or school/parish automation) that is low-cost and privacy-safe; optional service-hours linkage. |
| U8 | 1 | Buffer, Review & Showcase | What did we learn, and how do we show it? | Showcase of selected artifacts. |

## Unit details

### U0 - Launch: Computational Thinking, Design & Digital Citizenship (2 weeks)

**Essential question:** What is computer science, and how do we turn a problem into a plan a computer can follow?

**Core topics:** What CS is and is not; computational thinking (decomposition, pattern recognition, abstraction, algorithm design); flowcharts, pseudocode and unplugged algorithms; human-centered design; digital citizenship and school acceptable-use norms; growth mindset, debugging as learning; first look at the Python environment (or unplugged fallback).

**Key activities:** Unplugged algorithm task (e.g., peanut-butter sandwich or classroom robot); design a routine as a flowchart; team-norms and studio-culture charter; guided tour of the Python environment or teacher-approved browser tools; baseline diagnostic (not graded); portfolio/notebook setup.

**Assessments:** Non-graded diagnostic; exit tickets; team charter; Everyday Algorithm mini-task.

**Project:** Everyday Algorithm mini-design + peer trace (formative).

**KAS CS 2018 codes:** [H-AP-02](../../standards/standards_reference.md#std-h-ap-02), [H-AP-07](../../standards/standards_reference.md#std-h-ap-07), [H-CS-01](../../standards/standards_reference.md#std-h-cs-01), [H-IC-02](../../standards/standards_reference.md#std-h-ic-02), [H-IC-03](../../standards/standards_reference.md#std-h-ic-03)

**CSTA 2026 codes:** [HS-ALG-IM-09](../../standards/standards_reference.md#std-hs-alg-im-09), [HS-SOC-CE-46](../../standards/standards_reference.md#std-hs-soc-ce-46), [HS-SOC-HI-38](../../standards/standards_reference.md#std-hs-soc-hi-38)

**Note:** do not assume devices in week 1; all launch activities have an unplugged version.

### U1 - Algorithms & Programming Foundations in Python (6 weeks)

**Essential question:** How do we express logic precisely so a computer can execute it?

**Core topics:** Variables, data types and input/output; expressions and operators; Boolean logic and conditionals; definite and indefinite loops; tracing, debugging, and systematic troubleshooting; algorithm design; evaluating efficiency, correctness and clarity; reading code and trace tables.

**Key activities:** Guided code-alongs; pair programming; Parsons problems; trace-table warm-ups; debugging challenges; code-reading tasks; short lecture bursts with immediate practice; optional offline paper code tracing.

**Assessments:** Weekly code labs; practical quiz (write/trace/fix small programs); debugging-log entries; mini-program with planning record and tests.

**Project:** Interactive Tool (quiz, converter, probability game, or similar) with a one-page design plan, code, and test evidence.

**KAS CS 2018 codes:** [H-AP-05](../../standards/standards_reference.md#std-h-ap-05), [H-AP-06](../../standards/standards_reference.md#std-h-ap-06), [H-AP-13](../../standards/standards_reference.md#std-h-ap-13), [H-AP-14](../../standards/standards_reference.md#std-h-ap-14), [H-AP-23](../../standards/standards_reference.md#std-h-ap-23), [H-CS-03](../../standards/standards_reference.md#std-h-cs-03)

**CSTA 2026 codes:** [HS-ALG-PS-01](../../standards/standards_reference.md#std-hs-alg-ps-01), [HS-ALG-PS-02](../../standards/standards_reference.md#std-hs-alg-ps-02), [HS-ALG-PS-03](../../standards/standards_reference.md#std-hs-alg-ps-03), [HS-PRO-RD-17](../../standards/standards_reference.md#std-hs-pro-rd-17), [HS-PRO-TR-19](../../standards/standards_reference.md#std-hs-pro-tr-19)

### U2 - Functions, Modular Design & Teamwork (4 weeks)

**Essential question:** How do we break big problems into reusable, testable parts, and how do teams do that well?

**Core topics:** Functions with parameters and return values; decomposition; scope; modules, libraries and APIs; docstrings and code documentation; refactoring; version control concepts, IDEs and collaborative workflows; team roles and peer review; user feedback and iterative refinement; recursion as an enrichment topic; comparing languages (Python vs block-based/other).

**Key activities:** Refactor a single large program into functions; library scavenger hunt; peer code review with a rubric; team sprint with defined roles; bug triage; gallery walk of function designs.

**Assessments:** Refactor deliverable; code-review participation and quality; quiz on functions, scope and tracing; team sprint checklist.

**Project:** Modular App Sprint: a small team-built tool (may feed the capstone or later projects).

**KAS CS 2018 codes:** [H-AP-03](../../standards/standards_reference.md#std-h-ap-03), [H-AP-08](../../standards/standards_reference.md#std-h-ap-08), [H-AP-09](../../standards/standards_reference.md#std-h-ap-09), [H-AP-10](../../standards/standards_reference.md#std-h-ap-10), [H-AP-11](../../standards/standards_reference.md#std-h-ap-11), [H-AP-16](../../standards/standards_reference.md#std-h-ap-16), [H-AP-17](../../standards/standards_reference.md#std-h-ap-17), [H-AP-18](../../standards/standards_reference.md#std-h-ap-18), [H-AP-19](../../standards/standards_reference.md#std-h-ap-19), [H-AP-21](../../standards/standards_reference.md#std-h-ap-21), [H-AP-22](../../standards/standards_reference.md#std-h-ap-22), [H-AP-24](../../standards/standards_reference.md#std-h-ap-24)

**CSTA 2026 codes:** [HS-PRO-PD-12](../../standards/standards_reference.md#std-hs-pro-pd-12), [HS-PRO-PD-13](../../standards/standards_reference.md#std-hs-pro-pd-13), [HS-PRO-PD-14](../../standards/standards_reference.md#std-hs-pro-pd-14), [HS-PRO-PD-15](../../standards/standards_reference.md#std-hs-pro-pd-15), [HS-PRO-RD-18](../../standards/standards_reference.md#std-hs-pro-rd-18), [HS-PRO-TR-20](../../standards/standards_reference.md#std-hs-pro-tr-20), [HS-SOC-CE-45](../../standards/standards_reference.md#std-hs-soc-ce-45), [HS-ALG-IM-10](../../standards/standards_reference.md#std-hs-alg-im-10), [HS-ALG-IM-11](../../standards/standards_reference.md#std-hs-alg-im-11)

### U3 - Data Structures, Files & Data Collection (5 weeks)

**Essential question:** How do we store, organize, and ethically collect data so it can be used and trusted?

**Core topics:** Lists, tuples, dictionaries and strings; reading and writing CSV/text files; data organization and storage tradeoffs; database design concepts; planning data collection; data quality, cleaning and validation; privacy, consent, intellectual property and licenses; data dictionaries.

**Key activities:** Data dictionary creation; CSV cleaning lab in Python; dictionary-based inventory project; privacy and licensing scenario cards; dataset critique; file-management practice.

**Assessments:** Data cleaning lab; file I/O and data-structure quiz; privacy/scenario response; data dictionary review.

**Project:** Data Collection & Cleaning: a team dataset (synthetic or locally collected; no personal data).

**KAS CS 2018 codes:** [H-AP-15](../../standards/standards_reference.md#std-h-ap-15), [H-AP-20](../../standards/standards_reference.md#std-h-ap-20), [H-DA-01](../../standards/standards_reference.md#std-h-da-01), [H-DA-02](../../standards/standards_reference.md#std-h-da-02), [H-DA-03](../../standards/standards_reference.md#std-h-da-03), [H-DA-04](../../standards/standards_reference.md#std-h-da-04), [H-DA-05](../../standards/standards_reference.md#std-h-da-05), [H-DA-06](../../standards/standards_reference.md#std-h-da-06), [H-DA-07](../../standards/standards_reference.md#std-h-da-07), [H-IC-04](../../standards/standards_reference.md#std-h-ic-04), [H-IC-07](../../standards/standards_reference.md#std-h-ic-07)

**CSTA 2026 codes:** [HS-PRO-VD-16](../../standards/standards_reference.md#std-hs-pro-vd-16), [HS-DAT-DC-21](../../standards/standards_reference.md#std-hs-dat-dc-21), [HS-DAT-DC-22](../../standards/standards_reference.md#std-hs-dat-dc-22), [HS-DAT-DC-23](../../standards/standards_reference.md#std-hs-dat-dc-23), [HS-DAT-DC-24](../../standards/standards_reference.md#std-hs-dat-dc-24)

### U4 - Data Analysis, Modeling & Visualization (4 weeks)

**Essential question:** How do we turn data into evidence and communicate it honestly?

**Core topics:** Summary statistics and distributions; detecting patterns and outliers; computational models and simulations; model assumptions and limitations; honest and accessible visualization (design, color, alt text, labels); interactive data visuals; using evidence to support a claim; data storytelling.

**Key activities:** Chart critique (bad chart to good chart); Python/spreadsheet analysis lab; simulation (dice, queue, population, or similar); interactive visualization build; data-story workshop.

**Assessments:** Data investigation report and visualization artifact; analysis quiz; peer critique using a rubric.

**Project:** Data Investigation & Interactive Visualization: a community-relevant or school-approved dataset, with citations and a one-page data story.

**KAS CS 2018 codes:** [H-DA-04](../../standards/standards_reference.md#std-h-da-04), [H-DA-05](../../standards/standards_reference.md#std-h-da-05), [H-DA-06](../../standards/standards_reference.md#std-h-da-06), [H-DA-07](../../standards/standards_reference.md#std-h-da-07), [H-DA-08](../../standards/standards_reference.md#std-h-da-08), [H-DA-09](../../standards/standards_reference.md#std-h-da-09), [H-IC-07](../../standards/standards_reference.md#std-h-ic-07)

**CSTA 2026 codes:** [HS-DAT-DC-21](../../standards/standards_reference.md#std-hs-dat-dc-21), [HS-DAT-DI-25](../../standards/standards_reference.md#std-hs-dat-di-25), [HS-DAT-DI-26](../../standards/standards_reference.md#std-hs-dat-di-26), [HS-DAT-IM-27](../../standards/standards_reference.md#std-hs-dat-im-27), [HS-DAT-IM-28](../../standards/standards_reference.md#std-hs-dat-im-28)

### U5 - Computing Systems, Networks & Cybersecurity (5 weeks)

**Essential question:** How do computers and networks work, and how do we protect them and ourselves?

**Core topics:** Abstraction, hardware/software layers, and OS roles; logic, input, and output; systematic troubleshooting; the internet as a network of networks (packets, routers, switches, addressing, DNS); bandwidth, latency and topology; malware and social engineering; security measures, tradeoffs and defense-in-depth; laws, privacy, and responsible disclosure; device capabilities and limitations.

**Key activities:** Paper CPU and Boolean-logic lab; internet-journey role-play; packet-routing simulation; phishing and social-engineering analysis using safe samples; security audit of a fictional scenario; network troubleshooting cases; device capabilities lab if devices are available.

**Assessments:** Systems and networking quiz; defensive security recommendation memo; troubleshooting practical; lab notebook.

**Project:** Security & Network Community Brief: recommendations for a fictional school or parish organization, weighing usability, cost, feasibility, privacy and ethics.

**KAS CS 2018 codes:** [H-CS-02](../../standards/standards_reference.md#std-h-cs-02), [H-CS-04](../../standards/standards_reference.md#std-h-cs-04), [H-CS-05](../../standards/standards_reference.md#std-h-cs-05), [H-NI-01](../../standards/standards_reference.md#std-h-ni-01), [H-NI-02](../../standards/standards_reference.md#std-h-ni-02), [H-NI-03](../../standards/standards_reference.md#std-h-ni-03), [H-NI-04](../../standards/standards_reference.md#std-h-ni-04), [H-NI-05](../../standards/standards_reference.md#std-h-ni-05)

**CSTA 2026 codes:** [HS-SYS-HW-29](../../standards/standards_reference.md#std-hs-sys-hw-29), [HS-SYS-HW-30](../../standards/standards_reference.md#std-hs-sys-hw-30), [HS-SYS-SE-31](../../standards/standards_reference.md#std-hs-sys-se-31), [HS-SYS-SE-32](../../standards/standards_reference.md#std-hs-sys-se-32), [HS-SYS-SE-33](../../standards/standards_reference.md#std-hs-sys-se-33), [HS-SYS-NT-34](../../standards/standards_reference.md#std-hs-sys-nt-34), [HS-SYS-NT-35](../../standards/standards_reference.md#std-hs-sys-nt-35), [HS-SYS-IM-36](../../standards/standards_reference.md#std-hs-sys-im-36), [HS-SYS-IM-37](../../standards/standards_reference.md#std-hs-sys-im-37)

**Note:** defensive security only; no exploitation instructions or live attack tools.

### U6 - Impacts of Computing, AI Literacy & Responsible Design (5 weeks)

**Essential question:** Who benefits, who is harmed, and how should we design and use software and AI responsibly?

**Core topics:** What AI/ML is (training data, models, prediction, probabilistic vs deterministic); strengths and limits of generative AI; bias, fairness, accuracy, privacy, misinformation; evaluating AI-generated code and text; academic integrity, attribution, licensing and open source; digital divide; accessibility and inclusive design; historical and policy trajectories; Catholic Social Teaching ethics lens (human dignity, common good, option for the poor, care for creation); computing careers.

**Key activities:** Data-bias and "how models see" lab; evaluate AI-generated code and explanations against tests; accessibility audit of a real site/document; technology-impact timeline; policy debate; build class AI-use guidelines; human-centered design brief.

**Assessments:** AI output evaluation memo; accessibility audit; ethics position paper or debate; unit quiz.

**Project:** Responsible Design Brief: propose a human-centered computing solution (with AI/data components) for a local need, with benefits/harms analysis and accessibility plan.

**KAS CS 2018 codes:** [H-AP-01](../../standards/standards_reference.md#std-h-ap-01), [H-AP-12](../../standards/standards_reference.md#std-h-ap-12), [H-IC-01](../../standards/standards_reference.md#std-h-ic-01), [H-IC-05](../../standards/standards_reference.md#std-h-ic-05), [H-IC-06](../../standards/standards_reference.md#std-h-ic-06), [H-IC-08](../../standards/standards_reference.md#std-h-ic-08), [H-DA-09](../../standards/standards_reference.md#std-h-da-09)

**CSTA 2026 codes:** [HS-ALG-PS-04](../../standards/standards_reference.md#std-hs-alg-ps-04), [HS-ALG-PS-05](../../standards/standards_reference.md#std-hs-alg-ps-05), [HS-ALG-ML-06](../../standards/standards_reference.md#std-hs-alg-ml-06), [HS-ALG-ML-07](../../standards/standards_reference.md#std-hs-alg-ml-07), [HS-ALG-ML-08](../../standards/standards_reference.md#std-hs-alg-ml-08), [HS-ALG-IM-09](../../standards/standards_reference.md#std-hs-alg-im-09), [HS-DAT-IM-27](../../standards/standards_reference.md#std-hs-dat-im-27), [HS-DAT-IM-28](../../standards/standards_reference.md#std-hs-dat-im-28), [HS-SOC-HI-39](../../standards/standards_reference.md#std-hs-soc-hi-39), [HS-SOC-ET-40](../../standards/standards_reference.md#std-hs-soc-et-40), [HS-SOC-ET-41](../../standards/standards_reference.md#std-hs-soc-et-41), [HS-SOC-ET-42](../../standards/standards_reference.md#std-hs-soc-et-42), [HS-SOC-HU-43](../../standards/standards_reference.md#std-hs-soc-hu-43), [HS-SOC-HU-44](../../standards/standards_reference.md#std-hs-soc-hu-44), [HS-SYS-IM-37](../../standards/standards_reference.md#std-hs-sys-im-37)

**Note:** AI literacy is conceptual and evaluative, not model-building from scratch; no paid AI subscriptions required.

### U7 - Capstone: Build, Test & Communicate (4 weeks)

**Essential question:** How can we design, build, and improve a computing artifact that serves a real need?

**Core topics:** Project scoping and user research; design process; prototyping and iteration; testing and usability feedback; documentation; portfolio assembly; presentation and defense; service and ethics reflection.

**Key activities:** Capstone sprints with checkpoints; peer usability reviews; portfolio curation; exhibition/pitch; individual conferences.

**Assessments:** Capstone product and process portfolio; demo/interview; final reflection; portfolio defense (replaces a traditional final exam).

**Project:** Capstone: individual or team artifact (tool, data story, AI-literacy resource, or school/parish automation) that is low-cost and privacy-safe; optional service-hours linkage.

**KAS CS 2018 codes:** [H-AP-04](../../standards/standards_reference.md#std-h-ap-04), [H-CS-01](../../standards/standards_reference.md#std-h-cs-01), [H-IC-05](../../standards/standards_reference.md#std-h-ic-05)

**CSTA 2026 codes:** [HS-ALG-IM-11](../../standards/standards_reference.md#std-hs-alg-im-11), [HS-ALG-IM-09](../../standards/standards_reference.md#std-hs-alg-im-09), [HS-SOC-ET-42](../../standards/standards_reference.md#std-hs-soc-et-42), [HS-PRO-TR-20](../../standards/standards_reference.md#std-hs-pro-tr-20)

### U8 - Buffer, Review & Showcase (1 week)

**Essential question:** What did we learn, and how do we show it?

**Core topics:** Review, catch-up, portfolio finishing, showcase; teacher conferences; next-step pathways (next CS course, dual credit, careers).

**Key activities:** Review games; portfolio peer review; showcase; reflection and goal-setting.

**Assessments:** Portfolio completion; reflection; no new content.

**Project:** Showcase of selected artifacts.

**Note:** buffer/exhibition; no new standards. Use for portfolio completion, retakes, and showcase.

## Pacing guardrails

- The weekly order is a recommendation, not a lockstep. Keep the sequence: programming basics before
  functions/data; data collection/cleaning before analysis; systems/security before impacts/AI; capstone last.
- Re-entry after interruptions: use 10-minute retrieval starters from prior units; maintain a running
  "debugging log" and portfolio so transfer does not depend on memory alone.
- If a topic needs more time, borrow from U8 buffer first, then trim optional extension activities
  (e.g., recursion enrichment, interactive visualization depth), not priority-anchor assessments.
- Every unit has at least one unplugged/paper fallback and one device-based option to survive device or
  network outages.


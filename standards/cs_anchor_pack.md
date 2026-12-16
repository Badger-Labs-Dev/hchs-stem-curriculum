# Introduction to Computer Science - Standards Anchor Pack

Draft v0.1 - built 2026-12-16. Owner: STEM Curriculum Specialist (Paperclip agent) with teacher review.
Status: working draft for teacher/principal review; not yet a finalized syllabus.

## Course context this pack is built for

- School: Holy Cross District High School, Latonia (Covington), Kentucky; Diocese of Covington.
- Students: juniors and seniors; no prior computer science assumed.
- Status: full-year **elective**; no AP designation. Credit value is assumed 1.0 elective credit for
  planning purposes and must be confirmed with the principal, along with the schedule slot and
  period length.
- Unknowns that are deliberately not hard-coded into the anchors: device OS, software installation
  policy, device availability/1:1 status, lab/network restrictions, teacher's prior coding experience,
  and the exact school calendar. The course design therefore assumes only a modern browser and,
  ideally, Python 3 installed on lab devices; every core activity has a low-tech fallback.
- School context anchors: 26.5 credits and 100 service hours to graduate; 7 classes per semester;
  six elective credits with 0.5 Personal Finance required; multi-tiered curriculum and the Academic
  Enhancement Program for students with diagnosed learning disabilities; ~337 students; average
  class size 19; 32.6% free/reduced lunch; dual-credit partnerships with Thomas More, NKU,
  Campbellsville, and Xavier. Existing technology courses: Computer Applications, Intro to Web
  Design (HTML, grades 10-11), Mechanical Drawing/CAD (TurboCAD, 0.5 cr), Architectural Drawing
  (0.5 cr), Industrial Arts I, Personal Finance. No current programming or engineering course.

## Anchor hierarchy

| Role | Anchor set | Version | Notes |
|---|---|---|---|
| Primary state benchmark | Kentucky Academic Standards for Computer Science (KAS CS), high school (9-12) | October 2018, v1.2 | The current Kentucky CS elective standard set. KDE says CS standards are slated for a December 2026 update; re-check before finalizing for the next year. |
| Primary national benchmark | 2026 CSTA PK-12 Computer Science Standards, High School Foundational (Grades 9-12) | 2026 | Used under CC BY-NC-SA 4.0 (CSTA; DOI 10.1145/3820482). AI is distributed across the five concepts. |
| Supporting | KAS for Technology (2019; 2026 revision approved by KBE 6 Aug 2026, in regulatory process) | 2019 / 2026 | Digital citizenship, tool fluency, responsible use. Not the same as CS standards. |
| Supporting | KAS for Mathematics (adopted 2019): MP.1-MP.8; KY.HS.N.4-N.6 | 2019 | Practices plus units/accuracy; see `supporting_anchors.md`. |
| Supporting | AI4K12 Five Big Ideas in AI | current | Perception; Representation and Reasoning; Learning; Natural Interaction; Societal Impact. |
| Identity/context | Diocese of Covington curriculum policy; USCCB Catholic Social Teaching themes | current | Diocese does not adopt Common Core and leaves curriculum decisions to the certified teacher and principal. Use KAS as a benchmark, not a mandate. |

Why this hierarchy: Holy Cross is a private Catholic school in the Diocese of Covington, which
explicitly does not adopt Common Core State Standards and places course decisions with the teacher
and principal. Kentucky's KAS are used because Holy Cross is a college-prep school in Kentucky
(average ACT 22; KY Pre-College Curriculum and college admissions expectations) and because they
provide an external, verifiable benchmark. The 2026 CSTA standards are added because the state CS
standards are mid-revision and CSTA 2026 is the current national benchmark, including AI literacy.

## Priority KAS CS anchors (24 of 51 high school standards)

These are the standards this first-year course will deliberately assess for mastery (beyond
introduce/expose). The complete set of all 51 KAS CS high school standards, with exact text and
priority flag, is in `standards/cs_kas_2018_hs.csv`.

| Code | Concept / Subconcept | Standard statement |
|---|---|---|
| H-AP-02 | Algorithms & Programming / Program Development | Use a development process in creating a computational artifact that leads to a minimum viable product followed by reflection, analysis, and iteration. |
| H-AP-04 | Algorithms & Programming / Program Development | Design and iteratively develop event-driven computational artifacts for practical intent, personal expression, or to address a societal issue. |
| H-AP-05 | Algorithms & Programming / Modularity | Decompose problems into smaller components through systematic analysis, using constructs such as procedures, modules, and/or objects. |
| H-AP-09 | Algorithms & Programming / Program Development | Evaluate and refine computational artifacts to make them more usable and accessible using systematic testing and debugging. |
| H-AP-10 | Algorithms & Programming / Program Development | Systematically design and develop programs for broad audiences by incorporating feedback from users. |
| H-AP-11 | Algorithms & Programming / Program Development | Design and develop computational artifacts working in team roles using collaborative tools.* |
| H-AP-12 | Algorithms & Programming / Program Development | Describe how artificial intelligence drives many software and physical systems.* |
| H-AP-14 | Algorithms & Programming / Algorithms | Evaluate algorithms in terms of their efficiency, correctness, and clarity.* |
| H-AP-17 | Algorithms & Programming / Program Development | Construct solutions to problems using student-created components, such as procedures, modules and/or objects.* |
| H-AP-19 | Algorithms & Programming / Program Development | Select and employ an appropriate component or library to facilitate programming solutions.* |
| H-AP-23 | Algorithms & Programming / Program Development | Evaluate key qualities (including correctness, usability, readability, and efficiency) of a program.* |
| H-CS-03 | Computing Systems / Troubleshooting | Develop guidelines that convey systematic troubleshooting strategies that others can use to identify and fix errors. |
| H-DA-02 | Data & Analysis / Collection, Visualization & Transformation | Collect data using appropriate data collection tools and techniques to support a claim or to communicate information. |
| H-DA-04 | Data & Analysis / Collection, Visualization & Transformation | Explain the privacy concerns related to the collection and generation of data. |
| H-DA-05 | Data & Analysis / Collection, Visualization & Transformation | Use data analysis tools (e.g. formulas and other software data / statistical tools) to process and transform the data to make it more useful and reliable. |
| H-DA-06 | Data & Analysis / Inference & Models | Use data analysis tools and techniques to identify patterns and analyze data represented in complex systems. |
| H-DA-08 | Data & Analysis / Collection, Visualization & Transformation | Create interactive data visualizations using software tools to help others better understand real-world phenomena. |
| H-IC-01 | Impacts of Computing / Culture | Reduce bias and equity deficits through the design of accessible computational artifacts. |
| H-IC-02 | Impacts of Computing / Social Interactions | Evaluate and assess how computing impacts personal, ethical, social, economic, and cultural practices. |
| H-IC-05 | Impacts of Computing / Safety, Law & Ethics | Evaluate and design computational artifacts to maximize their benefit to society.* |
| H-IC-06 | Impacts of Computing / Culture | Evaluate the impact of the digital divide (i.e. inequity of computing access, education and influence) on the development of local communities and society. |
| H-NI-02 | Networks & Internet / Cybersecurity | Give examples to illustrate how sensitive data can be affected by viruses, malware and other attacks. |
| H-NI-03 | Networks & Internet / Cybersecurity | Recommend security measures to address various scenarios based on factors such as usability, efficiency, feasibility, and ethical impacts. |
| H-NI-05 | Networks & Internet / Cybersecurity | Compare ways software developers protect devices and information from unauthorized access. * |

## Priority CSTA 2026 anchors (30 of 46 high school foundational standards)

The full 46 high-school foundational standards (concept, code, exact statement, priority flag) are
in `standards/cs_csta_2026_hs.csv`. CSTA 2026 is © 2026 Computer Science Teachers Association,
licensed CC BY-NC-SA 4.0.

| Code | Concept | Standard statement |
|---|---|---|
| HS-ALG-IM-09 | Algorithms & Design | Design a computing technology using human-centered design principles. |
| HS-ALG-IM-10 | Algorithms & Design | Evaluate the ethical implications, societal impacts, and potential biases of rule-based and data-driven algorithms. |
| HS-ALG-ML-06 | Algorithms & Design | Justify the selection of a type of AI algorithm to accomplish a task. |
| HS-ALG-ML-07 | Algorithms & Design | Evaluate training data by examining its source, quality, representativeness, potential biases, and privacy implications. |
| HS-ALG-PS-01 | Algorithms & Design | Design an algorithm using appropriate data structures to solve a problem or express an idea. |
| HS-ALG-PS-02 | Algorithms & Design | Optimize the design of an algorithm using procedural abstraction and control structures. |
| HS-ALG-PS-03 | Algorithms & Design | Evaluate algorithms for efficiency, correctness, and clarity, using metrics or test cases. |
| HS-ALG-PS-05 | Algorithms & Design | Evaluate AI-generated output to assess bias, accuracy, and potential harms. |
| HS-DAT-DC-22 | Data & Analysis | Create a data dictionary that describes the name, type, and allowable values for each attribute and the logical relationships between variables in a dataset. |
| HS-DAT-DC-23 | Data & Analysis | Use a computational tool to clean and organize text-based data. |
| HS-DAT-DI-25 | Data & Analysis | Create a data visualization of a multivariate dataset to answer a question or make a classification or prediction. |
| HS-DAT-DI-26 | Data & Analysis | Evaluate a data simulation or visualization to answer a data question, inform decision-making, and identify potential limitations. |
| HS-PRO-PD-12 | Programming | Create a modular program that uses procedures, external libraries, or objects to improve reusability and readability. |
| HS-PRO-PD-13 | Programming | Use documentation, libraries, application programming interfaces (APIs), and other tools in program development. |
| HS-PRO-PD-15 | Programming | Collaborate on a programming project using a defined workflow that includes design documentation and clear task roles. |
| HS-PRO-RD-17 | Programming | Analyze how a segment of code works, including the role of parameters, return values, and data structures. |
| HS-PRO-RD-18 | Programming | Evaluate AI-generated code for accuracy, reliability, and alignment with program requirements. |
| HS-PRO-TR-19 | Programming | Evaluate a computing technology’s alignment with design specifications and responsible design values, including its correctness, effectiveness, and user experience. |
| HS-PRO-TR-20 | Programming | Refine a computing technology based on user feedback, testing results, and responsible design values to improve its effectiveness and impact. |
| HS-PRO-VD-16 | Programming | Create a program that uses appropriate data structures to store, access, and manipulate data. |
| HS-SOC-CE-45 | Computing & Society | Analyze how diverse teams of people use computational thinking and computing technologies to solve problems and express ideas. |
| HS-SOC-CE-46 | Computing & Society | Connect computing knowledge and skills acquired to students’ personal goals and career aspirations. |
| HS-SOC-ET-41 | Computing & Society | Evaluate the societal and environmental impacts of an emerging technology, including those that lead to inequities in access and outcomes. |
| HS-SOC-ET-42 | Computing & Society | Design a conceptual solution to a real-world problem using an emerging technology, analyzing its potential benefits and harms. |
| HS-SOC-HU-43 | Computing & Society | Evaluate how human choices in using, designing, deploying, and regulating computing technologies have risks, benefits, and long-term impacts. |
| HS-SYS-NT-34 | Systems & Security | Diagram a network of computing systems, including hardware and software. |
| HS-SYS-NT-35 | Systems & Security | Analyze how the internet functions as a network of networks and how it differs from other types of networks. |
| HS-SYS-SE-31 | Systems & Security | Identify different types of cybersecurity and physical security measures and the trade-offs for users, data, and devices. |
| HS-SYS-SE-32 | Systems & Security | Classify the causes and impacts of security breaches and social engineering attacks for individuals, industries, communities, and governments. |
| HS-SYS-SE-33 | Systems & Security | Formulate a solution to a security flaw in a given system. |

## Coverage rule

1. Every KAS CS high school standard (51) and every CSTA 2026 high school foundational standard
   (46) is referenced at least once in the scope and sequence (introduce/expose level) so the course
   has no blind spots.
2. The priority anchors above (24 KAS + 30 CSTA) are the ones with explicit summative assessments,
   rubric criteria, and mastery evidence in the traceability matrix.
3. All priority anchors are cross-walked; the scope and sequence maps each unit to both KAS CS and
   CSTA codes. Where a KAS statement and a CSTA statement overlap, assessment evidence can serve both.
4. Do not claim AP, dual-credit, or CTE status from this pack. Any dual-credit arrangement (e.g.,
   with NKU or Thomas More) must be negotiated separately and may add college-level outcomes.

## What this pack is not

- It is not a curriculum; it is the set of external anchors plus course-level selection and rationale.
- It is not a legal compliance claim on a private Catholic school; it is an alignment and
  college-readiness record for the principal and accreditation file.
- It does not require any paid software, vendor platform, or device purchase.

## Alignment rationale (draft for the principal/diocesan/accreditation file)

The Introduction to Computer Science course is a full-year elective for juniors and seniors at Holy
Cross District High School. Because the Diocese of Covington does not adopt Common Core State
Standards and places curriculum decisions with the certified teacher and principal, the course uses
the Kentucky Academic Standards for Computer Science (October 2018, v1.2) and the 2026 CSTA PK-12
Computer Science Standards (high school foundational) as external benchmarks. It addresses all five
KAS CS concepts (Algorithms & Programming; Computing Systems; Data & Analysis; Impacts of Computing;
Networks & Internet) and adds AI literacy through the 2026 CSTA standards and AI4K12's Five Big Ideas.
Supporting mathematics anchors (KAS Math MP.1-MP.8 and KY.HS.N.4-N.6) are used for quantitative
reasoning and data work. The course supports the school's mission through a Catholic Social Teaching
ethics lens (human dignity, common good, care for creation, option for the poor and vulnerable) and
a service-linked capstone option. All standards are documented as benchmarks, not as state mandates.
The school should re-check KDE's KAS for Computer Science update (reported for December 2026) before
printing the final syllabus, and treat this pack as versioned.

## Version and change log

- v0.1 (2026-12-16): initial anchor pack. KAS CS Oct 2018 v1.2 (51 HS standards, 24 priority);
  CSTA 2026 HS foundational (46 standards, 30 priority); supporting anchors in `supporting_anchors.md`.
- Watch items: KAS CS update (KDE reported December 2026); KAS Technology 2026 implementation date;
  confirm course credit/schedule with the principal; confirm Python/device policy before choosing
  tools.


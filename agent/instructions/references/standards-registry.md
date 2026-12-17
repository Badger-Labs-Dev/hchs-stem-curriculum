# Standards registry for the Holy Cross STEM project

Verified 2026-12-16. Full exact standard text and tables are in the anchor packs in
`references/standards/`. If a project artifact cites a standard, the code and wording must match
those packs or a newer official source verified with a URL/retrieval date.

The host repository also has a generated anchored reference for all 237 standards at
`/paperclip/curriculum-repo/standards/standards_reference.md` (anchors such as `#std-h-ap-02` and
`#std-3-1-5`). Course Markdown must link every standard code to that reference (see AGENTS.md Hard
rules); do not edit the generated reference by hand.

## Primary and supporting anchor sets

| Anchor set | Version / date | Publisher | Source URL | Role |
|---|---|---|---|---|
| Kentucky Academic Standards for Computer Science (KAS CS) | October 2018, v1.2 | KDE | https://www.education.ky.gov/curriculum/standards/kyacadstand/Documents/Kentucky_Academic_Standards_Computer_Science.pdf | CS primary state benchmark; 51 HS standards |
| 2026 CSTA PK-12 Computer Science Standards, High School Foundational | 2026 (DOI 10.1145/3820482) | CSTA; CC BY-NC-SA 4.0 | https://csteachers.org/pk12standards/ | CS primary national benchmark; 46 HS foundational standards |
| KDE CTE Engineering Technology Program Standards matrix (Engineering I column) | current matrix, retrieved 2026-12-16 | KDE, Office of Career and Technical Education | https://www.education.ky.gov/CTE/ctepa/Engr/Documents/Eng-TechEd_Standards.xlsx | Engineering primary benchmark; 140 Eng I indicators total |
| Kentucky Academic Standards for Science | December 2022 | KDE | https://www.education.ky.gov/curriculum/standards/kyacadstand/Documents/Kentucky_Academic_Standards_for_Science_2022.pdf | Engineering support (HS-ETS1-1..4; SEPs/CCCs) |
| Kentucky Academic Standards for Mathematics | Adopted 2019 | KDE | https://www.education.ky.gov/curriculum/standards/kyacadstand/Documents/Kentucky_Academic_Standards_Mathematics.pdf | Both courses support (MP.1-MP.8; KY.HS.N.4-N.6) |
| Kentucky Academic Standards for Technology | 2019 (revision 2026 in regulatory process) | KDE | https://www.education.ky.gov/curriculum/standards/kyacadstand/Documents/KAS_Technology.pdf | Both courses support (digital citizenship/tool fluency) |
| ITEEA Standards for Technological and Engineering Literacy (STEL) | 2020 | ITEEA | https://www.iteea.org/stel | Engineering support (cite titles/practices/contexts only; copyrighted) |
| AI4K12 Five Big Ideas in AI | current | AI4K12 | https://ai4k12.org/ | CS AI literacy support |
| Diocese of Covington curriculum policy | retrieved 2026-12-16 | Diocese of Covington | https://covdio.org/schools/curriculum | Identity/context; does not adopt Common Core; teacher/principal decide curriculum |

School sources: https://hchscov.com/academics/academic-structure and the 2026 curriculum guide
https://hchscov.com/wp-content/uploads/2026/03/holy-cross-district-high-school-curriculum-guide.pdf.

## Priority anchors (mastery assessed; everything else is exposure/support unless conditional)

### CS - KAS CS priority (24)

- Algorithms & Programming: H-AP-02, H-AP-04, H-AP-05, H-AP-09, H-AP-10, H-AP-11, H-AP-12, H-AP-14, H-AP-17, H-AP-19, H-AP-23
- Computing Systems: H-CS-03
- Data & Analysis: H-DA-02, H-DA-04, H-DA-05, H-DA-06, H-DA-08
- Impacts of Computing: H-IC-01, H-IC-02, H-IC-05, H-IC-06
- Networks & Internet: H-NI-02, H-NI-03, H-NI-05

### CS - CSTA 2026 HS foundational priority (30)

- Algorithms & Design: HS-ALG-IM-09, HS-ALG-IM-10, HS-ALG-ML-06, HS-ALG-ML-07, HS-ALG-PS-01, HS-ALG-PS-02, HS-ALG-PS-03, HS-ALG-PS-05
- Programming: HS-PRO-PD-12, HS-PRO-PD-13, HS-PRO-PD-15, HS-PRO-RD-17, HS-PRO-RD-18, HS-PRO-TR-19, HS-PRO-TR-20, HS-PRO-VD-16
- Data & Analysis: HS-DAT-DC-22, HS-DAT-DC-23, HS-DAT-DI-25, HS-DAT-DI-26
- Systems & Security: HS-SYS-NT-34, HS-SYS-NT-35, HS-SYS-SE-31, HS-SYS-SE-32, HS-SYS-SE-33
- Computing & Society: HS-SOC-CE-45, HS-SOC-CE-46, HS-SOC-ET-41, HS-SOC-ET-42, HS-SOC-HU-43

### Engineering - KDE CTE Engineering I priority indicators (62)

- Content standard 1.0: 1.1.1, 1.1.15, 1.1.17, 1.1.18, 1.1.2, 1.1.3, 1.1.4, 1.1.5, 1.1.9, 1.2.1, 1.2.2, 1.2.4
- Content standard 2.0: 2.1.1, 2.2.2, 2.2.3, 2.3.4
- Content standard 3.0: 3.1.1, 3.1.12, 3.1.13, 3.1.2, 3.1.4, 3.1.5, 3.1.7, 3.1.9, 3.2.11, 3.2.13, 3.2.14, 3.2.3, 3.2.7, 3.2.8, 3.2.9
- Content standard 4.0: 4.1.1, 4.1.3, 4.1.5, 4.1.6, 4.2.1, 4.2.2, 4.2.5, 4.2.7, 4.3.1, 4.3.11, 4.3.12, 4.3.13, 4.3.5, 4.4.1, 4.4.2, 4.4.3, 4.4.5
- Content standard 5.0: 5.1.2, 5.1.3, 5.1.6, 5.2.7
- Content standard 6.0: 6.2.2, 6.2.4
- Content standard 11.0: 11.2.1, 11.2.3, 11.2.4, 11.2.5, 11.2.6, 11.2.7, 11.8.2, 11.8.8

### Engineering - equipment-dependent (conditional) indicators (8)

- 1.3.2, 1.3.3, 1.3.4, 12.1.6, 12.2.2, 12.4.1, 5.2.9, 6.2.12


Caveats for correct use:
- KAS CS 2018 is the current anchor; KDE reports CS standards will be updated in December 2026.
  Re-check before finalizing for SY 2027-28. KAS Technology was revised in 2026 (KBE supported
  6 August 2026; 704 KAR 8:090 regulatory process; AI appears across seven concept areas).
- CSTA 2026 is copyright (c) 2026 CSTA, CC BY-NC-SA 4.0; attribute and share-alike adaptations.
- KDE CTE alignment is a content benchmark only; it does not make the course an approved CTE
  program and does not confer dual credit. Confirm any pathway with the principal and KDE/partner
  college before advertising.
- ITEEA STEL is copyrighted; cite standard/practice/context names; do not reproduce benchmarks.
- KAS standards are public KDE documents. In a private Diocese of Covington school they are
  benchmarks, not legal mandates; see the rationale memos in the anchor packs.
- The school's existing courses include Mechanical Drawing/CAD (TurboCAD) and Architectural
  Drawing; coordinate with them for the Engineering CAD/documentation units. No existing
  programming/CS or engineering-design course exists.


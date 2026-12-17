# Standards sources and provenance

Retrieved 2026-12-16 for the Holy Cross District High School STEM curriculum project.
All source files are snapshotted in `sources/` with SHA-256 checksums in
`sources/SHA256SUMS.txt`. Parsed, exact-text extracts used by the anchor packs are in
`standards/*.csv`.

| Anchor set | Version / date | Publisher | Source URL | Local snapshot |
|---|---|---|---|---|
| Kentucky Academic Standards for Computer Science | October 2018, v1.2 (K-12; high school band) | Kentucky Department of Education (KDE) | https://www.education.ky.gov/curriculum/standards/kyacadstand/Documents/Kentucky_Academic_Standards_Computer_Science.pdf | `sources/kas_cs_2018_v1.2.pdf` |
| Kentucky Academic Standards for Science | December 2022 | KDE | https://www.education.ky.gov/curriculum/standards/kyacadstand/Documents/Kentucky_Academic_Standards_for_Science_2022.pdf | `sources/kas_science_2022.pdf` |
| Kentucky Academic Standards for Mathematics | Adopted 2019 | KDE | https://www.education.ky.gov/curriculum/standards/kyacadstand/Documents/Kentucky_Academic_Standards_Mathematics.pdf | `sources/kas_math_2019.pdf` |
| Kentucky Academic Standards for Technology | 2019 (PDF generated 2020) | KDE | https://www.education.ky.gov/curriculum/standards/kyacadstand/Documents/KAS_Technology.pdf | `sources/kas_technology_2019.pdf` |
| 2026 CSTA PK-12 Computer Science Standards (high-school foundational extract, 46 standards) | 2026 (released July 2026) | Computer Science Teachers Association (CSTA); CC BY-NC-SA 4.0 | https://csteachers.org/pk12standards/ ; https://csteachers.org/wp-content/uploads/2026/07/2026-CSTA-PK%E2%80%9312-Computer-Science-Standards.pdf ; https://csteachers.org/wp-content/uploads/2026/07/High-School-Foundational-Standards.pdf | `sources/csta_2026_full_standards.pdf`, `sources/csta_2026_hs_foundational.pdf` |
| Kentucky CTE Engineering Technology Education Program Standards matrix (content standards 1.0-12.0; "Eng I" course alignment column) | Undated current matrix, retrieved 2026-12-16 | KDE, Office of Career and Technical Education | https://www.education.ky.gov/CTE/ctepa/Engr/Documents/Eng-TechEd_Standards.xlsx | `sources/kde_cte_engineering_technology_standards_matrix.xlsx` |
| Standards for Technological and Engineering Literacy (STEL) | 2020 | International Technology and Engineering Educators Association (ITEEA) | https://www.iteea.org/stel | Not redistributed (copyrighted); titles/practices/contexts cited only |
| Diocese of Covington curriculum policy | Current page, retrieved 2026-12-16 | Diocese of Covington, Department of Catholic Schools | https://covdio.org/schools/curriculum | Not snapshotted; policy facts quoted briefly |

Version-watch items (verified 2026-12-16 via web sources):

- KDE's 2026 standards cycle reworked the KAS for Technology, Computer Science, and Library Media.
  The revised KAS for Technology was supported by LSAC (28 July 2026) and KBE (6 August 2026) and
  is moving through the regulatory process under 704 KAR 8:090; it puts AI in all seven concept areas.
  Source: https://apps.legislature.ky.gov/law/kar/titles/704/008/090/REG and
  https://mediaportal.education.ky.gov/wp-content/uploads/2026/09/District-Technology-Leaders-Webcast-September-2026-Notes-PDF.pdf
- The same KDE September 2026 webcast notes say the KAS for Computer Science and Library Media will be
  updated in December 2026. Treat the 2018 KAS for Computer Science as the current anchor and re-check
  KDE for the replacement before finalizing the course for SY 2027-28.
- CSTA 2026 (DOI 10.1145/3820482) is the current national CS benchmark. It replaces the 2017 CSTA
  standards and distributes AI across its five concepts. Used under CC BY-NC-SA 4.0 with attribution.

Extraction and fidelity rules

- Standard codes and statements are copied from the official documents, not paraphrased.
- Asterisks are preserved where the source prints them (they flag a descriptor or note in the source).
- KAS CS statements were parsed from the PDF text layer; known PDF reading-order artifacts were corrected
  (H-AP-24) and every statement was checked against the source layout. H-NI-04/H-NI-05 asterisk spacing
  differs in the PDF (`topology). *`); the wording is unchanged.
- CSTA 2026 statements were parsed from the official high-school foundational extract; the PDF's
  "rulebased" glyph-loss was restored to "rule-based" for HS-ALG-IM-10.
- The CTE matrix marks Engineering I depth with `I` (introduced, as used in this project) and a small
  number of `I/P` entries; `I/P` entries are labelled as such in the CSV. The matrix has no indicator
  marked `P` for Engineering I in the sheets parsed.
- The CTE matrix's course columns are not a statement that this Catholic school course is an approved
  Kentucky CTE program. Alignment only; confirm any program/credential/dual-credit use with the principal.
- Kentucky is a local-control state, and the Diocese of Covington states it does not adopt Common Core
  State Standards; KAS documents are used in this project as a college-readiness benchmark, not as a
  legal mandate on a private Catholic school.

## Generated standards reference

`standards/standards_reference.md` is generated from the three standards CSV registries by
`tools/generate_standards_reference.py`; do not edit it by hand. Every course Markdown mention of a
standard code links to an anchor such as `#std-h-ap-02` or `#std-3-1-5` in that file. Rebuild it and
rerun `tools/link_standards.py` after any registry change, then rebuild the site and PDFs. The site
builder publishes the reference as `site/standards/standards_reference.html` and copies the local
source snapshots to `site/standards/sources/` for offline verification.

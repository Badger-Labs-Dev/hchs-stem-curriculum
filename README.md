# Holy Cross STEM — lesson decks

Public host for the **daily lesson decks** of the Holy Cross District High School (Latonia, KY)
STEM courses, served on GitHub Pages.

- **URL scheme:** `/decks/<course>/<lesson>/` — e.g. `decks/intro-cs/u01-l01/`.
- **Each deck:** `index.html` (static wrapper: `<hyperframes-slideshow>` + `<hyperframes-player>` +
  duplicated island) and `composition/` (the HyperFrames project as authored). Present with
  arrow keys; `P` opens presenter notes. Decks are **never rendered to MP4** (workspace ADR 0006).
- **Component bundles:** pinned in `assets/hf/` (`hyperframes-player-0.10.85.js`,
  `hyperframes-slideshow-0.10.85.js`). A CLI upgrade is a deliberate bump: re-export every deck
  and re-verify navigation.
- **Production:** decks are authored in the private workspace
  (`Badger-Labs-Dev/hchs-stem-curriculum-workspace`, `courses/<slug>/units/NN/decks/`) and
  exported by `tools/decks/export_decks.py` (issue #266). This repo holds built output only
  (workspace ADR 0001 split).
- **Presenter notes:** kept on public decks by teacher decision, 2027-01-01 (issue #276).
- **Provenance:** the pre-2027-01-01 tree (v0.1 curriculum trial) is archived as tag
  `archive/v0.1-trial`; nothing was deleted without a tag.
- **Design language:** `docs/design/hchs-design-language.md` in the workspace — school red
  `#c20019` / ink `#111111` (hchscov.com palette, KHSAA-corroborated), WCAG-verified pairs.

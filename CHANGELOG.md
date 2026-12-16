# Changelog

Each version entry covers PRISMA-LSR items L2 (what changed in the methods), L3 (what changed in the results) and L4 (authors and their roles).

## Unreleased (v2 in preparation)
- **Language (2026-12-16):** we translated the review, data, protocol and code into English. No extracted number changed.
- **Wording (2026-12-16):** we rewrote the page text, the 38 study summaries and the 7 claim verdicts as plain sentences. A script compared every number in each field before and after; none changed.
- **Math (2026-12-16):** new page section, "The math behind the argument", with six of our own derivations (lesion maps as weighted sums of connectome rows, degree and PC1 under averaging, case-control contrasts, what the degree null and rLNM remove, and connectome size and significance). It replaces the old technical note on ℓᵀC. `scripts/math_checks.py` checks every result on synthetic data (14 of 14 pass). No extracted data or certainty grade changed.
- **Page (2026-12-16):** new white design. An inflated brain with a connectome degree map sits in the background, turns as you scroll and fades behind the data sections.
- **Screened:** 2 records from the 2026-12-16 search, both the same study posted on bioRxiv and on Research Square.
  - Included: Petersen et al., "Determinants of domain-specific cognitive impairment after stroke" (bioRxiv, November 2026). We coded it intermediate, with mixed evidence on claims (c) and (f). Its sample overlaps with Pet26.
  - The same day, two independent LLM screeners re-screened and re-extracted it with ReviewPyper stages 04 and 05 (files in `review/`). They agreed on all 5 inclusion questions. On claim (c) one said mixed and one said defence; we kept mixed. Both called claim (d) mixed, but a third coder (Jev) called it not addressed, and we agreed: the study compares a functional with a structural connectome rather than swapping connectomes of one kind. A person still has to check this coding.
  - Excluded: the Research Square posting of the same study (duplicate).
- **Certainty grades:** unchanged from v1. We will reassess them for the v2 release.
- **Release trigger:** not met yet. The new study is a preprint, so criterion 1 (a peer-reviewed study on a, b, c or f) does not apply, and criterion 3 needs 3 new studies; we have 1.

## v1, 15 December 2026
- **Initial search:** Undermind, PubMed and Europe PMC, with forward and backward citations.
  - 283 records found, about 198 after removing duplicates (an approximate count).
  - We assessed 46 in full text or abstract, excluded 9 and included 37.
- **Included:** 15 articles, 13 preprints and 9 letters or comments, 20 of them from 2026.
- **Methods (L2):** initial version. See `protocol/PROTOCOL.md`.
- **Results (L3):** initial version.
- **Authors and roles (L4):** Niels Pacheco-Barrios conceived the review and did the search, extraction and synthesis, with AI assistance (Claude) for extraction and synthesis. Every number was checked against the PDF or the abstract.
- **Known limitations:**
  - one reviewer;
  - 11 studies were read from the abstract only;
  - the deduplicated count is approximate.

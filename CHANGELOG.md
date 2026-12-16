# Changelog

Each version reports PRISMA-LSR items L2 (changes in methods), L3 (changes in results) and L4 (authors and roles).

## Unreleased (v2 in preparation)
- **Language:** the review, data, protocol and code are now in English (2026-12-16). No extracted numbers changed in the translation.
- **Page:** white design with an inflated brain and a connectome degree map fixed in the background; it turns as you scroll and fades behind the data sections (2026-12-16).
- **Screened:** 2 records from the 2026-12-16 search (one study posted on bioRxiv and Research Square).
  - Included: Petersen et al., "Determinants of domain-specific cognitive impairment after stroke" (bioRxiv, November 2026), position intermediate, claims (c) and (f), both mixed. Its sample overlaps with Pet26.
  - Re-screened and re-extracted the same day with ReviewPyper stages 04 and 05 by two independent LLM screeners (files in `review/`). They agreed on all 5 inclusion questions. The claim (c) disagreement (mixed vs defence) was resolved as mixed. Both screeners also coded claim (d) as mixed; a third coder (Jev) coded it not addressed, and the reviewer agreed, because the study changes connectome modality rather than swapping connectomes of one kind. A human check is still pending.
  - Excluded: the Research Square posting of the same study (duplicate).
- **Certainty grades:** unchanged from v1. They will be reassessed when v2 is released.
- **Release trigger:** not met yet. The new study is a preprint, so criterion 1 (peer-reviewed study on a, b, c or f) does not apply; 1 of the 3 new studies needed for criterion 3.

## v1, 15 December 2026
- **Initial search:** Undermind, PubMed and Europe PMC, with forward and backward citations.
  - 283 records identified; about 198 after removing duplicates (approximate).
  - 46 assessed in full text or abstract: 9 excluded and 37 included.
- **Included:** 15 articles, 13 preprints and 9 letters or comments; 20 of them from 2026.
- **Methods (L2):** initial version. See `protocol/PROTOCOL.md`.
- **Results (L3):** initial version.
- **Authors and roles (L4):** Niels Pacheco-Barrios: conception, search, extraction and synthesis. Extraction and synthesis were AI-assisted (Claude); every number was checked against the PDF or abstract.
- **Known limitations:**
  - one reviewer;
  - 11 studies were read without the PDF;
  - the deduplicated count is approximate.

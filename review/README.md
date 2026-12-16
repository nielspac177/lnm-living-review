# ReviewPyper stage files

Full-text screening (stage 04) and extraction (stage 05) for studies screened in for v2, following ReviewPyper
(Howard CW. Review PyPer v1.0.0. Zenodo; 2025. doi:10.5281/zenodo.15465733).

Adaptations: Claude subagents instead of OpenAI models; legal full-text sources only; two independent screeners.
Every LLM decision and extracted number is a first pass and needs a check by two people before it counts.

- `criteria.md`, `screen_question.txt`, `keywords.txt`: stage 0 set-up.
- `fulltext_questions.json`: question → expected value (1 = yes is good, 0 = yes is bad).
- `extraction_questions.json`: question → column label in `data/studies.json`.
- `master_list.csv`: one row per record and stage.
- `extraction.csv`: per-screener answers and the consensus.

Petersen et al. 2026 (Pet26c): screeners agreed on 5 of 5 inclusion questions. On claim (c) one coded
mixed and one coded defence; the consensus is mixed, because the functional LNM results lean the other way.

Third coder, Jev (TypeSafe System One, model jev-1.14.0, 16 December 2026; script kept outside this
repo). It was given a 150-word summary of Pet26c, not the full text, and asked only the coding
questions. Position I (probability 0.58), claim (c) mixed (0.79), claim (f) mixed (0.88): all agree
with the consensus. On claim (d) Jev answered "not addressed" (0.68; mixed 0.17). Pet26c compares a
functional (GSP1000) with a structural (dTOR985) connectome, which is a change of modality, not a
swap between connectomes of the same kind. On 16 December 2026 the reviewer accepted Jev's
reading and recoded (d) as not addressed, so the consensus is now position I, claims (c) and (f) mixed.

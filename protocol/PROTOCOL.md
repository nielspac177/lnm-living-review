# Protocol: living systematic review of the lesion network mapping methodological controversy

**Status:** draft, not yet registered on OSF. It will be registered before version 2 is released.
**Reporting guideline:** PRISMA 2020 with its PRISMA-LSR extension (Akl et al. 2024, *BMJ*, doi:10.1136/bmj-2024-079183).

## 1. Question and rationale for the living mode
Do lesion network mapping (LNM) maps computed with a normative connectome identify symptom-specific networks, or do they mainly reflect connectome properties (degree or PC1)?

The review is kept living because it meets the three criteria of Elliott et al. 2017 (doi:10.1016/j.jclinepi.2017.08.010):
- the question is a priority for people who use LNM in clinical work and research;
- certainty is low or moderate for five of the seven claims;
- new evidence arrives quickly: about 20 studies in 2026 alone.

## 2. Eligibility
- **Include:** work from 2015 onward, of any type (articles, preprints, letters, comments), that tests, criticizes or defends the validity, specificity or predictive value of LNM with a normative connectome. Also disconnection analogues that address the same question.
- **Exclude:**
  - applications of LNM to one symptom without a methodological test;
  - reviews without new data;
  - press articles.

## 3. Living-mode parameters (PRISMA-LSR, item L1)
| Step | Frequency or criterion |
|---|---|
| PubMed and Europe PMC search (includes bioRxiv and medRxiv) | Automatic, every Monday (`.github/workflows/weekly-search.yml`) |
| Undermind (deep search and forward citations of the seed papers) | Manual, every month |
| Screening | Monthly, on Issues labelled `screening` |
| Extraction and certainty | When a new version is decided |
| Release of a new version | When any criterion in section 4 is met |

The exact queries and the log of every search are in `data/searches.csv`.

## 4. Criteria for releasing a new version
1. A new peer-reviewed study that addresses claims (a), (b), (c) or (f).
2. A study that changes the certainty grade of any claim.
3. Three or more new studies included since the previous version.
4. If none of the above is met, one version every 6 months.

## 5. Extraction and certainty
- **Data extracted from each study:** question, design, data, numerical results, position, and direction for each claim (a)–(g).
- **Source:** every number is checked against the PDF or, if there is no PDF, the abstract. The "Source" column of the table says which.
- **Certainty per claim:** a GRADE-style judgement (high, moderate, low or very low), justified in the synthesis.
- **Reviewers:** in version 1 one reviewer did the extraction. From version 2, a second reviewer will independently check the numbers and position assignments in each PR.

## 6. Analysis
There is no meta-analysis. If one is added, the statistical plan will be fixed before seeing the data and will use methods that control error from repeated updating (Simmonds et al. 2017, doi:10.1016/j.jclinepi.2017.08.008).

## 7. Flow diagram
Approach 4 of Kahale et al. 2021 (doi:10.12688/f1000research.51723.1): cumulative previous searches and the latest update shown separately.

## 8. Retirement
Criteria from Murad et al. 2023 (doi:10.1136/bmjebm-2022-112100). The review is retired when any of these happens:
- the evidence is conclusive for claims (a), (b), (c) and (f);
- the question stops mattering;
- studies stop being published;
- there are no resources to continue.

## 9. Versions and citation
- Each version is a git tag (`v1`, `v2`, …) with an entry in `CHANGELOG.md` that covers PRISMA-LSR items L2 to L4.
- Zenodo archives each release, with a DOI per version and a concept DOI for the latest.

## 10. Conflicts of interest and funding
To be completed before registration.

# Protocol: living systematic review of the lesion network mapping methodological controversy

**Status:** draft, not yet registered on OSF. We will register it before releasing version 2.
**Reporting guideline:** PRISMA 2020 with its PRISMA-LSR extension (Akl et al. 2024, *BMJ*, doi:10.1136/bmj-2024-079183).

## 1. Question and rationale for the living mode
Do lesion network mapping (LNM) maps computed with a normative connectome identify symptom-specific networks, or do they mainly reflect connectome properties (degree or PC1)?

We keep the review living because it meets the three criteria of Elliott et al. 2017 (doi:10.1016/j.jclinepi.2017.08.010):
- the answer matters to people who use LNM in clinical work and research;
- certainty is low or moderate for five of the seven claims;
- new studies keep arriving, about 20 in 2026 alone.

## 2. Eligibility
- **Include:** work from 2015 onward, of any type (articles, preprints, letters, comments), that tests, criticizes or defends the validity, specificity or predictive value of LNM with a normative connectome. Disconnection analogues that ask the same question are also eligible.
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

`data/searches.csv` holds the exact queries and a log of every search run.

## 4. Criteria for releasing a new version
1. A new peer-reviewed study that addresses claims (a), (b), (c) or (f).
2. A study that changes the certainty grade of any claim.
3. Three or more new studies included since the previous version.
4. If none of the above is met, one version every 6 months.

## 5. Extraction and certainty
- **Data extracted from each study:** question, design, data, numerical results, position, and the direction of evidence for each claim, (a) to (g).
- **Source:** we check every number against the PDF, or against the abstract when there is no PDF. The "Source" column of the table says which one we used.
- **Certainty per claim:** a GRADE-style judgement (high, moderate, low or very low), with the reasons given in the synthesis.
- **Reviewers:** one reviewer did the extraction for version 1. From version 2 on, a second reviewer will check the numbers and position codes in each PR independently.

## 6. Analysis
The review has no meta-analysis. If we add one, we will fix the statistical plan before seeing the data and use methods that control the error from repeated updating (Simmonds et al. 2017, doi:10.1016/j.jclinepi.2017.08.008).

## 7. Flow diagram
We use approach 4 of Kahale et al. 2021 (doi:10.12688/f1000research.51723.1), which shows the cumulative earlier searches and the latest update separately.

## 8. Retirement
Following Murad et al. 2023 (doi:10.1136/bmjebm-2022-112100), we will retire the review when any of these happens:
- the evidence is conclusive for claims (a), (b), (c) and (f);
- the question stops mattering;
- studies stop being published;
- there are no resources to continue.

## 9. Versions and citation
- Each version gets a git tag (`v1`, `v2` and so on) and an entry in `CHANGELOG.md` covering PRISMA-LSR items L2 to L4.
- Zenodo archives each release with its own DOI, plus a concept DOI that always points to the latest version.

## 10. Conflicts of interest and funding
To be completed before registration.

# The LNM controversy: a living systematic review

Does lesion network mapping measure symptom networks or the shape of the connectome? This review tracks the methodological argument over that question from 2015 onward and is updated as new studies appear.

- **Page:** https://nielspac177.github.io/lnm-living-review/
- **Current version:** v1, released 15 December 2026, with 37 studies. Version 2 is in preparation and has 1 new study so far; see [CHANGELOG.md](CHANGELOG.md).
- **Protocol:** [protocol/PROTOCOL.md](protocol/PROTOCOL.md), written to PRISMA 2020 and PRISMA-LSR.

## How it works
1. **Every Monday** a GitHub Action searches PubMed and Europe PMC and opens a `screening` Issue listing new candidates. A person decides what gets in; the Action never includes a study by itself.
2. **Screening is done in a pull request** that edits `data/screening.csv`. The same PR adds each included study to `data/studies.json`, one line per study, with `added` set to the version it enters.
3. **Every PR runs `scripts/validate.py`,** which checks the file structure, checks that screening decisions and included studies agree, and resolves every DOI on CrossRef.
4. **When a release criterion in the protocol is met,** we publish a new version: a `vN` git tag, a CHANGELOG entry and a Zenodo DOI.

## Data
| File | Contents |
|---|---|
| `data/studies.json` | One record per included study |
| `data/claims.json` | Claims (a) to (g), each with its certainty grade and verdict |
| `data/screening.csv` | Every candidate we assessed, with the decision and the reason |
| `data/searches.csv` | Every search: date, source, query and number of results |

## Corrections
If you find a wrong number, position or claim code, please [open a correction](../../issues/new?template=correction.md). The "Our view" section of the page is our interpretation; everything else summarizes published work.

## Credits
The turning brain on the page is an inflated fs_LR 32k cortical surface rendered with the General Neuroimage Viewer. `assets/README.md` lists the sources.

## Licence
Text, data and images: CC BY 4.0. Code: MIT. See [LICENSE.md](LICENSE.md).

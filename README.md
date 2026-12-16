# The LNM controversy: a living systematic review

Does lesion network mapping measure symptom networks or the shape of the connectome? This is a living systematic review of the methodological controversy, from 2015 to today.

- **Page:** https://nielspac177.github.io/lnm-living-review/
- **Current version:** v1, 15 December 2026, 37 studies. Version 2 is in preparation (1 new study screened in so far). See [CHANGELOG.md](CHANGELOG.md).
- **Protocol:** [protocol/PROTOCOL.md](protocol/PROTOCOL.md). Follows PRISMA 2020 and PRISMA-LSR.

## How it works
1. **Every Monday,** a GitHub Action searches PubMed and Europe PMC and opens a `screening` Issue with new candidates. It never includes a study on its own.
2. **Screening happens in a PR** that edits `data/screening.csv`. Included studies are added to `data/studies.json`, one line per study, with `added` set to the version they enter.
3. **Every PR is validated automatically:** `scripts/validate.py` checks the structure, that screening and studies agree, and that every DOI resolves on CrossRef.
4. **When a protocol criterion is met,** a version is released: a `vN` tag, a CHANGELOG entry, and a Zenodo DOI.

## Data
| File | Contents |
|---|---|
| `data/studies.json` | One record per included study |
| `data/claims.json` | Claims (a)–(g) with certainty and verdict |
| `data/screening.csv` | Every candidate assessed, with decision and reason |
| `data/searches.csv` | Every search: date, source, query and number of results |

## Corrections
If a number, position or claim was extracted incorrectly, [open a correction](../../issues/new?template=correction.md). The "Our view" section of the page is interpretation; the rest summarizes published work.

## Credits
The brain render on the page was made with the General Neuroimage Viewer from the fs_LR 32k cortical surface and Lead-DBS-distributed atlases in MNI space. See `assets/README.md`.

## Licence
Text, data and images: CC BY 4.0. Code: MIT. See [LICENSE.md](LICENSE.md).

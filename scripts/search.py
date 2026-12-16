#!/usr/bin/env python3
"""Búsqueda semanal de candidatos nuevos para la revisión viva.

Consulta PubMed (E-utilities) y Europe PMC (que indexa bioRxiv y medRxiv)
desde la fecha de la última búsqueda registrada en data/searches.csv.
Descarta los registros cuyo DOI ya está en data/studies.json o
data/screening.csv y escribe una lista en Markdown para el cribado humano.
Nunca incluye un estudio por su cuenta.

Uso:
  python scripts/search.py --out candidatos.md          # solo busca
  python scripts/search.py --out candidatos.md --log    # además registra la búsqueda
"""
import argparse
import csv
import datetime as dt
import json
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = {"User-Agent": "lnm-living-review/1.0 (+https://github.com/nielspac177/lnm-living-review)"}
PUBMED_Q = ('"lesion network mapping" AND (specificity OR validity OR "null model" '
            'OR connectome OR bias OR methodological)')
EPMC_Q = ('"lesion network mapping" AND (van den Heuvel OR "null model" '
          'OR "principal component" OR specificity OR robust)')


def get_json(url, tries=3):
    for attempt in range(1, tries + 1):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)
        except (OSError, ValueError):
            if attempt == tries:
                raise
            time.sleep(10 * attempt)


def pubmed(since, until):
    base = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
    params = {"db": "pubmed", "term": PUBMED_Q, "retmax": 200, "retmode": "json",
              "datetype": "edat", "mindate": f"{since:%Y/%m/%d}",
              "maxdate": f"{until:%Y/%m/%d}", "tool": "lnm-living-review"}
    ids = get_json(base + "esearch.fcgi?" + urllib.parse.urlencode(params))["esearchresult"]["idlist"]
    if not ids:
        return []
    summ = get_json(base + "esummary.fcgi?" + urllib.parse.urlencode(
        {"db": "pubmed", "id": ",".join(ids), "retmode": "json", "tool": "lnm-living-review"}))["result"]
    out = []
    for pid in ids:
        r = summ.get(pid, {})
        doi = next((a["value"] for a in r.get("articleids", []) if a.get("idtype") == "doi"), "")
        out.append({"source": "PubMed", "id": f"PMID:{pid}", "doi": doi.lower(),
                    "title": r.get("title", ""),
                    "first_author": (r.get("authors") or [{}])[0].get("name", ""),
                    "date": r.get("sortpubdate", "")[:10], "venue": r.get("fulljournalname", "")})
    return out


def europepmc(since, until):
    q = f"{EPMC_Q} AND FIRST_PDATE:[{since:%Y-%m-%d} TO {until:%Y-%m-%d}]"
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode(
        {"query": q, "format": "json", "pageSize": 200, "resultType": "lite"})
    out = []
    for r in get_json(url).get("resultList", {}).get("result", []):
        preprint = r.get("source") == "PPR"
        venue = r.get("journalTitle") or (r.get("bookOrReportDetails") or {}).get("publisher", "")
        out.append({"source": "Europe PMC" + (" (preprint)" if preprint else ""),
                    "id": f"{r.get('source')}:{r.get('id')}", "doi": (r.get("doi") or "").lower(),
                    "title": r.get("title", ""),
                    "first_author": (r.get("authorString") or "").split(",")[0],
                    "date": r.get("firstPublicationDate", ""), "venue": venue})
    return out


DOI_RE = re.compile(r"^10\.\d{4,9}/\S+$")


def md(text):
    """Escape external text for the Issue body: no markdown, links or @mentions."""
    text = re.sub(r"<[^>]*>", "", str(text))  # PubMed titles may carry HTML tags
    text = re.sub(r"([\\`*_{}\[\]()#+!|<>~])", r"\\\1", text)
    return text.replace("@", "@​")


def norm_title(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()


def known_records():
    dois, titles = set(), set()
    for s in json.loads((ROOT / "data/studies.json").read_text()):
        dois.add(s["doi"].lower())
        titles.add(norm_title(s["ti"]))
    with open(ROOT / "data/screening.csv", newline="") as f:
        for row in csv.DictReader(f):
            if row["doi"]:
                dois.add(row["doi"].lower())
    return dois, titles


def last_search_date():
    with open(ROOT / "data/searches.csv", newline="") as f:
        dates = [row["hasta"] for row in csv.DictReader(f) if row["hasta"]]
    return dt.date.fromisoformat(max(dates)) if dates else dt.date(2026, 12, 15)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", type=dt.date.fromisoformat, help="por defecto, la última búsqueda registrada")
    ap.add_argument("--out", default="candidatos.md")
    ap.add_argument("--log", action="store_true", help="agrega las búsquedas a data/searches.csv")
    a = ap.parse_args()
    since, until = a.since or last_search_date(), dt.date.today()

    dois, titles = known_records()
    seen, new, log_rows, failed = set(), [], [], []
    for source, query, fn in [("PubMed", PUBMED_Q, pubmed), ("Europe PMC", EPMC_Q, europepmc)]:
        try:
            hits = fn(since, until)
        except (OSError, ValueError, KeyError) as e:
            # A failed source is not logged, so the next run searches its window again.
            failed.append(f"{source}: {e}")
            continue
        n_new = 0
        for h in hits:
            key = h["doi"] or norm_title(h["title"])
            if (h["doi"] and h["doi"] in dois) or norm_title(h["title"]) in titles or key in seen:
                continue
            seen.add(key)
            new.append(h)
            n_new += 1
        log_rows.append([f"{until}", source, query, f"{since}", f"{until}", len(hits), n_new])

    out = pathlib.Path(a.out)
    if new:
        lines = [f"Búsqueda automática del {since} al {until}. "
                 f"{len(new)} candidatos nuevos; ninguno se incluyó todavía.", "",
                 "Para cada uno: decide **incluido** o **excluido** (con motivo) en "
                 "`data/screening.csv` mediante un PR.", ""]
        for h in new:
            if DOI_RE.match(h["doi"]):
                url = "https://doi.org/" + urllib.parse.quote(h["doi"], safe="/")
                doi = f" · [{md(h['doi'])}]({url})"
            else:
                doi = " · sin DOI válido"
            lines.append(f"- [ ] **{md(h['title'])}** — {md(h['first_author'])} · {md(h['venue'])} · "
                         f"{md(h['date'])} · {md(h['source'])} `{h['id']}`{doi}")
        out.write_text("\n".join(lines) + "\n")
    elif out.exists():
        out.unlink()

    if a.log:
        with open(ROOT / "data/searches.csv", "a", newline="") as f:
            csv.writer(f).writerows(log_rows)
    print(f"{since} → {until}: " + ", ".join(f"{r[1]} {r[5]} resultados / {r[6]} nuevos" for r in log_rows))
    for f in failed:
        print("FALLÓ", f)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()

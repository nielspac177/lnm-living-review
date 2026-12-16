#!/usr/bin/env python3
"""Validate the review data before a version is released.

Checks the structure of data/studies.json and data/claims.json, that every
included study is in data/screening.csv and, with --crossref, that every DOI
resolves on CrossRef and its first author matches the recorded one.
Exits with code 1 on errors; author mismatches are warnings.
"""
import argparse
import csv
import json
import pathlib
import re
import sys
import time
import unicodedata
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
REQ = {"id": str, "au": str, "y": int, "mo": int, "ti": str, "ve": str, "ty": str, "p": str,
       "q": str, "dz": str, "da": str, "r": str, "cl": str, "src": int, "doi": str, "added": str}
CL_RE = re.compile(r"^[a-g]:[cdmn](,[a-g]:[cdmn])*$")


def fold(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--crossref", action="store_true")
    a = ap.parse_args()
    errors, warnings = [], []

    studies = json.loads((ROOT / "data/studies.json").read_text())
    ids, dois = set(), set()
    for s in studies:
        sid = s.get("id", "?")
        for k, t in REQ.items():
            if not isinstance(s.get(k), t):
                errors.append(f"{sid}: '{k}' missing or not {t.__name__}")
        if s.get("p") not in {"C", "D", "I", "M"}:
            errors.append(f"{sid}: invalid position {s.get('p')!r}")
        if s.get("ty") not in {"art", "pre", "car"}:
            errors.append(f"{sid}: invalid type {s.get('ty')!r}")
        if not 1 <= s.get("mo", 0) <= 12:
            errors.append(f"{sid}: month out of range")
        if not re.fullmatch(r"v[1-9][0-9]*", s.get("added", "")):
            errors.append(f"{sid}: 'added' must be a version such as v1")
        if not CL_RE.match(s.get("cl", "")):
            errors.append(f"{sid}: 'cl' must look like a:c,b:d (claim a–g, direction c/d/m/n)")
        if sid in ids:
            errors.append(f"{sid}: duplicate id")
        if s.get("doi", "").lower() in dois:
            errors.append(f"{sid}: duplicate DOI")
        ids.add(sid)
        dois.add(s.get("doi", "").lower())

    claims = json.loads((ROOT / "data/claims.json").read_text())
    if [c["id"] for c in claims] != list("abcdefg"):
        errors.append("claims.json: expected claims a–g in order")
    for c in claims:
        if c.get("certainty_score") not in {1, 2, 3, 4}:
            errors.append(f"claims.json ({c.get('id')}): certainty_score must be 1–4")

    with open(ROOT / "data/screening.csv", newline="") as f:
        included = {r["key"] for r in csv.DictReader(f) if r["decision"] == "included"}
    for missing in sorted(ids - included):
        errors.append(f"{missing}: in studies.json but not 'included' in screening.csv")
    for extra in sorted(included - ids):
        errors.append(f"{extra}: 'included' in screening.csv but missing from studies.json")

    if a.crossref:
        for s in studies:
            url = "https://api.crossref.org/works/" + s["doi"]
            req = urllib.request.Request(url, headers={"User-Agent": "lnm-living-review/1.0"})
            try:
                with urllib.request.urlopen(req, timeout=30) as r:
                    m = json.load(r)["message"]
            except Exception as e:  # noqa: BLE001 - any failure means the DOI did not resolve
                errors.append(f"{s['id']}: DOI {s['doi']} does not resolve on CrossRef ({e})")
                continue
            fam = fold((m.get("author") or [{}])[0].get("family", ""))
            if fam and fam.split()[-1] not in fold(s["au"]):
                warnings.append(f"{s['id']}: first author on CrossRef '{fam}', recorded '{s['au']}'")
            time.sleep(0.2)

    for w in warnings:
        print("WARNING:", w)
    for e in errors:
        print("ERROR:", e)
    print(f"{len(studies)} studies, {len(claims)} claims, {len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()

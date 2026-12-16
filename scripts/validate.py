#!/usr/bin/env python3
"""Valida los datos de la revisión antes de publicar una versión.

Comprueba la estructura de data/studies.json y data/claims.json, que cada
estudio incluido figure en data/screening.csv y, con --crossref, que cada DOI
resuelva en CrossRef y que su primer autor coincida con el registrado.
Sale con código 1 si hay errores; las discrepancias de autor son avisos.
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
       "q": str, "dz": str, "da": str, "r": str, "cl": str, "src": int, "doi": str}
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
                errors.append(f"{sid}: falta «{k}» o no es {t.__name__}")
        if s.get("p") not in {"C", "D", "I", "M"}:
            errors.append(f"{sid}: postura inválida {s.get('p')!r}")
        if s.get("ty") not in {"art", "pre", "car"}:
            errors.append(f"{sid}: tipo inválido {s.get('ty')!r}")
        if not 1 <= s.get("mo", 0) <= 12:
            errors.append(f"{sid}: mes fuera de rango")
        if not CL_RE.match(s.get("cl", "")):
            errors.append(f"{sid}: «cl» debe ser como a:c,b:d (afirmación a–g, dirección c/d/m/n)")
        if sid in ids:
            errors.append(f"{sid}: id duplicado")
        if s.get("doi", "").lower() in dois:
            errors.append(f"{sid}: DOI duplicado")
        ids.add(sid)
        dois.add(s.get("doi", "").lower())

    claims = json.loads((ROOT / "data/claims.json").read_text())
    if [c["id"] for c in claims] != list("abcdefg"):
        errors.append("claims.json: se esperan las afirmaciones a–g en orden")
    for c in claims:
        if c.get("certainty_score") not in {1, 2, 3, 4}:
            errors.append(f"claims.json ({c.get('id')}): certainty_score debe ser 1–4")

    with open(ROOT / "data/screening.csv", newline="") as f:
        included = {r["clave"] for r in csv.DictReader(f) if r["decision"] == "incluido"}
    for missing in sorted(ids - included):
        errors.append(f"{missing}: está en studies.json pero no como «incluido» en screening.csv")
    for extra in sorted(included - ids):
        errors.append(f"{extra}: «incluido» en screening.csv pero falta en studies.json")

    if a.crossref:
        for s in studies:
            url = "https://api.crossref.org/works/" + s["doi"]
            req = urllib.request.Request(url, headers={"User-Agent": "lnm-living-review/1.0"})
            try:
                with urllib.request.urlopen(req, timeout=30) as r:
                    m = json.load(r)["message"]
            except Exception as e:  # noqa: BLE001 - any failure means the DOI did not resolve
                errors.append(f"{s['id']}: el DOI {s['doi']} no resuelve en CrossRef ({e})")
                continue
            fam = fold((m.get("author") or [{}])[0].get("family", ""))
            if fam and fam.split()[-1] not in fold(s["au"]):
                warnings.append(f"{s['id']}: primer autor en CrossRef «{fam}», registrado «{s['au']}»")
            time.sleep(0.2)

    for w in warnings:
        print("AVISO:", w)
    for e in errors:
        print("ERROR:", e)
    print(f"{len(studies)} estudios, {len(claims)} afirmaciones, {len(errors)} errores, {len(warnings)} avisos")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""T0.5: Prüft, ob zitierte Def./Satz-Nummern in den angegebenen Folien vorkommen.

  python3 00_meta/check_sources.py [--strict]

Kein Ersatz für T1: Es prüft nur, ob die Nummer im PDF existiert, nicht ob
die Aussage stimmt.
"""
import re
import sys
import pathlib
import subprocess
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
SIS = pathlib.Path("/home/harmy/Uni/sisyphus")
NUM = re.compile(r"\b(?:Def(?:inition)?|Satz|Lemma|Korollar|Folgerung|Theorem)\s*(\d+\.\d+)")
CITE = re.compile(r"(?:Def(?:inition)?|Satz|Lemma|Korollar|Folgerung|Theorem)\s*(\d+\.\d+(?:\s*[–-]\s*\d+\.\d+)?)")
ANYNUM = re.compile(r"\d+\.\d+(?:\s*[–-]\s*\d+\.\d+)?")
AX = re.compile(r"\((K|G|V)(\d+)\)")
RANGES = {"K": 9, "G": 4, "V": 8}
HELD = {"1", "2", "3", "4", "5"}
VL = re.compile(r"VL\s*(\d+)([a-z]?)")
_cache = {}


def expand(raw):
    """'5.30–5.34' → {'5.30', ..., '5.34'}; sonst {'5.30'}."""
    parts = re.split(r"\s*[–-]\s*", raw)
    if len(parts) == 2:
        a, b = parts
        try:
            ma, na = (int(x) for x in a.split("."))
            mb, nb = (int(x) for x in b.split("."))
        except ValueError:
            return {parts[0]}
        if ma == mb and 0 <= nb - na <= 20:
            return {f"{ma}.{i}" for i in range(na, nb + 1)}
    return {parts[0]}



def pdf_text(path):
    if path not in _cache:
        try:
            _cache[path] = subprocess.run(
                ["pdftotext", "-layout", str(path), "-"],
                capture_output=True, text=True, timeout=30).stdout
        except Exception:
            _cache[path] = ""
    return _cache[path]


def candidates(source, sisyphus):
    out = []
    if sisyphus and sisyphus.endswith(".pdf"):
        p = SIS / sisyphus
        if p.exists():
            out.append(p)
    for num, letter in VL.findall(source or ""):
        n = int(num)
        for course in ("MafI1", "RS", "Logik"):
            base = SIS / "ws26" / course / "Vorlesungen"
            for folder in (base, base / "WS25"):
                if folder.exists():
                    out += list(folder.glob(f"VL{n:02d}{letter}*.pdf"))
    return list(dict.fromkeys(out))


def main():
    strict = "--strict" in sys.argv
    notes = sorted((ROOT / "10_concepts").glob("*.md")) + sorted((ROOT / "50_exercises").rglob("*.md"))
    checked = missing = skipped = 0
    report = []
    unverifiable = []
    stated = set()
    for p in list((ROOT / "10_concepts").glob("*.md")) + list((ROOT / "15_bridges").glob("*.md")) + list((ROOT / "30_examples").glob("*.md")):
        for title in re.findall(r"^> \[!abstract\]\s*(.+)$", p.read_text(encoding="utf-8"), re.M):
            for raw in CITE.findall(title):
                stated |= expand(raw)
    unstated = defaultdict(set)
    axiom_bad = set()
    for p in notes:
        text = p.read_text(encoding="utf-8")
        fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not fm:
            continue
        head = fm.group(1)
        sisy = re.search(r'^sisyphus:\s*"([^"]*)"', head, re.M)
        src = re.search(r'^source:\s*"([^"]*)"', head, re.M)
        rel = p.relative_to(ROOT)
        in_scope = rel.parts[0] == "50_exercises" and len(rel.parts) > 1 and rel.parts[1] == "MafI1"
        if in_scope:
            for raw in CITE.findall(text):
                for n in expand(raw):
                    if n.split(".")[0] not in HELD:
                        continue
                    if n not in stated:
                        unstated[n].add(p.stem)
        for kind, num in AX.findall(text):
            if not 1 <= int(num) <= RANGES[kind]:
                axiom_bad.add(f"({kind}{num}) in {p.stem}")
        nums = sorted(set(NUM.findall(text)))
        if not nums:
            continue
        pdfs = candidates(src.group(1) if src else "", sisy.group(1) if sisy else "")
        if not pdfs:
            skipped += 1
            continue
        corpus = re.sub(r"\s+", " ", " ".join(pdf_text(x) for x in pdfs))
        if len(corpus.strip()) < 100:
            unverifiable.append(f"{p.stem}: Quelle ohne Text (Scan) — Nummern nicht prüfbar")
            continue
        absent = [n for n in nums if not re.search(rf"(?<!\d){re.escape(n)}(?!\d)", corpus)]
        checked += 1
        if absent:
            missing += 1
            report.append(f"{p.stem}: nicht im PDF: {', '.join(absent)}  ({pdfs[0].name})")
    for line in report:
        print("WARN  " + line)
    for line in unverifiable:
        print("INFO  " + line)
    for n, stems in sorted(unstated.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        names = ", ".join(sorted(stems)[:5]) + (" …" if len(stems) > 5 else "")
        print(f"WARN  {n}: zitiert, aber nirgends als Satz/Definition formuliert — {names}")
    for line in sorted(axiom_bad):
        print("WARN  Axiom außerhalb des Bereichs: " + line)
    print(f"\n{checked} Notizen mit Nummern geprüft · {missing} mit Abweichung · "
          f"{len(unverifiable)} nicht prüfbar (Scan) · {skipped} ohne PDF-Quelle · "
          f"{len(unstated)} Nummern ohne Nachschlageort · {len(axiom_bad)} Axiom-Fehler")
    return 1 if (strict and (missing or unstated or axiom_bad)) else 0


if __name__ == "__main__":
    sys.exit(main())

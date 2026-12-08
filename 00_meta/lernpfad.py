#!/usr/bin/env python3
"""Lernpfade prüfen und indexieren.

  python3 00_meta/lernpfad.py --index
  python3 00_meta/lernpfad.py --check
"""
import re
import sys
import pathlib
from collections import defaultdict

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
PATHS = ROOT / "45_paths"
INDEX = ROOT / "00_meta" / "LERNPFADE.md"
REQUIRED = ("title", "id", "type", "course", "status", "source")
STATION = re.compile(r"^### Station \d+ — (.+)$", re.M)
LINK = re.compile(r"\[\[([^\]|#]+)")


def fm_of(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    try:
        return yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        return {}


def paths():
    return sorted(PATHS.glob("*.md"))


def index():
    rows = []
    for p in paths():
        fm = fm_of(p.read_text(encoding="utf-8"))
        concepts = fm.get("concepts") or []
        if isinstance(concepts, str):
            concepts = [concepts]
        rows.append((str(fm.get("id", "—")), str(fm.get("title", p.stem)),
                     str(fm.get("course", "—")), ", ".join(map(str, concepts)),
                     str(fm.get("status", "—")), p.stem))
    rows.sort()
    lines = [
        "---",
        'title: "Lernpfade"',
        'aliases: ["Lernpfad-Register", "LERNPFADE"]',
        "tags: [meta]",
        "status: draft",
        'source: "generiert von 00_meta/lernpfad.py"',
        "---",
        "",
        "> [!warning]- Ungeprüft · draft",
        "> Automatisch erzeugt von `00_meta/lernpfad.py`. Nicht von Hand ändern.",
        "",
        "# Lernpfade",
        "",
        "| ID | Titel | Kurs | Konzepte | Status | Pfad |",
        "|---|---|---|---|---|---|",
    ]
    for pid, title, course, concepts, status, stem in rows:
        lines.append(f"| {pid} | {title} | {course} | {concepts} | {status} | [[{stem}]] |")
    lines.append("")
    lines.append(f"*{len(rows)} Pfade. Neu erzeugen: `python3 00_meta/lernpfad.py --index`.*")
    lines.append("")
    INDEX.write_text("\n".join(lines), encoding="utf-8")
    print(f"{INDEX.relative_to(ROOT)}: {len(rows)} Pfade")


def known_notes():
    known = set()
    for p in ROOT.rglob("*.md"):
        if {".obsidian", ".git", ".trash"} & set(p.parts):
            continue
        known.add(p.stem.lower())
        fm = fm_of(p.read_text(encoding="utf-8"))
        for alias in fm.get("aliases") or []:
            known.add(str(alias).lower())
    return known


def check():
    known = known_notes()
    errors = []
    ids = defaultdict(list)
    count = 0
    for p in paths():
        text = p.read_text(encoding="utf-8")
        fm = fm_of(text)
        count += 1
        for key in REQUIRED:
            if not fm.get(key):
                errors.append(f"{p.stem}: Feld '{key}' fehlt")
        if fm.get("type") != "lernpfad":
            errors.append(f"{p.stem}: type ist nicht 'lernpfad'")
        ids[str(fm.get("id", "—"))].append(p.stem)

        stations = STATION.findall(text)
        if not 2 <= len(stations) <= 6:
            errors.append(f"{p.stem}: {len(stations)} Stationen (erwartet 2–6)")
        blocks = re.split(r"^### Station \d+ — ", text, flags=re.M)[1:]
        for i, block in enumerate(blocks, 1):
            for marker in ("**Lesen:**", "**Überspringen:**", "**Wofür:**"):
                if marker not in block:
                    errors.append(f"{p.stem}: Station {i} ohne {marker}")
        for sec in ("## Stop-Kriterium", "## Checkpoint"):
            if sec not in text:
                errors.append(f"{p.stem}: Abschnitt fehlt: {sec}")

        for target in LINK.findall(text):
            t = target.strip()
            if t and "…" not in t and t.lower() not in known:
                errors.append(f"{p.stem}: Linkziel fehlt: [[{t}]]")

    for pid, stems in ids.items():
        if len(stems) > 1:
            errors.append(f"ID {pid} doppelt: {', '.join(stems)}")

    for e in errors:
        print("ERROR  " + e)
    print(f"\n{count} Pfade · {len(errors)} Fehler")
    return 1 if errors else 0


def main():
    if "--index" in sys.argv:
        index()
        return 0
    if "--check" in sys.argv:
        return check()
    print("Aufruf: python3 00_meta/lernpfad.py --index | --check")
    return 1


if __name__ == "__main__":
    sys.exit(main())

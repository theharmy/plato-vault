#!/usr/bin/env python3
"""T0-Prüfung für Plato. Aufruf:  python3 00_meta/check.py [--strict]

ERROR  = Regelverstoß, vor dem Commit beheben.
WARN   = Hinweis, kein Blocker.
PLAN   = verlinkte, aber noch nicht geschriebene Notiz — Fortschrittsanzeige.
"""
import re
import sys
import pathlib
from collections import defaultdict

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SISYPHUS = pathlib.Path("/home/harmy/Uni/sisyphus")
META = {"CONVENTIONS.md", "GLOSSARY.md", "Note-Skelett.md", "SOURCES.md", "PLAN.md"}
CAPS = {"10_concepts": (450, 900), "20_notation": (200, 500),
        "15_bridges": (300, 650), "30_examples": (350, 700)}
BANNED = re.compile(r'[<>{}|\\:*?"]')
ARTEFACT = re.compile(r"\x24\{\}")   # Export-Artefakt, absichtlich zerlegt
CODE = re.compile(r"```.*?```|`[^`\n]+`", re.S)


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, None
    try:
        return yaml.safe_load(m.group(1)) or {}, m.end()
    except yaml.YAMLError as exc:
        return exc, None


def main():
    strict = "--strict" in sys.argv
    files = sorted(p for p in ROOT.rglob("*.md")
                   if not {".obsidian", ".trash", ".git"} & set(p.parts))
    known = set()
    for p in files:
        known.add(p.stem.lower())
        fm, _ = frontmatter(p.read_text(encoding="utf-8"))
        if isinstance(fm, dict):
            for alias in fm.get("aliases") or []:
                known.add(str(alias).lower())
    errors, warnings, planned = [], [], defaultdict(set)

    glossary = {}
    gpath = ROOT / "00_meta" / "GLOSSARY.md"
    if gpath.exists():
        for line in gpath.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\|\s*\[\[([^\]|]+)\]\](?:\|[^\]]*)?\s*\|\s*(.+?)\s*\|\s*$", line)
            if m:
                glossary[m.group(1).strip()] = m.group(2).strip()

    for path in files:
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        fm, offset = frontmatter(text)

        if BANNED.search(path.name):
            errors.append(f"{rel}: verbotenes Zeichen im Dateinamen")
        if ARTEFACT.search(text) and path.name != "CONVENTIONS.md":
            errors.append(f"{rel}: Export-Artefakt im Mathe-Code")
        if text.count("$$") % 2:
            errors.append(f"{rel}: ungerade Anzahl $$")
        if isinstance(fm, Exception) or fm is None:
            errors.append(f"{rel}: keine gültige Frontmatter")
            continue

        body = text[offset:]
        words = len(re.findall(r"\S+", body))
        is_meta = path.name in META

        if not is_meta:
            for key in ("title", "status", "source"):
                if key not in fm:
                    errors.append(f"{rel}: Feld '{key}' fehlt")
            if fm.get("status") not in ("draft", "checked", "verified"):
                errors.append(f"{rel}: status={fm.get('status')!r}")
            if fm.get("status") == "draft" and "Ungeprüft" not in text:
                errors.append(f"{rel}: draft ohne Banner")
            sis = str(fm.get("sisyphus") or "").strip()
            if sis and not (SISYPHUS / sis).exists():
                warnings.append(f"{rel}: sisyphus-Pfad existiert nicht: {sis}")

        cap = CAPS.get(rel.parts[0])
        index = path.name in {"NOTATION.md", "PLAN.md"}
        if cap and not index and not fm.get("stub") and not cap[0] <= words <= cap[1]:
            warnings.append(f"{rel}: {words} Wörter, erwartet {cap[0]}–{cap[1]}")

        if rel.parts[0] == "10_concepts":
            m = re.search(r"\*\*In einem Satz\.\*\*\s*(.+)", body)
            if m and fm.get("title") in glossary:
                if m.group(1).strip() != glossary[fm["title"]]:
                    errors.append(f"{rel}: 'In einem Satz' weicht vom Glossar ab")
            elif fm.get("title") not in glossary:
                warnings.append(f"{rel}: kein Glossareintrag")

        if not is_meta:
            clean = CODE.sub("", text)
            targets = set(re.findall(r"\[\[([^\]|#]+)", clean))
            for key in ("requires", "leads_to"):
                for link in fm.get(key) or []:
                    m = re.match(r"\[\[([^\]|#]+)", str(link))
                    if m:
                        targets.add(m.group(1))
            for target in targets:
                if target.strip().lower() not in known:
                    planned[target.strip()].add(str(rel))

    for p, sources in sorted(planned.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        warnings.append(f"PLAN  [[{p}]] — {len(sources)} Notiz(en) warten")

    for w in dict.fromkeys(warnings):
        print(w if w.startswith("PLAN") else f"WARN   {w}")
    for e in dict.fromkeys(errors):
        print(f"ERROR  {e}")
    real = [w for w in set(warnings) if not w.startswith("PLAN")]
    print(f"\n{len(files)} Notizen · {len(set(errors))} Fehler · {len(real)} Hinweise · {len(planned)} offene Links")
    return 1 if errors or (strict and real) else 0


if __name__ == "__main__":
    sys.exit(main())

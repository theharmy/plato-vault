#!/usr/bin/env python3
"""Vollständigkeitscheck für Plato. Erzeugt 00_meta/REPORT.md.

Aufruf:
  python3 00_meta/audit.py          # nur lokal
  python3 00_meta/audit.py --site   # zusätzlich alle Sitemap-URLs prüfen
"""
import re
import sys
import yaml
import pathlib
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
SISYPHUS = pathlib.Path("/home/harmy/Uni/sisyphus/ws26")
SITE = "https://theharmy.github.io/plato"
CHECK_SITE = "--site" in sys.argv

CONCEPT_SECTIONS = ["## Lesen & Schreiben", "## Definition", "## Bild", "## Beispiele",
                    "## Typische Aufgaben & Fallen", "## Selbsttest", "## Verknüpfungen"]
NOTATION_SECTIONS = ["## Lesen & Schreiben", "## Definition", "## Beispiele", "## Selbsttest"]
BRIDGE_SECTIONS = ["## Was du schon kennst", "## Was daraus wird", "## Vorkommen"]
EXERCISE_SECTIONS = ["## Aufgabe", "## Was man aus dem Blatt mitnimmt", "## Verknüpfungen"]


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    try:
        return yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        return {}


def main():
    notes = [p for p in ROOT.rglob("*.md")
             if not {".obsidian", ".git", ".trash"} & set(p.parts)]
    text = {p: p.read_text(encoding="utf-8") for p in notes}
    fm = {p: frontmatter(t) for p, t in text.items()}

    problems = defaultdict(list)   # severity -> messages
    stats = {}

    # --- Struktur ---
    bodies = [p for p in notes if fm[p].get("status") and "stub: true" not in text[p]]
    concepts = [p for p in bodies if p.relative_to(ROOT).parts[0] == "10_concepts"]
    bridges = [p for p in bodies if p.relative_to(ROOT).parts[0] == "15_bridges"]
    notation = [p for p in bodies if p.relative_to(ROOT).parts[0] == "20_notation" and p.stem != "NOTATION"]
    exercises = [p for p in bodies if p.relative_to(ROOT).parts[0] == "50_exercises" and re.search(r"UE\s?0?\d", p.stem)]
    maps = [p for p in bodies if p.relative_to(ROOT).parts[0] == "40_maps"]

    for p in concepts:
        for sec in CONCEPT_SECTIONS:
            if sec not in text[p]:
                problems["FAIL"].append(f"{p.stem}: Abschnitt fehlt: {sec}")
        if "[!failure]" not in text[p]:
            problems["WARN"].append(f"{p.stem}: kein Nicht-Beispiel")
        if text[p].count("[!question]") < 3:
            problems["WARN"].append(f"{p.stem}: weniger als 3 Selbsttests")
    for p in notation:
        for sec in NOTATION_SECTIONS:
            if sec not in text[p]:
                problems["WARN"].append(f"{p.stem}: Abschnitt fehlt: {sec}")
    for p in bridges:
        for sec in BRIDGE_SECTIONS:
            if sec not in text[p]:
                problems["WARN"].append(f"{p.stem}: Abschnitt fehlt: {sec}")
    for p in exercises:
        for sec in EXERCISE_SECTIONS:
            if sec not in text[p]:
                problems["WARN"].append(f"{p.stem}: Abschnitt fehlt: {sec}")
        if "[!example]-" not in text[p]:
            problems["WARN"].append(f"{p.stem}: keine gefaltete Lösung")

    stats["Konzepte"] = len(concepts)
    stats["Brücken"] = len(bridges)
    stats["Notation"] = len(notation) + 1  # + Indexseite
    stats["Übungen"] = len(exercises)
    stats["Karten"] = len(maps)

    # --- Stubs ---
    stubs = [p.stem for p in notes if "stub: true" in text[p]]
    stats["Stubs"] = len(stubs)

    # --- Quellen ---
    no_sis = [p.stem for p in concepts if not str(fm[p].get("sisyphus") or "").strip()]
    prework = [p.stem for p in concepts if "noch nicht gehalten" in text[p]]
    gtuw = [p.stem for p in notes if "provenance:" in text[p]]
    stats["ohne Sisyphus-Pfad"] = len(no_sis)
    stats["vorausgearbeitet"] = len(prework)
    stats["GTUW-Herkunft"] = len(gtuw)

    # --- Links / Orphans ---
    known = set()
    for p in notes:
        known.add(p.stem.lower())
        for a in fm[p].get("aliases") or []:
            known.add(str(a).lower())
    inbound = Counter()
    broken = []
    for p in notes:
        if p.name == "REPORT.md":
            continue
        clean = re.sub(r"```.*?```", "", text[p], flags=re.S)
        for t in set(re.findall(r"\[\[([^\]|#]+)", clean)):
            if "…" in t:
                continue
            key = t.strip().lower()
            inbound[key] += 1
            if key not in known:
                broken.append(f"{p.stem} → [[{t}]]")
    orphans = sorted(p.stem for p in notes
                     if p.relative_to(ROOT).parts[0] in ("10_concepts", "15_bridges", "20_notation")
                     and inbound[p.stem.lower()] == 0)
    stats["offene Links"] = len(broken)
    stats["Orphans"] = len(orphans)

    # --- Redundanz ---
    dup_titles = [t for t, c in Counter(p.stem.lower() for p in notes).items() if c > 1]
    cluster_labels = set()
    for f in sorted((ROOT / "00_meta" / "plan").glob("*.yml")):
        d = yaml.safe_load(f.read_text(encoding="utf-8"))
        for c in d.get("clusters", []):
            cluster_labels.add(c["label"])
    cluster_bodies = defaultdict(int)
    for f in sorted((ROOT / "00_meta" / "plan").glob("*.yml")):
        d = yaml.safe_load(f.read_text(encoding="utf-8"))
        for c in d.get("clusters", []):
            for n in c["notes"]:
                np = ROOT / "10_concepts" / f"{n['title']}.md"
                if np.exists() and "stub: true" not in np.read_text(encoding="utf-8"):
                    cluster_bodies[c["label"]] += 1
    stub_cluster = [s for s in stubs if s in cluster_labels and cluster_bodies.get(s, 0) > 0]

    # --- Übungen / Material ---
    ex_by_course = Counter(p.relative_to(ROOT).parts[1] for p in exercises)
    material = {}
    if SISYPHUS.exists():
        for course in ("MafI1", "Logik", "DAP1", "RS", "RvS", "WRUMS"):
            d = SISYPHUS / course
            if d.exists():
                material[course] = sum(1 for _ in d.rglob("*.pdf"))

    # --- Site ---
    site_bad = []
    site_total = 0
    if CHECK_SITE:
        try:
            xml = urllib.request.urlopen(f"{SITE}/sitemap.xml", timeout=20).read().decode()
            urls = re.findall(r"<loc>([^<]+)</loc>", xml)
            site_total = len(urls)

            def code(u):
                try:
                    req = urllib.request.Request(u, method="HEAD")
                    with urllib.request.urlopen(req, timeout=15) as r:
                        return u, r.status
                except Exception:
                    return u, 0

            with ThreadPoolExecutor(max_workers=12) as ex:
                for u, c in ex.map(code, urls):
                    if c != 200:
                        site_bad.append(f"{c} {u}")
        except Exception as exc:
            problems["WARN"].append(f"Site-Check fehlgeschlagen: {exc}")

    # --- Report ---
    def verdict(ok, warn=0):
        return "OK" if ok and not warn else ("WARN" if not ok and not warn else "FAIL")

    lines = [
        "---",
        "title: Vollständigkeitsbericht",
        "aliases: [Report, Audit, Vollständigkeitsbericht]",
        "status: checked",
        'source: "00_meta/audit.py"',
        "---",
        "",
        "# Vollständigkeitsbericht",
        "",
        f"Stand: {date.today():%Y-%m-%d}. Erzeugt von `00_meta/audit.py`; nicht von Hand editieren.",
        "",
        "## Ampel",
        "",
        "| Bereich | Status | Befund |",
        "|---|---|---|",
    ]
    struct_bad = sum(1 for m in problems["FAIL"] if "Abschnitt" in m)
    lines.append(f"| Struktur | {'OK' if not struct_bad else 'FAIL'} | {struct_bad} fehlende Pflichtabschnitte |")
    lines.append(f"| Links | {'OK' if not broken else 'FAIL'} | {len(broken)} offene, {len(orphans)} Orphans |")
    lines.append(f"| Stubs | {'OK' if len(stubs) == 0 else 'WARN'} | {len(stubs)} geplant |")
    lines.append(f"| Quellen | {'OK' if not no_sis else 'WARN'} | {len(no_sis)} ohne Sisyphus-Pfad, {len(prework)} vorausgearbeitet |")
    if CHECK_SITE:
        lines.append(f"| Site | {'OK' if not site_bad else 'FAIL'} | {site_total} Seiten, {len(site_bad)} nicht 200 |")
    lines.append("")

    lines += ["## Kennzahlen", ""]
    for k, v in stats.items():
        lines.append(f"- {k}: **{v}**")
    lines.append("")

    if stubs:
        lines += ["## Stubs (geplant)", ""]
        lines.append(", ".join(sorted(stubs)))
        lines.append("")

    if no_sis:
        lines += ["## Konzepte ohne Sisyphus-Pfad", ""]
        lines.append(", ".join(sorted(no_sis)))
        lines.append("")

    if broken:
        lines += ["## Offene Links", ""]
        for b in broken[:40]:
            lines.append(f"- {b}")
        lines.append("")

    if orphans:
        lines += ["## Orphans (kein eingehender Link)", ""]
        lines.append(", ".join(orphans))
        lines.append("")

    if stub_cluster:
        lines += ["## Redundanz-Verdacht", ""]
        lines.append("Stubs, deren Titel einem Cluster-Label entspricht: " + ", ".join(stub_cluster))
        lines.append("")

    if dup_titles:
        lines += ["## Doppelte Dateinamen", ""]
        lines.append(", ".join(dup_titles))
        lines.append("")

    if material:
        lines += ["## Material in Sisyphus", "", "| Kurs | PDFs |", "|---|---|"]
        for c, n in material.items():
            lines.append(f"| {c} | {n} |")
        lines.append("")

    if ex_by_course:
        lines += ["## Übungsnotizen", "", "| Kurs | Notizen |", "|---|---|"]
        for c, n in sorted(ex_by_course.items()):
            lines.append(f"| {c} | {n} |")
        lines.append("")

    lines += ["## Fix-Liste", ""]
    all_problems = problems["FAIL"] + problems["WARN"]
    if not all_problems:
        lines.append("Nichts Offenes auf struktureller Ebene. Inhaltliche Prüfung bleibt T1 (Lesen).")
    else:
        for m in all_problems[:40]:
            lines.append(f"- {m}")
        if len(all_problems) > 40:
            lines.append(f"- … und {len(all_problems) - 40} weitere")
    lines.append("")

    (ROOT / "00_meta" / "REPORT.md").write_text("\n".join(lines), encoding="utf-8")

    print(f"FAIL {len(problems['FAIL'])} · WARN {len(problems['WARN'])} · "
          f"{stats['Konzepte']} Konzepte · {stats['Stubs']} Stubs · {stats['offene Links']} offene Links")
    if CHECK_SITE:
        print(f"Site: {site_total} Seiten, {len(site_bad)} nicht 200")
    return 0


if __name__ == "__main__":
    sys.exit(main())

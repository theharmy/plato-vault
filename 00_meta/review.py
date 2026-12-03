#!/usr/bin/env python3
"""Review-Werkzeug für Plato.

  python3 00_meta/review.py --list        # OFFEN.md neu erzeugen, Fortschritt aktualisieren
  python3 00_meta/review.py --progress    # Zahlen ausgeben
  python3 00_meta/review.py "Menge"       # Notiz auf checked setzen, Banner entfernen

Promoten entfernt nur den „Ungeprüft"-Banner; Inhalt bleibt unangetastet.
"""
import re
import sys
import yaml
import pathlib
from datetime import date
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLAN = ROOT / "00_meta" / "plan"
OFFEN = ROOT / "00_meta" / "OFFEN.md"
REVIEW = ROOT / "00_meta" / "REVIEW.md"
FOLDERS = ("10_concepts", "15_bridges", "20_notation", "50_exercises")


def fm_of(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, 0
    try:
        return yaml.safe_load(m.group(1)) or {}, m.end()
    except yaml.YAMLError:
        return {}, m.end()


def plan_notes():
    out = []
    for f in sorted(PLAN.glob("*.yml")):
        d = yaml.safe_load(f.read_text(encoding="utf-8"))
        for c in d.get("clusters", []):
            for n in c["notes"]:
                out.append((d["label"], c["label"], n["title"], "10_concepts"))
        for n in d.get("notes", []):
            out.append((d["label"], d["label"], n["title"], d.get("folder", "10_concepts")))
    return out


def note_state(folder, title):
    p = ROOT / folder / f"{title}.md"
    if not p.exists():
        return None, p
    t = p.read_text(encoding="utf-8")
    fm, _ = fm_of(t)
    if fm.get("status") in ("checked", "verified"):
        return fm["status"], p
    if "stub: true" in t:
        return "stub", p
    return "draft", p


def collect():
    rows = []
    for strand, cluster, title, folder in plan_notes():
        state, _ = note_state(folder, title)
        rows.append((strand, cluster, title, folder, state))
    # Übungen (nicht im Plan)
    for p in sorted((ROOT / "50_exercises").rglob("*.md")):
        t = p.read_text(encoding="utf-8")
        fm, _ = fm_of(t)
        state = fm.get("status")
        if state not in ("checked", "verified"):
            state = "stub" if "stub: true" in t else "draft"
        rows.append(("Übungen", p.parent.name, p.stem, str(p.parent.relative_to(ROOT)), state))
    return rows


def counts(rows):
    c = defaultdict(lambda: defaultdict(int))
    for strand, _, _, _, state in rows:
        c[strand][state or "fehlt"] += 1
    return c


def write_progress(rows):
    c = counts(rows)
    lines = ["<!-- progress:start -->", "", "| Strang | geprüft | offen | gesamt |", "|---|---|---|---|"]
    for strand, d in c.items():
        done = d.get("checked", 0) + d.get("verified", 0)
        total = sum(d.values())
        lines.append(f"| {strand} | {done} | {total - done} | {total} |")
        lines += []
    lines.append("")
    lines.append(f"Stand: {date.today():%Y-%m-%d}")
    lines.append("<!-- progress:end -->")
    block = "\n".join(lines)
    t = REVIEW.read_text(encoding="utf-8")
    t = re.sub(r"<!-- progress:start -->.*?<!-- progress:end -->", block, t, flags=re.S)
    REVIEW.write_text(t, encoding="utf-8")


def write_offen(rows):
    groups = defaultdict(lambda: defaultdict(list))
    for strand, cluster, title, folder, state in rows:
        groups[strand][cluster].append((title, state))
    out = [
        "---",
        "title: Offene Review-Queue",
        "aliases: [Offen, To-do]",
        "tags: [meta]",
        f"source: \"00_meta/review.py, {date.today():%Y-%m-%d}\"",
        "status: checked",
        "---",
        "",
        "# Offene Review-Queue",
        "",
        f"Stand: {date.today():%Y-%m-%d}. Erzeugt von `python3 00_meta/review.py --list`.",
        "",
        "- `[ ]` = draft · `[x]` = checked · `[x] ✓` = verified · Stubs stehen am Ende.",
        "",
    ]
    order = [s for s in groups if s != "Übungen"] + (["Übungen"] if "Übungen" in groups else [])
    for strand in order:
        out += [f"## {strand}", ""]
        for cluster, items in groups[strand].items():
            drafts = [(t, s) for t, s in items if s not in ("checked", "verified", "stub")]
            done = sum(1 for _, s in items if s in ("checked", "verified"))
            total = len(items)
            out.append(f"### {cluster} ({done}/{total})")
            for title, state in items:
                if state in ("stub",):
                    continue
                box = "x" if state in ("checked", "verified") else " "
                mark = " ✓" if state == "verified" else ""
                out.append(f"- [{box}] [[{title}]]{mark}")
            out.append("")
    stubs = [(s, c, t) for s, c, t, _, st in rows if st == "stub"]
    if stubs:
        out += ["## Stubs (noch kein Body)", ""]
        for strand, cluster, title in stubs:
            out.append(f"- [[{title}]] — {strand} / {cluster}")
        out.append("")
    OFFEN.write_text("\n".join(out), encoding="utf-8")


def find(name):
    for folder in FOLDERS:
        for p in (ROOT / folder).rglob("*.md"):
            t = p.read_text(encoding="utf-8")
            fm, offset = fm_of(t)
            if p.stem.lower() == name.lower() or str(fm.get("title", "")).lower() == name.lower():
                return p, t, fm, offset
    return None


def quiz(name):
    hit = find(name)
    if not hit:
        print(f"nicht gefunden: {name}")
        return 1
    p, t, fm, _ = hit
    print(f"**{p.stem}**  ·  status: {fm.get('status')}")
    print(f"Quelle: {fm.get('source')}")
    print(f"Sisyphus: {fm.get('sisyphus') or '—'}")
    qs = re.findall(r"^> \[!question\]-?\s*(.+)$", t, re.M)
    if qs:
        print("\nSelbsttest (erst beantworten, dann vergleichen):")
        for i, q in enumerate(qs, 1):
            print(f"  {i}. {q}")
    else:
        print("\nKeine Selbsttestfragen hinterlegt.")
    print(f"\nDanach: python3 00_meta/review.py \"{p.stem}\"")
    return 0


def promote(name):
    name = name.strip()
    candidates = []
    for folder in FOLDERS:
        for p in (ROOT / folder).rglob("*.md"):
            t = p.read_text(encoding="utf-8")
            fm, offset = fm_of(t)
            if p.stem.lower() == name.lower() or str(fm.get("title", "")).lower() == name.lower():
                candidates.append((p, t, fm, offset))
    if not candidates:
        print(f"nicht gefunden: {name}")
        return 1
    p, t, fm, offset = candidates[0]
    if "stub: true" in t:
        print(f"{p.stem} ist ein Stub — erst schreiben, dann promoten.")
        return 1
    if fm.get("status") in ("checked", "verified"):
        print(f"{p.stem} ist bereits {fm['status']}.")
        return 0
    body = t[offset:]
    m = re.match(r"\n?> \[!warning\][^\n]*\n(?:>[^\n]*\n)*\n?", body)
    if m and ("Ungeprüft" in m.group(0) or "Gerüst" in m.group(0)):
        t = t[:offset] + "\n" + body[m.end():]
    t = re.sub(r"^status: .*$", "status: checked", t, count=1, flags=re.M)
    p.write_text(t, encoding="utf-8")
    print(f"{p.stem}: draft → checked, Banner entfernt")
    rows = collect()
    write_offen(rows)
    write_progress(rows)
    # nächste offene Notiz im selben Cluster
    for strand, cluster, title, folder, state in rows:
        if title == p.stem and state == "checked":
            continue
        if cluster == next((c for s, c, ti, f, st in rows if ti == p.stem), None) and state == "draft":
            print(f"als Nächstes im Cluster: {title}")
            break
    return 0


def main():
    if "--list" in sys.argv:
        rows = collect()
        write_offen(rows)
        write_progress(rows)
        print("OFFEN.md und Fortschritt aktualisiert")
        return 0
    if "--quiz" in sys.argv:
        args = [a for a in sys.argv[1:] if not a.startswith("--")]
        return quiz(" ".join(args)) if args else (print("Nutzung: review.py --quiz \"Titel\"") or 1)
    if "--progress" in sys.argv:
        for strand, d in counts(collect()).items():
            done = d.get("checked", 0) + d.get("verified", 0)
            print(f"{strand:22} {done:3}/{sum(d.values()):3}")
        return 0
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if args:
        return promote(" ".join(args))
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main())

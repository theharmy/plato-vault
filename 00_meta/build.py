#!/usr/bin/env python3
"""Spine-Generator. Liest 00_meta/plan/*.yml und erzeugt:
  - 00_meta/GLOSSARY.md   (kanonische Ein-Satz-Definitionen)
  - 00_meta/PLAN.md       (Reihenfolge und Vollständigkeit)
  - Stub-Notizen in 10_concepts/, 15_bridges/, 40_maps/

Vorhandene Notizen werden nie überschrieben.
Aufruf:  python3 00_meta/build.py [--no-stubs]
"""
import json
import re
import sys
import pathlib
from collections import defaultdict

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLAN = ROOT / "00_meta" / "plan"
BANNED = re.compile(r'[<>{}|\\:*?"]')
NO_STUBS = "--no-stubs" in sys.argv
REFRESH = "--refresh" in sys.argv


def q(value):
    return json.dumps(value, ensure_ascii=False)


def load_plan():
    docs = []
    for path in sorted(PLAN.glob("*.yml")):
        docs.append(yaml.safe_load(path.read_text(encoding="utf-8")))
    return docs


def collect(docs):
    """Liste aller Notizen mit Metadaten, in Plan-Reihenfolge."""
    notes, glossary = [], []
    for doc in docs:
        strand, label, tag = doc["strand"], doc["label"], doc["tag"]
        for cluster in doc.get("clusters", []):
            for index, note in enumerate(cluster["notes"]):
                notes.append({
                    "title": note["title"], "en": note.get("en", ""),
                    "sentence": note.get("sentence", ""), "tag": tag,
                    "folder": "10_concepts", "source": cluster["source"],
                    "strand": strand, "strand_label": label,
                    "cluster": cluster["label"], "cluster_key": cluster["key"],
                    "first": index == 0,
                })
                glossary.append((strand, label, note["title"], note.get("sentence", "")))
        for note in doc.get("notes", []):
            notes.append({
                "title": note["title"], "en": note.get("en", ""),
                "sentence": note.get("sentence", ""), "tag": tag,
                "folder": doc.get("folder", "10_concepts"), "source": note.get("source") or doc.get("source", ""),
                "strand": strand, "strand_label": label,
                "cluster": label, "cluster_key": strand,
                "first": False,
            })
    return notes, glossary


def validate(notes):
    errors = []
    seen = {}
    for n in notes:
        if BANNED.search(n["title"]):
            errors.append(f"verbotenes Zeichen im Titel: {n['title']}")
        if n["title"] in seen:
            errors.append(f"Titel doppelt: {n['title']}")
        seen[n["title"]] = True
        if n["folder"] == "10_concepts" and not n["sentence"]:
            errors.append(f"Konzept ohne Satz: {n['title']}")
    return errors


def stub(note):
    aliases = [note["en"]] if note["en"] else []
    lines = [
        "---",
        f"title: {q(note['title'])}",
        f"aliases: [{', '.join(q(a) for a in aliases)}]",
        f"tags: [{note['tag']}]",
        "status: draft",
        "stub: true",
        f"source: {q(note['source'])}",
        'sisyphus: ""',
        "requires: []",
        "leads_to: []",
        "---",
        "",
        "> [!warning]- Ungeprüft · Stub",
        f"> Quelle: {note['source']}",
        f"> Body folgt im Batch `{note['cluster_key']}`. Gerüst: [[Note-Skelett]].",
        "",
        f"# {note['title']}",
        "",
    ]
    if note["sentence"]:
        lines += [f"**In einem Satz.** {note['sentence']}", ""]
    lines += [
        "> [!todo] Body fehlt",
        "> Diese Notiz trägt bisher nur Definition und Platzhalter. Der Body entsteht",
        "> nach dem Skelett in [[Note-Skelett]].",
        "",
        "## Verknüpfungen",
        "",
        "- Bauplan: [[Plan]]",
    ]
    if note["folder"] == "10_concepts":
        lines.append(f"- Karte: [[{note['strand_label']}]]")
        lines.append(f"- Cluster: {note['cluster']}")
    lines.append("")
    return "\n".join(lines)


def write_glossary(glossary):
    by_strand = defaultdict(lambda: defaultdict(list))
    labels = {}
    for strand, label, title, sentence in glossary:
        by_strand[strand][label].append((title, sentence))
        labels[strand] = label
    out = [
        "---",
        "title: Glossar",
        "aliases: [Glossary, Definitionen, Glossar]",
        "tags: [meta]",
        "status: draft",
        "---",
        "",
        "> [!warning]- Ungeprüft · draft",
        "> Generiert aus `00_meta/plan/*.yml` — nicht von Hand editieren.",
        "",
        "# Glossar — kanonische Ein-Satz-Definitionen",
        "",
        "> [!info] Regel",
        "> Der Satz hier ist **verbindlich**. Die erste Zeile jeder Konzeptnotiz unter",
        "> *In einem Satz* ist dieser Satz, wörtlich. Weicht eine Notiz ab, ist die Notiz",
        "> falsch — nicht das Glossar.",
        ">",
        f"> {sum(len(v) for v in by_strand.values()) + 0} Einträge. Quelle: `00_meta/plan/`.",
        "",
    ]
    for strand in ("fundament", "linalg", "stochastik"):
        if strand not in by_strand:
            continue
        out += [f"## {labels[strand]}", "", "| Begriff | Kanonischer Satz |", "|---|---|"]
        for cluster_notes in by_strand[strand].values():
            for title, sentence in cluster_notes:
                out.append(f"| [[{title}]] | {sentence} |")
        out.append("")
    # Zählung im Kopf nachziehen
    total = sum(len(v) for sub in by_strand.values() for v in sub.values())
    for i, line in enumerate(out):
        if line.startswith("> ") and "Einträge. Quelle" in line:
            out[i] = f"> {total} Einträge. Quelle: `00_meta/plan/`."
    (ROOT / "00_meta" / "GLOSSARY.md").write_text("\n".join(out), encoding="utf-8")


def write_plan(notes):
    status = {}
    for n in notes:
        path = ROOT / n["folder"] / f"{n['title']}.md"
        if not path.exists():
            status[n["title"]] = "fehlt"
        elif "stub: true" in path.read_text(encoding="utf-8"):
            status[n["title"]] = "stub"
        else:
            status[n["title"]] = "body"
    counts = defaultdict(int)
    for v in status.values():
        counts[v] += 1

    by_strand = defaultdict(list)
    for n in notes:
        by_strand[(n["strand"], n["strand_label"])].append(n)

    out = [
        "---",
        "title: Plan",
        "aliases: [Inventory, Bauplan]",
        "tags: [meta]",
        "status: checked",
        "---",
        "",
        "# Bauplan",
        "",
        "> [!info] Was das ist",
        "> Die verbindliche Reihenfolge des Ausbaus. Generiert aus `00_meta/plan/*.yml`.",
        "> Innerhalb eines Clusters wird von oben nach unten geschrieben: jede Notiz darf",
        "> auf alles darüber verlinken.",
        "",
        f"**{len(notes)} Notizen** · {counts['body']} mit Body · {counts['stub']} Stubs · {counts['fehlt']} offen",
        "",
        "| Strang | Cluster | Notizen | Quelle |",
        "|---|---|---|---|",
    ]
    for (strand, label), items in by_strand.items():
        clusters = defaultdict(list)
        for n in items:
            clusters[(n["cluster"], n["source"])].append(n)
        for (cluster, source), ns in clusters.items():
            out.append(f"| {label} | {cluster} | {len(ns)} | {source} |")
    out.append("")
    for (strand, label), items in by_strand.items():
        out += [f"## {label}", ""]
        clusters = defaultdict(list)
        for n in items:
            clusters[n["cluster"]].append(n)
        for cluster, ns in clusters.items():
            out += [f"### {cluster}", ""]
            for i, n in enumerate(ns, 1):
                mark = {"body": "✓", "stub": "◻", "fehlt": "·"}[status[n["title"]]]
                out.append(f"{i}. {mark} [[{n['title']}]]")
            out.append("")
    out += [
        "## Legende",
        "",
        "| Zeichen | Bedeutung |",
        "|---|---|",
        "| ✓ | Body geschrieben |",
        "| ◻ | Stub, nur Definition |",
        "| · | noch nicht angelegt |",
        "",
    ]
    (ROOT / "00_meta" / "PLAN.md").write_text("\n".join(out), encoding="utf-8")


def write_stubs(notes):
    created = 0
    for n in notes:
        path = ROOT / n["folder"] / f"{n['title']}.md"
        if path.exists():
            if REFRESH and "stub: true" in path.read_text(encoding="utf-8"):
                path.write_text(stub(n), encoding="utf-8")
                created += 1
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(stub(n), encoding="utf-8")
        created += 1
    return created


def main():
    docs = load_plan()
    notes, glossary = collect(docs)
    errors = validate(notes)
    if errors:
        for e in errors:
            print(f"ERROR {e}")
        return 1
    write_glossary(glossary)
    created = 0 if NO_STUBS else write_stubs(notes)
    write_plan(notes)
    print(f"{len(notes)} Notizen im Plan · {len(glossary)} Glossareinträge · {created} Stubs neu")
    return 0


if __name__ == "__main__":
    sys.exit(main())

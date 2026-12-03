#!/usr/bin/env python3
"""Erzeugt 00_meta/SAETZE.md aus den [!abstract]-Titeln der Konzeptnotizen.

Aufruf: python3 00_meta/register.py
"""
import re
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "00_meta" / "SAETZE.md"
CONCEPTS = ROOT / "10_concepts"
COURSES = ("MafI1", "Logik", "WRUMS", "RS", "RvS", "DAP1")
NUM = re.compile(r"\d+\.\d+(?:\s*[–-]\s*\d+\.\d+)?")


def course(source: str) -> str:
    for c in COURSES:
        if source.startswith(c):
            return c
    return "—"


def first_number(nums):
    raw = nums[0].split("–")[0].split("-")[0]
    return tuple(int(x) for x in raw.split("."))


def main():
    rows = []
    for p in sorted(CONCEPTS.glob("*.md")):
        text = p.read_text(encoding="utf-8")
        m = re.search(r'^source:\s*"([^"]*)"', text, re.M)
        src = m.group(1) if m else ""
        for title in re.findall(r"^> \[!abstract\]\s*(.+)$", text, re.M):
            nums = NUM.findall(title)
            if not nums:
                continue
            rows.append((course(src), nums, title.strip(), p.stem, src))

    rows.sort(key=lambda r: (
        COURSES.index(r[0]) if r[0] in COURSES else len(COURSES),
        first_number(r[1]),
        r[3].lower(),
    ))

    lines = [
        "---",
        'title: "Satz- und Definitionsregister"',
        'aliases: ["Sätze", "Register", "SAETZE"]',
        "tags: [meta]",
        "status: draft",
        'source: "generiert aus den [!abstract]-Titeln der Konzeptnotizen"',
        "---",
        "",
        "> [!warning]- Ungeprüft · draft",
        "> Automatisch erzeugt von `00_meta/register.py`. Kanonischer Ort ist die verlinkte Notiz — hier steht nur der Index. Nicht von Hand ändern.",
        "",
        "# Satz- und Definitionsregister",
        "",
        "**Wofür.** Jede Nummer, die in einer Notiz zitiert wird, muss nachschlagbar sein. Dieses Register zeigt, wo im Vault welche Definition oder welcher Satz steht.",
        "",
        "| Nummer | Was | Notiz | Quelle |",
        "|---|---|---|---|",
    ]
    for _, nums, title, stem, src in rows:
        was = title.replace("|", "/")
        quelle = src.replace("|", "/")[:70]
        lines.append(f"| {', '.join(nums)} | {was} | [[{stem}]] | {quelle} |")
    lines.append("")
    lines.append(f"*{len(rows)} Einträge. Neu erzeugen: `python3 00_meta/register.py`.*")
    lines.append("")

    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {len(rows)} Einträge")


if __name__ == "__main__":
    main()

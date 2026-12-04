---
title: "Rechnerstrukturen"
aliases: ["RS", "Rechnerstrukturen Karte"]
tags: [rs, moc]
status: draft
source: "RS, VL02–07 (WS26/27)"
sisyphus: "ws26/RS/Vorlesungen/"
---

> [!warning]- Ungeprüft · Gerüst · WS26/27
> Destillat, keine Nacherzählung: neun Konzepte aus den Kapiteln 4–8. Die Folien und das Skript liegen in Sisyphus, die Zahlendarstellung im Ordner `Zahlensysteme/`.

# Rechnerstrukturen — Einstiegskarte

> [!info] Wie diese Karte benutzt wird
> RS ist ein Hybrid: halb Mathematik (Boolesche Funktionen, Minimierung), halb Technik (Gatter, Flipflops, Takte). Diese Karte deckt die mathematische Seite ab und verlinkt für den Rest auf die Folien in Sisyphus.

## Wenn du hier hängst

| Symptom | Öffne |
|---|---|
| „Wie stellt man negative Zahlen dar?“ | Sisyphus: `Zahlensysteme/zweierkomplementdarstellung.md` |
| „Was ist ein Bit, Byte, Hexadezimalzahl?“ | Sisyphus: `Zahlensysteme/binaersystem.md`, `hexadezimalsystem.md` |
| „Wie funktioniert IEEE 754?“ | Sisyphus: `Zahlensysteme/gleitkommadarstellung.md` |
| „Wie addiert ein Rechner zwei Binärzahlen?“ | [[Addierer]] |
| „Was ist überhaupt ein Schaltnetz?“ | [[Schaltnetz]], [[Gatter]] |
| „Wie minimiere ich eine boolesche Funktion?“ | [[Karnaugh-Veitch-Diagramm]], [[Quine-McCluskey]] |
| „Was ist ein PLA oder PAL?“ | [[Programmierbare Bausteine]] |
| „Was ist ein Schaltwerk, und was ist ein Flipflop?“ | [[Schaltwerk]], [[Bistabile Kippstufe]] |
| „Wie beschreibt man einen Automaten?“ | [[Zustandsautomat]] |

## Fünf Ideen

1. **Repräsentation.** Bits, Bytes, Zweierkomplement, Gleitkomma — wie Zahlen im Speicher liegen. → Sisyphus `Zahlensysteme/`
2. **Boolesche Funktionen.** Wahrheitstafel wird Schaltung; Gatter sind die Bausteine. → [[Schaltnetz]], [[Gatter]]
3. **Rechnerarithmetik.** Addition, Übertrag, Überlauf — was die Hardware wirklich rechnet. → [[Addierer]]
4. **Optimierung.** Weniger Gatter für dieselbe Funktion. → [[Karnaugh-Veitch-Diagramm]], [[Quine-McCluskey]]
5. **Zustand und Takt.** Schaltwerke, Flipflops, Automaten — Rechnen mit Gedächtnis. → [[Schaltwerk]], [[Bistabile Kippstufe]], [[Zustandsautomat]]

## Die Stufen

**Stufe 3 — Repräsentation von Daten.** Wie Zahlen im Speicher liegen.
- Sisyphus: `Zahlensysteme/` (Binär, Hex, Zweierkomplement, Bias, Gleitkomma, Festkomma)

**Stufe 4 — Boolesche Funktionen und Schaltnetze.** Aus Wahrheitstafeln werden Schaltungen.
- [[Schaltnetz]] · [[Gatter]]

**Stufe 5 — Rechnerarithmetik.** Addition, Übertrag, Überlauf.
- [[Addierer]]

**Stufe 6 — Optimierung.** Weniger Gatter für dieselbe Funktion.
- [[Karnaugh-Veitch-Diagramm]] · [[Quine-McCluskey]]

**Stufe 7 — Programmierbare Bausteine.** Die Funktion wird zur Konfiguration.
- [[Programmierbare Bausteine]]

**Stufe 8 — Synchrone Schaltwerke.** Zustand, Takt, Rückkopplung.
- [[Schaltwerk]] · [[Bistabile Kippstufe]] · [[Zustandsautomat]]

## Was hier bewusst fehlt

- **Zahlendarstellung** ist bereits in Sisyphus (`Zahlensysteme/`) und wird nicht dupliziert.
- **Boolesche Algebra und Normalformen** stehen ebenfalls in Sisyphus (`Boolesche Algebra/`); hier gibt es nur die Schaltungsseite.
- **Technische Details** (CMOS, Timing, Speicherhierarchie) bleiben in den Folien — das ist nichts, was eine Konzeptnotiz besser macht.

> [!info] Legende
> - Wikilinks zeigen auf Plato-Notizen.
> - `Pfad` in Backticks zeigt auf eine Notiz in Sisyphus; Cross-Vault-Links funktionieren in Obsidian nicht.
> - Alles `draft`; die Quellen stehen im Banner jeder Notiz.

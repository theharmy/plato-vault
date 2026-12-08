---
title: "Lernpfad"
aliases: ["Lernpfade", "Linearer Pfad", "Lesepfad"]
tags: [meta, methode]
status: draft
source: "eigene Vorlage, aus UE08 A1 entwickelt"
requires: ["[[Aufgaben-Decoder]]", "[[Beweisformen]]", "[[SAETZE]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Vorlage für lineare Lesepfade. Kein Stoff.

# Lernpfad

**Wofür.** Eine Aufgabe blockiert, weil das Vorwissen verstreut ist. Ein Lernpfad ordnet nur die Stellen, die diese Aufgabe braucht — mit **lesen** und **überspringen**.

## Zwei Ebenen

| Ebene | Lebt wo | Lebensdauer | Inhalt |
|---|---|---|---|
| **Konzeptpfad** | `45_paths/` (Plato) | dauerhaft | „Wie lese ich mich in X ein?“ |
| **Aufgabenpfad** | `ws26/` (Sisyphus) | bis zur Abgabe | „Nutze LP-…, dann Aufgabe.“ |

Der Aufgabenpfad **dupliziert keine Leseanweisungen**. Er nennt nur die Pfad-IDs.

## Konzeptpfad — Frontmatter

```yaml
---
title: "LP-IND-01 — Induktion bei Polynomidentitäten"
aliases: ["LP-IND-01"]
id: LP-IND-01
type: lernpfad
course: MafI1
concepts: ["Vollständige Induktion", "Vektorraum"]
prerequisites: []
status: draft
source: "UE08 A1(a)/(b), VL03b"
---
```

Regeln:

- `id` ist stabil und eindeutig: `LP-<Bereich>-<Nr>`.
- `concepts` sind die beteiligten Notizen, keine Kopien.
- `prerequisites` nennt andere Pfad-IDs, nicht Vorlesungen.
- `course` bleibt kursweit, nicht semesterweit.

## Stationen-Format

```markdown
### Station 1 — [[Vollständige Induktion]]

- **Lesen:** „Definition“, „Bild“, „Der Bauplan“.
- **Überspringen:** starke/strukturelle Induktion.
- **Wofür:** IA, IV, IS.
```

**Pflicht:** 2–6 Stationen, jede mit **Lesen**, **Überspringen**, **Wofür**. Dazu `## Stop-Kriterium` und `## Checkpoint`.

**„Überspringen“ ist Pflicht.** Ohne Streichen wird der Pfad wieder ein Berg.

## Aufgabenpfad — Sisyphus

```markdown
## Lernpfad

- **LP-IND-01** — Induktion bei Polynomidentitäten → A1(a), A1(b)
- **LP-LA-01** — Basis nachweisen → A1(c)
```

Details, Stop-Kriterien und Checkpoints stehen im Konzeptpfad, nicht hier.

## Beispiel

UE08 A1(a) → [[LP-IND-01]] · UE08 A1(c) → [[LP-LA-01]] · UE07 A1 → [[LP-LA-02]]

## Index und Check

```bash
python3 00_meta/lernpfad.py --index   # LERNPFADE.md neu erzeugen
python3 00_meta/lernpfad.py --check   # Pfade prüfen
```

Der Index steht in [[LERNPFADE]]. Er wird **generiert**, nicht von Hand gepflegt.

`--check` prüft: Pflichtfelder, eindeutige IDs, 2–6 Stationen, Lesen/Überspringen/Wofür, Stop/Checkpoint, existierende Linkziele.

## Lebenszyklus

| Was | Regel |
|---|---|
| Konzeptpfad | bleibt; kein Semester im Namen |
| Aufgabenpfad | `semester: WS26/27`; nach der Abgabe archivieren |
| Konzept umbenannt | Alias setzen; `--check` findet den Bruch |
| Pfad >6 Stationen | aufteilen oder streichen |
| Pfad 3× benutzt | „core“ markieren |
| Pfad nie benutzt | nach zwei Semestern archivieren |

## Was nicht

- Ein dauerhafter Pfad pro Aufgabe.
- Definitionen in den Pfad kopieren.
- Den Index von Hand pflegen.
- Einen Pfad ohne „Überspringen“ schreiben.
- Das Framework bauen, bevor drei Pfade existieren.

## Verknüpfungen

- Methode: [[Aufgaben-Decoder]] · [[Beweisformen]]
- Aufgabentypen: [[ANSATZ-BIBLIOTHEK|Ansatz-Bibliothek]]
- Index: [[LERNPFADE]]
- Nummern: [[SAETZE]]

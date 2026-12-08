---
title: Konventionen
aliases: [Conventions, Styleguide, Regeln, Konventionen]
tags: [meta]
status: checked
---

# Konventionen — Plato

> [!info] Wozu diese Datei
> Jeder Agent und jedes zukünftige Ich liest das hier zuerst. Fehlt eine Regel, wird sie hier ergänzt — nicht stillschweigend anders gemacht.

## 1. Rolle: Plato vs. Sisyphus

| | Sisyphus | Plato |
|---|---|---|
| Zeit | chronologisch | zeitlos |
| Bindung | Vorlesung, Übung, Semester | Thema |
| Inhalt | was gesagt wurde, Beweise, Aufgaben | warum, Intuition, Beispiele, Notation, Fehlerbilder |
| Autorität | **verbindlich** | erklärend |

- Nichts wird von Plato nach Sisyphus geschrieben. Die Richtung ist immer Sisyphus → Plato.
- Was Sisyphus schon gut abdeckt, wird **nicht neu geschrieben**: `sisyphus:`-Pfad in die Frontmatter, dazu Zusammenfassung, Notation und Beispiele.
- Keine Aussage lebt an zwei Orten. Ein kanonischer Ort pro Begriff, überall sonst ein Link.

## 2. Sprache

- Deutsch, sachlich-technisch, keine Anrede, keine Füllsätze.
- „du“ nur in **Fallen** und **Selbsttest**.
- Fachbegriff deutsch, englische Entsprechung in `aliases` und einmal in **Lesen & Schreiben**.
- Kein „wie wir bereits gesehen haben“, kein „natürlich“, kein „offensichtlich“.

## 3. Formeln (LaTeX)

- Inline `$...$`, Display `$$...$$`. **Kein** `${}...{}$` — das ist ein Export-Artefakt aus Sisyphus.
- Zahlenräume: `\mathbb{R}^n`, `\mathbb{C}`, `\mathbb{N}`, `\mathbb{Z}`, `\mathbb{Q}`; allgemeiner Körper `\mathbb{K}`.
- Vektoren `\mathbf{v}`, Komponenten `v_i`, Skalare `\lambda, \mu`, Matrizen `A`, Einheitsmatrix `I_n`.
- Operatoren: `\operatorname{span}`, `\ker`, `\operatorname{im}`, `\dim`, `\operatorname{rg}`, `\langle \mathbf{v},\mathbf{w}\rangle`, `\lVert \mathbf{v}\rVert`.
- Matrizen mit `\begin{pmatrix}`. Mehrzeilige Rechnungen mit `aligned`, Begründung rechts in `\text{...}`.

## 4. Ordner

| Ordner | Inhalt | Typ |
|---|---|---|
| `00_meta/` | Konventionen, Glossar, Skelett, Quellen | — |
| `10_concepts/` | ein Begriff pro Notiz | Konzept |
| `15_bridges/` | „X zu Y“ — Voraussetzung wird Spezialfall | Brücke |
| `20_notation/` | ein Symbol / eine Symbolfamilie | Notation |
| `20_notation/NOTATION.md` | Symbolverzeichnis, alle Familien | Index |
| `30_examples/` | wiederverwendete Beispiele | Beispiel |
| `35_traps/` | Verwechslungen, die eine eigene Notiz verdienen | Falle |
| `40_maps/` | Einstiegskarten pro Strang | Karte |
| `45_paths/` | Lernpfade: nur die Stellen, die eine Aufgabe braucht | Pfad |
| `50_exercises/` | Übungsblätter: Aufgaben, gefaltete Lösungen, Matrix | Übung |
| `90_inbox/` | Rohentwürfe, unverlinkt | — |

## 5. Frontmatter

```yaml
---
title: Basis
aliases: [basis, Basis eines Vektorraums, basis of a vector space]
tags: [math/linalg]
status: draft          # draft | checked | verified
source: "MafI1 VL06, Def 2.18 (Folie 5) / Bosch, Kap. 2"
sisyphus: "Lineare Algebra/"   # leer, wenn Sisyphus nichts hat
requires: ["[[Lineare Unabhängigkeit]]", "[[Spann]]"]
leads_to: ["[[Dimension]]", "[[Koordinaten bezüglich einer Basis]]"]
---
```

`requires` und `leads_to` sind immer Wikilinks und bilden den DAG. Wer eine Notiz schreibt, deren Ziel noch fehlt, legt den Link trotzdem an — die Spine-Phase füllt ihn.

## 6. Status und Banner

Jede ungeprüfte Notiz beginnt mit:

```
> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL06, Def 2.18
```

- `draft` — Agent, von niemandem gelesen.
- `checked` — gegen Vorlesung/Buch gelesen, Banner entfernt.
- `verified` — selbst nachgerechnet, bewiesen oder in einer Übung benutzt.

Prüfstufen:

| Stufe | Was | Aufwand |
|---|---|---|
| T0 | automatisch: Links, Frontmatter, LaTeX, Symbole im Decoder | 0 |
| T0.5 | `check_sources.py`: zitierte Def./Satz-Nummern im PDF vorhanden | 0 |
| T1 | Definition + Nicht-Beispiel + Fallen gegen Quelle lesen | 60–90 s |
| T2 | benutzt / aus dem Kopf reproduziert | beim Lernen |

## 7. Länge

| Typ | Wörter |
|---|---|
| Konzept | 450–900 |
| Notation | 200–500 |
| Brücke | 300–650 |
| Beispiel | 350–700 |
| Karte | frei |

Außerhalb des Bereichs gibt `check.py` eine Warnung — kein Blocker. Kürzen ist trotzdem besser als aufblähen.

> [!info] Pilot-Korrektur
> Erste Fassung war 100–150 Wörter für Notation und 250–350 für Brücken. Am Pilot gemessen zu knapp: eine Notation mit Definition, drei Beispielen und Selbsttest braucht realistisch 300+. Die Werte oben sind die gültigen.

## 8. Namen

- Konzept: deutscher Fachbegriff, Singular, **keine Nummer**. `Lineare Unabhängigkeit.md`, `Basis.md`.
- Brücke: `X zu Y.md`, z. B. `Körper zu Vektorraum.md`.
- Beispiel: beschreibender Fragesatz ohne `?`. `Zwei Vektoren als Basis.md`.
- Notation: sprechbarer Name, Symbol als `alias`. `span.md`, `ker.md`.
- Verboten in Dateinamen: `: ? * " < > | { } / \ →`.
- Kein Datum, keine Semesterangabe im Namen.

## 9. Callouts

| Callout | Verwendung |
|---|---|
| `[!abstract]` | Definition |
| `[!example]` | Beispiel, Rechenschritt |
| `[!failure]` | Nicht-Beispiel |
| `[!warning]` | Falle, ungeprüfter Stand |
| `[!question]` | Selbsttest |
| `[!info]` | Kontext, Einordnung |
| `[!hint]` | Eselsbrücke |

## 10. Lösungsformat (Übungen)

Jede Aufgabenlösung folgt dem Schema in [[Beweisformen]]:

0. **Notation** — die der Aufgabe; ein Wechsel wird in einem Satz angesagt und übersetzt.
1. **Aufgabe** wörtlich.
2. **Zu zeigen** — formale Übersetzung („eindeutig“ ⇒ zwei Kandidaten, „bijektiv“ ⇒ injektiv + surjektiv).
3. **Vorwissen** — Definitionen und Axiomnummern, verlinkt.
4. **Beweisform** — warum diese Figur aus der Behauptung folgt.
5. **Lösung** — Schrittkette, jede Zeile mit Begründung.
6. **Warum darf ich das?** — Berechtigung der nicht-trivialen Schritte.
7. **Prüfer-Checkliste** und **typischer Fehler**.

Kurzfassungen sind erlaubt, aber nicht in `50_exercises/`.

## 11. Quellen

- Jede Notiz hat `source`. Vorlesung vor Buch vor Web. Siehe `SOURCES.md`.
- Definitionen **nie** aus Wikipedia. Web ist für Beispiele und Intuition erlaubt, mit Link.
- Weicht das Buch von der Vorlesung ab, gilt die Vorlesung; die Abweichung steht in einem `[!info]`-Abschnitt „Varianten“.

## 12. Quellenanker

Jede `source`-Zeile nennt **VL, Nummer und Folie**, nicht nur die VL:

```
source: "MafI1 VL14, Def 5.20 (Folie 3)"
```

Der Anker macht T0.5 und deine T1-Prüfung in Sekunden möglich. Wo die Folie keine Nummer trägt, steht die Foliennummer allein. Bei Vorlauf aus WS25 steht das Semester ausdrücklich dabei.

## 13. Commits

Ein Commit pro Batch: `batch: <name> (n Notizen)`. Vor dem Commit T0 laufen lassen.

## 14. Sätze und Nummern

- Jede zitierte Nummer (Def./Satz/Lemma/Korollar) muss im Vault nachschlagbar sein: in der Notiz selbst oder im [[SAETZE|Satz-Register]].
- Das Register wird aus den `[!abstract]`-Titeln erzeugt: `python3 00_meta/register.py`.
- Keine Nummer ohne Quelle (VL, Folie). Was nicht im Skript steht, ist **(Ergänzung)**.
- Der Mathe-Check ist T1.5 in [[REVIEW]], nicht `check.py`.

## 15. Lernpfade

- **Konzeptpfade** liegen in `45_paths/` (Plato) und bleiben semesterübergreifend. **Aufgabenpfade** liegen in `ws26/` (Sisyphus) und werden nach der Abgabe archiviert.
- Jeder Konzeptpfad hat `id`, `type: lernpfad`, `course`, `concepts`, `status`, `source`.
- 2–6 Stationen, jede mit **Lesen**, **Überspringen**, **Wofür**; dazu `## Stop-Kriterium` und `## Checkpoint`.
- Index: `python3 00_meta/lernpfad.py --index` → [[LERNPFADE]].
- Check: `python3 00_meta/lernpfad.py --check`.
- Regeln und Vorlage: [[LERNPFAD]].

---
title: Quellen
aliases: [Sources, Literatur]
tags: [meta]
status: draft
---

> [!warning]- Ungeprüft · draft
> Pfade und Links aus Sisyphus übernommen, noch nicht einzeln aufgerufen.

# Quellen

> [!info] Rangordnung
> 1. **Vorlesung / Skript** — verbindlich für Definitionen, Notation und Reihenfolge.
> 2. **Lehrbuch** — für zweite Formulierung, Gegenbeispiele, Aufgaben.
> 3. **Web** — nur für Intuition und zusätzliche Beispiele, mit Link.
>
> Weicht 2. von 1. ab, gilt 1.; die Abweichung kommt in `[!info] Varianten`.

## Vorlesungen (ws26)

| Kurs | Quelle | Pfad / Link |
|---|---|---|
| MafI1 (LA) | Vorlesungs-PDFs VL01–07 | `sisyphus/ws26/MafI1/Vorlesungen/` |
| MafI1 (LA) | Slides | https://decker.cs.tu-dortmund.de/decks/harmeling/lecture-linear-algebra/ |
| Logik | Folienskript | https://moodle.tu-dortmund.de/pluginfile.php/3739227/mod_resource/content/2/24WS-logik-folienskript.pdf |
| DAP1 | Slides | https://decker.cs.tu-dortmund.de/decks/howar/dap1ws2627/ |
| RS | Skript Teil 1 | https://moodle.tu-dortmund.de/pluginfile.php/3714494/mod_resource/content/1/rs-skript1.pdf |
| RvS | Kurose/Ross, *Computer Networking* | Moodle-Literaturliste |
| WRUMS | Vorlesung + Übungsblätter | Moodle |

## Vorlesungsdecks (Sisyphus ist die Quelle)

**Rangordnung:** Sisyphus ist die primäre Quelle. GodTierUniWork ist ein älteres Archiv; es wird nur benutzt, wenn ein Thema in Sisyphus fehlt. Was dort nur einmal existiert, wurde als Kopie nach Sisyphus übernommen — die GTUW-Originale bleiben unangetastet, damit deren Links nicht brechen.

| Thema | Ort in Sisyphus |
|---|---|
| LA VL01–15 (WS26/27) | `ws26/MafI1/Vorlesungen/VL##_….pdf` |
| LA VL19–32 (WS25) | `ws26/MafI1/Vorlesungen/WS25/VL##_….pdf` |
| LA-Notizen VL13–18 (WS25) | **nicht in Sisyphus** — GTUW-Notizen, werden neu geschrieben |
| Alle anderen Kurse | `ws26/<Kurs>/Vorlesungen/` |

> [!info] Grenze (Stand 2026-12-01)
> Gehalten ist VL01–VL15 (bis Inverse Matrix). Die Notizen zu VL08–VL15 wurden gegen die **aktuellen WS26/27-PDFs** abgeglichen. Ab VL16 (LGS, Determinante, Eigenwerte, Skalarprodukt) sind die Notizen Vorlauf aus den WS25-Folien und tragen den Banner „in WS26 noch nicht gehalten“.

> [!info] Regel für vorausgearbeitete Notizen
> `source` nennt die VL und das Semester, `sisyphus` den Pfad **in Sisyphus**. Vorausgearbeitete Notizen tragen im Banner den Zusatz **„in WS26 noch nicht gehalten“**, solange die Vorlesung sie nicht erreicht hat. Def- und Satznummern nur übernehmen, wenn sie auf der Folie stehen.

> [!warning] Formeln aus PDFs
> `pdftotext` verliert die Mathe-Ebene — Formeln erscheinen als Lücken. Formeln nur über das Seitenbild prüfen: `pdftoppm -f N -l N -png datei.pdf out` und das Bild lesen. Nummern und Titel stehen meist im Text.

## Bücher

| Gebiet | Buch |
|---|---|
| Lineare Algebra | Bosch, *Lineare Algebra* |
| Lineare Algebra | Fischer, *Lineare Algebra* |
| Lineare Algebra (anschaulich) | Lay, *Linear Algebra and Its Applications* |
| Analysis | Forster, *Analysis 1* |
| Stochastik | Georgii, *Stochastik* |
| Diskrete Mathematik | Matousek/Nešetřil, *Invitation to Discrete Mathematics* |

## Web

| Seite | Erlaubt für |
|---|---|
| ProofWiki | Beweisideen, Gegenbeispiele |
| Paul's Online Math Notes | zusätzliche Rechnungen |
| 3Blue1Brown | Intuition (nie als Quelle) |
| Wikipedia | erster Überblick, nie Definition |

## Konvention für `source`

```
MafI1 VL06, Def 2.18            ← Vorlesung, mit Nummer
Bosch, Kap. 2                    ← Buch, Kapitel
Bosch, Kap. 2 / MafI1 VL06      ← beides, Vorlesung zuerst
```

Ist ein Thema in der Vorlesung noch nicht dran, steht das ausdrücklich drin:

```
source: "Bosch, Kap. 2 — in MafI1 noch nicht behandelt (nach VL06)"
```

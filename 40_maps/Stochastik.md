---
title: "Stochastik"
aliases: ["stochastics map", "WRUMS", "Statistik"]
tags: [math/stochastik, moc]
status: draft
source: "WRUMS, Skript (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
---

> [!warning]- Ungeprüft · Gerüst · Stand 2026-12-01
> Diese Karte ist noch kein fertiger Einstieg. **15 Notizen** sind aus dem Skript geschrieben (Kap. 2–4, 5.1–5.2); **25 Themen** sind geplant, aber das Skript endet derzeit bei 5.2. Alles ist `draft` und von niemandem geprüft.

# Stochastik — Einstiegskarte

> [!info] Wie du diese Karte benutzt
> Such dein Symptom, öffne die Notiz. Die Stufen sind nach Anspruch geordnet: unten die Beschreibung von Daten, oben das Schließen von Daten auf Modelle.

## Wenn du hier hängst

| Symptom | Öffne |
|---|---|
| „Ich habe Daten und weiß nicht, wo ich anfange“ | [[Merkmal und Datentyp]] |
| „Mittelwert oder Median — wann was?“ | [[Lagemaß]] |
| „Was sagt die Varianz eigentlich?“ | [[Streuungsmaß]] |
| „Ich kann einen Boxplot nicht lesen“ | [[Quantil]], [[Boxplot]] |
| „Hängen zwei Merkmale zusammen?“ | [[Zusammenhangsmaß]], [[Lineare Regression]] |
| „Was ist überhaupt ein Wahrscheinlichkeitsraum?“ | [[Wahrscheinlichkeitsraum]] |
| „Welche Axiome gelten, und was folgt daraus?“ | [[Kolmogorov-Axiome]] |
| „Wie komme ich von $P(A)$ auf $P(A^c)$?“ | [[Gegenereignis]] |
| „Alle Ergebnisse gleich wahrscheinlich“ | [[Laplace-Experiment]] |

## Fünf Ideen

1. **Daten beschreiben.** Merkmale, Häufigkeiten, Lage und Streuung — bevor modelliert wird. → [[Häufigkeitstabelle]], [[Lagemaß]], [[Streuungsmaß]]
2. **Wahrscheinlichkeitsraum.** Ergebnisse, Ereignisse, Maß — der formale Rahmen. → [[Wahrscheinlichkeitsraum]], [[Kolmogorov-Axiome]]
3. **Bedingte Wahrscheinlichkeit.** Information verändert Wahrscheinlichkeiten; Unabhängigkeit und Bayes. → [[Bedingte Wahrscheinlichkeit]], [[Satz von Bayes]]
4. **Zufallsvariablen.** Zahlen statt Ergebnisse; Erwartungswert und Varianz. → [[Zufallsvariable]], [[Erwartungswert]], [[Varianz]]
5. **Grenzwertsätze und Schließen.** Warum sich vieles normalverteilt — und wie man von der Stichprobe auf die Grundgesamtheit schließt. → [[Zentraler Grenzwertsatz]], [[Konfidenzintervall]], [[Hypothesentest]]

## Die Stufen

**Stufe 1 — Deskriptiv ✓.** Daten beschreiben, bevor irgendetwas modelliert wird.
- [[Merkmal und Datentyp]] · [[Häufigkeitstabelle]] · [[Grafische Darstellung]] · [[Lagemaß]] · [[Streuungsmaß]] · [[Quantil]] · [[Boxplot]] · [[Zusammenhangsmaß]] · [[Lineare Regression]]

**Stufe 2 — Wahrscheinlichkeitsräume ✓.** Der formale Rahmen: Ergebnisse, Ereignisse, Maße.
- [[Wahrscheinlichkeitsraum]] · [[Ereignis]] · [[Kolmogorov-Axiome]] · [[Wahrscheinlichkeitsmaß]] · [[Gegenereignis]] · [[Laplace-Experiment]]

**Stufe 3 — Bedingte Wahrscheinlichkeit ◻.** Information verändert Wahrscheinlichkeiten.
- [[Bedingte Wahrscheinlichkeit]] · [[Unabhängigkeit]] · [[Totale Wahrscheinlichkeit]] · [[Satz von Bayes]]

**Stufe 4 — Zufallsvariablen ◻.** Zahlen statt Ergebnisse.
- [[Zufallsvariable]] · [[Verteilung]] · [[Verteilungsfunktion]] · [[Dichte]] · [[Erwartungswert]] · [[Varianz]] · [[Kovarianz]]

**Stufe 5 — Verteilungen ◻.** Die wiederkehrenden Formen.
- [[Bernoulli-Verteilung]] · [[Binomialverteilung]] · [[Geometrische Verteilung]] · [[Poisson-Verteilung]] · [[Gleichverteilung]] · [[Normalverteilung]] · [[Exponentialverteilung]]

**Stufe 6 — Grenzwertsätze ◻.** Warum sich vieles normalverteilt.
- [[Gesetz der großen Zahlen]] · [[Zentraler Grenzwertsatz]]

**Stufe 7 — Schließende Statistik ◻.** Von der Stichprobe auf die Grundgesamtheit.
- [[Deskriptive Statistik]] · [[Schätzer]] · [[Konfidenzintervall]] · [[Hypothesentest]] · [[p-Wert]]

**Stufe 8 — Markoffketten ·.** Steht in der Skript-Übersicht, ist aber noch nicht ausgearbeitet.

## Was noch fehlt

- **Stufen 3–7 sind Stubs.** Sie haben eine Definition, aber keinen Body. Grund: Das Skript endet am 1. Dezember bei Kap. 5.2. Sobald die Vorlesung weitergeht, werden sie nachgezogen.
- **Stufe 8 fehlt ganz.** Markoffketten sind angekündigt, aber im Skript noch nicht vorhanden.
- **Nichts ist geprüft.** `draft` heißt: Der Inhalt stammt aus dem Skript, wurde aber von niemandem gegengelesen.

> [!info] Legende
> - ✓ geschrieben, aus dem Skript, ungeprüft
> - ◻ Stub, nur die Definition
> - · geplant, im Skript noch nicht vorhanden
> - `status: draft` in jeder Notiz; Banner oben sagt die Quelle.

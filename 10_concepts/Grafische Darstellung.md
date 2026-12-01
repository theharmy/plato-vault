---
title: "Grafische Darstellung"
aliases: ["graphical display", "Diagramm", "Histogramm", "Säulendiagramm"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 2–4 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Merkmal und Datentyp]]", "[[Häufigkeitstabelle]]"]
leads_to: ["[[Boxplot]]", "[[Zusammenhangsmaß]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 2–4 (WS26/27)

# Grafische Darstellung

**In einem Satz.** Grafische Darstellungen machen die Verteilung eines Merkmals sichtbar, etwa als Balken-, Kreis- oder Histogramm.

## Lesen & Schreiben

- Liest man: „Säulendiagramm“, „Balkendiagramm“, „Kreisdiagramm“, „Histogramm“, „empirische Verteilungsfunktion“
- Symbole: Höhe $f_j$ im Säulendiagramm · Fläche $f_j$ im Histogramm · Klassen $K_j=(v_{j-1},v_j]$
- Synonyme: Chart, Plot · englisch: bar chart, pie chart, histogram, empirical distribution function
- Nicht verwechseln mit: [[Häufigkeitstabelle]] — die Tabelle ist die Datenbasis, die Grafik die visuelle Umsetzung

## Definition

> [!abstract] Grafische Darstellung
> Die Wahl der Grafik folgt dem Skalenniveau.
> - **Nominal oder ordinal:** Säulendiagramm mit einer Säule je Ausprägung und Höhe $f_j$. Alternativ ein Kreisdiagramm, bei dem der Winkel beziehungsweise die Fläche $f_j$ darstellt.
> - **Quantitativ diskret:** Treppendarstellung der empirischen Verteilungsfunktion $F_N$.
> - **Quantitativ stetig:** Klassierung in $K_j=(v_{j-1},v_j]$ und Histogramm. Dort gilt für die Höhe
> $$ h_j=\frac{f_j}{v_j-v_{j-1}}, $$
> denn der **Flächeninhalt** einer Säule ist $h_j\cdot(v_j-v_{j-1})=f_j$.
>
> Bei gleich breiten Klassen ist $h_j$ proportional zu $f_j$; dann darf die y-Achse auch absolute Häufigkeiten zeigen.

> [!info] Varianten
> Das Skript empfiehlt das Säulendiagramm gegenüber dem Kreisdiagramm, weil das Auge Säulenhöhen leichter vergleicht. Dreidimensionale Darstellungen sollen vermieden werden, weil sie Flächen verzerren.

## Bild

Eine Grafik ersetzt die Tabelle durch eine Fläche. Beim Säulendiagramm trägt die Höhe die Information, beim Histogramm die Fläche. Diese Unterscheidung ist der ganze Unterschied zwischen beiden: Wer beim Histogramm die Höhe als Häufigkeit liest, interpretiert nur bei gleich breiten Klassen richtig.

## Beispiele

> [!example] Säulendiagramm zur Urliste
> Zur Urliste $2,4,4,4,5,5,7,9$ aus [[Häufigkeitstabelle]] gehören die relativen Häufigkeiten $f=(0.125,0.375,0.250,0.125,0.125)$. Im Säulendiagramm stehen fünf Säulen über $2,4,5,7,9$; die höchste Säule bei $4$ erreicht $0.375$. Die Fläche zwischen den Säulen ist leer, weil die Ausprägungen diskret sind.

> [!example] Histogramm mit ungleichen Klassenbreiten
> Das Skriptbeispiel klassiert Bearbeitungszeiten:
>
> | Klasse | $N_j$ | $f_j$ | Breite | Höhe $f_j/\text{Breite}$ |
> |---|---|---|---|---|
> | $(3,4.5]$ | 7 | 0.583 | 1.5 | 0.389 |
> | $(4.5,5]$ | 1 | 0.083 | 0.5 | 0.167 |
> | $(5,6]$ | 0 | 0 | 1 | 0 |
> | $(6,8]$ | 3 | 0.250 | 2 | 0.125 |
> | $(8,9]$ | 1 | 0.083 | 1 | 0.083 |
>
> Die erste Klasse ist am höchsten, obwohl ihre Dichte $0.389$ kleiner als $f_1=0.583$ ist. Nur die Fläche $0.389\cdot1.5=0.583$ gibt den Anteil wieder.

> [!example] Empirische Verteilungsfunktion
> Für dieselbe Urliste springt $F_N$ bei $2$ auf $0.125$, bei $4$ auf $0.500$, bei $5$ auf $0.750$, bei $7$ auf $0.875$ und bei $9$ auf $1$. Zwischen den Sprungstellen ist $F_N$ konstant. Die Treppe ist rechtsseitig stetig; die Sprunghöhe an $x_{(j)}$ ist genau $f_j$.

> [!failure] Höhe mit Anteil verwechselt
> Im Histogramm mit ungleichen Breiten die Höhe $0.389$ der ersten Klasse als „$38.9\%$ der Daten“ zu lesen, ist falsch; der Anteil ist $58.3\%$. Bei einem dreidimensional gezeichneten Kreisdiagramm wird zusätzlich die Fläche optisch überhöht, sodass kleine Anteile größer wirken.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Passende Grafik zum Skalenniveau wählen, Histogrammhöhen aus $f_j$ und Klassenbreite berechnen, $F_N$ aus der Tabelle zeichnen.
- **Falle:** Bei ungleichen Klassenbreiten die y-Achse als relative Häufigkeit beschriften. Dort steht eine Dichte; nur die Fläche ist ein Anteil.
- **Falle:** Ein Histogramm wie ein Säulendiagramm lesen. Beim Histogramm berühren sich die Säulen, weil die Klassen lückenlos aneinander anschließen.
- **Falle:** Eine Grafik mit zu vielen Klassen wählen. Das Skript zeigt beim Gewicht, dass eine zu feine Klassenbreite ein unruhiges Bild mit zufälligen Zacken erzeugt.

## Selbsttest

> [!question]- Warum ist beim Histogramm die Fläche und nicht die Höhe der Anteil?
> Weil die Klassen unterschiedlich breit sein können. Eine breite Klasse enthält bei gleicher Dichte mehr Beobachtungen; erst Dichte mal Breite ergibt den Anteil.

> [!question]- Wann darf die y-Achse eines Histogramms absolute Häufigkeiten zeigen?
> Bei gleich breiten Klassen. Dann ist die Höhe proportional zur relativen Häufigkeit, und der konstante Faktor ändert nur die Skala.

> [!question]- Warum wird das Säulendiagramm dem Kreisdiagramm vorgezogen?
> Das Auge schätzt Höhen genauer als Winkel oder Flächen. Zudem lassen sich Säulen leichter sortieren und beschriften; 3D-Effekte verzerren zusätzlich.

## Verknüpfungen

- Braucht: [[Merkmal und Datentyp]], [[Häufigkeitstabelle]]
- Führt zu: [[Boxplot]], [[Zusammenhangsmaß]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

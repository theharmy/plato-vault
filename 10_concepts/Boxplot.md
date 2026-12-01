---
title: "Boxplot"
aliases: ["box plot", "Box-Whisker-Plot", "Kastendiagramm", "Fünf-Punkte-Zusammenfassung"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 2–4 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Quantil]]", "[[Streuungsmaß]]"]
leads_to: ["[[Grafische Darstellung]]", "[[Deskriptive Statistik]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 2–4 (WS26/27)

# Boxplot

**In einem Satz.** Ein Boxplot stellt Median, Quartile und Ausreißer einer Verteilung grafisch dar.

## Lesen & Schreiben

- Liest man: „Boxplot“, „Box-Whisker-Plot“, „Kastendiagramm“, „Fünf-Punkte-Zusammenfassung“
- Symbole: $q_{0.25}$ unteres Quartil · $q_{0.75}$ oberes Quartil · $\operatorname{med}_x$ Median · $qd_x=q_{0.75}-q_{0.25}$ · Zäune $q_{0.75}+1.5\,qd_x$ und $q_{0.25}-1.5\,qd_x$
- Synonyme: box-and-whisker plot · englisch: box plot
- Nicht verwechseln mit: dem Histogramm aus [[Grafische Darstellung]] — der Boxplot zeigt wenige Quantile, das Histogramm die ganze Verteilungsform

## Definition

> [!abstract] Boxplot
> Die **Fünf-Punkte-Zusammenfassung** einer Verteilung besteht aus Minimum, unterem Quartil $q_{0.25}$, Median $\operatorname{med}_x$, oberem Quartil $q_{0.75}$ und Maximum; optional wird der Mittelwert ergänzt.
>
> Der Boxplot zeichnet
> - eine **Box** von $q_{0.25}$ bis $q_{0.75}$,
> - einen **Strich** in der Box bei $\operatorname{med}_x$,
> - **Whisker** von der Box nach unten und oben.
>
> In der einfachen Form reichen die Whisker bis zum Minimum und Maximum. In der robusteren Form, die das Skript empfiehlt, reichen sie nur bis zum größten Datenpunkt $\le q_{0.75}+1.5\,qd_x$ und zum kleinsten Datenpunkt $\ge q_{0.25}-1.5\,qd_x$. Alle Beobachtungen außerhalb dieser Grenzen werden als einzelne Punkte eingezeichnet und als Ausreißer markiert.

> [!info] Varianten
> Die genauen Whisker-Grenzen hängen von der Software ab. Das Skript legt $1.5\cdot qd_x$ zugrunde und zeichnet die Whisker bis zum jeweils äußersten Datenpunkt innerhalb der Zäune, nicht bis zum Zaun selbst.

## Bild

Der Boxplot ist eine komprimierte Verteilung: Die Box enthält die mittleren $50\%$ der Daten, ihre Höhe ist der Interquartilsabstand. Der Medianstrich zeigt die Lage innerhalb der Box; ist er nach oben verschoben, sind die unteren $50\%$ breiter gestreut. Die Whisker zeigen die Reichweite ohne Ausreißer, die Punkte die Ausreißer. Viele Boxplots nebeneinander vergleichen Verteilungen auf wenig Raum.

## Beispiele

> [!example] Boxplot ohne Ausreißer
> Urliste $2,4,4,4,5,5,7,9$ mit $N=8$. Nach der Skriptregel ist $q_{0.25}=4$, $\operatorname{med}_x=4.5$ und $q_{0.75}=6$, also $qd_x=2$. Die Zäune sind $6+3=9$ und $4-3=1$. Alle Daten liegen in $[1,9]$, die Whisker reichen bis $2$ und $9$. Die Box geht von $4$ bis $6$, der Medianstrich liegt bei $4.5$.

> [!example] Boxplot mit Ausreißer
> Urliste $1,2,3,4,5,6,7,8,9,50$ mit $N=10$. Es ist $q_{0.25}=x_{(3)}=3$, $\operatorname{med}_x=\tfrac12(x_{(5)}+x_{(6)})=5.5$ und $q_{0.75}=x_{(8)}=8$; damit $qd_x=5$. Der obere Zaun ist $8+7.5=15.5$. Der größte Datenpunkt darunter ist $9$, also endet der obere Whisker bei $9$. Die Beobachtung $50$ liegt außerhalb und wird als Punkt gezeichnet. Der untere Zaun ist $3-7.5=-4.5$; der untere Whisker reicht bis $1$.

> [!example] Zwei Verteilungen vergleichen
> Zwei Boxplots mit gleichem Median, aber verschieden hohen Boxen haben dieselbe Lage und verschiedene Streuung. Ein nach oben verschobener Median zeigt eine andere Lage, eine längere obere Whisker-Reihe eine rechtsschiefe Verteilung. Der Boxplot zeigt diese Unterschiede, ohne alle Rohdaten zu benötigen.

> [!failure] Whisker bis zum Maximum
> Bei der Urliste mit $50$ die Whisker trotzdem bis $50$ zu ziehen, macht den Ausreißer unsichtbar und bläht die Darstellung auf. Der obere Whisker gehört nach der robusten Regel nur bis $9$; $50$ ist ein eigener Punkt. Ebenso falsch ist eine Box von Minimum bis Maximum: Die Box ist immer der Quartilsabstand.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Quartile und Median nach der Skriptregel berechnen, Zäune bestimmen, Whisker und Ausreißer zeichnen, zwei Boxplots vergleichen.
- **Falle:** Die Box als „alle Daten“ lesen. Sie enthält nur die mittleren $50\%$; die Whisker und Punkte tragen den Rest.
- **Falle:** Den Zaun selbst als Whisker-Ende zeichnen. Der Whisker endet beim äußersten **Datenpunkt** innerhalb des Zauns.
- **Falle:** Ausreißer als Messfehler abtun. Ein Punkt außerhalb der Zäune ist zunächst nur ein ungewöhnlicher Wert; ob er falsch ist, sagt der Boxplot nicht.

## Selbsttest

> [!question]- Welche fünf Zahlen braucht ein Boxplot?
> Minimum, unteres Quartil, Median, oberes Quartil und Maximum. Der Mittelwert ist optional und wird oft als zusätzliches Symbol eingezeichnet.

> [!question]- Warum sind die Whisker nicht immer Minimum und Maximum?
> Weil Minimum und Maximum sehr empfindlich gegen einzelne Extremwerte sind. Die $1.5$-IQR-Regel kürzt die Whisker auf den Bereich, in dem die Masse der Daten liegt, und markiert den Rest separat.

> [!question]- Was bedeutet eine Box, deren Median genau in der Mitte liegt?
> Dass die mittleren $50\%$ symmetrisch um den Median verteilt sind, soweit es Quartile zeigen. Über die Form der Verteilung außerhalb der Box sagt das nichts.

## Verknüpfungen

- Braucht: [[Quantil]], [[Streuungsmaß]]
- Führt zu: [[Grafische Darstellung]], [[Deskriptive Statistik]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

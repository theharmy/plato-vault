---
title: "Lagemaß"
aliases: ["measure of location", "Lageparameter", "Zentrum", "Mittelwert", "Median", "Modus"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 2–4 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Merkmal und Datentyp]]", "[[Häufigkeitstabelle]]"]
leads_to: ["[[Streuungsmaß]]", "[[Quantil]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 2–4 (WS26/27)

# Lagemaß

**In einem Satz.** Ein Lagemaß beschreibt, wo die Daten typischerweise liegen, etwa Mittelwert, Median oder Modus.

## Lesen & Schreiben

- Liest man: „Lagemaß“, „Zentrum“, „durchschnittlich“, „typischer Wert“
- Symbole: $\bar x$ arithmetisches Mittel · $\operatorname{med}_x$ Median · $\operatorname{mod}_x$ Modalwert · $x_{(1)}\le\dots\le x_{(N)}$ geordnete Liste
- Synonyme: Lageparameter, Maß der zentralen Tendenz · englisch: measure of location, mean, median, mode
- Nicht verwechseln mit: [[Streuungsmaß]] — Lage sagt wo, Streuung sagt wie weit auseinander

## Definition

> [!abstract] Lagemaß
> Ein Lagemaß ist eine repräsentative Merkmalsausprägung, von der die beobachteten Werte möglichst wenig abweichen. Welches Maß zulässig ist, hängt vom Skalenniveau ab.
>
> **Nominal.** Mit der Dummykodierung $d_i(j)=\mathbf{1}_{x_i=x_{(j)}}$ und euklidischer Distanz ist die mittlere Distanz genau für die häufigste Ausprägung minimal. Der **Modalwert** ist
> $$ \operatorname{mod}_x=x_{(j^*)}, \qquad j^*=\arg\max_j N_j. $$
>
> **Ordinal.** Der Median ist die mittlere Beobachtung der geordneten Liste:
> $$ \operatorname{med}_x= \begin{cases} x_{((N+1)/2)}, & N \text{ ungerade},\\ \{x_{(N/2)},x_{(N/2+1)}\}, & N \text{ gerade}. \end{cases} $$
> Bei geradem $N$ bleibt der Median im ordinalen Fall eine **Menge** aus zwei Werten, weil kein sinnvoller Abstand und damit kein Mittelwert der beiden definiert ist.
>
> **Quantitativ.** Das arithmetische Mittel ist
> $$ \bar x=\frac{1}{N}\sum_{i=1}^{N} x_i $$
> und minimiert $\Delta(z)=\sum_{i=1}^{N}(x_i-z)^2$. Der Median ist für gerades $N$ als $\tfrac12\bigl(x_{(N/2)}+x_{(N/2+1)}\bigr)$ definiert und minimiert $\sum_{i=1}^{N}|x_i-z|$.

> [!info] Varianten
> Im ordinalen Fall notiert das Skript bei geradem $N$ das Paar $\{x_{(N/2)},x_{(N/2+1)}\}$; im quantitativen Fall wird daraus der Mittelwert gebildet. Diese Fallunterscheidung ist keine Schlamperei, sondern folgt aus der fehlenden Metrik.

## Bild

Das Lagemaß ist ein Kompromiss zwischen allen Punkten. Der Mittelwert sucht den Schwerpunkt und bestraft große Abweichungen quadratisch; der Median sucht die Mitte der sortierten Reihe und bestraft jede Abweichung linear. Deshalb springt der Mittelwert bei einem Ausreißer, der Median kaum.

## Beispiele

> [!example] Modalwert bei nominalen Daten
> Urliste: $A,B,A,C,A$. Die Häufigkeiten sind $N_A=3$, $N_B=1$, $N_C=1$, also $\operatorname{mod}_x=A$. Ein Mittelwert der Kodierungen $1,2,1,3,1$ wäre $1.6$ und damit keine zulässige Ausprägung.

> [!example] Median bei ordinalen Daten
> Noten $1,2,2,3,4$ mit $N=5$: geordnet ist die mittlere Position $(5+1)/2=3$, also $\operatorname{med}_x=2$. Bei $1,2,3,4$ mit $N=4$ ist der Median die Menge $\{2,3\}$; die Zahl $2.5$ setzt bereits gleiche Abstände zwischen den Noten voraus und ist ordinal nicht definiert.

> [!example] Mittelwert und Median bei quantitativen Daten
> Urliste $2,3,3,5,7$ mit $N=5$: $\bar x=(2+3+3+5+7)/5=20/5=4$, und der Median ist $x_{(3)}=3$. Der Modus ist $3$, weil $3$ zweimal vorkommt. Die drei Lagemaße fallen hier auseinander; das ist kein Fehler, sondern zeigt die unterschiedliche Empfindlichkeit gegenüber der Verteilung.

> [!failure] Mittelwert auf ordinalen Daten
> Aus den Noten $1,2,3,4$ den Mittelwert $2.5$ zu bilden und als „durchschnittliche Note“ zu melden, ist ordinal nicht zulässig. Die Abstände zwischen den Noten sind nicht als gleich definiert; zulässig ist hier der Median, also die Menge $\{2,3\}$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Skalenniveau bestimmen, zulässiges Lagemaß wählen, Mittelwert und Median aus der Urliste berechnen, Modalwert aus einer Häufigkeitstabelle ablesen.
- **Falle:** Bei geradem $N$ den Median automatisch als Mittelwert der beiden mittleren Werte angeben. Das gilt nur für quantitative Daten; ordinal bleibt es das Paar.
- **Falle:** Den Mittelwert als robust bezeichnen. Ein einziger Ausreißer verschiebt ihn stark, den Median nicht.
- **Falle:** Beim Modalwert Eindeutigkeit unterstellen. Bei Gleichstand gibt es mehrere Modalwerte oder keinen ausgezeichneten.

## Selbsttest

> [!question]- Warum minimiert der Mittelwert die quadratischen Abweichungen?
> Setzt man die Ableitung von $\sum(x_i-z)^2$ nach $z$ null, folgt $\sum 2(z-x_i)=0$ und damit $z=\frac1N\sum x_i=\bar x$. Die zweite Ableitung ist $2N>0$, also liegt ein Minimum vor.

> [!question]- Warum ist der Median bei ordinalen Daten mit geradem $N$ keine einzelne Zahl?
> Weil zwischen den beiden mittleren Kategorien kein metrischer Abstand definiert ist. Ohne Abstand gibt es keinen begründeten Mittelwert; daher bleibt nur die Angabe der beiden mittleren Werte.

> [!question]- Wann sind Mittelwert und Median gleich?
> Bei einer symmetrischen Verteilung ohne Ausreißer, etwa bei $1,2,3,4,5$ mit Mittelwert $3$ und Median $3$. Allgemein gilt Gleichheit nicht; sie ist ein Spezialfall.

## Verknüpfungen

- Braucht: [[Merkmal und Datentyp]], [[Häufigkeitstabelle]]
- Führt zu: [[Streuungsmaß]], [[Quantil]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

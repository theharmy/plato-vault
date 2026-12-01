---
title: "Häufigkeitstabelle"
aliases: ["frequency table", "Häufigkeitsverteilung", "absolute Häufigkeit", "relative Häufigkeit"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 2–4 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Merkmal und Datentyp]]"]
leads_to: ["[[Grafische Darstellung]]", "[[Lagemaß]]", "[[Quantil]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 2–4 (WS26/27)

# Häufigkeitstabelle

**In einem Satz.** Eine Häufigkeitstabelle zählt, wie oft jede Ausprägung eines Merkmals vorkommt.

## Lesen & Schreiben

- Liest man: „absolute Häufigkeit $N_j$“, „relative Häufigkeit $f_j$“, „Summenhäufigkeit $s_j$“
- Symbole: $N_j=N(x_{(j)})$ · $f_j=N_j/N$ · $s_j=\sum_{k=1}^{j} f_k$
- Synonyme: Häufigkeitsverteilung, Kontingenztafel (bei zwei Merkmalen) · englisch: frequency table
- Nicht verwechseln mit: [[Grafische Darstellung]] — die Tabelle zählt, das Diagramm zeigt; beides beruht auf denselben Häufigkeiten

## Definition

> [!abstract] Häufigkeitstabelle
> Sei $X$ ein Merkmal mit Wertebereich $W_X=\{x_{(1)},\dots,x_{(J)}\}$ und Urliste $x_1,\dots,x_N$. Mit der Dummyvariable $d_i(j)=\mathbf{1}_{x_i=x_{(j)}}$ ist die **absolute Häufigkeit** von $x_{(j)}$
> $$ N_j=\sum_{i=1}^{N} d_i(j), $$
> und die **relative Häufigkeit** ist $f_j=N_j/N$. Es gilt $\sum_{j=1}^{J} N_j=N$ und $\sum_{j=1}^{J} f_j=1$.
>
> Bei quantitativ diskreten Merkmalen kommt die **relative Summenhäufigkeit** hinzu:
> $$ s_j=\sum_{k=1}^{j} f_k=\frac{\#\{x_n\mid x_n\le x_{(j)}\}}{N}. $$
>
> Die Tabelle listet $x_{(j)}$, $N_j$ und $f_j$ zeilenweise auf; bei diskreten quantitativen Daten zusätzlich $s_j$.

> [!info] Varianten
> Bei stetigen, unklassierten Daten ist eine Häufigkeitstabelle nicht sinnvoll, weil bei exakter Messung jede Beobachtung genau einmal vorkommt. Abhilfe ist die Klassierung in Intervalle, die das Skalenniveau auf ordinal senkt.

## Bild

Die Tabelle ist eine Rangliste der Ausprägungen mit einem Zähler daneben. $N_j$ beantwortet „wie viele?“, $f_j$ beantwortet „welcher Anteil?“, $s_j$ beantwortet „wie viele höchstens?“. Der Sprung von $s_{j-1}$ auf $s_j$ ist genau $f_j$; so entsteht aus der Tabelle die Treppenfunktion der empirischen Verteilung.

## Beispiele

> [!example] Kleine Urliste
> Urliste: $2,4,4,4,5,5,7,9$ mit $N=8$. Sortiert ist $x_{(1)}=2$, $x_{(2)}=4$, $x_{(3)}=5$, $x_{(4)}=7$, $x_{(5)}=9$.
>
> | $j$ | $x_{(j)}$ | $N_j$ | $f_j$ | $s_j$ |
> |---|---|---|---|---|
> | 1 | 2 | 1 | $1/8=0.125$ | 0.125 |
> | 2 | 4 | 3 | $3/8=0.375$ | 0.500 |
> | 3 | 5 | 2 | $2/8=0.250$ | 0.750 |
> | 4 | 7 | 1 | $1/8=0.125$ | 0.875 |
> | 5 | 9 | 1 | $1/8=0.125$ | 1.000 |
>
> Kontrolle: $\sum N_j=1+3+2+1+1=8=N$ und $\sum f_j=1$.

> [!example] Empirische Verteilungsfunktion aus der Tabelle
> Zur selben Urliste gehört
> $$ F_N(x)= \begin{cases} 0, & x<2,\\ s_j, & x\ge 2,\ \text{mit } j=\max\{\tilde j\mid x_{(\tilde j)}\le x\}. \end{cases} $$
> Also $F_N(2)=0.125$, $F_N(3)=0.125$, $F_N(4)=0.500$, $F_N(8)=0.875$ und $F_N(9)=1$. Die Funktion ist rechtsseitig stetig und steigt nur an den Ausprägungen.

> [!example] Absolute und relative Häufigkeit
> Kommt eine Ausprägung $40$-mal in $N=200$ Beobachtungen vor, so ist $N_j=40$ und $f_j=40/200=0.2$. Die absolute Zahl hängt vom Stichprobenumfang ab, der Anteil nicht; deshalb werden Verteilungen meist über $f_j$ verglichen.

> [!failure] Keine Häufigkeitstabelle
> Eine Tabelle mit einer Zeile pro Beobachtung und überall $f_j=1/N$ zählt nichts zusammen; bei stetigen Daten ist sie nur eine umsortierte Urliste. Ebenso unbrauchbar ist eine Summenhäufigkeit bei nominalen Daten, weil die Reihenfolge der Kategorien willkürlich ist und $s_j$ mit der Sortierung wechselt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Urliste auszählen, $N_j$, $f_j$ und bei diskreten Daten $s_j$ tabellieren, aus der Tabelle $F_N$ ablesen.
- **Falle:** Relative Häufigkeiten nach dem Runden zu $1$ addieren wollen. $0.33+0.33+0.33=0.99$ ist kein Widerspruch, sondern Rundung; exakt gilt $\sum f_j=1$.
- **Falle:** $s_j$ als „Anteil genau bei $x_{(j)}$“ lesen. $s_j$ ist der Anteil **höchstens** $x_{(j)}$, also $P_N(X\le x_{(j)})$.
- **Falle:** Bei stetigen Daten unklassiert tabellieren. Erst die Klassierung erzeugt sinnvolle Häufigkeiten je Intervall.

## Selbsttest

> [!question]- Warum gilt $\sum_{j=1}^{J} N_j=N$?
> Weil jede der $N$ Beobachtungen genau eine Ausprägung besitzt und die Dummyvariablen $d_i(j)$ für jedes $i$ genau eine $1$ haben. Die Zeilensumme der Dummymatrix ist $1$, die Gesamtsumme daher $N$.

> [!question]- Was ist der Unterschied zwischen $f_j$ und $s_j$?
> $f_j$ ist der Anteil der Beobachtungen mit Ausprägung $x_{(j)}$, $s_j$ der Anteil mit Ausprägung höchstens $x_{(j)}$. Es gilt $s_j-s_{j-1}=f_j$ mit $s_0=0$.

> [!question]- Wann ist eine Häufigkeitstabelle für stetige Daten sinnlos?
> Wenn jedes Messergebnis verschieden ist. Dann hat jede Zeile $N_j=1$ und $f_j=1/N$; die Tabelle enthält keine Verdichtung. Erst Klassen fassen Werte zusammen.

## Verknüpfungen

- Braucht: [[Merkmal und Datentyp]]
- Führt zu: [[Grafische Darstellung]], [[Lagemaß]], [[Quantil]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

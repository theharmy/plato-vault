---
title: "WRUMS UE04"
aliases: ["Übungsblatt 4 WRUMS", "WRUMS UE04", "Statistik Blatt 4"]
tags: [math/stochastik, uebung]
status: draft
source: "WRUMS Übungsblatt 4 (WS26/27)"
sisyphus: "ws26/WRUMS/Uebungen/UE04.pdf"
requires: ["[[Zusammenhangsmaß]]", "[[Lineare Regression]]", "[[Wahrscheinlichkeitsraum]]", "[[Ereignis]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS Übungsblatt 4 (WS26/27). Keine offizielle Musterlösung; eigene Rechnungen.

# WRUMS Blatt 4 — $\chi^2$-Identität, Regression, Ereignisse

**Worum es geht.** Eine Formel umformen statt auswendig lernen, einen Datensatz vollständig regressieren (Kovarianz, Korrelation, Gerade, Spearman) und Ereignisse als Mengen schreiben.

## Aufgabe 1 — Die $\chi^2$-Identität

> [!question] Aufgabe 1
> Beweise
> $$ \sum_{j,k}\frac{(N_{jk}-v_{jk})^2}{v_{jk}} = N\left(\sum_{j,k}\frac{N_{jk}^2}{N_{j\bullet}N_{\bullet k}}-1\right), \qquad v_{jk}=\frac{N_{j\bullet}N_{\bullet k}}{N}. $$

> [!example]- Lösung
> Ausmultiplizieren:
> $$ \frac{(N-v)^2}{v} = \frac{N^2}{v} - 2N + v. $$
> Summieren über alle $j,k$:
> $$ \sum_{j,k}\frac{(N_{jk}-v_{jk})^2}{v_{jk}} = \sum_{j,k}\frac{N_{jk}^2}{v_{jk}} - 2\underbrace{\sum_{j,k}N_{jk}}_{=N} + \underbrace{\sum_{j,k}v_{jk}}_{=N}. $$
> Die beiden letzten Terme heben sich fast auf: $-2N+N = -N$. Also
> $$ \chi^2 = \sum_{j,k}\frac{N_{jk}^2}{v_{jk}} - N = N\left(\sum_{j,k}\frac{N_{jk}^2}{N_{j\bullet}N_{\bullet k}} - 1\right), $$
> weil $v_{jk}=N_{j\bullet}N_{\bullet k}/N$. $\square$

**Konzepte:** [[Zusammenhangsmaß]]

## Aufgabe 2 — Kaffee und Schlaf

> [!question] Aufgabe 2
> $x$: Tassen Kaffee $5,3,1,5,6$; $y$: Schlafstunden $4,4,8,6,3$.
> (a) Streudiagramm. (b) Kovarianz. (c) Korrelation nach Bravais–Pearson. (d) Regressionskoeffizienten $c,d$. (e) Gerade einzeichnen. (f) Spearman.

> [!example]- Lösung
> $n=5$, $\bar x = 4$, $\bar y = 5$.
>
> **Kovarianz:**
> $$ \sum_i (x_i-\bar x)(y_i-\bar y) = 1\cdot(-1)+(-1)(-1)+(-3)(3)+1\cdot1+2\cdot(-2) = -12, $$
> $$ \operatorname{cov}_{xy} = \frac{-12}{4} = -3. $$
>
> **Varianzen:** $s_x^2 = (1+1+9+1+4)/4 = 4$, $s_y^2 = 4$; also $s_x=s_y=2$.
>
> **Korrelation:**
> $$ r_{xy} = \frac{\operatorname{cov}_{xy}}{s_x s_y} = \frac{-3}{4} = -0{,}75. $$
> Das ist ein **starker negativer** linearer Zusammenhang: mehr Kaffee, weniger Schlaf.
>
> **Regression** $y = c + dx$:
> $$ d = \frac{\operatorname{cov}_{xy}}{s_x^2} = \frac{-3}{4} = -0{,}75, \qquad c = \bar y - d\bar x = 5 + 3 = 8. $$
> Also $\hat y = 8 - 0{,}75x$.
>
> **Spearman:** Ränge $x$: $[3{,}5,\ 2,\ 1,\ 3{,}5,\ 5]$; Ränge $y$: $[2{,}5,\ 2{,}5,\ 5,\ 4,\ 1]$. Differenzen $[1,-0{,}5,-4,-0{,}5,4]$, Quadratsumme $33{,}5$:
> $$ r_s = 1 - \frac{6\cdot 33{,}5}{5(25-1)} = 1 - \frac{201}{120} = -0{,}675. $$
> Spearman ist betragsmäßig kleiner als Pearson, weil die Ränge die extremen Abstände stauchen.

**Konzepte:** [[Lineare Regression]], [[Zusammenhangsmaß]], [[Kovarianz]]

## Aufgabe 3 — Glücksrad

> [!question] Aufgabe 3
> Glücksrad mit den zwölf Monaten. (a) $\Omega$. (b) $A$: 31 Tage, $B$: beginnt mit J, $C$: kein „r“, $D$: viertes Quartal. (c) Kombinationen. (d) paarweise disjunkt?

> [!example]- Lösung (a)
> $$ \Omega = \{\text{Januar},\text{Februar},\dots,\text{Dezember}\}, \qquad |\Omega| = 12. $$

> [!example]- Lösung (b)
> - $A = \{\text{Januar},\text{März},\text{Mai},\text{Juli},\text{August},\text{Oktober},\text{Dezember}\}$
> - $B = \{\text{Januar},\text{Juni},\text{Juli}\}$
> - $C = \{\text{Mai},\text{Juni},\text{Juli},\text{August}\}$
> - $D = \{\text{Oktober},\text{November},\text{Dezember}\}$

> [!example]- Lösung (c)
> - $A \cap B = \{\text{Januar},\text{Juli}\}$
> - $B \cup C = \{\text{Januar},\text{Juni},\text{Juli},\text{Mai},\text{August}\}$
> - $C \setminus A = \{\text{Juni}\}$
> - $B^c = \Omega \setminus B$ (neun Monate ohne J)
> - $(B \cup D) \cap A = \{\text{Januar},\text{Juli},\text{Oktober},\text{Dezember}\}$
> - $(A \cap B) \cup D = \{\text{Januar},\text{Juli},\text{Oktober},\text{November},\text{Dezember}\}$
> - $A \cap B \cap C = \{\text{Juli}\}$ (Januar enthält „r“)

> [!example]- Lösung (d)
> Disjunkt sind $B$ und $D$ sowie $C$ und $D$: $B \cap D = \emptyset$, $C \cap D = \emptyset$. Alle anderen Paare schneiden sich, z. B. $A \cap D = \{\text{Oktober},\text{Dezember}\}$.

**Konzepte:** [[Wahrscheinlichkeitsraum]], [[Ereignis]], [[Mengenoperation]]

## Was man aus dem Blatt mitnimmt

- Die $\chi^2$-Formel ist nur eine Umformung: $(N-v)^2/v = N^2/v - 2N + v$, und die Summen von $N$ und $v$ sind beide $N$.
- Kovarianz hat eine Einheit, Korrelation nicht; nur $r$ ist zwischen $-1$ und $1$ vergleichbar.
- $d = \operatorname{cov}/s_x^2$ und $c = \bar y - d\bar x$ — die Gerade geht immer durch $(\bar x,\bar y)$.
- Ereignisse sind Mengen: Durchschnitt, Vereinigung, Komplement und Differenz funktionieren genau wie in der Mengenlehre.

## Verknüpfungen

- Braucht: [[Zusammenhangsmaß]], [[Lineare Regression]], [[Wahrscheinlichkeitsraum]], [[Ereignis]]
- Vorher: [[WRUMS UE03]]
- In Sisyphus: `ws26/WRUMS/Uebungen/UE04.pdf`

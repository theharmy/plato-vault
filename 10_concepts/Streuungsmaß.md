---
title: "Streuungsmaß"
aliases: ["measure of dispersion", "Streuung", "Varianz", "Standardabweichung", "Spannweite", "Interquartilsabstand"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 2–4 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Lagemaß]]"]
leads_to: ["[[Quantil]]", "[[Boxplot]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 2–4 (WS26/27)

# Streuungsmaß

**In einem Satz.** Ein Streuungsmaß beschreibt, wie weit die Daten um ihr Zentrum streuen, etwa Varianz, Standardabweichung oder Spannweite.

## Lesen & Schreiben

- Liest man: „Streuung“, „Variabilität“, „mittlere Abweichung“, „Streuung um das Zentrum“
- Symbole: $s_x^2$ empirische Varianz · $s_x$ Standardabweichung · $R_x$ Spannweite · $qd_x$ Interquartilsabstand · $D$ Simpson-Index
- Synonyme: Dispersionsmaß, Variabilitätsmaß · englisch: measure of dispersion, variance, standard deviation, range
- Nicht verwechseln mit: [[Lagemaß]] — die Streuung ist ohne Bezug zum Zentrum nicht interpretierbar

## Definition

> [!abstract] Streuungsmaß
> Streuung ist umso höher, je schlechter sich konkrete Werte vorhersagen lassen. Das Maß richtet sich nach dem Skalenniveau.
>
> **Nominal.** Simpson's $D$ ist der Anteil der Paare mit unterschiedlichen Ausprägungen:
> $$ D=1-\sum_{j=1}^{J} f_j^2, \qquad 0\le D\le 1-\frac1J. $$
> Normiert: $D_z=\dfrac{J\bigl(1-\sum_j f_j^2\bigr)}{J-1}$ mit $0\le D_z\le1$.
>
> **Ordinal.** Dispersionsindex nach Leti:
> $$ D_L=\sum_{j=1}^{J-1} F_N[x_{(j)}]\,\bigl(1-F_N[x_{(j)}]\bigr), \qquad 0\le D_L\le\frac{J-1}{4}, $$
> normiert $D_{LZ}=\dfrac{4}{J-1}D_L$ mit $0\le D_{LZ}\le1$.
>
> **Quantitativ.** Empirische Varianz und Standardabweichung:
> $$ \operatorname{var}_x=s_x^2=\frac{1}{N-1}\sum_{i=1}^{N}(x_i-\bar x)^2, \qquad s_x=\sqrt{s_x^2}. $$
> Alternativ wird $d_x^2=\frac{N-1}{N}s_x^2=\frac1N\sum_i(x_i-\bar x)^2$ verwendet. Weitere Maße sind der Variationskoeffizient $v_x=s_x/\bar x$, die mittlere absolute Medianabweichung
> $$ md_x=\frac1N\sum_{i=1}^{N}|x_i-\operatorname{med}_x|, $$
> die mediane absolute Medianabweichung $mad_x=\operatorname{med}(|x_i-\operatorname{med}_x|)$, die Spannweite $R_x=x_{(N)}-x_{(1)}$ und der Interquartilsabstand $qd_x=q_{0.75}-q_{0.25}$.

> [!info] Varianten
> Das Skript definiert die empirische Varianz mit Nenner $N-1$. Die Variante $d_x^2$ mit Nenner $N$ ist die deskriptive mittlere quadratische Abweichung; beide unterscheiden sich um den Faktor $(N-1)/N$. Aus der Häufigkeitstabelle gilt $d_x^2=\sum_{j=1}^{J} f_j(x_{(j)}-\bar x)^2$ und mit dem Verschiebungssatz $d_x^2=\overline{x^2}-\bar x^2$.

## Bild

Streuung ist die Breite des Schwarms um sein Zentrum. Die Spannweite misst nur von außen nach außen und reagiert auf einen einzigen Ausreißer; die Varianz mittelt alle quadrierten Abstände und reagiert ebenfalls stark; der Interquartilsabstand ignoriert die äußeren $50\%$ und ist deshalb robuster. Kein Maß ist für alle Zwecke das beste.

## Beispiele

> [!example] Varianz, Spannweite und IQR
> Urliste $2,4,4,4,5,5,7,9$ mit $N=8$ und $\bar x=5$. Die Abweichungsquadrate sind $9,1,1,1,0,0,4,16$, ihre Summe ist $32$. Damit
> $$ s_x^2=\frac{32}{7}\approx4.571, \qquad s_x\approx2.138, \qquad d_x^2=\frac{32}{8}=4. $$
> Die Spannweite ist $R_x=9-2=7$. Mit $q_{0.25}=4$ und $q_{0.75}=6$ folgt $qd_x=2$. Der IQR ist hier deutlich kleiner als die Spannweite, weil die Ränder weiter außen liegen.

> [!example] Simpson-Index
> Für $J=3$ mit $f=(0.5,0.3,0.2)$ ist
> $$ D=1-(0.5^2+0.3^2+0.2^2)=1-0.38=0.62. $$
> Der Maximalwert bei $J=3$ ist $1-1/3\approx0.667$, also $D_z=3\cdot0.62/2=0.93$. Bei $f=(1,0,0)$ wäre $D=0$; bei $f=(1/3,1/3,1/3)$ wäre $D=1-1/3$ und $D_z=1$.

> [!example] Leti-Index
> Für $J=3$ mit $F_N[x_{(1)}]=0.5$ und $F_N[x_{(2)}]=0.8$ ist
> $$ D_L=0.5\cdot0.5+0.8\cdot0.2=0.25+0.16=0.41. $$
> Wegen $(J-1)/4=0.5$ ist $D_{LZ}=4\cdot0.41/2=0.82$. Der Index wächst, wenn sich die Beobachtungen auf die beiden Enden der Ordnung verteilen.

> [!failure] Falscher Nenner
> Wer aus $32$ Abweichungsquadraten bei $N=8$ die Zahl $32/8=4$ berechnet und sie als $s_x^2$ nach der Skriptdefinition ausgibt, verwechselt $d_x^2$ mit $s_x^2$. Der Skriptwert ist $32/7\approx4.571$. Bei großem $N$ ist der Unterschied klein, bei kleinem $N$ nicht.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Streuungsmaß zum Skalenniveau wählen, Varianz aus Urliste oder Häufigkeitstabelle berechnen, Spannweite und IQR aus Quantilen bestimmen.
- **Falle:** Standardabweichungen verschiedener Merkmale mit verschiedenen Einheiten vergleichen. Dafür ist der Variationskoeffizient $v_x$ gedacht; er ist dimensionslos, setzt aber $\bar x>0$ voraus.
- **Falle:** Die Spannweite als robust bezeichnen. Sie besteht nur aus $\min$ und $\max$ und ändert sich mit einem einzigen Ausreißer.
- **Falle:** Bei nominalen Daten eine Varianz berechnen. Zulässig ist dort Simpson's $D$; bei ordinalen Daten Leti, sofern die Ordnung genutzt werden soll.

## Selbsttest

> [!question]- Warum verwendet das Skript $N-1$ statt $N$ in der Varianz?
> Weil $s_x^2$ als erwartungstreue Schätzung der Varianz der Grundgesamtheit dient. Die Division durch $N-1$ korrigiert die Tatsache, dass $\bar x$ selbst aus den Daten geschätzt wird. Die rein deskriptive Variante $d_x^2$ nutzt $N$.

> [!question]- Was misst der Interquartilsabstand anders als die Spannweite?
> Er erfasst die mittleren $50\%$ der Daten zwischen unterem und oberem Quartil. Die äußeren Viertel bleiben unberücksichtigt, deshalb ist er gegen Ausreißer robuster.

> [!question]- Wann ist Simpson's $D$ null?
> Wenn eine Ausprägung die relative Häufigkeit $1$ hat und alle anderen $0$. Dann sind alle Beobachtungen gleich, die Streuung ist minimal.

## Verknüpfungen

- Braucht: [[Lagemaß]]
- Führt zu: [[Quantil]], [[Boxplot]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

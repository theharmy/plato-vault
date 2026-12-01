---
title: "Elementarmatrix"
aliases: ["elementary matrix", "Elementarmatrizen", "elementare Matrix"]
tags: [math/linalg]
status: draft
source: "MafI1 VL15 (WS26/27), Def 5.30–5.34"
sisyphus: "ws26/MafI1/Vorlesungen/VL15_inverse-matrix.pdf"
requires: ["[[Matrix]]", "[[Gauß-Verfahren]]"]
leads_to: ["[[Inverse Matrix]]", "[[Determinante]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL15 (WS26/27), Def 5.30–5.34

# Elementarmatrix

**In einem Satz.** Eine Elementarmatrix entsteht aus der Einheitsmatrix durch eine einzelne Zeilenumformung.

## Lesen & Schreiben

- Liest man: „$P_{ij}$ vertauscht die Zeilen $i$ und $j$“, „$Q_{\lambda i}$ skaliert Zeile $i$“, „$R_{\lambda ij}$ addiert ein Vielfaches einer Zeile“
- Symbole: $P_{ij}$ · $Q_{\lambda i}$ mit $\lambda \neq 0$ · $R_{\lambda ij}$ mit $i \neq j$ · $E_{ij}$ (eine Eins an Stelle $(i,j)$, sonst Nullen) · $E$ Einheitsmatrix
- Englisch: elementary matrix · Nicht verwechseln mit: [[Matrix]] — eine Elementarmatrix ist eine Matrix, aber nur wenige Matrizen sind elementar

## Definition

> [!abstract] Elementarmatrix — Def 5.30–5.34
> Sei $E$ die $n \times n$-Einheitsmatrix und $E_{ij}$ die Matrix mit einer Eins an der Stelle $(i,j)$ und sonst Nullen (Def 5.30). Eine **Elementarmatrix** ist eine der Matrizen
> - $P_{ij} = E - E_{ii} - E_{jj} + E_{ij} + E_{ji}$ — vertauscht die Zeilen $i$ und $j$ (Satz 5.31),
> - $Q_{\lambda i} = E - E_{ii} + \lambda E_{ii}$ mit $\lambda \neq 0$ — multipliziert Zeile $i$ mit $\lambda$ (Satz 5.32),
> - $R_{\lambda ij} = E + \lambda E_{ji}$ mit $i \neq j$ — addiert das $\lambda$-Fache der Zeile $i$ zur Zeile $j$ (Satz 5.33).
>
> Bestandteile:
> - Für jede Matrix $A$ führt $P_{ij}A$, $Q_{\lambda i}A$ bzw. $R_{\lambda ij}A$ genau die entsprechende Zeilenumformung an $A$ aus; von rechts wirken dieselben Matrizen auf Spalten, bei $R_{\lambda ij}$ die Transponierte $R_{\lambda ij}^{\mathsf{T}}$.
> - Jede Elementarmatrix ist ein Isomorphismus, also invertierbar: $P_{ij}^{-1} = P_{ij}$, $Q_{\lambda i}^{-1} = Q_{1/\lambda,i}$, $R_{\lambda ij}^{-1} = R_{-\lambda ij}$.
> - Die Menge $\mathcal{E}$ aller elementaren Umformungen ist Def 5.34; dass jede invertierbare Matrix ein Produkt von Elementarmatrizen ist, rechtfertigt das Gauß-Jordan-Verfahren (Algorithmus 5.38).

## Bild

Eine Elementarmatrix ist ein einzelner Handgriff, in einer Matrix gespeichert. Statt „vertausche Zeile 1 und 2“ zu sagen, multipliziert man von links mit $P_{12}$ — der Handgriff wird selbst zu einem Objekt, mit dem man rechnen kann. Die gesamte Zeilenreduktion eines Gleichungssystems ist damit ein Produkt: $S_k \cdots S_1 A = A'$. Weil jede $S_i$ invertierbar ist, lässt sich das Produkt rückwärts auflösen, und genau das liefert $A^{-1}$.

## Beispiele

> [!example] Zeilenaddition
> $R_{3,1,2} = \begin{pmatrix} 1 & 0 \\ 3 & 1 \end{pmatrix}$. Für $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ ist $R_{3,1,2}A = \begin{pmatrix} 1 & 2 \\ 3 & 7 \end{pmatrix}$: Das Dreifache der ersten Zeile wurde zur zweiten addiert.

> [!example] Zeilentausch
> $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} = P_{12}$ vertauscht die Zeilen: $P\begin{pmatrix} a & b \\ c & d \end{pmatrix} = \begin{pmatrix} c & d \\ a & b \end{pmatrix}$. Zweimal angewandt ergibt sich wieder die Ausgangsmatrix, also $P^{-1} = P$.

> [!example] Inverse als Elementarmatrix
> Zu $R_{3,1,2} = \begin{pmatrix} 1 & 0 \\ 3 & 1 \end{pmatrix}$ ist $R_{3,1,2}^{-1} = R_{-3,1,2} = \begin{pmatrix} 1 & 0 \\ -3 & 1 \end{pmatrix}$. Die Probe: $R_{3,1,2}R_{-3,1,2} = \begin{pmatrix} 1 & 0 \\ 3-3 & 1 \end{pmatrix} = I_2$. Dieselbe Umformung rückwärts, mit $-\lambda$.

> [!failure] Kein Beispiel
> $\begin{pmatrix} 0 & 1 \\ 2 & 0 \end{pmatrix}$ ist keine Elementarmatrix. Sie entsteht aus $I_2$ durch zwei Umformungen, nämlich Tausch und Skalierung: $\begin{pmatrix} 0 & 1 \\ 2 & 0 \end{pmatrix} = Q_{2,2}P_{12}$. Das Produkt $Q_{2,2}P_{12}$ ist ein Produkt von Elementarmatrizen, aber selbst keine.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Zeilenumformung als Matrix schreiben — die Umformung an $I_n$ vornehmen und das Ergebnis als $P_{ij}$, $Q_{\lambda i}$ oder $R_{\lambda ij}$ notieren.
- **Aufgabentyp:** $A^{-1}$ über Gauss-Jordan bestimmen — die Umformungen, die $A$ zu $I_n$ bringen, als Produkt $S_k \cdots S_1$ sammeln; dasselbe Produkt ergibt $A^{-1}$.
- **Falle:** Links und rechts. $S A$ macht eine Zeilenumformung, $A S$ eine Spaltenumformung; bei $R_{\lambda ij}$ wirkt von rechts $R_{\lambda ij}^{\mathsf{T}}$.
- **Falle:** Skalieren mit $\lambda = 0$ ist keine zulässige Umformung; $Q_{0i}$ ist nicht invertierbar und zerstört die Zeile. Auch eine Zeile zu sich selbst zu addieren ist keine der drei Typen und ändert den Rang.
- **Falle:** „Invertierbar“ und „elementar“ sind verschieden. Jede Elementarmatrix ist invertierbar, aber die meisten invertierbaren Matrizen sind keine Elementarmatrix.
- **Falle:** Die Determinante einer Elementarmatrix ist nicht immer $1$: $P_{ij}$ hat $\det = -1$, $Q_{\lambda i}$ hat $\det = \lambda$, $R_{\lambda ij}$ hat $\det = 1$.

## Selbsttest

> [!question]- Warum ist $R_{\lambda ij}$ invertierbar, obwohl sie nicht wie eine Inverse aussieht?
> Weil die Zeilenumformung „addiere $\lambda$ mal Zeile $i$ zu Zeile $j$“ durch „addiere $-\lambda$ mal Zeile $i$ zu Zeile $j$“ rückgängig gemacht wird. Also ist $R_{-\lambda ij}$ die Inverse.

> [!question]- Was bewirkt $A R_{\lambda ij}^{\mathsf{T}}$?
> Eine Spaltenumformung an $A$. Die transponierte Matrix wirkt von rechts auf die Spalten, so wie $R_{\lambda ij}$ von links auf die Zeilen wirkt. Beides ist dieselbe Umformung, nur auf der anderen Seite.

> [!question]- Warum ist jede invertierbare Matrix ein Produkt von Elementarmatrizen?
> Das Gauß-Verfahren bringt $A$ durch Zeilenumformungen auf Stufenform; ist $A$ invertierbar, ist die Stufenform $I_n$. Jede Umformung ist eine Multiplikation von links mit einer Elementarmatrix, also $S_k \cdots S_1 A = I_n$. Auflösen ergibt $A = S_1^{-1}\cdots S_k^{-1}$, ein Produkt von Elementarmatrizen.

## Verknüpfungen

- Braucht: [[Matrix]], [[Gauß-Verfahren]]
- Führt zu: [[Inverse Matrix]], [[Determinante]]
- In Sisyphus: —

---
title: "Elementarmatrix"
aliases: ["elementary matrix", "Elementarmatrizen", "elementare Matrix"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25, VL15 (GTUW-Notiz, wird neu geschrieben)"
sisyphus: ""
provenance: GodTierUniWork/20_Projects/WS25_MaFI1/Vorlesung/VL15_Inverse_Matrix.md
requires: ["[[Matrix]]", "[[Gauß-Verfahren]]"]
leads_to: ["[[Inverse Matrix]]", "[[Determinante]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25, VL15 (GTUW-Notiz, wird neu geschrieben)

# Elementarmatrix

**In einem Satz.** Eine Elementarmatrix entsteht aus der Einheitsmatrix durch eine einzelne Zeilenumformung.

## Lesen & Schreiben

- Liest man: „$E$ ist eine Elementarmatrix“, „Multiplikation mit $E$ von links vertauscht die Zeilen“
- Symbole: $P_{ij}$ (Zeilen $i$ und $j$ tauschen) · $D_i(\lambda)$ (Zeile $i$ mit $\lambda \neq 0$ skalieren) · $E_{ij}(\lambda) = I_n + \lambda \mathbf{e}_i\mathbf{e}_j^{\mathsf{T}}$ (Vielfaches von Zeile $j$ zu Zeile $i$ addieren)
- Englisch: elementary matrix · Nicht verwechseln mit: [[Matrix]] — eine Elementarmatrix ist eine Matrix, aber nur wenige Matrizen sind elementar

## Definition

> [!abstract] Elementarmatrix
> Eine **Elementarmatrix** $E \in \mathbb{K}^{n \times n}$ ist eine Matrix, die aus der Einheitsmatrix $I_n$ durch **eine** der folgenden Zeilenumformungen entsteht:
> - Vertauschen zweier Zeilen: $E = P_{ij}$.
> - Multiplizieren einer Zeile mit $\lambda \neq 0$: $E = D_i(\lambda)$.
> - Addieren des $\lambda$-Fachen einer Zeile zu einer anderen: $E = E_{ij}(\lambda)$ mit $i \neq j$.
>
> Bestandteile:
> - Für jede Matrix $A \in \mathbb{K}^{n \times p}$ führt $EA$ genau diese Zeilenumformung an $A$ aus.
> - Jede Elementarmatrix ist invertierbar; die Inverse ist wieder eine Elementarmatrix derselben Art: $P_{ij}^{-1} = P_{ij}$, $D_i(\lambda)^{-1} = D_i(1/\lambda)$, $E_{ij}(\lambda)^{-1} = E_{ij}(-\lambda)$.
> - Jede invertierbare Matrix ist ein Produkt von Elementarmatrizen; das ist die Rechtfertigung für das Gauß-Jordan-Verfahren.

## Bild

Eine Elementarmatrix ist ein einzelner Handgriff, in einer Matrix gespeichert. Statt „vertausche Zeile 1 und 2“ zu sagen, multipliziert man von links mit $P_{12}$ — der Handgriff wird selbst zu einem Objekt, mit dem man rechnen kann. Die gesamte Zeilenreduktion eines Gleichungssystems ist damit ein Produkt: $E_k \cdots E_1 A = R$. Weil jede $E_i$ invertierbar ist, lässt sich das Produkt rückwärts auflösen, und genau das liefert $A^{-1}$.

## Beispiele

> [!example] Zeilenaddition
> $E = \begin{pmatrix} 1 & 0 \\ 3 & 1 \end{pmatrix} = E_{21}(3)$. Für $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ ist $EA = \begin{pmatrix} 1 & 2 \\ 3 & 7 \end{pmatrix}$: Das Dreifache der ersten Zeile wurde zur zweiten addiert.

> [!example] Zeilentausch
> $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} = P_{12}$ vertauscht die Zeilen: $P\begin{pmatrix} a & b \\ c & d \end{pmatrix} = \begin{pmatrix} c & d \\ a & b \end{pmatrix}$. Zweimal angewandt ergibt sich wieder die Ausgangsmatrix, also $P^{-1} = P$.

> [!example] Inverse als Elementarmatrix
> Zu $E = \begin{pmatrix} 1 & 0 \\ 3 & 1 \end{pmatrix}$ ist $E^{-1} = \begin{pmatrix} 1 & 0 \\ -3 & 1 \end{pmatrix}$. Die Probe: $E E^{-1} = \begin{pmatrix} 1 & 0 \\ 3-3 & 1 \end{pmatrix} = I_2$. Dieselbe Umformung rückwärts, mit $-\lambda$.

> [!failure] Kein Beispiel
> $\begin{pmatrix} 0 & 1 \\ 2 & 0 \end{pmatrix}$ ist keine Elementarmatrix. Sie entsteht aus $I_2$ durch zwei Umformungen, nämlich Tausch und Skalierung; eine Elementarmatrix erlaubt genau eine. Das Produkt $P_{12}D_1(2)$ ist ein Produkt von Elementarmatrizen, aber selbst keine.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Zeilenumformung als Matrix schreiben — die Umformung an $I_n$ vornehmen und das Ergebnis als $E$ notieren.
- **Aufgabentyp:** $A^{-1}$ über Gauss-Jordan bestimmen — die Umformungen, die $A$ zu $I_n$ bringen, als Produkt $E_k \cdots E_1$ sammeln; dasselbe Produkt ergibt $A^{-1}$.
- **Falle:** Links und rechts. $EA$ macht eine Zeilenumformung, $AE$ eine Spaltenumformung. Wer die Seite verwechselt, rechnet an der falschen Stelle.
- **Falle:** Skalieren mit $\lambda = 0$ ist keine zulässige Umformung; $D_i(0)$ ist nicht invertierbar und zerstört die Zeile. Auch eine Zeile zu sich selbst zu addieren ist keine der drei Typen und ändert den Rang.
- **Falle:** „Invertierbar“ und „elementar“ sind verschieden. Jede Elementarmatrix ist invertierbar, aber die meisten invertierbaren Matrizen sind keine Elementarmatrix.
- **Falle:** Die Determinante einer Elementarmatrix ist nicht immer $1$: $P_{ij}$ hat $\det = -1$, $D_i(\lambda)$ hat $\det = \lambda$, $E_{ij}(\lambda)$ hat $\det = 1$.

## Selbsttest

> [!question]- Warum ist $E_{ij}(\lambda)$ invertierbar, obwohl sie nicht wie eine Inverse aussieht?
> Weil die Zeilenumformung „addiere $\lambda$ mal Zeile $j$ zu Zeile $i$“ durch „addiere $-\lambda$ mal Zeile $j$ zu Zeile $i$“ rückgängig gemacht wird. Also ist $E_{ij}(-\lambda)$ die Inverse.

> [!question]- Was bewirkt $AE$ für eine Elementarmatrix $E$?
> Eine Spaltenumformung an $A$. Die Matrix $E$ wirkt von rechts auf die Spalten, so wie $EA$ von links auf die Zeilen wirkt. Beides ist dieselbe Umformung, nur auf der anderen Seite.

> [!question]- Warum ist jede invertierbare Matrix ein Produkt von Elementarmatrizen?
> Das Gauß-Verfahren bringt $A$ durch Zeilenumformungen auf Stufenform; ist $A$ invertierbar, ist die Stufenform $I_n$. Jede Umformung ist eine Multiplikation von links mit einer Elementarmatrix, also $E_k \cdots E_1 A = I_n$. Auflösen ergibt $A = E_1^{-1}\cdots E_k^{-1}$, ein Produkt von Elementarmatrizen.

## Verknüpfungen

- Braucht: [[Matrix]], [[Gauß-Verfahren]]
- Führt zu: [[Inverse Matrix]], [[Determinante]]
- In Sisyphus: —

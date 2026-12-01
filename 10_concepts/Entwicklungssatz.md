---
title: Entwicklungssatz
aliases: ["cofactor expansion", "Laplace-Entwicklung", "Entwicklung nach Zeile oder Spalte"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25, VL16 (GTUW-Notiz, wird neu geschrieben)"
sisyphus: ""
provenance: GodTierUniWork/20_Projects/WS25_MaFI1/Vorlesung/VL16_Determinante.md
requires: ["[[Determinante]]", "[[Matrix]]"]
leads_to: ["[[Determinantenregeln]]", "[[Inverse Matrix]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25, VL16 (GTUW-Notiz, wird neu geschrieben)

# Entwicklungssatz

**In einem Satz.** Der Entwicklungssatz berechnet die Determinante durch Entwicklung nach einer Zeile oder Spalte.

## Lesen & Schreiben

- Liest man: „Entwicklung nach der $i$-ten Zeile“, „Entwicklung nach der $j$-ten Spalte“, „Kofaktor“
- Symbole: $A_{ij}$ (Streichmatrix), $(-1)^{i+j}\det(A_{ij})$ (Kofaktor), $\det(A)$
- Englisch: cofactor expansion, Laplace expansion · Nicht verwechseln mit: [[Determinante]] selbst — der Entwicklungssatz ist ein **Verfahren**, keine neue Zahl
- In MafI1 ist die Laplace-Entwicklung die rekursive Definition der Determinante für $n \ge 3$

## Definition

> [!abstract] Laplace-Entwicklung — VL16
> Sei $A = (a_{ij}) \in \mathbb{K}^{n \times n}$. Die Matrix $A_{ij} \in \mathbb{K}^{(n-1) \times (n-1)}$ entsteht durch Streichen der $i$-ten Zeile und der $j$-ten Spalte. Dann gilt für jedes feste $i$
> $$ \det(A) = \sum_{j=1}^{n} (-1)^{i+j}\, a_{ij} \det(A_{ij}), $$
> und für jedes feste $j$
> $$ \det(A) = \sum_{i=1}^{n} (-1)^{i+j}\, a_{ij} \det(A_{ij}). $$
>
> Der Ausdruck $(-1)^{i+j}\det(A_{ij})$ heißt **Kofaktor** von $a_{ij}$. Die Vorzeichen bilden ein Schachbrettmuster mit $+$ in der linken oberen Ecke:
> $$ \begin{pmatrix} + & - & + & \cdots \\ - & + & - & \\ + & - & + & \\ \vdots & & & \ddots \end{pmatrix}. $$
> Für $n = 1$ ist $\det(a_{11}) = a_{11}$; damit ist die Rekursion verankert.

> [!info] Varianten
> Die Spaltenversion folgt aus der Zeilenversion mit $\det(A^{\mathsf{T}}) = \det(A)$. VL17 ordnet die drei Wege so: Laplace für kleine Matrizen oder viele Nullen, Leibniz für die Theorie, Gauß für große Matrizen.

## Bild

Der Satz zerlegt eine $n \times n$-Determinante in $n$ Stücke der Größe $(n-1) \times (n-1)$. Jedes Stück ist der Beitrag eines Eintrags, gewichtet mit dem Rest der Matrix, den dieser Eintrag „nicht sieht“. Deshalb entwickelt man entlang der Zeile oder Spalte mit den meisten Nullen: Null-Einträge tragen nichts bei. Das Schachbrett aus $+$ und $-$ hält die Orientierung der verbleibenden Zeilen und Spalten fest.

## Beispiele

> [!example] Entwicklung nach der ersten Zeile
> $$ A = \begin{pmatrix} 1 & 2 & 3 \\ 0 & 4 & 5 \\ 0 & 6 & 7 \end{pmatrix}. $$
> Entwicklung nach Zeile 1:
> $$ \det(A) = 1 \cdot \det \begin{pmatrix} 4 & 5 \\ 6 & 7 \end{pmatrix} - 2 \cdot \det \begin{pmatrix} 0 & 5 \\ 0 & 7 \end{pmatrix} + 3 \cdot \det \begin{pmatrix} 0 & 4 \\ 0 & 6 \end{pmatrix}. $$
> Die letzten beiden Determinanten sind $0$, also $\det(A) = 1 \cdot (28-30) = -2$.

> [!example] Günstige Zeile wählen
> Für dieselbe Matrix liefert Zeile 2 nur einen Beitrag:
> $$ \det(A) = -0 + 4 \cdot \det \begin{pmatrix} 1 & 3 \\ 0 & 7 \end{pmatrix} - 5 \cdot \det \begin{pmatrix} 1 & 2 \\ 0 & 6 \end{pmatrix} = 4 \cdot 7 - 5 \cdot 6 = -2. $$
> Gleiches Ergebnis bei deutlich weniger Rechnung.

> [!example] Oberdreiecksmatrix
> Bei $A = \begin{pmatrix} 2 & 9 & 1 \\ 0 & 3 & 4 \\ 0 & 0 & 5 \end{pmatrix}$ entwickle man nach der ersten Spalte. Es bleibt $2 \cdot \det \operatorname{diag}(3,5) = 30$; die beiden anderen Summanden verschwinden.

> [!failure] Vorzeichen vergessen
> Wer bei $\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ als $1 \cdot 4 + 2 \cdot 3 = 10$ rechnet, hat das Minus des Kofaktors $(-1)^{1+2}$ unterschlagen. Richtig ist $1 \cdot 4 - 2 \cdot 3 = -2$. Das Vorzeichen gehört zum Kofaktor, nicht zum Eintrag.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Determinante einer $3 \times 3$- oder $4 \times 4$-Matrix von Hand — Zeile oder Spalte mit den meisten Nullen wählen, dann rekursiv entwickeln.
- **Aufgabentyp:** Inverse über die Adjunkte — VL17 notiert $A^{-1} = \frac{1}{\det(A)} \tilde{A}$ mit der Komplementärmatrix $\tilde{A}$; die Kofaktoren sind genau ihre Einträge.
- **Falle:** Die Streichmatrix $A_{ij}$ entsteht durch Streichen von Zeile $i$ **und** Spalte $j$. Wer nur eine von beiden streicht, rechnet eine falsche Größe.
- **Falle:** Das Vorzeichen ist $(-1)^{i+j}$, nicht $(-1)^{i \cdot j}$ und nicht „alternierend ab dem ersten Eintrag“.
- **Falle:** Entwicklung nach einer Zeile und Entwicklung nach einer Spalte müssen dasselbe liefern. Weichen die Ergebnisse ab, ist ein Index oder ein Vorzeichen falsch.

## Selbsttest

> [!question]- Warum darf man nach einer beliebigen Zeile entwickeln?
> Alle Zeilenversionen folgen aus derselben Summenformel, nur anders gruppiert. Der Beweis sortiert die Permutationen danach, welches Bild der feste Index $i$ hat; jede Gruppe ergibt genau einen Summanden.

> [!question]- Welche Zeile wählt man praktisch?
> Die mit den meisten Nullen. Jede Null spart eine komplette $(n-1)$-Determinante. Bei einer Dreiecksmatrix ist die erste Spalte oder die letzte Zeile optimal.

> [!question]- Warum ist das Vorzeichen bei $a_{12}$ negativ?
> $i+j = 1+2 = 3$ ist ungerade, also $(-1)^3 = -1$. Das Schachbrett beginnt oben links mit $+$ und wechselt zeilen- und spaltenweise.

## Verknüpfungen

- Braucht: [[Determinante]], [[Matrix]]
- Führt zu: [[Determinantenregeln]], [[Inverse Matrix]]
- In Sisyphus: —
- Vorlesung: `GodTierUniWork/20_Projects/WS25_MaFI1/Vorlesung/VL16_Determinante.md`

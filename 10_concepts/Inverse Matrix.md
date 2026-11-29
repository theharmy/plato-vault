---
title: "Inverse Matrix"
aliases: ["inverse matrix", "invertierbare Matrix", "reguläre Matrix", "Kehrmatrix"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, 13-matrizenmultiplikation-deck.pdf / VL15_Inverse_Matrix.md"
sisyphus: ""
requires: ["[[Matrix]]", "[[Determinante]]"]
leads_to: ["[[Isomorphismus]]", "[[Lineare Abbildung]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, 13-matrizenmultiplikation-deck.pdf / VL15_Inverse_Matrix.md (in WS26 noch nicht gehalten)

# Inverse Matrix

**In einem Satz.** Die inverse Matrix $A^{-1}$ macht die Abbildung rückgängig; sie existiert genau dann, wenn $\det A \neq 0$.

## Lesen & Schreiben

- Liest man: „$A$ invers“, „$A$ ist invertierbar“, „$A$ ist regulär“, „$A$ hoch minus eins“
- Symbole: $A^{-1}$ · $A A^{-1} = A^{-1}A = I_n$ · $\det A \neq 0$ · $\operatorname{rg} A = n$
- Gegenteil: singulär, nicht invertierbar, $\det A = 0$
- Englisch: inverse matrix, invertible matrix, nonsingular · Nicht verwechseln mit: [[Umkehrabbildung]] — dieselbe Sache, aber dort als Abbildung $W \to V$ formuliert

## Definition

> [!abstract] Inverse Matrix — Def 5.11
> Sei $A \in \mathbb{K}^{m \times n}$. $A$ heißt **invertierbar**, wenn die zugehörige lineare Abbildung $f_A \colon \mathbb{K}^n \to \mathbb{K}^m$ ein [[Isomorphismus]] ist. Die Matrix zur Umkehrabbildung heißt dann die **inverse Matrix** $A^{-1}$.
>
> Bestandteile:
> - Äquivalent: Es gibt genau eine Matrix $A^{-1}$ mit $AA^{-1} = A^{-1}A = I_n$ (Satz 5.12).
> - Ist $A$ invertierbar, so ist $A$ quadratisch; für $m \neq n$ gibt es keine beidseitige Inverse.
> - Äquivalent sind: $A$ invertierbar, $\det A \neq 0$, $\operatorname{rg} A = n$, $\ker f_A = \{\mathbf{0}\}$.
> - Für $2 \times 2$ gilt $\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad-bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$, falls $ad-bc \neq 0$.

## Bild

Invertierbar heißt: keine Information geht verloren. Die Abbildung ordnet jedem Eingabevektor genau einen Ausgabevektor zu und trifft jeden Ausgabevektor genau einmal — man kann den Pfeil umdrehen. Die Determinante misst genau diese Verlustfreiheit: $\det A = 0$ bedeutet, dass verschiedene Vektoren auf denselben Wert fallen und die Umkehrung nicht mehr eindeutig wäre.

## Beispiele

> [!example] Zwei mal zwei
> $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ hat $\det A = 2\cdot1 - 1\cdot1 = 1 \neq 0$. Also ist $A^{-1} = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$, und die Probe ergibt $AA^{-1} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$.

> [!example] Drehung
> $R = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ dreht um $90^\circ$. Die Rückdrehung um $-90^\circ$ ist $R^{-1} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} = R^{\mathsf{T}}$. Bei Drehungen ist die Inverse die Transponierte.

> [!example] Diagonalmatrix
> $D = \begin{pmatrix} 2 & 0 \\ 0 & 4 \end{pmatrix}$ ist invertierbar mit $D^{-1} = \begin{pmatrix} \tfrac{1}{2} & 0 \\ 0 & \tfrac{1}{4} \end{pmatrix}$. Kein Diagonaleintrag ist null, also ist $\det D = 8 \neq 0$.

> [!failure] Kein Beispiel
> $A = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$ hat $\det A = 4 - 4 = 0$ und ist damit singulär. Die zweite Spalte ist das Doppelte der ersten; $A$ bildet $(2,-1)^{\mathsf{T}}$ auf $\mathbf{0}$ ab. Ein solches $A$ kann keine Inverse haben, weil der Nullvektor kein eindeutiges Urbild besitzt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Inverse berechnen — bei $2 \times 2$ die Formel, sonst Gauss-Jordan auf $(A \mid I_n)$; rechts entsteht $A^{-1}$.
- **Aufgabentyp:** Invertierbarkeit entscheiden — Determinante berechnen oder den Rang bestimmen; nicht die Inverse ausrechnen, wenn nur die Existenz gefragt ist.
- **Falle:** Nicht jede quadratische Matrix ist invertierbar. Quadratisch ist notwendig, $\det A \neq 0$ ist entscheidend.
- **Falle:** $A^{-1}$ ist nicht die matrixweise Kehrwertbildung. Aus $a_{ij} \neq 0$ folgt nichts über die Invertierbarkeit.
- **Falle:** $(AB)^{-1} = B^{-1}A^{-1}$, nicht $A^{-1}B^{-1}$. Die Reihenfolge dreht sich wie beim Ausziehen von Schuhen und Socken.
- **Falle:** $A\mathbf{x} = \mathbf{b}$ löst man mit $A^{-1}\mathbf{b}$ nur, wenn $A^{-1}$ bekannt ist. Das Gauß-Verfahren ist meist billiger und numerisch stabiler.

## Selbsttest

> [!question]- Warum gibt es zu einer $2 \times 3$-Matrix keine Inverse?
> Eine Inverse müsste beide Gleichungen $AB = I$ und $BA = I$ erfüllen, und die Formate passen nicht zusammen. Für $A \in \mathbb{K}^{2 \times 3}$ wäre $BA = I_3$ nur mit $B \in \mathbb{K}^{3 \times 2}$ möglich, dann ist $AB$ aber eine $2 \times 2$-Matrix und $BA$ eine $3 \times 3$-Matrix.

> [!question]- Ist $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ invertierbar, und wie lautet die Inverse?
> Ja, $\det A = 1 \neq 0$. Die Inverse ist $\begin{pmatrix} 1 & -1 \\ 0 & 1 \end{pmatrix}$: Sie subtrahiert die erste Zeile von der zweiten und macht damit das Addieren rückgängig.

> [!question]- Folgt aus $\det A \neq 0$ die Invertierbarkeit auch über $\mathbb{Z}$?
> Nein. Die Formel enthält $\frac{1}{\det A}$, und dieser Kehrwert liegt im Allgemeinen nicht in $\mathbb{Z}$. Über einem Körper ist $\det A \neq 0$ äquivalent zur Invertierbarkeit, über $\mathbb{Z}$ nicht.

## Verknüpfungen

- Braucht: [[Matrix]], [[Determinante]]
- Führt zu: [[Isomorphismus]], [[Lineare Abbildung]]
- In Sisyphus: —

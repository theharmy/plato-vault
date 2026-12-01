---
title: "Transponierte"
aliases: ["transpose", "transponierte Matrix", "Transposition"]
tags: [math/linalg]
status: draft
source: "MafI1 VL15 (WS26/27), Def 5.27 / Satz 5.28"
sisyphus: "ws26/MafI1/Vorlesungen/VL15_inverse-matrix.pdf"
requires: ["[[Matrix]]"]
leads_to: ["[[Skalarprodukt]]", "[[Orthogonale Matrix]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL15 (WS26/27), Def 5.27 / Satz 5.28

# Transponierte

**In einem Satz.** Die Transponierte $A^{\mathsf{T}}$ vertauscht Zeilen und Spalten.

## Lesen & Schreiben

- Liest man: „$A$ transponiert“, „$A$ quer“, „Spiegelung an der Diagonalen“
- Symbole: $A^{\mathsf{T}}$ · $(A^{\mathsf{T}})_{ij} = a_{ji}$ · für $\mathbf{v} \in \mathbb{K}^n$ ist $\mathbf{v}^{\mathsf{T}}$ ein Zeilenvektor
- Format: aus $m \times n$ wird $n \times m$; die Diagonale bleibt stehen
- Englisch: transpose · Nicht verwechseln mit: [[Inverse Matrix]] — transponieren geht immer, invertieren nur bei $\det A \neq 0$

## Definition

> [!abstract] Transponierte — Def 5.27
> Sei $A = (a_{ij}) \in \mathbb{K}^{m \times n}$. Die **Transponierte** $A^{\mathsf{T}} \in \mathbb{K}^{n \times m}$ ist definiert durch
> $$ (A^{\mathsf{T}})_{ij} = a_{ji}, \qquad i = 1,\dots,n, \quad j = 1,\dots,m. $$
>
> Bestandteile:
> - Zeile $i$ von $A^{\mathsf{T}}$ ist Spalte $i$ von $A$; Spalte $j$ von $A^{\mathsf{T}}$ ist Zeile $j$ von $A$.
> - $(A^{\mathsf{T}})^{\mathsf{T}} = A$ und $(A+B)^{\mathsf{T}} = A^{\mathsf{T}} + B^{\mathsf{T}}$.
> - $(\lambda A)^{\mathsf{T}} = \lambda A^{\mathsf{T}}$ für $\lambda \in \mathbb{K}$.
> - $(AB)^{\mathsf{T}} = B^{\mathsf{T}} A^{\mathsf{T}}$; die Reihenfolge dreht sich (Satz 5.28).
> - Ist $A$ invertierbar, so ist $(A^{\mathsf{T}})^{-1} = (A^{-1})^{\mathsf{T}}$.
> - $A$ heißt **symmetrisch**, wenn $A^{\mathsf{T}} = A$; das geht nur bei quadratischem $A$ (Def 5.29).

## Bild

Transponieren klappt das Schema an der Hauptdiagonalen auf. Aus einer Tabelle, in der Zeilen die Datensätze sind, wird eine Tabelle, in der Spalten die Datensätze sind — derselbe Inhalt, andere Richtung. Für Abbildungen bedeutet das einen Wechsel der Perspektive: Aus einem Spaltenvektor wird eine Linearform, die einem Vektor eine Zahl zuordnet. Deshalb taucht die Transponierte überall dort auf, wo Skalarprodukte ins Spiel kommen.

## Beispiele

> [!example] Konkret
> $A = \begin{pmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{pmatrix} \in \mathbb{R}^{2 \times 3}$, also $A^{\mathsf{T}} = \begin{pmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{pmatrix} \in \mathbb{R}^{3 \times 2}$. Die erste Zeile von $A$ wird die erste Spalte von $A^{\mathsf{T}}$.

> [!example] Symmetrisch
> $S = \begin{pmatrix} 1 & 2 \\ 2 & 5 \end{pmatrix}$ erfüllt $S^{\mathsf{T}} = S$. Symmetrie heißt $a_{ij} = a_{ji}$ für alle $i,j$; die Einträge oberhalb und unterhalb der Diagonalen stimmen überein.

> [!example] Produktregel
> Mit $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ und $B = \begin{pmatrix} 1 & 0 \\ 3 & 1 \end{pmatrix}$ ist $AB = \begin{pmatrix} 7 & 2 \\ 3 & 1 \end{pmatrix}$, also $(AB)^{\mathsf{T}} = \begin{pmatrix} 7 & 3 \\ 2 & 1 \end{pmatrix}$. Andererseits ist $B^{\mathsf{T}}A^{\mathsf{T}} = \begin{pmatrix} 1 & 3 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix} = \begin{pmatrix} 7 & 3 \\ 2 & 1 \end{pmatrix}$.

> [!failure] Kein Beispiel
> $(AB)^{\mathsf{T}} = A^{\mathsf{T}}B^{\mathsf{T}}$ gilt im Allgemeinen nicht. Mit den Matrizen oben wäre $A^{\mathsf{T}}B^{\mathsf{T}} = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}\begin{pmatrix} 1 & 3 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 3 \\ 2 & 7 \end{pmatrix}$, was von $(AB)^{\mathsf{T}}$ verschieden ist. Die Reihenfolge muss sich drehen.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Transponierte berechnen — Zeilen und Spalten tauschen, dabei das neue Format notieren; eine $3 \times 2$-Matrix wird $2 \times 3$.
- **Aufgabentyp:** Symmetrie prüfen — $a_{ij}$ gegen $a_{ji}$ vergleichen; bei rechteckigen Matrizen ist die Frage sinnlos.
- **Falle:** Die Reihenfolge bei Produkten. $(AB)^{\mathsf{T}} = B^{\mathsf{T}}A^{\mathsf{T}}$; wer $A^{\mathsf{T}}B^{\mathsf{T}}$ schreibt, vertauscht die Faktoren.
- **Falle:** $\mathbf{v}^{\mathsf{T}}$ ist ein anderes Objekt als $\mathbf{v}$: Zeilenvektor statt Spaltenvektor. Das Format entscheidet, ob ein Produkt definiert ist.
- **Falle:** $\det(A^{\mathsf{T}}) = \det A$ und $\operatorname{rg}(A^{\mathsf{T}}) = \operatorname{rg} A$ — Transponieren ändert weder Determinante noch Rang. Es ist keine neue Information, nur eine andere Anordnung.
- **Falle:** Aus $A^{\mathsf{T}}A = I$ folgt nicht $AA^{\mathsf{T}} = I$, wenn $A$ rechteckig ist. Bei quadratischen Matrizen folgt es.

## Selbsttest

> [!question]- Welches Format hat $A^{\mathsf{T}}$ für $A \in \mathbb{R}^{4 \times 2}$?
> $A^{\mathsf{T}} \in \mathbb{R}^{2 \times 4}$: vier Spalten werden vier Zeilen, zwei Zeilen werden zwei Spalten. Die Anzahl der Einträge bleibt $8$.

> [!question]- Warum gilt $(AB)^{\mathsf{T}} = B^{\mathsf{T}}A^{\mathsf{T}}$?
> Der Eintrag $(AB)_{ij}$ ist $\sum_k a_{ik}b_{kj}$. In der Transponierten steht er an Stelle $(j,i)$, und dort summiert $B^{\mathsf{T}}A^{\mathsf{T}}$ über $k$ die Produkte $b_{kj}a_{ik}$ — dieselben Summanden in derselben Reihenfolge.

> [!question]- Ist $A^{\mathsf{T}}A$ immer symmetrisch?
> Ja, denn $(A^{\mathsf{T}}A)^{\mathsf{T}} = A^{\mathsf{T}}(A^{\mathsf{T}})^{\mathsf{T}} = A^{\mathsf{T}}A$. Das gilt für jedes Format, für das das Produkt definiert ist.

## Verknüpfungen

- Braucht: [[Matrix]]
- Führt zu: [[Skalarprodukt]], [[Orthogonale Matrix]]
- In Sisyphus: —

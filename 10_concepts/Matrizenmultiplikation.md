---
title: "Matrizenmultiplikation"
aliases: ["matrix multiplication", "Matrixprodukt", "Matrizenprodukt"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, 13-matrizenmultiplikation-deck.pdf"
sisyphus: ""
requires: ["[[Matrix]]", "[[Komposition]]"]
leads_to: ["[[Inverse Matrix]]", "[[Darstellungsmatrix]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, 13-matrizenmultiplikation-deck.pdf (in WS26 noch nicht gehalten)

# Matrizenmultiplikation

**In einem Satz.** Die Matrizenmultiplikation verknüpft Abbildungen: $(AB)\mathbf{v} = A(B\mathbf{v})$.

## Lesen & Schreiben

- Liest man: „$A$ mal $B$“, „$AB$“, „Zeile mal Spalte“
- Symbole: $A \in \mathbb{K}^{m \times n}$, $B \in \mathbb{K}^{n \times p}$, dann $AB \in \mathbb{K}^{m \times p}$ · $(AB)_{ij} = \sum_{k=1}^{n} a_{ik}b_{kj}$
- Englisch: matrix multiplication · Nicht verwechseln mit: [[Komposition]] — dieselbe Verknüpfung, aber die Reihenfolge dreht sich: $g \circ f$ entspricht $BA$, nicht $AB$

## Definition

> [!abstract] Matrizenmultiplikation — Def 5.6
> Seien $A = (a_{ik}) \in \mathbb{K}^{m \times n}$ und $B = (b_{kj}) \in \mathbb{K}^{n \times p}$. Das **Produkt** $AB \in \mathbb{K}^{m \times p}$ ist definiert durch
> $$ (AB)_{ij} = \sum_{k=1}^{n} a_{ik}b_{kj}, \qquad i = 1,\dots,m, \quad j = 1,\dots,p. $$
>
> Bestandteile:
> - Zeile $i$ von $A$ wird mit Spalte $j$ von $B$ multipliziert; die Summe steht an Stelle $(i,j)$.
> - Die innere Dimension muss passen: Spaltenzahl von $A$ gleich Zeilenzahl von $B$, sonst ist $AB$ nicht definiert.
> - Für $\mathbf{v} \in \mathbb{K}^p$ gilt $(AB)\mathbf{v} = A(B\mathbf{v})$; das kommutative Diagramm aus Satz 5.7 sagt, dass die rechte Matrix zuerst wirkt.
> - Das Produkt ist assoziativ und distributiv (M1)–(M3), im Allgemeinen aber nicht kommutativ. Mit der Einheitsmatrix gilt $I_m A = A = A I_n$.

## Bild

Zwei Maschinen hintereinander: $B$ verarbeitet den Vektor, $A$ verarbeitet das Ergebnis. Die mittlere Dimension ist die Zahl der Zwischenergebnisse und verschwindet aus dem Format. Deshalb ist die Multiplikation keine komponentenweise Rechnung, sondern das Aneinanderhängen von Abbildungen — und deshalb ist sie assoziativ, obwohl die Formel nach einer willkürlichen Summe aussieht.

$$ \mathbb{K}^p \xrightarrow{\ B\ } \mathbb{K}^n \xrightarrow{\ A\ } \mathbb{K}^m $$

## Beispiele

> [!example] Zwei mal zwei
> $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ und $B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Dann ist $AB = \begin{pmatrix} 0+2 & 1+0 \\ 0+4 & 3+0 \end{pmatrix} = \begin{pmatrix} 2 & 1 \\ 4 & 3 \end{pmatrix}$; $B$ vertauscht die Spalten von $A$.

> [!example] Reihenfolge zählt
> $D = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$ streckt die erste Achse, $R = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ dreht um $90^\circ$. Dann ist $DR = \begin{pmatrix} 0 & -2 \\ 1 & 0 \end{pmatrix}$, aber $RD = \begin{pmatrix} 0 & -1 \\ 2 & 0 \end{pmatrix}$. Erst strecken und dann drehen ist nicht dasselbe wie erst drehen und dann strecken.

> [!example] Produkt ist null ohne Nullfaktor
> Für $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ gilt $N^2 = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}$. Die Matrix ist nicht die Nullmatrix, ihr Quadrat schon. Matrizen sind also keine Zahlen: Aus $AB = 0$ folgt nicht $A = 0$ oder $B = 0$ (Satz 5.10).

> [!failure] Kein Beispiel
> Komponentenweises Multiplizieren ist nicht das Matrixprodukt. Für die beiden Matrizen oben ergäbe das $\begin{pmatrix} 0 & 2 \\ 3 & 0 \end{pmatrix}$, das Matrixprodukt ist aber $\begin{pmatrix} 2 & 1 \\ 4 & 3 \end{pmatrix}$. Wer „Eintrag mal Eintrag“ rechnet, verliert die Verträglichkeit mit der Komposition.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Produkt berechnen — zuerst beide Formate notieren, die innere Dimension prüfen, dann jede Zeile gegen jede Spalte summieren.
- **Aufgabentyp:** Komposition in eine Matrix übersetzen — Matrizen in der Reihenfolge der Abbildungen von rechts nach links multiplizieren.
- **Falle:** Die innere Dimension. $A \in \mathbb{K}^{2 \times 3}$ und $B \in \mathbb{K}^{2 \times 2}$ lassen sich nicht multiplizieren, auch wenn beide quadratisch aussehen.
- **Falle:** Reihenfolge. $AB$ und $BA$ sind verschiedene Matrizen, oft mit verschiedenen Formaten; nur Sonderfälle stimmen überein.
- **Falle:** Nullteiler. Aus $AB = 0$ folgt nichts über $A$ oder $B$; Kürzen ist nur mit invertierbaren Matrizen erlaubt.
- **Falle:** Transponieren. Es gilt $(AB)^{\mathsf{T}} = B^{\mathsf{T}}A^{\mathsf{T}}$, die Reihenfolge dreht sich — siehe [[Transponierte]].

## Selbsttest

> [!question]- Warum ist $AB$ nur bei passender innerer Dimension definiert?
> Jeder Eintrag $(AB)_{ij}$ ist die Summe über $k$ von $a_{ik}b_{kj}$. Der Index $k$ läuft über die Spalten von $A$ und zugleich über die Zeilen von $B$; beide Anzahlen müssen übereinstimmen.

> [!question]- Welche Matrix gehört zu $g \circ f$, wenn $A$ zu $f$ und $B$ zu $g$ gehört?
> Die Matrix $BA$. Zuerst wirkt $f$, also $A$, auf den Vektor, danach $g$, also $B$: $(BA)\mathbf{v} = B(A\mathbf{v}) = g(f(\mathbf{v}))$.

> [!question]- Gilt $(AB)^2 = A^2B^2$?
> Nur wenn $A$ und $B$ kommutieren. Allgemein ist $(AB)^2 = ABAB$, und ohne $BA = AB$ lässt sich das nicht zu $AABB$ umsortieren.

## Verknüpfungen

- Braucht: [[Matrix]], [[Komposition]]
- Führt zu: [[Inverse Matrix]], [[Darstellungsmatrix]], [[Transponierte]]
- In Sisyphus: —

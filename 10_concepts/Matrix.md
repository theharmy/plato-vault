---
title: "Matrix"
aliases: ["matrix", "Matrizen", "Koeffizientenmatrix"]
tags: [math/linalg]
status: draft
source: "MafI1 VL11a (WS26/27)"
sisyphus: "ws26/MafI1/Vorlesungen/VL11a_matrizen.pdf"
requires: ["[[Vektor]]", "[[Lineare Abbildung]]"]
leads_to: ["[[Matrizenmultiplikation]]", "[[Darstellungsmatrix]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL11a (WS26/27) (in WS26 noch nicht gehalten)

# Matrix

**In einem Satz.** Eine Matrix ist ein rechteckiges Schema von Skalaren, das eine lineare Abbildung beschreibt.

## Lesen & Schreiben

- Liest man: „$A$ ist eine $m \times n$-Matrix“, „$A$ hat $m$ Zeilen und $n$ Spalten“, „der Eintrag $a_{ij}$“
- Symbole: $A = (a_{ij}) \in \mathbb{K}^{m \times n}$ · $a_{ij}$ steht in Zeile $i$, Spalte $j$ · $A\mathbf{v}$ ist das Matrix-Vektor-Produkt
- $m \times n$ heißt Format; $m = n$ heißt quadratisch, sonst rechteckig
- Englisch: matrix · Nicht verwechseln mit: [[Lineare Abbildung]] — die Matrix ist ein Schema von Zahlen, die Abbildung eine Vorschrift zwischen Vektorräumen. Für Abbildungen $\mathbb{K}^n \to \mathbb{K}^m$ ist die Zuordnung kanonisch, für beliebige Vektorräume braucht sie Basen, siehe [[Darstellungsmatrix]]

## Definition

> [!abstract] Matrix — Def 4.41
> Sei $\mathbb{K}$ ein Körper und $m,n \in \mathbb{N}$. Eine **$m \times n$-Matrix** über $\mathbb{K}$ ist ein rechteckiges Schema
> $$ A = \begin{pmatrix} a_{11} & \cdots & a_{1n} \\ \vdots & & \vdots \\ a_{m1} & \cdots & a_{mn} \end{pmatrix}, \qquad a_{ij} \in \mathbb{K}. $$
>
> Bestandteile:
> - $m$ Zeilen, $n$ Spalten; $a_{ij}$ steht in Zeile $i$ und Spalte $j$. Die Einträge heißen Koeffizienten.
> - Die $j$-te Spalte ist ein Vektor in $\mathbb{K}^m$, die $i$-te Zeile ein Zeilenvektor in $\mathbb{K}^{1 \times n}$. Die Spalten sind die Bilder der Einheitsvektoren (Satz 4.45).
> - $A$ definiert die Abbildung $f_A \colon \mathbb{K}^n \to \mathbb{K}^m$ durch $f_A(\mathbf{v}) = A\mathbf{v}$ mit $(A\mathbf{v})_i = \sum_{j=1}^{n} a_{ij}v_j$.
> - $\mathbb{K}^{m \times n}$ ist mit komponentenweiser Addition und Skalarmultiplikation selbst ein Vektorraum der Dimension $mn$.

> [!info] Zwei Lesarten
> Als Schema ist eine Matrix ein Datensatz mit $mn$ Einträgen, den man addieren, skalieren und transponieren kann. Als Abbildung ist sie die lineare Vorschrift $\mathbf{v} \mapsto A\mathbf{v}$. Die zweite Lesart erklärt, warum die Multiplikation so definiert ist, wie sie definiert ist.

## Bild

Eine Matrix ist ein Rechenbrett: Der Vektor $\mathbf{v}$ sagt, wie stark jede Spalte zählt, und $A\mathbf{v}$ ist die gewichtete Summe dieser Spalten. Damit ist das Bild von $f_A$ genau der [[Spann]] der Spalten, und die Frage „welche Vektoren sind erreichbar?“ wird zu einer Frage über Spalten.

$$ A\mathbf{v} = v_1 \begin{pmatrix} a_{11} \\ \vdots \\ a_{m1} \end{pmatrix} + \dots + v_n \begin{pmatrix} a_{1n} \\ \vdots \\ a_{mn} \end{pmatrix} $$

## Beispiele

> [!example] Format und Einträge
> $A = \begin{pmatrix} 1 & 2 & 0 \\ -1 & 0 & 3 \end{pmatrix} \in \mathbb{R}^{2 \times 3}$. Es ist $a_{12} = 2$, $a_{21} = -1$ und $a_{23} = 3$. Zwei Zeilen, drei Spalten, sechs Einträge.

> [!example] Matrix-Vektor-Produkt
> Mit $A$ wie oben und $\mathbf{v} = (1,-1,2)^{\mathsf{T}}$ gilt $A\mathbf{v} = (1 - 2 + 0,\; -1 + 0 + 6)^{\mathsf{T}} = (-1,5)^{\mathsf{T}}$. Über die Spalten gelesen: $1\cdot(1,-1)^{\mathsf{T}} - 1\cdot(2,0)^{\mathsf{T}} + 2\cdot(0,3)^{\mathsf{T}} = (-1,5)^{\mathsf{T}}$.

> [!example] Matrix als Abbildung
> $R = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ beschreibt die Drehung um $90^\circ$ gegen den Uhrzeigersinn: $R(1,0)^{\mathsf{T}} = (0,1)^{\mathsf{T}}$ und $R(0,1)^{\mathsf{T}} = (-1,0)^{\mathsf{T}}$. Die Spalten sind die Bilder der Einheitsvektoren.

> [!failure] Kein Beispiel
> $\begin{pmatrix} 1 & 2 & 3 \end{pmatrix}$ ist eine $1 \times 3$-Matrix, aber keine Abbildung $\mathbb{R}^3 \to \mathbb{R}^3$. Das Format legt Definitions- und Zielraum fest: $1 \times 3$ heißt $\mathbb{R}^3 \to \mathbb{R}^1$. Wer nur die Zahlen sieht, vergleicht Abbildungen mit verschiedenen Definitionsbereichen.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Format bestimmen und $A\mathbf{v}$ berechnen — Zeilen von $A$ mit $\mathbf{v}$ multiplizieren; die Spaltenzahl von $A$ muss die Länge von $\mathbf{v}$ sein.
- **Aufgabentyp:** Spaltenraum ablesen — die Spalten von $A$ auf lineare Unabhängigkeit prüfen, um die Dimension des Bildes zu erhalten.
- **Falle:** $a_{ij}$ liest sich Zeile zuerst, Spalte danach. $a_{12}$ ist der Eintrag in Zeile 1, Spalte 2 — nicht umgekehrt.
- **Falle:** $A\mathbf{v}$ ist nur definiert, wenn die Spaltenzahl von $A$ zur Länge von $\mathbf{v}$ passt. $m \times n$ mal $n \times 1$ ergibt $m \times 1$.
- **Falle:** „Matrix“ und „lineare Abbildung“ sind nicht dasselbe Objekt. Die Zuordnung ist zwischen $\mathbb{K}^n$ und $\mathbb{K}^m$ kanonisch, für beliebige Räume gehören Basen dazu.
- **Falle:** $\mathbb{K}^{m \times n}$ hat Dimension $mn$, nicht $m+n$. Die Einträge sind frei wählbar.

## Selbsttest

> [!question]- Welches Format hat $A\mathbf{v}$ für $A \in \mathbb{R}^{2 \times 3}$ und $\mathbf{v} \in \mathbb{R}^3$?
> $A\mathbf{v} \in \mathbb{R}^{2 \times 1}$, also ein Spaltenvektor mit zwei Einträgen. Die innere Dimension $3$ kürzt sich, übrig bleibt die Zeilenzahl von $A$.

> [!question]- Warum ist das Bild von $f_A$ der Spann der Spalten?
> Weil $A\mathbf{v} = \sum_{j=1}^{n} v_j \mathbf{s}_j$ gilt, wobei $\mathbf{s}_j$ die $j$-te Spalte ist. Jeder Wert ist eine Linearkombination der Spalten, und jede Linearkombination entsteht durch passende Wahl von $\mathbf{v}$.

> [!question]- Ist jede Matrix eine lineare Abbildung?
> Jede Matrix definiert eine lineare Abbildung $\mathbf{v} \mapsto A\mathbf{v}$. Umgekehrt gehört zu jeder linearen Abbildung $\mathbb{K}^n \to \mathbb{K}^m$ genau eine Matrix (Satz 4.46). Zwischen beliebigen Vektorräumen braucht die Zuordnung Basen.

## Verknüpfungen

- Braucht: [[Vektor]], [[Lineare Abbildung]]
- Führt zu: [[Matrizenmultiplikation]], [[Darstellungsmatrix]], [[Transponierte]]
- In Sisyphus: —

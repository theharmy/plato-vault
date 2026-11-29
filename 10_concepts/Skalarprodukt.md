---
title: "Skalarprodukt"
aliases: ["dot product", "inner product", "inneres Produkt", "Standardskalarprodukt"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, MAFI_VL23_skalarprodukte.pdf"
sisyphus: ""
requires: ["[[Vektor]]", "[[Transponierte]]", "[[Summenzeichen]]"]
leads_to: ["[[Norm]]", "[[Orthogonalität]]", "[[Projektion]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, MAFI_VL23_skalarprodukte.pdf (in WS26 noch nicht gehalten)

# Skalarprodukt

**In einem Satz.** Das Skalarprodukt ordnet zwei Vektoren einen Skalar zu, der Längen und Winkel kodiert.

## Lesen & Schreiben

- Liest man: „Skalarprodukt von $\mathbf{v}$ und $\mathbf{w}$“, „$\mathbf{v}$ Punkt $\mathbf{w}$“, „inneres Produkt“
- Symbole: $\langle \mathbf{v},\mathbf{w}\rangle$ · $\mathbf{v}\cdot\mathbf{w}$ · $\mathbf{w}^{\mathsf{T}}\mathbf{v}$
- Englisch: dot product, inner product · Nicht verwechseln mit: [[Matrizenmultiplikation]] — dort entsteht eine Matrix, hier eine Zahl
- Das Ergebnis ist ein Skalar, kein Vektor

## Definition

> [!abstract] Skalarprodukt — Def 8.1
> Sei $V$ ein reeller Vektorraum. Ein Skalarprodukt in $V$ ist eine Abbildung
> $$
> \langle \cdot,\cdot\rangle \colon V \times V \to \mathbb{R}
> $$
> mit den folgenden Eigenschaften für alle $\mathbf{v},\mathbf{w},\mathbf{u} \in V$ und alle $\lambda \in \mathbb{R}$:
> - **(S1) Bilinearität:** Die Abbildungen $\mathbf{v} \mapsto \langle \mathbf{v},\mathbf{w}\rangle$ und $\mathbf{w} \mapsto \langle \mathbf{v},\mathbf{w}\rangle$ sind linear.
> - **(S2) Symmetrie:** $\langle \mathbf{v},\mathbf{w}\rangle = \langle \mathbf{w},\mathbf{v}\rangle$.
> - **(S3) Positive Definitheit:** $\langle \mathbf{v},\mathbf{v}\rangle \ge 0$, und $\langle \mathbf{v},\mathbf{v}\rangle = 0 \iff \mathbf{v} = \mathbf{0}$.
>
> Ein Skalarprodukt ist also eine positiv definite symmetrische Bilinearform. Das Paar $(V,\langle \cdot,\cdot\rangle)$ heißt **euklidischer Vektorraum** (Def 8.2).

> [!info] Varianten
> Im $\mathbb{C}^n$ steht im ersten Argument das komplex Konjugierte: $\langle \mathbf{v},\mathbf{w}\rangle = \sum_{i=1}^{n} \bar v_i w_i$. Dann ist das Produkt hermitesch, und der Raum heißt unitär. Diese Notiz behandelt den reellen Fall.

## Bild

Das Skalarprodukt misst, wie stark zwei Pfeile in dieselbe Richtung zeigen. Stehen sie senkrecht aufeinander, ist der Beitrag jeder Komponente null, und die Summe verschwindet. Bei parallelen Pfeilen addieren sich die Beiträge vollständig. Genau deshalb steckt in $\langle \mathbf{v},\mathbf{w}\rangle = \lVert \mathbf{v}\rVert\,\lVert \mathbf{w}\rVert\cos\theta$ sowohl die Länge als auch der Winkel.

## Beispiele

> [!example] Standard-Skalarprodukt
> Im $\mathbb{R}^n$ ist $\langle \mathbf{x},\mathbf{y}\rangle := \sum_{i=1}^{n} x_i y_i = \mathbf{y}^{\mathsf{T}}\mathbf{x}$. Für $\mathbf{x} = (1,2,3)$ und $\mathbf{y} = (-1,0,2)$ folgt
> $$
> \langle \mathbf{x},\mathbf{y}\rangle = -1 + 0 + 6 = 5.
> $$

> [!example] Gewichtetes Skalarprodukt
> Sei $M$ invertierbar. Dann ist $\langle \mathbf{x},\mathbf{y}\rangle := (M\mathbf{x})^{\mathsf{T}}(M\mathbf{y})$ ein Skalarprodukt auf $\mathbb{R}^n$. Mit $M = \operatorname{diag}(2,1)$, $\mathbf{x} = (1,2)$, $\mathbf{y} = (3,4)$ ergibt sich $\langle \mathbf{x},\mathbf{y}\rangle = (2,2)^{\mathsf{T}}(6,4) = 12+8 = 20$.

> [!example] Spur-Skalarprodukt
> Auf dem Raum $\mathbb{R}^{m\times n}$ ist $\langle A,B\rangle := \operatorname{tr}(A^{\mathsf{T}}B)$ ein Skalarprodukt. Für $A = B = I_n$ ist $\langle I_n,I_n\rangle = \operatorname{tr}(I_n) = n$.

> [!failure] Die Determinante ist kein Skalarprodukt
> Die Determinante ist auf $n$ Spalten multilinear; für $n>2$ ist sie keine Abbildung $V\times V\to\mathbb{R}$. Für $n=2$ ist $\det(\mathbf{x},\mathbf{y})$ zwar bilinear, aber alternierend: $\det(\mathbf{x},\mathbf{x}) = 0$ auch für $\mathbf{x} \neq \mathbf{0}$, also scheitert (S3). Zudem ist sie antisymmetrisch statt symmetrisch.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Nachweisen, dass eine Abbildung ein Skalarprodukt ist — (S1) bis (S3) einzeln prüfen, bei (S3) die Richtung „$\langle \mathbf{v},\mathbf{v}\rangle = 0 \Rightarrow \mathbf{v} = \mathbf{0}$“ nicht vergessen.
- **Falle:** $\langle \mathbf{v},\mathbf{w}\rangle = 0$ heißt **nicht**, dass einer der Vektoren $\mathbf{0}$ ist. Es heißt nur, dass sie senkrecht stehen.
- **Falle:** Aus $\langle \mathbf{v},\mathbf{v}\rangle = 0$ folgt $\mathbf{v} = \mathbf{0}$ — das ist die positive Definitheit und darf nicht mit der bloßen Nichtnegativität verwechselt werden.
- **Falle:** Bilinear heißt **linear in jedem Argument einzeln**, nicht linear im Paar. $\langle \mathbf{v},\mathbf{v}\rangle$ ist kein lineares Funktional von $\mathbf{v}$.

## Selbsttest

> [!question]- Warum ist $\langle \mathbf{v},\mathbf{v}\rangle \ge 0$?
> Das fordert (S3) direkt. Im Standardfall ist jeder Summand $v_i^2$ nichtnegativ, die Summe also auch.

> [!question]- Was misst $\langle \mathbf{v},\mathbf{w}\rangle$, wenn beide Vektoren die Länge 1 haben?
> Den Kosinus des Winkels zwischen ihnen. Wegen $\lVert \mathbf{v}\rVert = \lVert \mathbf{w}\rVert = 1$ bleibt $\langle \mathbf{v},\mathbf{w}\rangle = \cos\theta$.

> [!question]- Ist $\mathbf{w}^{\mathsf{T}}\mathbf{v}$ dasselbe wie $\langle \mathbf{v},\mathbf{w}\rangle$?
> Ja, für Spaltenvektoren: Das Matrixprodukt $1\times n$ mal $n\times 1$ ergibt eine $1\times 1$-Matrix, also denselben Skalar.

## Verknüpfungen

- Braucht: [[Vektor]], [[Transponierte]], [[Summenzeichen]]
- Führt zu: [[Norm]], [[Orthogonalität]], [[Projektion]], [[Orthonormalbasis]]
- In Sisyphus: —

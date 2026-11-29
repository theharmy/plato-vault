---
title: "Orthogonale Matrix"
aliases: ["orthogonal matrix", "orthonormale Matrix", "orthogonale Matrizen", "Orthogonalmatrix"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, MAFI_VL25_Orthogonale_Abbildungen.pdf"
sisyphus: ""
requires: ["[[Orthonormalbasis]]", "[[Transponierte]]", "[[Matrizenmultiplikation]]", "[[Determinante]]"]
leads_to: ["[[Basiswechsel]]", "[[Eigenwert]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, MAFI_VL25_Orthogonale_Abbildungen.pdf (in WS26 noch nicht gehalten)

# Orthogonale Matrix

**In einem Satz.** Eine orthogonale Matrix erhält Längen und Winkel; ihre Spalten bilden eine Orthonormalbasis.

## Lesen & Schreiben

- Liest man: „$A$ ist orthogonal“, „orthogonale Matrix“, „orthonormale Matrix“, „$A$ ist eine Isometrie“
- Symbole: $A^{\mathsf{T}}A = I_n$ · $A^{-1} = A^{\mathsf{T}}$ · $\det A = \pm 1$ · $O(n)$, $SO(n)$
- Englisch: orthogonal matrix · Nicht verwechseln mit: [[Orthonormalbasis]] — die Spalten einer orthogonalen Matrix bilden eine, die Matrix selbst ist aber kein Vektor
- „Orthogonal“ bezieht sich hier auf die Spalten, nicht auf die Einträge

## Definition

> [!abstract] Orthogonale Matrix — Korollar 8.22
> Eine quadratische Matrix $A \in \mathbb{R}^{n\times n}$ heißt **orthogonal**, wenn
> $$
> A^{\mathsf{T}}A = I_n.
> $$
> Bestandteile (äquivalente Bedingungen):
> - $A$ ist invertierbar und $A^{-1} = A^{\mathsf{T}}$
> - $AA^{\mathsf{T}} = I_n$
> - die Spalten von $A$ bilden eine Orthonormalbasis des $\mathbb{R}^n$, ebenso die Zeilen
> - die zugehörige lineare Abbildung ist orthogonal im Sinne von Def 8.19, erhält also das Skalarprodukt: $\langle A\mathbf{v},A\mathbf{w}\rangle = \langle \mathbf{v},\mathbf{w}\rangle$
> - damit bleiben Längen und Winkel erhalten: $\lVert A\mathbf{v}\rVert = \lVert \mathbf{v}\rVert$
> - aus $A^{\mathsf{T}}A = I_n$ folgt $(\det A)^2 = 1$, also $\det A = \pm 1$ (Satz 8.24)
>
> Die Menge $O(n) := \{A \in \mathbb{R}^{n\times n} \mid A^{\mathsf{T}}A = I_n\}$ ist die orthogonale Gruppe, $SO(n) := \{A \in O(n) \mid \det A = 1\}$ die spezielle orthogonale Gruppe (Def 8.25).

## Bild

Eine orthogonale Matrix bewegt den Raum starr: Sie dreht oder spiegelt, ohne zu dehnen, zu stauchen oder zu scheren. Längen und Winkel bleiben unverändert, nur die Lage ändert sich. Deshalb beschreiben orthogonale Matrizen genau die Bewegungen, die ein rechtwinkliges Koordinatensystem in ein anderes rechtwinkliges überführen.

## Beispiele

> [!example] Drehung
> $$
> R_\theta = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}
> $$
> erfüllt $R_\theta^{\mathsf{T}}R_\theta = I_2$ wegen $\cos^2\theta+\sin^2\theta = 1$. Es gilt $\det R_\theta = 1$, also $R_\theta \in SO(2)$.

> [!example] Spiegelung
> $A = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ ist orthogonal: $A^{\mathsf{T}}A = A^2 = I_2$. Hier ist $\det A = -1$, also $A \in O(2) \setminus SO(2)$.

> [!example] Permutation
> $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ vertauscht die Koordinaten. $P^{\mathsf{T}}P = I_2$, und $\det P = -1$.

> [!failure] Keine orthogonale Matrix
> $A = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$ hat orthogonale Spalten, ist aber nicht orthogonal: $A^{\mathsf{T}}A = \begin{pmatrix} 4 & 0 \\ 0 & 1 \end{pmatrix} \neq I_2$. Die Spalten sind nicht normiert.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Prüfen, ob $A$ orthogonal ist: $A^{\mathsf{T}}A$ ausrechnen und mit $I_n$ vergleichen, nicht die Einträge einzeln ansehen.
- **Falle:** „Orthogonale Spalten“ genügt nicht. Die Spalten müssen zusätzlich die Länge 1 haben, sonst ist $A^{\mathsf{T}}A$ diagonal, aber nicht $I_n$.
- **Falle:** $A^{\mathsf{T}}A = I_n$ ist nur für quadratische Matrizen gleichbedeutend mit $AA^{\mathsf{T}} = I_n$. Bei rechteckigen Matrizen gilt das nicht.
- **Falle:** $\det A = \pm 1$ ist notwendig, aber nicht hinreichend. Eine Matrix mit Determinante $1$ kann trotzdem scheren.
- **Falle:** $O(n)$ ist hier die Menge der orthogonalen Matrizen, nicht die Landau-Notation für Laufzeiten. Die beiden Schreibweisen haben nichts miteinander zu tun.

## Selbsttest

> [!question]- Warum erhält eine orthogonale Matrix Längen?
> $\lVert A\mathbf{v}\rVert^2 = \langle A\mathbf{v},A\mathbf{v}\rangle = \mathbf{v}^{\mathsf{T}}A^{\mathsf{T}}A\mathbf{v} = \mathbf{v}^{\mathsf{T}}\mathbf{v} = \lVert \mathbf{v}\rVert^2$. Die Wurzel liefert die Behauptung.

> [!question]- Kann eine orthogonale Matrix die Determinante $0$ haben?
> Nein. Aus $A^{\mathsf{T}}A = I_n$ folgt $\det A \neq 0$, genauer $\det A = \pm 1$. Eine orthogonale Matrix ist immer invertierbar.

> [!question]- Ist jede Matrix mit orthogonalen Spalten orthogonal?
> Nein, nur wenn die Spalten auch normiert sind. Sonst ist $A^{\mathsf{T}}A$ eine Diagonalmatrix mit Einträgen $\lVert \text{Spalte}\rVert^2$, nicht die Einheitsmatrix.

## Verknüpfungen

- Braucht: [[Orthonormalbasis]], [[Transponierte]], [[Matrizenmultiplikation]], [[Determinante]]
- Führt zu: [[Basiswechsel]], [[Eigenwert]]
- In Sisyphus: —

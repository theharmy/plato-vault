---
title: "Orthonormalbasis"
aliases: ["orthonormal basis", "ONB", "Orthonormalsystem", "ONS"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, MAFI_VL24_Orthogonale_Vektoren.pdf"
sisyphus: ""
requires: ["[[Basis]]", "[[Orthogonalität]]", "[[Norm]]"]
leads_to: ["[[Gram-Schmidt]]", "[[Projektion]]", "[[Orthogonale Matrix]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, MAFI_VL24_Orthogonale_Vektoren.pdf (in WS26 noch nicht gehalten)

# Orthonormalbasis

**In einem Satz.** Eine Orthonormalbasis ist eine Basis aus paarweise orthogonalen Vektoren der Länge 1.

## Lesen & Schreiben

- Liest man: „Orthonormalsystem“, „ONS“, „Orthonormalbasis“, „ONB“, „orthonormiert“
- Symbole: $(\mathbf{e}_1,\dots,\mathbf{e}_k)$ · $\langle \mathbf{e}_i,\mathbf{e}_j\rangle = \delta_{ij}$ · $\mathbf{v} = \sum_{i=1}^{n}\langle \mathbf{v},\mathbf{e}_i\rangle\mathbf{e}_i$
- Englisch: orthonormal system, orthonormal basis · Nicht verwechseln mit: [[Basis]] — jede ONB ist eine Basis, aber nicht jede Basis ist orthonormal
- „Orthonormal“ = orthogonal **und** normiert; $\delta_{ij}$ ist das Kronecker-Symbol

## Definition

> [!abstract] Orthonormalsystem und Orthonormalbasis — Def 8.13
> Ein Tupel $(\mathbf{e}_1,\dots,\mathbf{e}_k)$ von Vektoren eines euklidischen Vektorraums heißt **orthonormal** oder **Orthonormalsystem**, wenn
> $$
> \langle \mathbf{e}_i,\mathbf{e}_j\rangle = \delta_{ij} =
> \begin{cases}
> 1, & i = j,\\
> 0, & i \neq j.
> \end{cases}
> $$
> Bestandteile:
> - paarweise orthogonal: $\langle \mathbf{e}_i,\mathbf{e}_j\rangle = 0$ für $i \neq j$
> - normiert: $\lVert \mathbf{e}_i\rVert = 1$ für alle $i$
> - Ein Orthonormalsystem, das zugleich eine Basis von $V$ ist, heißt **Orthonormalbasis**.
> - Ein Orthonormalsystem ist linear unabhängig (Lemma 8.14).

> [!info] Entwicklungsformel
> Ist $(\mathbf{e}_1,\dots,\mathbf{e}_n)$ eine ONB von $V$, so gilt für jedes $\mathbf{v} \in V$
> $$
> \mathbf{v} = \sum_{i=1}^{n}\langle \mathbf{v},\mathbf{e}_i\rangle\,\mathbf{e}_i
> $$
> (Lemma 8.15). Die Koeffizienten sind also einzelne Skalarprodukte.

## Bild

Eine Orthonormalbasis ist das ideale Koordinatensystem: Achsen stehen rechtwinklig aufeinander, und jede Achse ist mit demselben Maßstab 1 versehen. Dadurch muss man Koordinaten nicht durch ein Gleichungssystem bestimmen — ein einziges Skalarprodukt pro Achse genügt. Die Koeffizienten sind die Projektionen auf die einzelnen Richtungen.

## Beispiele

> [!example] Standardbasis
> $(\mathbf{e}_1,\dots,\mathbf{e}_n)$ ist eine ONB des $\mathbb{R}^n$: $\langle \mathbf{e}_i,\mathbf{e}_j\rangle = \delta_{ij}$. Die Kantenvektoren eines Würfels mit Kantenlänge 1 im Ursprung sind genau dieses Tupel.

> [!example] Gedrehte Basis im $\mathbb{R}^2$
> $\mathbf{e}_1 = \frac{1}{\sqrt{2}}(1,1)$ und $\mathbf{e}_2 = \frac{1}{\sqrt{2}}(1,-1)$. Beide haben Länge 1, und $\langle \mathbf{e}_1,\mathbf{e}_2\rangle = \frac{1}{2}(1-1) = 0$.

> [!example] Im $\mathbb{R}^3$
> $\mathbf{e}_1 = \frac{1}{\sqrt{2}}(1,1,0)$, $\mathbf{e}_2 = \frac{1}{\sqrt{2}}(1,-1,0)$, $\mathbf{e}_3 = (0,0,1)$ sind paarweise orthogonal und normiert.

> [!failure] Keine Orthonormalbasis
> $\{(1,0),(0,2)\}$ ist eine orthogonale Basis des $\mathbb{R}^2$, aber **keine** ONB: Der zweite Vektor hat Länge 2. Orthogonal allein genügt nicht, die Normierung fehlt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Koordinaten bezüglich einer ONB berechnen: Für jedes $i$ das Skalarprodukt $\langle \mathbf{v},\mathbf{e}_i\rangle$ bilden, ohne Gleichungssystem.
- **Falle:** Ein Orthonormalsystem muss **keine** Basis sein — es muss den umgebenden Raum nicht aufspannen. Erst mit der Basiseigenschaft wird daraus eine ONB.
- **Falle:** Die Formel $\mathbf{v} = \sum_i \langle \mathbf{v},\mathbf{e}_i\rangle\mathbf{e}_i$ gilt nur für Orthonormalbasen. Bei einer gewöhnlichen Basis sind die Koeffizienten keine Skalarprodukte.
- **Falle:** Ein Tupel ist geordnet. $(\mathbf{e}_1,\mathbf{e}_2)$ und $(\mathbf{e}_2,\mathbf{e}_1)$ sind verschiedene Orthonormalsysteme.

## Selbsttest

> [!question]- Warum sind die Koordinaten in einer ONB gerade die Skalarprodukte?
> Bildet man auf beiden Seiten von $\mathbf{v} = \sum_j c_j\mathbf{e}_j$ das Skalarprodukt mit $\mathbf{e}_i$, bleibt wegen $\langle \mathbf{e}_j,\mathbf{e}_i\rangle = \delta_{ij}$ nur $c_i$ übrig.

> [!question]- Ist jede orthogonale Basis automatisch eine ONB?
> Nein. Die Vektoren müssen zusätzlich die Länge 1 haben. Sonst stimmen die Entwicklungsformel und die Norm nicht.

> [!question]- Warum ist ein ONS aus $n$ Vektoren im $\mathbb{R}^n$ automatisch eine ONB?
> Ein ONS ist linear unabhängig (Lemma 8.14). $n$ linear unabhängige Vektoren in einem $n$-dimensionalen Raum bilden eine Basis.

## Verknüpfungen

- Braucht: [[Basis]], [[Orthogonalität]], [[Norm]]
- Führt zu: [[Gram-Schmidt]], [[Projektion]], [[Orthogonale Matrix]]
- In Sisyphus: —

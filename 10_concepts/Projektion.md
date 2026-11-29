---
title: "Projektion"
aliases: ["projection", "orthogonale Projektion", "Orthogonalprojektion", "Projektion auf einen Unterraum"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, MAFI_VL24_Orthogonale_Vektoren.pdf"
sisyphus: ""
requires: ["[[Skalarprodukt]]", "[[Orthonormalbasis]]", "[[Untervektorraum]]"]
leads_to: ["[[Gram-Schmidt]]", "[[Orthogonale Matrix]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, MAFI_VL24_Orthogonale_Vektoren.pdf (in WS26 noch nicht gehalten)

# Projektion

**In einem Satz.** Die Projektion eines Vektors auf einen Unterraum ist der nächstgelegene Punkt dieses Unterraums.

## Lesen & Schreiben

- Liest man: „Projektion von $\mathbf{v}$ auf $U$“, „Orthogonalprojektion“, „$\pi_U$“
- Symbole: $\pi_U(\mathbf{v})$ · $\mathbf{v} - \pi_U(\mathbf{v})$ · $\langle \mathbf{v},\mathbf{e}_i\rangle\mathbf{e}_i$
- Englisch: projection, orthogonal projection · Nicht verwechseln mit: [[Gram-Schmidt]] — dort wird die Projektion wiederholt als Baustein benutzt
- Das Ergebnis liegt in $U$, der Rest senkrecht dazu

## Definition

> [!abstract] Orthogonalprojektion — Korollar 8.18
> Sei $U \subseteq V$ ein endlichdimensionaler Unterraum eines euklidischen Vektorraums mit Orthonormalbasis $(\mathbf{e}_1,\dots,\mathbf{e}_k)$. Die Abbildung
> $$
> \pi_U \colon V \to V, \qquad \pi_U(\mathbf{v}) := \sum_{i=1}^{k}\langle \mathbf{v},\mathbf{e}_i\rangle\,\mathbf{e}_i
> $$
> heißt **Orthogonalprojektion** auf $U$.
> Bestandteile:
> - $\pi_U(\mathbf{v}) \in U$
> - $\mathbf{v} - \pi_U(\mathbf{v}) \in U^\perp$, also $\langle \mathbf{v}-\pi_U(\mathbf{v}),\mathbf{u}\rangle = 0$ für alle $\mathbf{u} \in U$
> - $\pi_U \circ \pi_U = \pi_U$
> - **Bestapproximation:** $\lVert \mathbf{v}-\pi_U(\mathbf{v})\rVert \le \lVert \mathbf{v}-\mathbf{u}\rVert$ für alle $\mathbf{u} \in U$
> - Für eine Gerade $U = \operatorname{span}(\mathbf{w})$ mit $\mathbf{w} \neq \mathbf{0}$ gilt $\pi_U(\mathbf{v}) = \frac{\langle \mathbf{v},\mathbf{w}\rangle}{\langle \mathbf{w},\mathbf{w}\rangle}\,\mathbf{w}$.

> [!info] Matrixform
> Hat $Q$ die ONB als Spalten, so ist $P = QQ^{\mathsf T}$ die Matrix von $\pi_U$ (Satz 8.19). Sind die Spalten von $A$ nur linear unabhängig, lautet die Formel $P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$.

## Bild

Die Projektion ist der Schatten von $\mathbf{v}$ auf $U$, wenn das Licht senkrecht auf $U$ steht. Der Schatten ist der Punkt in $U$, der $\mathbf{v}$ am nächsten liegt; der verbleibende Rest steht senkrecht auf $U$. Damit zerlegt sich jeder Vektor eindeutig in einen Anteil in $U$ und einen Anteil in $U^\perp$.

## Beispiele

> [!example] Auf eine Achse
> $U = \operatorname{span}(\mathbf{e}_1)$ im $\mathbb{R}^2$, $\mathbf{v} = (1,2)$. Dann ist $\pi_U(\mathbf{v}) = \langle \mathbf{v},\mathbf{e}_1\rangle\mathbf{e}_1 = (1,0)$.

> [!example] Auf eine Gerade
> $U = \operatorname{span}((1,1))$, $\mathbf{v} = (1,2)$. Mit $\langle \mathbf{v},\mathbf{w}\rangle = 3$ und $\langle \mathbf{w},\mathbf{w}\rangle = 2$ folgt $\pi_U(\mathbf{v}) = \frac{3}{2}(1,1) = \left(\tfrac{3}{2},\tfrac{3}{2}\right)$.

> [!example] Auf eine Ebene
> $U = \operatorname{span}(\mathbf{e}_1,\mathbf{e}_2)$ im $\mathbb{R}^3$, $\mathbf{v} = (1,2,3)$. Dann ist $\pi_U(\mathbf{v}) = (1,2,0)$; der Rest $(0,0,3)$ steht senkrecht auf $U$.

> [!failure] Ohne Nenner
> $\pi_U(\mathbf{v}) = \langle \mathbf{v},\mathbf{w}\rangle\mathbf{w}$ ist falsch, sobald $\lVert \mathbf{w}\rVert \neq 1$. Für $\mathbf{v} = (1,2)$, $\mathbf{w} = (1,1)$ ergäbe das $(3,3)$ statt $\left(\tfrac{3}{2},\tfrac{3}{2}\right)$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Zerlegung $\mathbf{v} = \pi_U(\mathbf{v}) + \mathbf{r}$ mit $\mathbf{r} \in U^\perp$ berechnen und beide Anteile prüfen.
- **Falle:** Die Summenformel braucht eine **Orthonormalbasis** von $U$. Mit einer gewöhnlichen Basis ist sie falsch; dann braucht man die Nenner $\lVert \mathbf{v}_i\rVert^2$.
- **Falle:** Für eine Gerade muss durch $\langle \mathbf{w},\mathbf{w}\rangle$ geteilt werden, nicht durch $\lVert \mathbf{w}\rVert$. Nur bei normiertem $\mathbf{w}$ fallen beide zusammen.
- **Falle:** Die Projektion ist kein Element von $U^\perp$, sondern von $U$. Der Rest $\mathbf{v}-\pi_U(\mathbf{v})$ liegt in $U^\perp$; außerdem ist $\operatorname{im}\pi_U = U$ und $\ker\pi_U = U^\perp$.

## Selbsttest

> [!question]- Warum ist $\mathbf{v}-\pi_U(\mathbf{v})$ orthogonal zu $U$?
> Für jeden Basisvektor $\mathbf{e}_j$ gilt $\langle \mathbf{v}-\sum_i\langle \mathbf{v},\mathbf{e}_i\rangle\mathbf{e}_i,\mathbf{e}_j\rangle = \langle \mathbf{v},\mathbf{e}_j\rangle - \langle \mathbf{v},\mathbf{e}_j\rangle = 0$.

> [!question]- Was ist die Projektion von $\mathbf{v}$ auf den Nullraum $\{\mathbf{0}\}$?
> Der Nullvektor, denn der einzige Punkt in $\{\mathbf{0}\}$ ist $\mathbf{0}$. Der Rest ist $\mathbf{v}$ selbst.

> [!question]- Warum ist $\pi_U$ idempotent?
> Für $\mathbf{u} \in U$ ist $\pi_U(\mathbf{u}) = \mathbf{u}$, weil $\mathbf{u}$ bereits in $U$ liegt. Also gilt $\pi_U(\pi_U(\mathbf{v})) = \pi_U(\mathbf{v})$.

## Verknüpfungen

- Braucht: [[Skalarprodukt]], [[Orthonormalbasis]], [[Untervektorraum]]
- Führt zu: [[Gram-Schmidt]], [[Orthogonale Matrix]]
- In Sisyphus: —

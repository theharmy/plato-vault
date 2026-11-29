---
title: "Orthogonalität"
aliases: ["orthogonality", "orthogonal", "senkrecht"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, MAFI_VL24_Orthogonale_Vektoren.pdf"
sisyphus: ""
requires: ["[[Skalarprodukt]]", "[[Norm]]"]
leads_to: ["[[Orthonormalbasis]]", "[[Projektion]]", "[[Gram-Schmidt]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, MAFI_VL24_Orthogonale_Vektoren.pdf (in WS26 noch nicht gehalten)

# Orthogonalität

**In einem Satz.** Zwei Vektoren sind orthogonal, wenn ihr Skalarprodukt 0 ist.

## Lesen & Schreiben

- Liest man: „$\mathbf{v}$ orthogonal zu $\mathbf{w}$“, „$\mathbf{v}$ senkrecht auf $\mathbf{w}$“
- Symbole: $\mathbf{v} \perp \mathbf{w}$ · $\langle \mathbf{v},\mathbf{w}\rangle = 0$ · $X^\perp$
- Englisch: orthogonal, perpendicular · Nicht verwechseln mit: [[Lineare Unabhängigkeit]] — orthogonal ist eine metrische Aussage, linear unabhängig eine algebraische
- $X^\perp$ liest man „orthogonales Komplement von $X$“

## Definition

> [!abstract] Orthogonalität — Def 8.7 (VL24)
> Sei $V$ ein euklidischer Vektorraum. Zwei Vektoren $\mathbf{v},\mathbf{w} \in V$ heißen orthogonal, wenn
> $$
> \mathbf{v} \perp \mathbf{w} :\iff \langle \mathbf{v},\mathbf{w}\rangle = 0.
> $$
> Bestandteile:
> - Für $\mathbf{v},\mathbf{w} \neq \mathbf{0}$ gilt $\mathbf{v} \perp \mathbf{w} \iff \angle(\mathbf{v},\mathbf{w}) = \pi/2$.
> - Der Nullvektor ist zu jedem Vektor orthogonal.
> - Für eine Teilmenge $X \subseteq V$ ist $X^\perp := \{\mathbf{v} \in V \mid \forall \mathbf{x} \in X: \langle \mathbf{v},\mathbf{x}\rangle = 0\}$ das orthogonale Komplement (Def 8.10).
> - $X^\perp$ ist ein Untervektorraum (Satz 8.11); für einen Unterraum $U$ gilt $U \cap U^\perp = \{\mathbf{0}\}$ (Satz 8.12).

> [!info] Satz des Pythagoras
> Für orthogonale Vektoren gilt $\lVert \mathbf{v}+\mathbf{w}\rVert^2 = \lVert \mathbf{v}\rVert^2 + \lVert \mathbf{w}\rVert^2$ (Satz 8.8). Der gemischte Term $2\langle \mathbf{v},\mathbf{w}\rangle$ verschwindet.

## Bild

Orthogonal heißt „kein gemeinsamer Anteil in der Richtung“. Zerlegt man $\mathbf{w}$ in einen Anteil parallel zu $\mathbf{v}$ und einen senkrechten Rest, so verschwindet bei orthogonalen Vektoren der parallele Anteil. Im $\mathbb{R}^2$ ist das der rechte Winkel; im $\mathbb{R}^n$ gibt es kein Bild mehr, aber dieselbe Rechnung.

## Beispiele

> [!example] Ebene
> $(1,2)$ und $(2,-1)$: $\langle (1,2),(2,-1)\rangle = 2-2 = 0$. Die Steigungen $2$ und $-\frac{1}{2}$ sind negativ reziprok.

> [!example] Standardbasis
> Für $\mathbf{e}_i,\mathbf{e}_j$ mit $i \neq j$ ist $\langle \mathbf{e}_i,\mathbf{e}_j\rangle = 0$. Die Standardbasis ist paarweise orthogonal.

> [!example] Funktionen
> Auf $C^0([-1,1])$ mit $\langle f,g\rangle = \int_{-1}^{1} f(x)g(x)\,dx$ gilt für $f(x)=x$ und $g(x)=1$: $\int_{-1}^{1} x\,dx = 0$, also $f \perp g$.

> [!failure] Kein Gegenbeispiel
> $(1,0)$ und $(1,1)$ sind linear unabhängig, aber **nicht** orthogonal: $\langle (1,0),(1,1)\rangle = 1 \neq 0$. Linear unabhängige Vektoren müssen keinen rechten Winkel bilden.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Parameter bestimmen, sodass zwei Vektoren orthogonal sind: $\langle \mathbf{v},\mathbf{w}\rangle = 0$ als Gleichung in dem Parameter lösen.
- **Falle:** Der Nullvektor ist zu jedem Vektor orthogonal, weil $\langle \mathbf{0},\mathbf{w}\rangle = 0$. Für eine Orthonormalbasis werden deshalb nur Vektoren der Länge 1 zugelassen.
- **Falle:** Orthogonalität hängt vom gewählten Skalarprodukt ab. Mit einer anderen Bilinearform kann dasselbe Paar einen anderen Winkel haben.
- **Falle:** Im $\mathbb{R}^n$ gilt $\dim U + \dim U^\perp = n$; das orthogonale Komplement ist ein Unterraum, kein einzelner Vektor.

## Selbsttest

> [!question]- Sind zwei orthogonale Vektoren automatisch linear unabhängig?
> Nur wenn beide ungleich $\mathbf{0}$ sind. Aus $\lambda\mathbf{v}+\mu\mathbf{w} = \mathbf{0}$ folgt durch Skalarprodukt mit $\mathbf{v}$ die Gleichung $\lambda\lVert \mathbf{v}\rVert^2 = 0$, also $\lambda = 0$; analog $\mu = 0$.

> [!question]- Warum gilt der Satz des Pythagoras auch im $\mathbb{R}^n$?
> Ausmultiplizieren liefert $\lVert \mathbf{v}+\mathbf{w}\rVert^2 = \lVert \mathbf{v}\rVert^2 + 2\langle \mathbf{v},\mathbf{w}\rangle + \lVert \mathbf{w}\rVert^2$. Der gemischte Term ist null, wenn $\mathbf{v} \perp \mathbf{w}$.

> [!question]- Ist $\mathbf{0}$ orthogonal zu sich selbst?
> Ja, denn $\langle \mathbf{0},\mathbf{0}\rangle = 0$. Deshalb verlangt eine Orthonormalbasis zusätzlich Länge 1, was $\mathbf{0}$ ausschließt.

## Verknüpfungen

- Braucht: [[Skalarprodukt]], [[Norm]]
- Führt zu: [[Orthonormalbasis]], [[Projektion]], [[Gram-Schmidt]]
- In Sisyphus: —

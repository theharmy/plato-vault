---
title: Vektor
aliases: ["vector", "Vektoren", "Spaltenvektor", "Zeilenvektor"]
tags: [math/linalg]
status: draft
source: "MafI1 VL04, Def 2.12 / VL06, Def 2.18"
sisyphus: "ws26/MafI1/Vorlesungen/04_reelle Vektorräume.md"
requires: ["[[Körper]]", "[[Tupel]]"]
leads_to: ["[[Vektorraum]]", "[[Linearkombination]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL04, Def 2.12 · VL06, Def 2.18

# Vektor

**In einem Satz.** Ein Vektor ist ein Element eines Vektorraums.

## Lesen & Schreiben

- Liest man: „Vektor $v$“, „der Vektor $\mathbf{v}$“, „der Nullvektor“
- Symbole: $\mathbf{v}$ · $\vec{v}$ · $v = (v_1,\dots,v_n)$ · $\mathbf{v} \in \mathbb{R}^n$ · $\mathbf{v} \in V$
- Spaltenvektor $\mathbf{v} = \begin{pmatrix} v_1 \\ \vdots \\ v_n \end{pmatrix}$, Zeilenvektor $\mathbf{v}^{\mathsf{T}} = (v_1,\dots,v_n)$
- Englisch: vector · Nicht verwechseln mit: [[Tupel]] (jedes Tupel ist ein Vektor in $\mathbb{R}^n$, aber nicht jeder Vektor ist ein Tupel)

## Definition

> [!abstract] Vektor — Def 2.12 (V1)–(V8)
> Sei $(\mathbb{K}, +, \cdot)$ ein Körper. Ein Tripel $(V, +, \cdot)$ mit nicht-leerer Menge $V$ und zwei Abbildungen
> $$ + \colon V \times V \to V, \qquad \cdot \colon \mathbb{K} \times V \to V $$
> heißt $\mathbb{K}$-Vektorraum, wenn die acht Axiome (V1)–(V8) gelten.
>
> Ein **Vektor** ist ein Element $\mathbf{v} \in V$. Ein **Skalar** ist ein Element $\lambda \in \mathbb{K}$.
>
> In MafI1 ist $\mathbb{K} = \mathbb{R}$ („reeller Vektorraum“); VL05 erweitert auf $\mathbb{K} = \mathbb{C}$.

> [!info] Die drei Gesichter
> Die Vorlesung führt zwei konkrete Modelle ein:
> - $n$-Tupel: $\mathbb{R}^n$ mit komponentenweiser Addition (Def 2.1) und skalarer Multiplikation (Def 2.2).
> - Reellwertige Funktionen: $M = \{f \colon [-1,1] \to \mathbb{R}\}$ mit $(f+g)(x) := f(x)+g(x)$ (Def 2.6) und $(\lambda f)(x) := \lambda f(x)$ (Def 2.7).
>
> Das dritte Gesicht — der Pfeil aus der Schule — ist kein eigenes Axiomensystem, sondern die Anschauung hinter $\mathbb{R}^2$ und $\mathbb{R}^3$.

## Bild

Ein Vektor ist keine Sorte Ding, sondern eine **Rolle**: alles, was man addieren und mit Skalaren multiplizieren kann, darf sie spielen. Ein Zahlentripel, eine Parabel, ein Pfeil und ein Polynom sind strukturell dasselbe — deshalb funktioniert ein Beweis über Vektorräume gleichzeitig für alle vier.

| Gesicht | Objekt | Addition | Skalar |
|---|---|---|---|
| Tupel | $(1,2,3) \in \mathbb{R}^3$ | komponentenweise | $\lambda(x,y,z) = (\lambda x,\lambda y,\lambda z)$ |
| Pfeil | Verschiebung in der Ebene | Hintereinanderhängen | strecken / stauchen |
| Funktion | $f(x) = x^2$ auf $[-1,1]$ | Funktionswerte addieren | Funktionswerte skalieren |

## Beispiele

> [!example] Tupel
> $\mathbf{v} = (1,2,3) \in \mathbb{R}^3$, $\mathbf{w} = (-1,0,2)$. Dann $\mathbf{v}+\mathbf{w} = (0,2,5)$ und $2\mathbf{v} = (2,4,6)$.

> [!example] Funktion
> $f(x) = x^2$ und $g(x) = 2x$ sind Vektoren in $M = \{f \colon [-1,1] \to \mathbb{R}\}$. Es gilt $(f+g)(x) = x^2 + 2x$ und $(3f)(x) = 3x^2$.

> [!example] Pfeil
> Der Pfeil von $(0,0)$ nach $(2,1)$ ist der Vektor $(2,1)$. Der Pfeil von $(1,1)$ nach $(3,2)$ ist **derselbe** Vektor — nur eine andere Platzierung.

> [!failure] Kein Beispiel
> Ein **Punkt** ist kein Vektor. Punkte haben keinen Ursprung, Vektoren sind Verschiebungen. Erst der Ortsvektor macht aus einem Punkt einen Vektor — und dann hängt das Ergebnis von der Wahl des Ursprungs ab.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Ist $V$ mit diesen Verknüpfungen ein Vektorraum?“ — Axiome (V1)–(V8) durchgehen, meist scheitert Abgeschlossenheit oder (V6) $1\mathbf{v} = \mathbf{v}$.
- **Falle:** Zeilen- und Spaltenvektor sind **nicht** dasselbe Objekt. $\mathbf{v} \neq \mathbf{v}^{\mathsf{T}}$, auch wenn beide dieselben Zahlen enthalten. Bei Matrixprodukten entscheidet das über die Dimension.
- **Falle:** $\mathbf{0}$ (Nullvektor) und $0$ (Null im Körper) sind verschiedene Objekte, auch wenn beide als „0“ gelesen werden.
- **Falle:** „Vektor = Pfeil“ trägt nur bis $\mathbb{R}^3$. Für Funktionen und Polynome gibt es kein Bild, aber dieselbe Algebra.
- **Falle:** $\mathbb{R}^2$ und $\mathbb{C}$ sind als $\mathbb{R}$-Vektorräume isomorph. Als $\mathbb{C}$-Vektorraum ist $\mathbb{C}$ aber eindimensional — und $\mathbb{R}^2$ ist gar keiner. Wer den Körper nicht mitdenkt, vergleicht zwei verschiedene Strukturen.

## Selbsttest

> [!question]- Ist $f(x) = x^2$ ein Vektor? In welchem Raum?
> Ja, in $M = \{f \colon [-1,1] \to \mathbb{R}\}$ mit punktweiser Addition und Skalarmultiplikation. „Vektor“ ist keine Aussage über das Objekt, sondern über die Struktur, in der es liegt.

> [!question]- Warum ist $(1,2) \neq (1,2)^{\mathsf{T}}$?
> Der eine ist ein Zeilenvektor ($1 \times 2$), der andere ein Spaltenvektor ($2 \times 1$). Sie sind über die Transposition verbunden, aber nicht identisch — Matrixprodukte behandeln sie unterschiedlich.

> [!question]- Was ist der Unterschied zwischen einem Punkt und einem Vektor?
> Ein Punkt ist ein Ort, ein Vektor eine Verschiebung. Der Differenzvektor $Q - P$ ist unabhängig vom Ursprung, der Ortsvektor $\overrightarrow{OP}$ nicht.

## Verknüpfungen

- Braucht: [[Körper]], [[Tupel]]
- Führt zu: [[Vektorraum]], [[Linearkombination]], [[Lineare Unabhängigkeit]]
- Brücke: [[Körper zu Vektorraum]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/04_reelle Vektorräume.md`

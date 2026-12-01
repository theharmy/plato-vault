---
title: "Homogenes System"
aliases: ["homogeneous system", "homogenes LGS", "homogenes Gleichungssystem"]
tags: [math/linalg]
status: draft
source: "MafI1 VL19 (WS25)"
sisyphus: "ws26/MafI1/Vorlesungen/WS25/VL19_Lineare-Gleichungssysteme.pdf"
requires: ["[[Lineares Gleichungssystem]]", "[[Kern]]", "[[Untervektorraum]]"]
leads_to: ["[[Lösungsmenge]]", "[[Gauß-Verfahren]]", "[[Rang]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL19 (WS25) (in WS26 noch nicht gehalten)

# Homogenes System

**In einem Satz.** Ein homogenes System hat die rechte Seite 0, und seine Lösungsmenge ist ein Untervektorraum.

## Lesen & Schreiben

- Liest man: „homogenes System“, „homogenes LGS“, „$A\mathbf{x}=\mathbf{0}$“, „Kern von $A$“
- Symbole: $\mathbf{b}=\mathbf{0}$ · $\operatorname{Lös}(A,\mathbf{0})=\ker A$ · $\dim\ker A=n-\operatorname{rg}A$
- Englisch: homogeneous system · Synonyme: homogenes Gleichungssystem, homogenes LGS
- Nicht verwechseln mit: einem **inhomogenen** System ($\mathbf{b}\neq\mathbf{0}$) — dort ist die Lösungsmenge im Allgemeinen kein Unterraum

## Definition

> [!abstract] Homogenes System — Def 7.1
> Ein lineares Gleichungssystem $A\mathbf{x}=\mathbf{b}$ heißt **homogen**, wenn $\mathbf{b}=\mathbf{0}$ gilt. Seine Lösungsmenge ist
> $$
> \operatorname{Lös}(A,\mathbf{0})=\ker A=\{\mathbf{x}\in\mathbb{K}^n \mid A\mathbf{x}=\mathbf{0}\}.
> $$
> Sie ist ein Untervektorraum von $\mathbb{K}^n$: Es gilt $A\mathbf{0}=\mathbf{0}$, und aus $A\mathbf{x}=\mathbf{0}$, $A\mathbf{y}=\mathbf{0}$ folgt
> $$
> A(\mathbf{x}+\mathbf{y})=\mathbf{0},\qquad A(\lambda\mathbf{x})=\lambda A\mathbf{x}=\mathbf{0}.
> $$
>
> Bestandteile:
> - **Triviale Lösung:** $\mathbf{0}$ ist immer Lösung; ein homogenes System ist nie unlösbar.
> - **Dimension:** Hat $A$ die Spaltenzahl $n$ und den Rang $r$, so hat eine Basis von $\ker A$ genau $n-r$ Elemente (Korollar 7.6), also $\dim\ker A=n-r$.
> - **Nichttriviale Lösung:** Es gibt eine Lösung $\mathbf{x}\neq\mathbf{0}$ genau dann, wenn $r<n$. Für quadratisches $A$ ist das äquivalent zu $\det A=0$.
> - **Inhomogener Fall:** Ist $\mathbf{x}_0$ eine Lösung von $A\mathbf{x}=\mathbf{b}$, so gilt $\operatorname{Lös}(A,\mathbf{b})=\mathbf{x}_0+\ker A$ (Satz 7.5).

## Bild

Das homogene System beschreibt die **blinden Richtungen** der Matrix: alle Verschiebungen, die das Ergebnis nicht ändern. Der Kern misst, wie viele Spalten von $A$ redundant sind — jede freie Variable liefert einen Basisvektor des Kerns. Im inhomogenen Fall ist die Lösungsmenge dieser Richtungsraum, verschoben an einen Punkt $\mathbf{x}_0$; das homogene System ist damit der „Nullpunkt“ der affinen Lösung.

## Beispiele

> [!example] Eine Gerade im $\mathbb{R}^3$
> $$
> \begin{aligned}
> x+y+z &= 0,\\
> x-y &= 0.
> \end{aligned}
> $$
> Aus $x=y$ und $z=-x- y=-2x$ folgt
> $$
> \operatorname{Lös}(A,\mathbf{0})=\{t(1,1,-2) \mid t\in\mathbb{R}\}=\operatorname{span}\{(1,1,-2)\}.
> $$
> Der Rang ist $2$, also $\dim\ker A=3-2=1$.

> [!example] Eine Ebene im $\mathbb{R}^3$
> Die eine Gleichung $x+y+z=0$ hat Rang $1$, also $\dim\ker A=2$. Eine Basis ist $((-1,1,0),(-1,0,1))$; beide Vektoren erfüllen die Gleichung und sind nicht Vielfache voneinander.

> [!example] Singuläre $2\times2$-Matrix
> Für $A=\begin{pmatrix}1&2\\2&4\end{pmatrix}$ ist $\operatorname{rg}A=1$ und $\det A=0$. Der Kern ist
> $$
> \ker A=\left\{t\begin{pmatrix}2\\-1\end{pmatrix} \;\middle|\; t\in\mathbb{R}\right\},
> $$
> denn $1\cdot2+2\cdot(-1)=0$ und $2\cdot2+4\cdot(-1)=0$.

> [!failure] Nullvektor als Eindeutigkeitsbeweis
> Aus $\mathbf{0}\in\operatorname{Lös}(A,\mathbf{0})$ folgt nicht, dass die Lösung eindeutig ist. $x+y=0$ hat die Nulllösung und zusätzlich die ganze Gerade $\{t(1,-1) \mid t\in\mathbb{R}\}$; die Null ist immer dabei, aber nicht immer allein.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** eine Basis von $\ker A$ bestimmen — Gauß-Verfahren, freie Variablen als Parameter, Basisvektoren ablesen.
- **Aufgabentyp:** $\dim\ker A$ über den Rang berechnen, ohne die Basis anzugeben.
- **Aufgabentyp:** ein inhomogenes System über $\mathbf{x}_0+\ker A$ lösen: eine Partikulärlösung plus Kernbasis.
- **Falle:** „Homogen heißt eindeutig lösbar“ verwechseln. Homogen heißt nur, dass $\mathbf{0}$ eine Lösung ist.
- **Falle:** Die Bedingung $r<n$ mit „mehr Unbekannte als Gleichungen“ verwechseln. Entscheidend ist der Rang, nicht die Zeilenzahl.
- **Falle:** $\det A=0$ als Kriterium auf nichtquadratische Matrizen anwenden; die Determinante existiert dort nicht.
- **Falle:** Den Kern im falschen Raum suchen. $\ker A\subseteq\mathbb{K}^n$ liegt im Definitionsbereich, nicht im $\mathbb{K}^m$ der rechten Seiten.
- **Falle:** Bei einem homogenen System eine Partikulärlösung suchen, die nicht $\mathbf{0}$ ist. $\mathbf{0}$ ist immer die naheliegende Wahl.

## Selbsttest

> [!question]- Warum ist $\operatorname{Lös}(A,\mathbf{0})$ ein Untervektorraum?
> Weil $\mathbf{0}$ enthalten ist und die Menge unter Addition und Skalarmultiplikation abgeschlossen ist: Aus $A\mathbf{x}=A\mathbf{y}=\mathbf{0}$ folgt $A(\mathbf{x}+\mathbf{y})=\mathbf{0}$ und $A(\lambda\mathbf{x})=\lambda\mathbf{0}=\mathbf{0}$.

> [!question]- Wann hat ein homogenes System eine nichttriviale Lösung?
> Genau dann, wenn $\operatorname{rg}A<n$ gilt, also mindestens eine freie Variable existiert. Bei quadratischem $A$ ist das äquivalent zu $\det A=0$.

> [!question]- Wie hängen homogene und inhomogene Lösungsmenge zusammen?
> Ist $\mathbf{x}_0$ eine Lösung von $A\mathbf{x}=\mathbf{b}$, so ist $\operatorname{Lös}(A,\mathbf{b})=\mathbf{x}_0+\ker A$. Die inhomogene Lösung ist also eine verschobene Kopie der homogenen.

## Verknüpfungen

- Braucht: [[Lineares Gleichungssystem]], [[Kern]], [[Untervektorraum]]
- Führt zu: [[Lösungsmenge]], [[Gauß-Verfahren]], [[Rang]]
- Karte: [[Lineare Algebra]]
- In Sisyphus: noch nichts

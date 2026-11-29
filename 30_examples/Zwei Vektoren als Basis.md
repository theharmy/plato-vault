---
title: Zwei Vektoren als Basis?
aliases: ["Ist das eine Basis", "Basis im R2 prüfen", "linear unabhängig prüfen"]
tags: [math/linalg]
status: draft
source: "MafI1 VL06 (Untervektorräume) / Bosch, Kap. 2 — Basis folgt in MafI1 nach VL06"
sisyphus: ""
requires: ["[[Basis]]", "[[Lineare Unabhängigkeit]]", "[[Spann]]"]
leads_to: ["[[Determinante]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL06 · Bosch, Kap. 2 — Basis folgt in MafI1 nach VL06

# Zwei Vektoren als Basis?

**Frage.** Ist $B = \{(1,0),\,(2,0)\}$ eine Basis von $\mathbb{R}^2$?

## Was zu zeigen ist

Eine [[Basis]] ist ein [[Lineare Unabhängigkeit|linear unabhängiges]] [[Erzeugendensystem]]. Zwei Bedingungen, beide nötig:

1. $\operatorname{span}(B) = \mathbb{R}^2$,
2. $\lambda(1,0) + \mu(2,0) = (0,0)$ nur mit $\lambda = \mu = 0$.

## Lösung

> [!example]- Schritt 1 — Linear unabhängig?
> Ansatz:
> $$
> \lambda(1,0) + \mu(2,0) = (\lambda + 2\mu,\ 0) \stackrel{!}{=} (0,0).
> $$
> Das ist **eine** Gleichung, nicht zwei: $\lambda + 2\mu = 0$. Wähle $\mu = 1$, dann $\lambda = -2$. Also
> $$
> -2(1,0) + 1(2,0) = (0,0)
> $$
> mit einem Koeffizienten $\neq 0$. Damit sind die Vektoren linear **abhängig** — und $B$ ist keine Basis. Schritt 2 ist nicht mehr nötig.

> [!example]- Schritt 2 — Was spannen sie stattdessen auf?
> Jede Linearkombination hat die Form $(\lambda + 2\mu,\, 0)$, also
> $$
> \operatorname{span}(B) = \{(t,0) \mid t \in \mathbb{R}\} = \text{x-Achse} \neq \mathbb{R}^2.
> $$
> Beide Bedingungen scheitern — aus demselben Grund: die Vektoren zeigen in dieselbe Richtung.

## Variante

Ersetze $(2,0)$ durch $(1,1)$: $B' = \{(1,0),(1,1)\}$.

$$
\det \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} = 1 \neq 0
\quad\Longrightarrow\quad B' \text{ ist eine Basis.}
$$

Koordinaten von $(a,b)$ bezüglich $B'$: aus $(a,b) = x(1,0) + y(1,1) = (x+y,\,y)$ folgt $y = b$ und $x = a - b$. Also

$$
(a,b) = (a-b)\cdot(1,0) + b\cdot(1,1).
$$

## Rechenkontrolle

```python
import sympy as sp

A = sp.Matrix([[1, 2], [0, 0]])   # Spalten sind die Vektoren
A.det(), A.rank()                 # (0, 1)  -> abhängig, Rang 1

B = sp.Matrix([[1, 1], [0, 1]])
B.det(), B.rank()                 # (1, 2)  -> Basis
```

## Was man daraus mitnimmt

- **Abhängigkeit schlägt alles.** Ein einziger nichttrivialer Koeffizientenvektor genügt, um „keine Basis“ zu zeigen — man muss das Erzeugendensystem dann nicht mehr prüfen.
- **Zwei Vektoren in $\mathbb{R}^2$:** Basis $\iff$ Determinante $\neq 0$ $\iff$ nicht parallel. Bei $n$ Vektoren in $\mathbb{R}^n$ ersetzt die Determinante die Rechnung; bei anderer Anzahl braucht man den [[Rang]].
- **Gleiche Richtung ist der Normalfall des Scheiterns.** Wer zwei Vektoren aufschreibt, die Vielfache voneinander sind, hat eine Gerade, keinen Raum.
- **Die Koordinatenformel ist der eigentliche Gewinn.** „Ist das eine Basis?“ ist nur die Vorfrage zu „wie schreibe ich einen Vektor darin?“.

## Verknüpfungen

- Braucht: [[Basis]], [[Lineare Unabhängigkeit]], [[Spann]]
- Führt zu: [[Determinante]], [[Koordinaten bezüglich einer Basis]], [[Rang]]

---
title: "Umkehrabbildung"
aliases: ["inverse function", "Umkehrfunktion", "inverse Abbildung"]
tags: [math/discrete]
status: draft
source: "MafI1 VL02"
sisyphus: "ws26/MafI1/Vorlesungen/02_Abbildungen.md"
requires: ["[[Bijektiv]]", "[[Komposition]]"]
leads_to: ["[[Mächtigkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL02

# Umkehrabbildung

**In einem Satz.** Die Umkehrabbildung $f^{-1}$ existiert genau dann, wenn $f$ bijektiv ist.

## Lesen & Schreiben

- Liest man: „$f$ hoch minus eins“, „die Umkehrung von $f$“, „$f$ rückwärts“
- Symbole: $f^{-1} \colon Y \to X$ mit $f^{-1}(y) = x \iff f(x) = y$
- Gleichungen: $f^{-1} \circ f = Id_X$ und $f \circ f^{-1} = Id_Y$
- Englisch: inverse function · Nicht verwechseln mit: $1/f$ (Kehrwert) und mit dem Urbild $f^{-1}(B)$ einer Menge

## Definition

> [!abstract] Umkehrabbildung
> Sei $f \colon X \to Y$ bijektiv. Dann heißt die Abbildung
> $$ f^{-1} \colon Y \to X, \qquad f^{-1}(y) = x \iff f(x) = y, $$
> die **Umkehrabbildung** von $f$.
>
> Bestandteile:
> - Definitionsmenge und Zielmenge tauschen: $f^{-1}$ geht von $Y$ nach $X$.
> - Surjektivität von $f$ garantiert, dass jedes $y$ ein Urbild hat; Injektivität garantiert, dass es nur eines gibt. Zusammen ist $f^{-1}$ wohldefiniert.
> - $f^{-1}$ ist selbst bijektiv, und es gilt $(f^{-1})^{-1} = f$.

> [!info] Existenz
> Die Umkehrung existiert genau dann, wenn $f$ bijektiv ist. Fehlt Surjektivität, hat ein $y$ kein Urbild; fehlt Injektivität, hat ein $y$ mehrere — in beiden Fällen entsteht keine Abbildung $Y \to X$.

## Bild

Die Umkehrabbildung ist der Rückwärtsgang: Jeder Pfeil wird umgedreht. Das funktioniert nur, wenn vorher jeder Zielpunkt genau einen Vorgänger hatte — sonst zeigt ein umgedrehter Pfeil ins Leere oder spaltet sich. Grafisch entsteht der Graph von $f^{-1}$ durch Spiegelung des Graphen von $f$ an der Geraden $y = x$.

| $f$ | $f^{-1}$ | Probe |
|---|---|---|
| $2x+1$ | $(y-1)/2$ | $2 \cdot \frac{y-1}{2} + 1 = y$ |
| $x^3$ | $\sqrt[3]{y}$ | $(\sqrt[3]{y})^3 = y$ |
| $e^x$ auf $\mathbb{R} \to (0,\infty)$ | $\ln(y)$ | $e^{\ln y} = y$ für $y > 0$ |

## Beispiele

> [!example] Affine Funktion
> $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = 2x+1$. Auflösen von $y = 2x+1$ nach $x$ ergibt $x = (y-1)/2$. Also ist $f^{-1}(y) = (y-1)/2$. Probe: $f(f^{-1}(y)) = y$ und $f^{-1}(f(x)) = x$.

> [!example] Exponentialfunktion
> $f \colon \mathbb{R} \to (0,\infty)$, $f(x) = e^x$, ist bijektiv. Die Umkehrung ist $f^{-1} \colon (0,\infty) \to \mathbb{R}$, $y \mapsto \ln(y)$. Auf $\mathbb{R} \to \mathbb{R}$ wäre $e^x$ nicht surjektiv und hätte keine Umkehrung.

> [!example] Endliche Menge
> $f \colon \{1,2,3\} \to \{a,b,c\}$ mit $1 \mapsto b$, $2 \mapsto c$, $3 \mapsto a$. Dann ist $f^{-1}(a) = 3$, $f^{-1}(b) = 1$, $f^{-1}(c) = 2$: dieselben Paare, Pfeilrichtung umgedreht.

> [!failure] Kein Beispiel
> $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^2$, besitzt keine Umkehrabbildung: $f$ ist weder injektiv noch surjektiv, und $f^{-1}(4)$ wäre nicht eindeutig. Die Schreibweise $f^{-1}(4) = 2$ ist falsch; das Urbild ist $\{-2,2\}$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Umkehrung bestimmen — $y = f(x)$ nach $x$ auflösen, dann Variablen tauschen, damit $f^{-1}$ wieder von der unabhängigen Variablen abhängt.
- **Aufgabentyp:** Bijektivität über die Umkehrung zeigen — eine Abbildung $g \colon Y \to X$ angeben und $g \circ f = Id_X$, $f \circ g = Id_Y$ nachrechnen. Das ersetzt die getrennten Injektivitäts- und Surjektivitätsbeweise.
- **Falle:** $f^{-1}$ ist nicht $1/f$. Für $f(x) = 2x$ ist $f^{-1}(y) = y/2$, nicht $1/(2x)$.
- **Falle:** $f^{-1}(B)$ als Urbild einer Menge ist auch ohne Bijektivität definiert. Nur der Funktionswert $f^{-1}(y)$ braucht die Umkehrabbildung.
- **Falle:** Definitions- und Zielmenge tauschen sich. Wer $f^{-1} \colon X \to Y$ schreibt, hat die Richtung verwechselt.
- **Falle:** Einschränken kann retten. $x \mapsto x^2$ ist auf $[0,\infty) \to [0,\infty)$ bijektiv und dort umkehrbar, auf $\mathbb{R} \to \mathbb{R}$ nicht.
- **Falle:** $\sin^{-1}$ ist mehrdeutig: in der Schule meist $\arcsin$, in der Algebra $\frac{1}{\sin}$. In dieser Sammlung immer $f^{-1}$ als Umkehrabbildung, Kehrwerte mit Bruchstrich.

## Selbsttest

> [!question]- Bestimme die Umkehrung von $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto 5x-3$.
> Aus $y = 5x-3$ folgt $x = (y+3)/5$. Also $f^{-1}(y) = (y+3)/5$. Probe: $f(f^{-1}(y)) = 5 \cdot \frac{y+3}{5} - 3 = y$.

> [!question]- Warum besitzt $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^3+1$, eine Umkehrung?
> $x \mapsto x^3+1$ ist streng monoton wachsend, also injektiv, und als stetiges Polynom ungeraden Grades surjektiv. Damit ist $f$ bijektiv, und $f^{-1}(y) = \sqrt[3]{y-1}$.

> [!question]- Ist $f^{-1}(\{4\})$ für $f(x) = x^2$ definiert, obwohl $f$ keine Umkehrung hat?
> Ja, als Urbildmenge: $f^{-1}(\{4\}) = \{x \mid x^2 = 4\} = \{-2,2\}$. Nur die Umkehrabbildung $f^{-1} \colon \mathbb{R} \to \mathbb{R}$ existiert nicht, weil $f$ nicht bijektiv ist.

## Verknüpfungen

- Braucht: [[Bijektiv]], [[Komposition]]
- Führt zu: [[Mächtigkeit]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/02_Abbildungen.md`

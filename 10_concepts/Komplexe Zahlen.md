---
title: "Komplexe Zahlen"
aliases: ["complex numbers", "ℂ", "komplexe Zahl", "imaginäre Einheit"]
tags: [math/discrete, math/linalg]
status: draft
source: "MafI1 VL05"
sisyphus: "ws26/MafI1/Vorlesungen/05_Komplexe Zahlen.md"
requires: ["[[Körper]]", "[[Tupel]]"]
leads_to: ["[[Vektorraum]]", "[[Eigenwert]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL05

# Komplexe Zahlen

**In einem Satz.** Die komplexen Zahlen sind $\mathbb{C} = \{a + bi \mid a,b \in \mathbb{R}\}$ mit $i^2 = -1$.

## Lesen & Schreiben

- Liest man: „$z$ gleich $a$ plus $b$ i“, „Realteil von $z$“, „konjugiert komplex“
- Symbole: $z = a+bi$ · $\operatorname{Re}(z) = a$, $\operatorname{Im}(z) = b$ · $\bar z = a-bi$ · $|z| = \sqrt{a^2+b^2}$
- Englisch: complex numbers; real part, imaginary part, complex conjugate
- Nicht verwechseln mit: [[Vektorraum]] — $\mathbb{C}$ ist als $\mathbb{R}$-Vektorraum zweidimensional, als $\mathbb{C}$-Vektorraum eindimensional

## Definition

> [!abstract] Komplexe Zahlen — Definition
> Auf $\mathbb{C} = \mathbb{R}^2$ werden zwei Verknüpfungen erklärt:
> $$ (a,b) + (c,d) := (a+c,\, b+d), \qquad (a,b)\cdot(c,d) := (ac-bd,\, ad+bc). $$
> Mit $i := (0,1)$ schreibt man $z = a+bi$ statt $(a,b)$. Dann gilt
> $$ i^2 = (0,1)\cdot(0,1) = (-1,0) = -1. $$
>
> Bestandteile:
> - $a = \operatorname{Re}(z)$ heißt Realteil, $b = \operatorname{Im}(z)$ Imaginärteil
> - $\mathbb{R}$ liegt in $\mathbb{C}$ als $\{a+0i \mid a \in \mathbb{R}\}$; die Rechnungen stimmen dort mit den reellen überein
> - $(\mathbb{C},+,\cdot)$ erfüllt die Körperaxiome (K1)–(K9) aus VL07

> [!info] Varianten
> Die Paar-Schreibweise $(a,b)$ und die Schreibweise $a+bi$ bezeichnen dasselbe. Wichtig ist, dass $i$ keine reelle Zahl ist, sondern ein neues Symbol mit der Rechenregel $i^2 = -1$; „$\sqrt{-1}$“ ist nur eine sprechende Abkürzung dafür.

## Bild

Die reellen Zahlen bilden eine Gerade; $\mathbb{C}$ füllt die Ebene. Addition ist Pfeiladdition, Multiplikation ist Drehstreckung: Der Betrag von $zw$ ist $|z|\cdot|w|$, und die Winkel addieren sich. Deshalb ist $i$ eine Drehung um $90^\circ$ — zweimal angewandt ergibt sie $180^\circ$, also die Multiplikation mit $-1$. Diese geometrische Lesart erklärt, warum $\mathbb{C}$ zwar ein Körper ist, aber keine sinnvolle Ordnung trägt.

## Beispiele

> [!example] Multiplikation
> $$ (2+3i)(1-i) = 2 - 2i + 3i - 3i^2 = 2 + i + 3 = 5+i. $$
> Der Schritt $-3i^2 = +3$ ist die einzige Stelle, an der $i^2 = -1$ eingeht. Alles andere ist Ausmultiplizieren und Zusammenfassen.

> [!example] Inverses bilden
> Für $z = 2+i$ ist $\bar z = 2-i$ und $z\bar z = 4+1 = 5$. Damit
> $$ \frac{1}{2+i} = \frac{2-i}{(2+i)(2-i)} = \frac{2-i}{5} = \tfrac{2}{5} - \tfrac{1}{5}i. $$
> Das Produkt $z\bar z = |z|^2$ ist stets reell und positiv für $z \neq 0$; deshalb liefert dieser Trick zu jedem $z \neq 0$ ein Inverses und damit (K8).

> [!example] Potenzen von $i$
> $i^0 = 1$, $i^1 = i$, $i^2 = -1$, $i^3 = -i$, $i^4 = 1$. Die Folge wiederholt sich mit Periode $4$, also ist $i^{n}$ allein durch $n \bmod 4$ bestimmt — dieselbe Reduktion wie in der [[Modulare Arithmetik]].

> [!failure] $\mathbb{C}$ lässt sich nicht anordnen
> Es gibt keine Ordnung auf $\mathbb{C}$, die mit Addition und Multiplikation verträglich ist und in der jedes Quadrat $\ge 0$ ist. Wäre $i > 0$, so folgte $i^2 > 0$, also $-1 > 0$; wäre $i < 0$, so ergäbe die Multiplikation mit $i$ ebenfalls einen Widerspruch. Deshalb schreibt man in $\mathbb{C}$ keine Ungleichungen wie $z < w$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** In die Form $a+bi$ bringen — ausmultiplizieren, $i^2$ ersetzen, Real- und Imaginärteil trennen.
- **Aufgabentyp:** Betrag und Inverses berechnen — $|z|^2 = z\bar z$ als reeller Nenner benutzen, nie durch $i$ teilen.
- **Falle:** $i$ wie eine Variable behandeln und $i^2$ stehen lassen. Das Endergebnis muss die Form $a+bi$ mit $a,b \in \mathbb{R}$ haben.
- **Falle:** $\operatorname{Im}(z)$ mit $bi$ verwechseln. Der Imaginärteil ist die reelle Zahl $b$, nicht $bi$.
- **Falle:** Aus $z^2 = w$ auf $z = \sqrt{w}$ schließen. In $\mathbb{C}$ hat jede Gleichung $z^2 = w$ für $w \neq 0$ zwei Lösungen; die Wurzel ist nicht eindeutig.
- **Falle:** $\mathbb{C}$ als zweidimensional über sich selbst ansehen. Über $\mathbb{C}$ ist $\dim_{\mathbb{C}} \mathbb{C} = 1$; die Dimension $2$ gilt über $\mathbb{R}$.

## Selbsttest

> [!question]- Warum ist $\mathbb{C}$ ein Körper?
> Weil Addition und Multiplikation die Axiome (K1)–(K9) erfüllen: Die Paar-Addition ist komponentenweise, die Multiplikation ist assoziativ und kommutativ, $0 = (0,0)$ und $1 = (1,0)$ sind neutral, und jedes $z \neq 0$ hat das Inverse $\bar z/|z|^2$.

> [!question]- Ist $i$ eine reelle Zahl?
> Nein. $i^2 = -1$, aber das Quadrat jeder reellen Zahl ist $\ge 0$. $i$ ist ein neues Element, das $\mathbb{R}$ zu $\mathbb{C}$ erweitert.

> [!question]- Warum ist $|z|^2 = z\bar z$ reell?
> Mit $z = a+bi$ ist $z\bar z = (a+bi)(a-bi) = a^2 - (bi)^2 = a^2+b^2$. Das ist eine Summe von Quadraten reeller Zahlen, also reell und nichtnegativ.

## Verknüpfungen

- Braucht: [[Körper]], [[Tupel]]
- Führt zu: [[Vektorraum]], [[Eigenwert]]
- Brücke: [[Körper zu Vektorraum]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/05_komplexe Zahlen.md`

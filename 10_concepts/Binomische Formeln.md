---
title: "Binomische Formeln"
aliases: ["binomial formulas", "binomische Formel", "erste binomische Formel", "zweite binomische Formel", "dritte binomische Formel"]
tags: [math/discrete]
status: draft
source: "Schulstoff / Brückenstoff"
sisyphus: ""
requires: ["[[Potenzen und Wurzeln]]"]
leads_to: ["[[Polynomdivision]]", "[[Ungleichungen]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Schulstoff / Brückenstoff

# Binomische Formeln

**In einem Satz.** Die binomischen Formeln sind $(a+b)^2 = a^2+2ab+b^2$, $(a-b)^2 = a^2-2ab+b^2$ und $(a+b)(a-b) = a^2-b^2$.

## Lesen & Schreiben

- „Binom“ heißt zweigliedrige Summe: $a+b$ oder $a-b$. Die Formeln beschreiben das Quadrat bzw. das Produkt zweier Binome.
- Man liest sie in beide Richtungen: links als Ausmultiplizieren, rechts als Faktorisieren.
- $a$ und $b$ dürfen selbst Terme sein, etwa $a = 3x$, $b = 2$.
- Englisch: binomial formulas · perfect square · difference of squares

## Definition

> [!abstract] Binomische Formeln
> Für $a, b$ in einem kommutativen Ring — insbesondere in $\mathbb{R}$ — gilt
> $$
> (a+b)^2 = a^2 + 2ab + b^2, \qquad
> (a-b)^2 = a^2 - 2ab + b^2, \qquad
> (a+b)(a-b) = a^2 - b^2.
> $$
> Die ersten beiden entstehen durch Ausmultiplizieren von $(a+b)(a+b)$ bzw. $(a-b)(a-b)$; die dritte, weil sich die gemischten Terme $+ab$ und $-ab$ aufheben.
>
> Bestandteile: zwei Quadrate und ein gemischtes Glied $2ab$, dessen Vorzeichen dem Vorzeichen in der Klammer folgt.

> [!info] Varianten
> Für höhere Potenzen gilt der binomische Lehrsatz mit den [[Binomialkoeffizient]]en, etwa $(a+b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$. Die drei Formeln oben sind der Fall $n = 2$ bzw. die Differenz zweier Quadrate.

## Bild

Die erste Formel ist eine Fläche: Ein Quadrat mit Seite $a+b$ zerfällt in ein Quadrat $a^2$, ein Quadrat $b^2$ und zwei Rechtecke $ab$. Das gemischte Glied $2ab$ ist kein Zusatz, sondern die beiden Rechtecke — wer es weglässt, zählt nur die Ecken. Die dritte Formel ist dieselbe Fläche, aus der ein quadratisches Stück herausgeschnitten und als Streifen umgelegt wird.

## Beispiele

> [!example] Ausmultiplizieren mit Termen
> $$
> (3x - 2)^2 = (3x)^2 - 2 \cdot 3x \cdot 2 + 2^2 = 9x^2 - 12x + 4.
> $$
> Wichtig ist, den ganzen Term zu quadrieren: $(3x)^2 = 9x^2$, nicht $3x^2$.

> [!example] Faktorisieren
> $$
> x^2 - 49 = (x-7)(x+7), \qquad x^2 + 6x + 9 = (x+3)^2.
> $$
> Im ersten Fall ist $49 = 7^2$, im zweiten ist $6x = 2 \cdot x \cdot 3$. Die Probe durch Ausmultiplizieren bestätigt beide Zerlegungen.

> [!example] Kopfrechnen
> $$
> 101^2 = (100+1)^2 = 10000 + 200 + 1 = 10201.
> $$
> Dasselbe Muster erlaubt $99 \cdot 101 = (100-1)(100+1) = 10000 - 1 = 9999$. Die Formeln sind Rechenabkürzungen, keine eigenen Rechengesetze.

> [!failure] Quadrat der Summe ohne gemischtes Glied
> $(a+b)^2 = a^2 + b^2$ ist falsch. Für $a = 3$, $b = 4$ steht links $49$, rechts $25$. Der Fehler entsteht, weil das Distributivgesetz nur einen der vier Teilprodukte liefert: $(a+b)(a+b) = a^2 + ab + ba + b^2$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Terme ausmultiplizieren, Faktoren zusammenfassen, Brüche und Wurzeln im Zähler dadurch vereinfachen.
- **Aufgabentyp:** Quadratische Ergänzung — $x^2 + bx$ wird zu $\left(x + \frac{b}{2}\right)^2 - \frac{b^2}{4}$ ergänzt; das ist die erste Formel rückwärts.
- **Falle:** Du vertauschst zweite und dritte Formel. $(a-b)^2$ hat drei Glieder, $a^2 - b^2$ nur zwei; $a^2 - b^2$ ist kein Quadrat, sondern ein Produkt.
- **Falle:** Du übersiehst das Vorzeichen des gemischten Glieds. Bei $(a-b)^2$ ist es $-2ab$, nicht $+2ab$.
- **Falle:** Du hältst $a^2 + b^2$ für faktorisierbar. Über $\mathbb{R}$ hat $a^2+b^2$ keine Zerlegung in lineare Faktoren; nur die Differenz $a^2-b^2$ zerfällt.
- **Falle:** Du erkennst die Struktur nicht, weil der Term nicht sortiert ist. $9 + 12x + 4x^2 = (3 + 2x)^2$ — erst die Quadrate und das doppelte Produkt identifizieren, dann die Wurzel ziehen.

## Selbsttest

> [!question]- Warum hat $(a+b)^2$ drei Glieder und nicht zwei?
> Weil beim Ausmultiplizieren vier Produkte entstehen: $a^2$, $ab$, $ba$, $b^2$. Die beiden gemischten Produkte sind gleich und werden zu $2ab$ zusammengefasst.

> [!question]- Ist $4x^2 - 9$ eine dritte binomische Formel?
> Ja, mit $a = 2x$ und $b = 3$: $4x^2 - 9 = (2x-3)(2x+3)$.

> [!question]- Wie faktorisierst du $x^2 - 10x + 25$?
> Als $(x-5)^2$, denn $25 = 5^2$ und $-10x = -2 \cdot x \cdot 5$. Das negative gemischte Glied zeigt, dass in der Klammer ein Minus steht.

## Verknüpfungen

- Braucht: [[Potenzen und Wurzeln]]
- Führt zu: [[Polynomdivision]], [[Ungleichungen]]
- In Sisyphus: —

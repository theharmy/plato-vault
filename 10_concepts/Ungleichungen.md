---
title: "Ungleichungen"
aliases: ["inequalities", "Ungleichung", "Intervall"]
tags: [math/discrete]
status: draft
source: "Schulstoff / Brückenstoff"
sisyphus: ""
requires: ["[[Betrag]]", "[[Binomische Formeln]]"]
leads_to: ["[[Vollständige Induktion]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Schulstoff / Brückenstoff

# Ungleichungen

**In einem Satz.** Ungleichungen löst man wie Gleichungen, aber die Richtung dreht sich bei Multiplikation mit einer negativen Zahl.

## Lesen & Schreiben

- $a < b$ heißt „$a$ ist kleiner als $b$“; $a \le b$ schließt Gleichheit ein. Analog $>$, $\ge$.
- Lösungsmengen sind Teilmengen von $\mathbb{R}$ und werden als Intervalle geschrieben: $[-2, 3)$, $(-\infty, 1] \cup (4, \infty)$.
- $a < b < c$ ist eine Kurzschreibweise für $a < b$ **und** $b < c$, nicht für zwei getrennte Aussagen.
- Englisch: inequality · interval · solution set

## Definition

> [!abstract] Ordnung und Äquivalenzumformungen
> Für $a, b \in \mathbb{R}$ bedeutet $a < b$, dass $b - a > 0$ ist. Die Ordnung ist verträglich mit Addition und Multiplikation:
> $$
> a < b \Rightarrow a + c < b + c, \qquad
> a < b \text{ und } c > 0 \Rightarrow ac < bc, \qquad
> a < b \text{ und } c < 0 \Rightarrow ac > bc.
> $$
>
> Bestandteile: Addition einer Zahl ist immer erlaubt; Multiplikation mit einer positiven Zahl erhält die Richtung, mit einer negativen kehrt sie um; Multiplikation mit 0 macht aus der Ungleichung eine Gleichung.

> [!info] Varianten
> Für $\le$ und $\ge$ gelten dieselben Regeln; die Richtung dreht sich ebenfalls. Der Kehrwert $a < b$ mit $a, b$ gleichen Vorzeichens ergibt $\frac{1}{a} > \frac{1}{b}$ — auch das ist eine Umkehrung.

## Bild

Eine Ungleichung beschreibt eine Halbgerade oder ein Intervall, keinen Punkt. Beim Umformen verschiebt man diese Menge, ohne sie zu verbiegen — außer beim Multiplizieren mit einer negativen Zahl: Dann wird die Menge an der Null gespiegelt, und links und rechts tauschen die Plätze. Wer die Richtung nicht dreht, löst die gespiegelte Aufgabe.

## Beispiele

> [!example] Lineare Ungleichung
> $$
> -3x + 1 \le 7 \iff -3x \le 6 \iff x \ge -2.
> $$
> Der letzte Schritt teilt durch $-3$ und dreht deshalb das Zeichen. Die Lösungsmenge ist $[-2, \infty)$; die Probe mit $x = 0$ ergibt $1 \le 7$, mit $x = -3$ ergibt $10 \le 7$ — falsch, wie erwartet.

> [!example] Quadratische Ungleichung
> $$
> x^2 - x - 6 < 0 \iff (x-3)(x+2) < 0.
> $$
> Ein Produkt zweier Faktoren ist genau dann negativ, wenn die Faktoren verschiedene Vorzeichen haben. Das ist zwischen den Nullstellen der Fall, also
> $$
> L = (-2, 3).
> $$
> Die Nullstellen selbst gehören nicht dazu, weil die Ungleichung strikt ist.

> [!example] Bruchungleichung mit Fallunterscheidung
> Für $\frac{1}{x} > 2$ ist $x \neq 0$ vorauszusetzen. Für $x > 0$ folgt $1 > 2x$, also $x < \frac{1}{2}$; für $x < 0$ ist die linke Seite negativ und damit nie größer als 2. Insgesamt ist $L = \left(0, \frac{1}{2}\right)$.

> [!failure] Durch die Variable teilen
> Wer $\frac{1}{x} > 2$ mit $x$ multipliziert und $1 > 2x$ schreibt, hat stillschweigend $x > 0$ angenommen. Für $x = -1$ ist $\frac{1}{-1} = -1 > 2$ falsch, die Rechnung liefert aber $1 > -2$ — eine wahre Aussage, also eine Scheinlösung.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Lineare Ungleichungen umformen und die Lösung als Intervall angeben; Beträge in Intervalle übersetzen.
- **Aufgabentyp:** Quadratische Ungleichungen über Faktorisierung und Vorzeichentabelle oder über die Parabel lösen.
- **Falle:** Du multiplizierst oder teilst durch eine negative Zahl und lässt das Zeichen stehen. Das ist der häufigste Fehler; bei jeder Division durch einen Term das Vorzeichen prüfen.
- **Falle:** Du multiplizierst mit einem Term, der sein Vorzeichen wechseln kann, ohne Fallunterscheidung. Bei $x$ im Nenner oder in einem Faktor geht das nie ohne Fälle.
- **Falle:** Du quadrierst beide Seiten. $x > -1$ und $x^2 > 1$ sind nicht äquivalent; Quadrieren ist nur für nichtnegative Seiten eine Äquivalenzumformung.
- **Falle:** Du schreibst bei strikter Ungleichung eckige Klammern. $x < 3$ ergibt $(-\infty, 3)$, nicht $(-\infty, 3]$.
- **Falle:** Du subtrahierst zwei Ungleichungen gleicher Richtung, etwa $a < b$ und $c < d$ zu $a - c < b - d$. Subtrahieren von Ungleichungen ist keine gültige Regel; nur Addieren ist erlaubt.

## Selbsttest

> [!question]- Was passiert beim Multiplizieren mit $-2$?
> Die Richtung dreht sich: Aus $3 < 5$ wird $-6 > -10$. Die Lösungsmenge der umgeformten Ungleichung bleibt dieselbe, nur die Schreibrichtung ist gespiegelt.

> [!question]- Warum ist $x^2 > 4$ nicht gleichbedeutend mit $x > 2$?
> Weil auch $x < -2$ die Ungleichung erfüllt, etwa $x = -3$ mit $9 > 4$. Richtig ist $|x| > 2$, also $x > 2$ oder $x < -2$.

> [!question]- Gehört bei $x^2 - x - 6 \le 0$ der Rand dazu?
> Ja, hier ist $L = [-2, 3]$. Bei $\le$ sind die Nullstellen eingeschlossen, bei $<$ nicht.

## Verknüpfungen

- Braucht: [[Betrag]], [[Binomische Formeln]]
- Führt zu: [[Vollständige Induktion]]
- In Sisyphus: —

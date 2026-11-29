---
title: "Betrag"
aliases: ["absolute value", "Absolutbetrag", "Betragsfunktion"]
tags: [math/discrete]
status: draft
source: "Schulstoff / Brückenstoff"
sisyphus: ""
requires: []
leads_to: ["[[Ungleichungen]]", "[[Norm]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Schulstoff / Brückenstoff

# Betrag

**In einem Satz.** Der Betrag einer Zahl ist ihr Abstand zur Null.

## Lesen & Schreiben

- $|x|$ liest man „Betrag von $x$“; das Ergebnis ist nie negativ.
- $|x-y|$ ist der Abstand der Punkte $x$ und $y$ auf der Zahlengeraden.
- Die senkrechten Striche sind keine Klammern: $|{-3}| = 3$, aber $|-3|$ und $|3|$ ergeben dasselbe.
- Englisch: absolute value · modulus

## Definition

> [!abstract] Betrag
> Für $x \in \mathbb{R}$ ist
> $$
> |x| =
> \begin{cases}
> x, & x \ge 0, \\
> -x, & x < 0.
> \end{cases}
> $$
> Äquivalent dazu ist $|x| = \sqrt{x^2}$. Für $x, y \in \mathbb{R}$ gilt
> $$
> |xy| = |x|\,|y|, \qquad |x+y| \le |x| + |y| \quad \text{(Dreiecksungleichung)}.
> $$
>
> Bestandteile: Fallunterscheidung nach dem Vorzeichen; der Betrag ist eine Funktion $\mathbb{R} \to [0, \infty)$.

> [!info] Varianten
> Für Vektoren und komplexe Zahlen tritt an die Stelle des Betrags die [[Norm]] bzw. der komplexe Betrag $|a+bi| = \sqrt{a^2+b^2}$. Beide verallgemeinern denselben Abstandsbegriff.

## Bild

Der Betrag misst nur den Abstand, nicht die Richtung: Ob man 3 Schritte nach links oder nach rechts geht, ist für die zurückgelegte Strecke egal. Deshalb ist der Graph von $|x|$ ein V mit Scheitel im Ursprung — die Gerade $y = x$ wird für negative $x$ an der $x$-Achse gespiegelt. Jede Betragsgleichung fragt damit nach allen Punkten mit einem bestimmten Abstand, und davon gibt es im Allgemeinen zwei.

## Beispiele

> [!example] Ausrechnen
> $$
> |{-7}| = 7, \qquad |3 - 8| = |{-5}| = 5, \qquad |0| = 0.
> $$
> Im zweiten Ausdruck wird zuerst die Differenz gebildet; der Betrag kommt erst danach. $|3| - |8| = -5$ wäre ein anderer Term.

> [!example] Betragsgleichung
> $$
> |x - 2| = 3 \iff x - 2 = 3 \ \text{oder}\ x - 2 = -3 \iff x = 5 \ \text{oder}\ x = -1.
> $$
> Gelesen als Abstand: Gesucht sind alle Punkte, die von 2 den Abstand 3 haben — das sind 5 und $-1$. Die Probe setzt beide Werte in die ursprüngliche Gleichung ein.

> [!example] Dreiecksungleichung
> Für $x = -3$ und $y = 5$ ist
> $$
> |x+y| = |2| = 2 \le 8 = 3 + 5 = |x| + |y|.
> $$
> Gleichheit tritt genau dann ein, wenn $x$ und $y$ dasselbe Vorzeichen haben oder einer von beiden 0 ist.

> [!failure] Betrag ist nicht additiv
> $|x+y| = |x| + |y|$ gilt nicht allgemein — das Beispiel oben zeigt $2 \neq 8$. Ebenfalls falsch ist $\sqrt{x^2} = x$: Für $x = -4$ steht links $4$, rechts $-4$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Betragsgleichungen lösen — beide Vorzeichenfälle getrennt aufschreiben und jede Lösung in die Ausgangsgleichung einsetzen.
- **Aufgabentyp:** Betragsungleichungen in Intervalle übersetzen, etwa $|x - 1| < 4 \iff -4 < x - 1 < 4 \iff -3 < x < 5$.
- **Falle:** Du setzt $|x| = x$ ohne Vorzeichenprüfung. Richtig ist $|x| = x$ nur für $x \ge 0$, sonst $-x$.
- **Falle:** Du verwechselst $|x| < r$ mit $|x| > r$. Das erste liefert ein beschränktes Intervall um 0, das zweite zwei nach außen offene Strahlen.
- **Falle:** Du quadrierst eine Betragsgleichung, ohne beide Seiten als nichtnegativ zu prüfen. $|x| = -1$ hat keine Lösung, $x^2 = 1$ aber schon.
- **Falle:** Du liest $|x - y|$ als $|x| - |y|$. Der Betrag einer Differenz ist der Abstand, nicht die Differenz der Abstände.

## Selbsttest

> [!question]- Warum ist $|x| \ge 0$ für alle $x$?
> Für $x \ge 0$ ist $|x| = x \ge 0$, für $x < 0$ ist $|x| = -x > 0$. Der Fall $|x| < 0$ kann nicht eintreten.

> [!question]- Wie viele Lösungen hat $|x+1| = 0$?
> Genau eine, $x = -1$. Ein Abstand ist nur dann 0, wenn beide Punkte zusammenfallen.

> [!question]- Was ist der Unterschied zwischen $|x| < 2$ und $x < 2$?
> $|x| < 2$ bedeutet $-2 < x < 2$, also ein Intervall um 0. $x < 2$ lässt alle negativen Zahlen beliebig klein werden und ist nach links unbeschränkt.

## Verknüpfungen

- Braucht: —
- Führt zu: [[Ungleichungen]], [[Norm]]
- In Sisyphus: —

---
title: "Polynomdivision"
aliases: ["polynomial division", "Polynomdivision mit Rest", "Division mit Rest"]
tags: [math/discrete]
status: draft
source: "Schulstoff / Brückenstoff"
sisyphus: ""
requires: ["[[Binomische Formeln]]"]
leads_to: ["[[Charakteristisches Polynom]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Schulstoff / Brückenstoff

# Polynomdivision

**In einem Satz.** Polynomdivision zerlegt ein Polynom in ein Vielfaches des Teilers plus einen Rest.

## Lesen & Schreiben

- $p(x) : q(x)$ liest man „$p$ geteilt durch $q$“; das Ergebnis besteht aus Quotient $s(x)$ und Rest $r(x)$.
- $\deg p$ ist der **Grad** von $p$, also der größte vorkommende Exponent mit Koeffizient $\neq 0$.
- Schreibweise: $p = s \cdot q + r$ mit $\deg r < \deg q$ oder $r = 0$.
- Englisch: polynomial long division · quotient · remainder

## Definition

> [!abstract] Division mit Rest für Polynome
> Seien $p, q$ Polynome über einem Körper $\mathbb{K}$ mit $q \neq 0$. Dann gibt es eindeutig bestimmte Polynome $s, r$ mit
> $$
> p = s \cdot q + r \qquad \text{und} \qquad \deg r < \deg q \ \text{oder} \ r = 0.
> $$
> $s$ heißt Quotient, $r$ Rest. Ist $r = 0$, so ist $q$ ein Faktor von $p$.
>
> Bestandteile: Gradvergleich zu Beginn jedes Schritts; Subtraktion des Vielfachen, das den höchsten Term verschwinden lässt.

> [!info] Varianten
> Für Zahlen heißt dieselbe Aussage Division mit Rest; für Polynome ist der Rest ein Polynom, keine Zahl. Der Rest lässt sich auch ohne Division auswerten: $r$ ist der Rest bei Division durch $x - a$ genau dann, wenn $p(a) = r$ gilt (Restwertsatz).

## Bild

Polynomdivision ist schriftliche Division mit Buchstaben: Man fragt in jedem Schritt, womit man den höchsten Term des Teilers multiplizieren muss, damit er den höchsten Term des Dividenden trifft — das liefert den nächsten Summanden des Quotienten. Danach wird subtrahiert, und der Grad sinkt. Der Rest ist das, was übrig bleibt, wenn der Grad unter den des Teilers gefallen ist. Nichts anderes passiert beim Teilen von 17 durch 5: $17 = 3 \cdot 5 + 2$.

## Beispiele

> [!example] Division ohne Rest
> $$
> (x^3 - 6x^2 + 11x - 6) : (x - 2)
> $$
> $x^3 : x = x^2$, also $x^2(x-2) = x^3 - 2x^2$; Subtraktion ergibt $-4x^2 + 11x$. Weiter mit $-4x^2 : x = -4x$, also $-4x(x-2) = -4x^2 + 8x$; Rest $3x - 6$. Schließlich $3x : x = 3$, also $3(x-2) = 3x - 6$; Rest 0. Damit
> $$
> x^3 - 6x^2 + 11x - 6 = (x-2)(x^2 - 4x + 3).
> $$

> [!example] Division mit Rest
> $$
> (x^3 + 1) : (x + 2) = x^2 - 2x + 4 \ \text{mit Rest} \ -7.
> $$
> Die Probe zeigt, warum der Rest nicht verschwinden darf:
> $$
> (x+2)(x^2 - 2x + 4) - 7 = x^3 + 8 - 7 = x^3 + 1.
> $$
> Der Rest hat Grad 0, also kleiner als $\deg(x+2) = 1$ — die Abbruchbedingung ist erfüllt.

> [!example] Fehlende Potenzen auffüllen
> $$
> (x^3 - 1) : (x - 1) = x^2 + x + 1.
> $$
> Vor dem Start werden die Lücken als $0x^2 + 0x$ geschrieben; sonst verrutschen die Spalten. Das Ergebnis ist die endliche geometrische Summe, die auch bei der Faktorisierung von $x^n - 1$ auftritt.

> [!failure] Rest unterschlagen
> Wer aus dem zweiten Beispiel $\frac{x^3+1}{x+2} = x^2 - 2x + 4$ liest, behauptet $x^3 + 1 = (x+2)(x^2-2x+4) = x^3 + 8$. Das ist für jedes $x$ falsch, etwa für $x = 0$: $1 \neq 8$. Der Rest gehört zur Antwort.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Nullstellen raten und per Polynomdivision den Grad senken, bis ein quadratischer Rest mit der Lösungsformel bleibt.
- **Aufgabentyp:** Prüfen, ob $x - a$ ein Faktor ist: Polynomdivision durchführen und den Rest kontrollieren, oder $p(a)$ ausrechnen.
- **Falle:** Beim Subtrahieren werden die Vorzeichen nicht durchgehend gedreht. $-(x^3 - 2x^2)$ ergibt $-x^3 + 2x^2$; ein vergessenes Minus zerstört alle folgenden Schritte.
- **Falle:** Fehlende Potenzen werden nicht mit $0$ aufgefüllt, und die Terme verrutschen spaltenweise.
- **Falle:** Du brichst ab, sobald der Grad des Rests kleiner ist, und nennst das Ergebnis trotzdem „aufgegangen“. Ein Rest $\neq 0$ bleibt Teil der Antwort.
- **Falle:** Du dividierst, obwohl $\deg p < \deg q$. Dann ist der Quotient 0 und der Rest $p$ — die Division ist nicht falsch, liefert aber nichts Neues.
- **Falle:** Der Divisor ist nicht normiert, etwa $2x - 4$. Die Rechnung funktioniert, aber Zwischenschritte werden unübersichtlich; besser zuerst $2$ ausklammern.

## Selbsttest

> [!question]- Wann geht eine Polynomdivision ohne Rest auf?
> Genau dann, wenn der Divisor ein Faktor des Dividenden ist, also $p = s \cdot q$ gilt. Äquivalent: $p(a) = 0$ für die Nullstelle $a$ von $q = x - a$.

> [!question]- Warum muss der Rest einen kleineren Grad als der Divisor haben?
> Sonst könnte man den Divisionsschritt fortsetzen: Ein Rest vom Grad $\ge \deg q$ lässt sich erneut durch $q$ teilen. Erst bei $\deg r < \deg q$ ist die Zerlegung eindeutig.

> [!question]- Wie prüfst du das Ergebnis von $(x^3 - 1) : (x-1)$?
> Durch Ausmultiplizieren: $(x-1)(x^2+x+1) = x^3 + x^2 + x - x^2 - x - 1 = x^3 - 1$. Die Probe ist schneller als eine zweite Division.

## Verknüpfungen

- Braucht: [[Binomische Formeln]]
- Führt zu: [[Charakteristisches Polynom]]
- In Sisyphus: —

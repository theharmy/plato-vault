---
title: "Potenzen und Wurzeln"
aliases: ["powers and roots", "Potenz", "Wurzel", "Potenzgesetze", "Wurzelgesetze"]
tags: [math/discrete]
status: draft
source: "Schulstoff / Brückenstoff"
sisyphus: ""
requires: ["[[Bruchrechnung]]"]
leads_to: ["[[Logarithmen]]", "[[Binomische Formeln]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Schulstoff / Brückenstoff

# Potenzen und Wurzeln

**In einem Satz.** Potenzgesetze fassen wiederholte Multiplikation zusammen, Wurzeln sind ihre Umkehrung.

## Lesen & Schreiben

- $a^n$ liest man „$a$ hoch $n$“; $a$ heißt **Basis**, $n$ **Exponent**. Für $n \in \mathbb{N}$ ist $a^n$ das Produkt von $n$ Faktoren $a$.
- $\sqrt[n]{a}$ liest man „$n$-te Wurzel aus $a$“; $n$ ist der **Wurzelgrad**, bei $n = 2$ schreibt man $\sqrt{a}$.
- $a^{-n} = \frac{1}{a^n}$ und $a^{1/n} = \sqrt[n]{a}$ für $a \ge 0$.
- Englisch: power · base · exponent · root · square root

## Definition

> [!abstract] Potenz und Wurzel
> Für $a \in \mathbb{R}$ und $n \in \mathbb{N}$ sei
> $$
> a^n = \underbrace{a \cdot a \cdots a}_{n \text{ Faktoren}}, \qquad a^0 = 1 \ (a \neq 0), \qquad a^{-n} = \frac{1}{a^n} \ (a \neq 0).
> $$
> Für $a \ge 0$ und $n \in \mathbb{N}$, $n \ge 1$, ist $\sqrt[n]{a}$ die eindeutige nichtnegative Zahl $x$ mit $x^n = a$. Für $a \ge 0$ gilt $\sqrt[n]{a} = a^{1/n}$.
>
> Potenzgesetze für $a, b > 0$ und $m, n \in \mathbb{R}$:
> $$
> a^m a^n = a^{m+n}, \qquad \frac{a^m}{a^n} = a^{m-n}, \qquad (a^m)^n = a^{mn}, \qquad (ab)^n = a^n b^n.
> $$

> [!info] Varianten
> Für ungerade Wurzelgrade ist $\sqrt[n]{a}$ auch für $a < 0$ definiert, etwa $\sqrt[3]{-8} = -2$. Die Umformung $a^{1/n}$ bleibt dann ungültig; sie setzt $a \ge 0$ voraus.

## Bild

Eine Potenz ist eine Abkürzung: Statt $2 \cdot 2 \cdot 2 \cdot 2 \cdot 2$ schreibt man $2^5$. Die Wurzel stellt die Frage rückwärts — „welche Zahl hoch $n$ ergibt $a$?“ — und ist deshalb nur dort eindeutig beantwortbar, wo das Quadrieren nichts doppelt trifft: bei nichtnegativen Zahlen. Genau diese Einschränkung ist der Preis für die Umkehrung.

## Beispiele

> [!example] Negative Exponenten
> $$
> 2^3 \cdot 2^{-5} = 2^{3-5} = 2^{-2} = \frac{1}{4}.
> $$
> Die Regel $a^m a^n = a^{m+n}$ gilt auch für negative Exponenten, weil $\frac{1}{2^2}$ als $2^{-2}$ geschrieben werden kann.

> [!example] Wurzel teilweise ziehen
> $$
> \sqrt{18} = \sqrt{9 \cdot 2} = \sqrt{9}\,\sqrt{2} = 3\sqrt{2}.
> $$
> Gesucht ist der größte Quadratfaktor unter der Wurzel; hier ist $18 = 9 \cdot 2$. Die Probe $(3\sqrt{2})^2 = 9 \cdot 2 = 18$ bestätigt das Ergebnis.

> [!example] Wurzel als Potenz
> $$
> \frac{\sqrt[3]{a^2}}{\sqrt[3]{a}} = a^{2/3} \cdot a^{-1/3} = a^{1/3} = \sqrt[3]{a} \qquad (a > 0).
> $$
> Brüche im Exponenten machen aus Wurzeltermen gewöhnliche Potenzen; danach greifen die Potenzgesetze.

> [!failure] Wurzel aus einer Summe
> $\sqrt{a+b} = \sqrt{a} + \sqrt{b}$ ist falsch: Für $a = b = 9$ steht links $\sqrt{18} \approx 4{,}24$, rechts $6$. Ebenso falsch ist $\sqrt{a^2} = a$ ohne Betrag — für $a = -3$ ist $\sqrt{9} = 3 \neq -3$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Terme mit Potenzen zusammenfassen, Wurzeln teilweise ziehen, Nenner rational machen ($\frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}$).
- **Aufgabentyp:** Exponentialgleichungen auf gleiche Basis bringen, etwa $2^{x+1} = 8 \iff 2^{x+1} = 2^3 \iff x = 2$.
- **Falle:** Du wendest $\sqrt{a}\sqrt{b} = \sqrt{ab}$ auf negative Argumente an. Für reelle Wurzeln müssen beide Faktoren nichtnegativ sein; $\sqrt{-4}\sqrt{-9}$ ist nicht $\sqrt{36}$.
- **Falle:** Du verwechselst $(a^m)^n = a^{mn}$ mit $a^{m^n}$, das von rechts nach links ausgewertet wird.
- **Falle:** Du addierst statt multiplizierst: $a^m + a^n \neq a^{m+n}$ — für $a = 2$, $m = n = 1$ wäre $4 = 4$, für $m = 1$, $n = 2$ aber $6 \neq 8$.
- **Falle:** Bei geradem Wurzelgrad ist $\sqrt{a^2} = |a|$, nicht $a$. Ohne Betrag verlierst du das Vorzeichen.

## Selbsttest

> [!question]- Warum ist $\sqrt{a^2} = |a|$ und nicht $a$?
> Weil $\sqrt{\cdot}$ per Definition nichtnegativ ist. Für $a = -3$ ist $a^2 = 9$ und $\sqrt{9} = 3 = |-3|$.

> [!question]- Darf man $\sqrt{-4} \cdot \sqrt{-9} = \sqrt{36} = 6$ rechnen?
> Nein. Beide Faktoren sind keine reellen Zahlen; das Wurzelgesetz setzt nichtnegative Argumente voraus. Im Komplexen ergibt das Produkt $-6$.

> [!question]- Was ist $2^{-3}$ und warum?
> $\frac{1}{2^3} = \frac{1}{8}$. Der negative Exponent zählt, wie oft der Kehrwert mit sich multipliziert wird, damit $2^{-3} \cdot 2^3 = 2^0 = 1$ gilt.

## Verknüpfungen

- Braucht: [[Bruchrechnung]]
- Führt zu: [[Logarithmen]], [[Binomische Formeln]]
- In Sisyphus: —

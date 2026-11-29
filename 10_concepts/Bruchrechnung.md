---
title: "Bruchrechnung"
aliases: ["fractions", "Bruch", "Kürzen", "Erweitern"]
tags: [math/discrete]
status: draft
source: "Schulstoff / Brückenstoff"
sisyphus: ""
requires: ["[[Natürliche Zahlen]]"]
leads_to: ["[[Potenzen und Wurzeln]]", "[[Binomische Formeln]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Schulstoff / Brückenstoff

# Bruchrechnung

**In einem Satz.** Brüche werden durch Erweitern auf einen Nenner gebracht und durch Multiplikation von Zähler und Nenner multipliziert.

## Lesen & Schreiben

- $\frac{a}{b}$ liest man „$a$ durch $b$“; $a$ heißt **Zähler**, $b$ **Nenner**. Der Nenner ist nie 0.
- **Erweitern:** Zähler und Nenner mit demselben Faktor $k \neq 0$ multiplizieren. **Kürzen:** beide durch denselben Faktor $k \neq 0$ teilen.
- **Gleichnamig machen:** Brüche durch Erweitern auf einen gemeinsamen Nenner bringen; der Hauptnenner ist das kleinste gemeinsame Vielfache der Nenner.
- Englisch: fraction · numerator · denominator · to cancel (kürzen)

## Definition

> [!abstract] Bruch und Bruchrechenregeln
> Für $a \in \mathbb{Z}$ und $b \in \mathbb{Z}\setminus\{0\}$ ist $\frac{a}{b}$ der Quotient $a : b$. Zwei Brüche sind genau dann gleich, wenn die Kreuzprodukte übereinstimmen:
> $$
> \frac{a}{b} = \frac{c}{d} \iff ad = bc.
> $$
> Für $b, d \neq 0$ gilt
> $$
> \frac{a}{b} + \frac{c}{d} = \frac{ad + bc}{bd}, \qquad
> \frac{a}{b} \cdot \frac{c}{d} = \frac{ac}{bd}, \qquad
> \frac{a}{b} : \frac{c}{d} = \frac{a}{b} \cdot \frac{d}{c}.
> $$
>
> Bestandteile: Zähler, Nenner, Bruchstrich als Divisionszeichen. Die letzte Regel gilt für $c \neq 0$, weil sonst durch 0 geteilt würde.

> [!info] Varianten
> Statt „Kürzen“ steht in manchen Texten „vereinfachen“. Ein Bruch heißt *vollständig gekürzt*, wenn Zähler und Nenner teilerfremd sind.

## Bild

Ein Bruch ist eine Division, die man stehen lässt, weil sie nicht aufgeht: $\frac{3}{4}$ ist der Anteil von drei Vierteln ebenso wie das Ergebnis von $3 : 4$. Erweitern und Kürzen ändern nur die Schreibweise, nicht den Wert — dieselbe Strecke, in größere oder feinere Stücke geteilt. Addition verlangt gleiche Stücke, Multiplikation nicht: Deshalb ist das Gleichnamigmachen nur beim Addieren und Subtrahieren nötig.

## Beispiele

> [!example] Ungleichnamig addieren
> Der Hauptnenner von $3$ und $4$ ist $12$. Erweitern liefert
> $$
> \frac{2}{3} + \frac{3}{4} = \frac{8}{12} + \frac{9}{12} = \frac{17}{12}.
> $$
> Das Ergebnis ist größer als 1; ein unechter Bruch ist kein Fehler.

> [!example] Doppelbruch auflösen
> $$
> \frac{5/6}{10/9} = \frac{5}{6} \cdot \frac{9}{10} = \frac{45}{60} = \frac{3}{4}.
> $$
> Durch einen Bruch zu teilen heißt, mit seinem Kehrwert zu multiplizieren. Gekürzt wird erst am Ende, dann in einem Schritt über den größten gemeinsamen Teiler.

> [!example] Bruchgleichung mit Definitionsmenge
> Für $\frac{1}{x-1} = \frac{2}{x+1}$ ist die Definitionsmenge $\mathbb{R}\setminus\{-1, 1\}$. Multiplikation mit $(x-1)(x+1)$ ergibt
> $$
> x + 1 = 2(x-1) \iff x + 1 = 2x - 2 \iff x = 3.
> $$
> Die Probe $x = 3$ liegt in der Definitionsmenge, also ist $L = \{3\}$.

> [!failure] Summen kürzen
> $\frac{x+1}{x+3}$ ist **nicht** $\frac{1}{3}$: Das $x$ ist hier Summand, kein Faktor, und darf nicht gekürzt werden. Ebenso falsch ist $\frac{1}{a+b} = \frac{1}{a} + \frac{1}{b}$ — für $a = b = 1$ stünde dort $\frac{1}{2} = 2$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Summen gleichnamig machen, Doppelbrüche in einen einfachen Bruch umformen, Bruchgleichungen lösen.
- **Aufgabentyp:** Terme wie $\frac{x^2-9}{x-3}$ vereinfachen — Zähler zuerst faktorisieren, dann kürzen: $\frac{(x-3)(x+3)}{x-3} = x+3$ für $x \neq 3$.
- **Falle:** Du kürzt Summanden. Kürzen geht nur über gemeinsame Faktoren des ganzen Zählers und des ganzen Nenners.
- **Falle:** Du multiplizierst eine Bruchgleichung mit einem Nenner, ohne vorher die Definitionsmenge zu bestimmen. Die Scheinlösung, bei der ein Nenner 0 wird, muss ausgeschlossen werden.
- **Falle:** Das Minus vor dem Bruch bezieht sich auf den ganzen Zähler: $-\frac{a+b}{c} = \frac{-(a+b)}{c}$, nicht $\frac{-a+b}{c}$.
- **Falle:** Bei $\frac{a}{b} = \frac{c}{d}$ wird über Kreuz multipliziert, ohne $b, d \neq 0$ zu prüfen.

## Selbsttest

> [!question]- Darf man in $\frac{x+2}{x+3}$ die $x$ kürzen?
> Nein. $x$ ist in Zähler und Nenner jeweils Summand. Kürzen darf nur gemeinsame Faktoren entfernen; hier gibt es keinen.

> [!question]- Wie lautet $\frac{1}{2} + \frac{1}{3}$ als ein Bruch?
> Hauptnenner 6: $\frac{3}{6} + \frac{2}{6} = \frac{5}{6}$.

> [!question]- Warum steht die Definitionsmenge bei einer Bruchgleichung vor dem Multiplizieren fest?
> Weil die Multiplikation mit einem Nenner Terme erzeugt, die auch dort definiert sind, wo der ursprüngliche Nenner 0 wäre. Ohne Definitionsmenge entstehen Scheinlösungen.

## Verknüpfungen

- Braucht: [[Natürliche Zahlen]]
- Führt zu: [[Potenzen und Wurzeln]], [[Binomische Formeln]]
- In Sisyphus: —

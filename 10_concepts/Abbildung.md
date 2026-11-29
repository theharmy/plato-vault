---
title: "Abbildung"
aliases: ["function", "Funktion", "Abbildungen", "mapping"]
tags: [math/discrete]
status: draft
source: "MafI1 VL02"
sisyphus: "ws26/MafI1/Vorlesungen/02_Abbildungen.md"
requires: ["[[Menge]]", "[[Kartesisches Produkt]]"]
leads_to: ["[[Bild und Urbild]]", "[[Injektiv]]", "[[Surjektiv]]", "[[Bijektiv]]", "[[Komposition]]", "[[Umkehrabbildung]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL02

# Abbildung

**In einem Satz.** Eine Abbildung $f \colon A \to B$ ordnet jedem $a \in A$ genau ein $f(a) \in B$ zu.

## Lesen & Schreiben

- Liest man: „$f$ ist eine Abbildung von $X$ nach $Y$“, „$f$ bildet $x$ auf $f(x)$ ab“
- Symbole: $f \colon X \to Y$ legt die Mengen fest, $x \mapsto f(x)$ die Zuordnung der Elemente
- $X$ heißt Definitionsmenge, $Y$ Zielmenge; $f(x)$ heißt Bild von $x$ oder Funktionswert
- Synonyme: Funktion, Abbildung · englisch: function, map
- Nicht verwechseln mit: [[Relation]] — jede Abbildung ist eine Relation, aber nicht jede Relation ist eine Abbildung

## Definition

> [!abstract] Abbildung — Def 1.16
> Eine Abbildung $f$ von $X$ nach $Y$,
> $$ f \colon X \to Y, \qquad x \mapsto f(x), $$
> ordnet jedem Element $x \in X$ genau ein Element $f(x) \in Y$ zu.
>
> Bestandteile:
> - Definitionsmenge $X$: jedes $x \in X$ bekommt einen Wert, keines bleibt ohne.
> - Zielmenge $Y$: alle Werte liegen in $Y$; nicht jedes Element von $Y$ muss getroffen werden.
> - Zuordnung $x \mapsto f(x)$: der Wert ist eindeutig. Zwei Werte für dasselbe $x$ sind keine Abbildung.

> [!info] Varianten
> Als Relation ist $f$ die Teilmenge $\{(x,f(x)) \mid x \in X\} \subseteq X \times Y$, in der jede erste Komponente genau einmal vorkommt. Die Vorlesung benutzt diese Sicht nicht; sie erklärt aber, warum „genau ein“ der gesamte Inhalt der Definition ist.

## Bild

Eine Abbildung ist eine Maschine mit Eingabefach $X$ und Ausgabefach $Y$: Jede Eingabe wird genau einmal verarbeitet. Im Ausgabefach dürfen Fächer leer bleiben, und mehrere Eingaben dürfen dasselbe Ergebnis liefern. Genau diese beiden Freiheiten trennen [[Injektiv]] und [[Surjektiv]].

| Frage | Antwort | Folge |
|---|---|---|
| Kann ein $x$ zwei Werte haben? | nein, per Definition | sonst keine Abbildung |
| Können zwei $x$ denselben Wert haben? | ja | dann nicht injektiv |
| Muss jedes $y$ getroffen werden? | nein | dann nicht surjektiv |

## Beispiele

> [!example] Identität
> Für eine Menge $M$ ist $Id_M \colon M \to M$, $x \mapsto x$, eine Abbildung. Jedes Element wird auf sich selbst abgebildet; $Id_M$ ist bijektiv. Ohne Index schreibt man nur $Id$.

> [!example] Projektion
> Für Mengen $A, B$ ist $\pi_1 \colon A \times B \to A$, $(a,b) \mapsto a$, eine Abbildung. Sie vergisst die zweite Komponente. Analog ist $\pi_2 \colon A \times B \to B$, $(a,b) \mapsto b$.

> [!example] Konstante Abbildung
> Sei $y_0 \in Y$. Dann ist $f \colon X \to Y$, $x \mapsto y_0$, eine Abbildung: alle Eingaben liefern dasselbe Ergebnis. Für $|X| \ge 2$ ist $f$ nicht injektiv, für $|Y| \ge 2$ nicht surjektiv.

> [!failure] Keine Abbildung
> $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto 1/x$ ist bei $x = 0$ nicht definiert, also keine Abbildung mit Definitionsmenge $\mathbb{R}$. Die Relation $x^2 + y^2 = 1$ ist ebenfalls keine Abbildung, weil zu $x = 0$ zwei Werte $y = \pm 1$ gehören.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Ist diese Zuordnung eine Abbildung?“ — für jedes $x$ prüfen, ob genau ein Wert existiert und in $Y$ liegt. Definitionslücken bei Wurzel, Kehrwert und Logarithmus sind die üblichen Kandidaten.
- **Falle:** $\to$ und $\mapsto$ vertauschen. $f \colon \mathbb{R} \to \mathbb{R}$ legt die Mengen fest, $x \mapsto x^2$ die Vorschrift. Eine vollständige Angabe braucht beides.
- **Falle:** Zielmenge und Bildmenge gleichsetzen. $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^2$ hat das Bild $[0,\infty)$, nicht $\mathbb{R}$.
- **Falle:** Der Variablenname ist beliebig. $x(y) = y+1$ beschreibt dieselbe Abbildung wie $f(x) = x+1$; der Name gehört nicht zur Abbildung.
- **Falle:** Eine Vorschrift ohne Definitionsmenge ist unvollständig. $x \mapsto \sqrt{x}$ ist auf $[0,\infty)$ eine Abbildung, auf $\mathbb{R}$ nicht.

## Selbsttest

> [!question]- Warum ist $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto \sqrt{x}$ keine Abbildung?
> Für $x < 0$ existiert kein reeller Wert. Die Definitionsmenge müsste $[0,\infty)$ sein; mit $X = \mathbb{R}$ bleibt ein Element ohne Bild.

> [!question]- Wie viele Abbildungen gibt es von $\{1,2\}$ nach $\{a,b,c\}$?
> $3^2 = 9$. Jedes der zwei Elemente wählt unabhängig einen der drei Werte; die Wahlfreiheit ist genau das, was die Definition erlaubt.

> [!question]- Was ist der Unterschied zwischen Zielmenge und Bild?
> Die Zielmenge $Y$ steht in der Angabe $f \colon X \to Y$. Das Bild $f(X) = \{f(x) \mid x \in X\}$ ist die Teilmenge der tatsächlich getroffenen Werte, also $f(X) \subseteq Y$.

## Verknüpfungen

- Braucht: [[Menge]], [[Kartesisches Produkt]]
- Führt zu: [[Bild und Urbild]], [[Injektiv]], [[Surjektiv]], [[Bijektiv]], [[Komposition]], [[Umkehrabbildung]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/02_Abbildungen.md`

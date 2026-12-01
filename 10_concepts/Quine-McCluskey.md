---
title: "Quine-McCluskey"
aliases: ["Quine-McCluskey algorithm", "QMC", "Quine-McCluskey-Verfahren"]
tags: [rs]
status: draft
source: "RS, VL05 (WS26/27)"
sisyphus: "ws26/RS/Vorlesungen/VL05.pdf"
requires: ["[[Wahrheitstabelle]]", "[[Karnaugh-Veitch-Diagramm]]"]
leads_to: ["[[Programmierbare Bausteine]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RS, VL05 (WS26/27)

# Quine-McCluskey

**In einem Satz.** Das Verfahren von Quine-McCluskey minimiert boolesche Funktionen systematisch durch wiederholtes Zusammenfassen von Termen, die sich in genau einem Bit unterscheiden.

## Lesen & Schreiben

- Liest man: „QM-Verfahren“, „Primimplikant“, „PI-Tafel“, „Kernimplikant“
- Symbole: Minterme als Bitmuster, „$-$“ für eine eliminierte Variable, $\sum m(\dots)$ für die Einsmenge
- Englisch: Quine-McCluskey algorithm · prime implicant chart · essential prime implicant
- Nicht verwechseln mit: [[Karnaugh-Veitch-Diagramm]] — gleiche Idee, aber grafisch und nur für wenige Variablen

## Definition

> [!abstract] Quine-McCluskey — Kap. 6
> Das Verfahren hat zwei Schritte.
>
> **1. Alle Primimplikanten berechnen.** Starte mit der Liste $L_0$ aller Minterme zu den einschlägigen Indizes. Ein Minterm wird als Bitmuster geschrieben, freie Stellen als „$-$“. Für $i = 0,1,2,\dots$ bilde
> $$
> L_{i+1} = \{\, m \mid \exists x_j \colon \{m x_j,\ m \overline{x_j}\} \subseteq L_i \,\}.
> $$
> Zwei Terme verschmelzen also, wenn sie sich in genau einer Bitstelle unterscheiden; diese Stelle wird zu „$-$“. Ein Term aus $L_i$, der in $L_{i+1}$ keine echte Verkürzung hat, ist ein **Primimplikant** (PI). Das wiederholt sich, bis $L_i$ leer ist.
>
> **2. Minimale Überdeckung wählen.** Die PI-Tafel hat eine Zeile pro Primimplikant und eine Spalte pro Eins der Funktion. Ein Eintrag 1 bedeutet: Dieser PI überdeckt diese Eins. Ein **Kernimplikant** ist der einzige PI in einer Spalte; er muss gewählt werden. Danach streicht man überdeckte Spalten und überdeckte Zeilen und wählt heuristisch weiter, bis alle Einsen überdeckt sind.
>
> Die Suche nach einer kostenminimalen Überdeckung ist im Allgemeinen NP-schwer; das Verfahren liefert mit der Heuristik eine gute, nicht immer die optimale Lösung.

> [!info] Varianten
> Werden nur die Literale gezählt, ist ein Minimalpolynom kostenminimal. Für PLAs zählt stattdessen die Zahl der verwendeten Monome; dort kann eine Darstellung mit mehr Literalen, aber gemeinsam genutzten Monomen günstiger sein.

## Bild

Quine-McCluskey ist das KV-Diagramm ohne Papier: Statt Blöcke zu sehen, werden Bitmuster paarweise verglichen. Jede Verschmelzung entspricht einer Kante im Würfel der Belegungen; ein Primimplikant ist ein maximaler Unterwürfel, der ganz in der Einsmenge liegt. Die PI-Tafel löst anschließend das Überdeckungsproblem.

## Beispiele

> [!example] Vier Minterme, zwei Primimplikanten
> Für $f(x,y,z) = \sum m(0,2,5,7)$ lauten die Minterme $000$, $010$, $101$, $111$.
> - $000$ und $010$ unterscheiden sich in $y$, also entsteht $0{-}0$, das ist $\neg x \land \neg z$.
> - $101$ und $111$ unterscheiden sich in $y$, also entsteht $1{-}1$, das ist $x \land z$.
>
> Weitere Verschmelzungen gibt es nicht. Die PI-Tafel
>
> | PI | 0 | 2 | 5 | 7 |
> |---|---|---|---|---|
> | $\neg x \land \neg z$ | 1 | 1 | 0 | 0 |
> | $x \land z$ | 0 | 0 | 1 | 1 |
>
> hat in jeder Spalte genau eine Eins. Beide Primimplikanten sind Kernimplikanten, und es gilt $f = \neg x \land \neg z \lor x \land z$.

> [!example] Zwei Runden bis zum Primimplikanten
> Für $f(x,y) = \sum m(0,1,2,3)$ sind alle vier Belegungen Eins. Erste Runde: $00$ und $01$ ergeben $0{-}$, $10$ und $11$ ergeben $1{-}$. Zweite Runde: $0{-}$ und $1{-}$ ergeben ${-}{-}$. Der einzige Primimplikant ist die Konstante 1; die Funktion ist immer wahr. Das Beispiel zeigt, dass ein PI mehrere Verschmelzungsrunden braucht.

> [!failure] Zwei Bits auf einmal
> $000$ und $011$ unterscheiden sich in zwei Bitstellen. Wer sie direkt zu $0{-}{-}$ zusammenfasst, überspringt die notwendigen Zwischenschritte $001$ oder $010$. Nur wenn diese Minterme ebenfalls zur Einsmenge gehören, ist die Verkürzung zulässig; sonst entsteht ein Term, der auch eine Null überdeckt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Alle Primimplikanten aus einer Mintermliste berechnen und die Verschmelzungsrunden tabellarisch festhalten.
- **Aufgabentyp:** PI-Tafel aufstellen, Kernimplikanten markieren und eine minimale Überdeckung angeben.
- **Falle:** Du fasst Terme zusammen, die sich in zwei oder mehr Bits unterscheiden. Erlaubt ist genau ein Unterschied pro Schritt.
- **Falle:** Du hältst jeden Term der letzten Runde für einen Primimplikanten. Ein Term ist nur PI, wenn er in der nächsten Runde keine echte Verkürzung mehr hat.
- **Falle:** Du wählst nur Kernimplikanten und übersiehst restliche Einsen. Nach dem Streichen muss die Tafel vollständig abgedeckt sein.
- **Falle:** Du verwechselst die Zahl der Literale mit der Zahl der Monome. Für die Gatterkosten zählen beide, für ein PLA vor allem die Monome.
- **Falle:** Du erwartest, dass die Heuristik immer das Optimum findet. Die minimale Überdeckung ist im Allgemeinen ein hartes Problem.

## Selbsttest

> [!question]- Wann dürfen zwei Terme verschmolzen werden?
> Wenn sie sich in genau einer Bitstelle unterscheiden und beide in der aktuellen Liste stehen. Diese Stelle wird zur freien Stelle „$-$“.

> [!question]- Was ist ein Kernimplikant?
> Ein Primimplikant, der als einziger eine bestimmte Eins überdeckt. Er muss in jeder Überdeckung vorkommen.

> [!question]- Warum ist die zweite Phase nicht trivial?
> Weil aus vielen Primimplikanten eine kleine Teilmenge gewählt werden muss, die alle Einsen überdeckt. Dieses Überdeckungsproblem ist NP-schwer; die Vorlesung verwendet deshalb eine Heuristik.

## Verknüpfungen

- Braucht: [[Wahrheitstabelle]], [[Karnaugh-Veitch-Diagramm]]
- Führt zu: [[Programmierbare Bausteine]]
- In Sisyphus: `ws26/RS/Vorlesungen/VL05.pdf`

---
title: "Tupel"
aliases: ["tuple", "n-Tupel", "geordnetes Paar"]
tags: [math/discrete]
status: draft
source: "MafI1 VL01"
sisyphus: "ws26/MafI1/Vorlesungen/01_Mengen.md"
requires: ["[[Menge]]", "[[Kartesisches Produkt]]"]
leads_to: ["[[Relation]]", "[[Abbildung]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL01

# Tupel

**In einem Satz.** Ein $n$-Tupel ist eine geordnete Liste von $n$ Objekten; $(1,2) \neq (2,1)$.

## Lesen & Schreiben

- $(a_1, a_2, \dots, a_n)$: „$n$-Tupel mit den Komponenten $a_1$ bis $a_n$“.
- Namen nach Länge: Paar ($n=2$), Tripel ($n=3$), Quadrupel ($n=4$).
- $A^n = A \times A \times \dots \times A$ ($n$ Faktoren) ist die Menge aller $n$-Tupel über $A$; $\mathbb{R}^2$ und $\mathbb{R}^3$ sind die bekannten Fälle.
- Synonyme: geordnete Liste, Folge endlicher Länge · englisch: tuple
- Nicht verwechseln mit: [[Menge]] — dort ist die Reihenfolge bedeutungslos.

## Definition

> [!abstract] Tupel — Def 1.13, 1.15
> Ein $n$-Tupel ist ein geordnetes System von $n$ Objekten:
> $$(a_1, a_2, \dots, a_n).$$
> Zwei Tupel gleicher Länge sind gleich, wenn sie komponentenweise übereinstimmen:
> $$(a_1,\dots,a_n) = (b_1,\dots,b_n) \iff a_i = b_i \text{ für alle } i.$$
>
> Bestandteile:
> - **Position** — die Stelle $i$ gehört zum Objekt; Vertauschen ergibt im Allgemeinen ein anderes Tupel.
> - **Länge** — die Anzahl $n$ der Komponenten; Tupel verschiedener Länge sind nie gleich.
> - **Komponenten** — die einzelnen Objekte $a_i$, die selbst Tupel oder Mengen sein dürfen.

## Bild

Ein Tupel ist eine Reihe beschrifteter Fächer: Fach $1$, Fach $2$ und so weiter. Der Inhalt macht das Tupel aus, aber der Platz, in dem er liegt, gehört dazu — zwei Reihen mit denselben Objekten in anderer Reihenfolge sind verschiedene Tupel. Anders als bei einer Menge gibt es hier keine Auswahl, nur eine Anordnung.

## Beispiele

> [!example] Reihenfolge zählt
> $(1,2) \neq (2,1)$, obwohl beide Tupel dieselben Zahlen enthalten. Als Mengen wären $\{1,2\}$ und $\{2,1\}$ gleich; als Tupel sind sie es nicht.

> [!example] Punkte der Ebene
> Ein Punkt in $\mathbb{R}^2$ ist ein Paar $(x,y)$ mit $x,y \in \mathbb{R}$. Der Punkt $(3,-1)$ hat $x$-Koordinate $3$ und $y$-Koordinate $-1$; $(-1,3)$ ist ein anderer Punkt.

> [!example] Alle Paare über einer Menge
> Für $A = \{0,1\}$ ist
> $$A^2 = \{(0,0), (0,1), (1,0), (1,1)\},$$
> also $|A^2| = |A|^2 = 4$. Jedes Paar ist ein Element von $A^2$, die einzelnen Nullen und Einsen sind es nicht.

> [!failure] Kein Beispiel
> $(1,2) = \{1,2\}$ ist keine gültige Gleichheit: Links steht ein geordnetes Paar, rechts eine ungeordnete Menge. Aus der Mengenschreibweise folgte $\{1,2\} = \{2,1\}$ und damit $(1,2) = (2,1)$ — ein Widerspruch.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Tupel auf Gleichheit prüfen; $A^n$ auflisten und seine Mächtigkeit $|A|^n$ berechnen; Tupel als Punkte oder Koordinaten lesen.
- **Falle:** Tupel und Menge verwechseln. $(1,2)$ ist geordnet, $\{1,2\}$ nicht; die Klammerart entscheidet.
- **Falle:** Nur die enthaltenen Objekte vergleichen und die Reihenfolge ignorieren. Für Gleichheit muss jede Position passen.
- **Falle:** Tupel verschiedener Länge vergleichen. $(1,2)$ und $(1,2,3)$ sind nie gleich, auch wenn die ersten Komponenten übereinstimmen.
- **Falle:** $\mathbb{R}^2$ als Zahl lesen. Ein Element von $\mathbb{R}^2$ ist ein Paar, eine reelle Zahl ist keines.

## Selbsttest

> [!question]- Sind $(1,2,3)$ und $(1,2,3)$ gleich? Und $(1,2,3)$ und $(3,2,1)$?
> Das erste Paar ist gleich, das zweite nicht: Die Komponenten müssen an jeder Position übereinstimmen.

> [!question]- Wie viele Elemente hat $\{a,b\}^3$?
> $2^3 = 8$. Jede der drei Positionen wird unabhängig mit $a$ oder $b$ besetzt.

> [!question]- Warum ist $\{1,2\}$ kein Paar?
> Weil die Mengenklammern keine Ordnung festlegen. $\{1,2\}$ und $\{2,1\}$ bezeichnen dieselbe Menge, $(1,2)$ und $(2,1)$ nicht.

## Verknüpfungen

- Braucht: [[Menge]], [[Kartesisches Produkt]]
- Führt zu: [[Relation]], [[Abbildung]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/01_Mengen.md`

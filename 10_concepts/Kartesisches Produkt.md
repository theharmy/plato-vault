---
title: "Kartesisches Produkt"
aliases: ["cartesian product", "Produktmenge"]
tags: [math/discrete]
status: draft
source: "MafI1 VL01"
sisyphus: "ws26/MafI1/Vorlesungen/01_Mengen.md"
requires: ["[[Menge]]"]
leads_to: ["[[Tupel]]", "[[Relation]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL01

# Kartesisches Produkt

**In einem Satz.** Das kartesische Produkt $A \times B$ ist die Menge aller geordneten Paare $(a,b)$ mit $a \in A$ und $b \in B$.

## Lesen & Schreiben

- „$A \times B$“ liest man „$A$ kreuz $B$“; die Elemente heißen Paare, nicht Elemente von $A$ oder $B$.
- Symbole: $\times$, $(a,b)$, $A \times B$, $\mathbb{R}^2 = \mathbb{R} \times \mathbb{R}$.
- Synonyme: Produktmenge, Kreuzprodukt (nicht mit dem Vektorprodukt verwechseln) · englisch: cartesian product
- Nicht verwechseln mit: [[Tupel]] — das Paar ist der einfachste Fall eines Tupels.

## Definition

> [!abstract] Kartesisches Produkt — Def 1.14
> Für Mengen $A$ und $B$ ist
> $$A \times B = \{(a,b) \mid a \in A,\ b \in B\}$$
> die Menge aller geordneten Paare mit erster Komponente aus $A$ und zweiter aus $B$.
>
> Bestandteile:
> - Die Paare sind **geordnet**: $(a,b) = (a',b')$ gilt genau dann, wenn $a = a'$ und $b = b'$.
> - Die Reihenfolge der Faktoren zählt: $A \times B$ und $B \times A$ sind im Allgemeinen verschieden.
> - Für endliche Mengen gilt $|A \times B| = |A| \cdot |B|$.

> [!info] Varianten
> Mehrfache Produkte schreibt man als $A \times B \times C$ oder kurz $A^3$ für $A \times A \times A$. Die Elemente heißen dann Tripel statt Paare.

## Bild

Das kartesische Produkt ist ein Koordinatensystem aus zwei Mengen: Jede Wahl einer ersten und einer zweiten Komponente ergibt genau einen Punkt. Deshalb hat die Ebene $\mathbb{R}^2$ zwei Achsen — die erste Komponente die waagerechte, die zweite die senkrechte. Die Reihenfolge der Achsen gehört zur Konstruktion, nicht zur Schreibweise.

## Beispiele

> [!example] Zwei kleine Mengen
> Mit $A = \{1,2\}$ und $B = \{a,b\}$:
> $$A \times B = \{(1,a), (1,b), (2,a), (2,b)\}.$$
> Es sind $2 \cdot 2 = 4$ Paare; jedes Paar ist ein Element von $A \times B$, nicht $1$ oder $a$ allein.

> [!example] Die Ebene als Produkt
> $\mathbb{R}^2 = \mathbb{R} \times \mathbb{R}$ ist die Menge aller Zahlenpaare $(x,y)$. Der Punkt $(3,-1)$ ist ein Element von $\mathbb{R}^2$; die Zahl $3$ allein ist keines.

> [!example] Produkt mit einer leeren Menge
> $A \times \emptyset = \emptyset$ für jedes $A$: Es gibt keine zweite Komponente, also kein Paar. Entsprechend ist $|A \times \emptyset| = |A| \cdot 0 = 0$.

> [!failure] Kein Beispiel
> $A \times B = B \times A$ gilt nicht allgemein. Mit $A = \{1\}$ und $B = \{2\}$ ist $A \times B = \{(1,2)\}$, aber $B \times A = \{(2,1)\}$ — verschiedene Paare, also verschiedene Mengen.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** $A \times B$ vollständig auflisten; Mächtigkeiten multiplizieren; Teilmengen von $A \times B$ angeben — das sind [[Relation]]en.
- **Falle:** Ein Paar $(a,b)$ mit dem Element $a$ oder $b$ verwechseln. $(1,a)$ ist ein neues Objekt, kein Element von $A$.
- **Falle:** $A \times B$ und $B \times A$ gleichsetzen. Nur bei $A = B$ oder $A = \emptyset$ stimmen sie überein.
- **Falle:** $|A \times B|$ als $|A| + |B|$ berechnen. Bei unabhängigen Komponenten werden die Anzahlen multipliziert.
- **Falle:** $\mathbb{R}^2$ mit $\mathbb{R}$ identifizieren. Die Ebene besteht aus Paaren, die Gerade aus Zahlen.

## Selbsttest

> [!question]- Wie viele Elemente hat $\{1,2,3\} \times \{0,1\}$?
> Sechs, denn $3 \cdot 2 = 6$. Es sind alle Paare $(i,j)$ mit $i \in \{1,2,3\}$ und $j \in \{0,1\}$.

> [!question]- Ist $(1,2)$ ein Element von $\{1,2\} \times \{1,2\}$?
> Ja. Beide Komponenten liegen in $\{1,2\}$, also gehört das Paar zum Produkt. Auch $(2,1)$ gehört dazu, und es ist ein anderes Element.

> [!question]- Warum ist $\mathbb{R} \times \emptyset$ leer?
> Weil kein Paar eine zweite Komponente aus $\emptyset$ haben kann. Ohne zweite Komponente gibt es kein Paar.

## Verknüpfungen

- Braucht: [[Menge]]
- Führt zu: [[Tupel]], [[Relation]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/01_Mengen.md`

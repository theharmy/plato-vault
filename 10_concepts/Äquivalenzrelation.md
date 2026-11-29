---
title: "Äquivalenzrelation"
aliases: ["equivalence relation", "Äquivalenz"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03a"
sisyphus: "ws26/MafI1/Vorlesungen/03a_Relationen.md"
requires: ["[[Relation]]", "[[Menge]]"]
leads_to: ["[[Äquivalenzklasse]]", "[[Ordnungsrelation]]", "[[Modulare Arithmetik]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03a

# Äquivalenzrelation

**In einem Satz.** Eine Äquivalenzrelation ist reflexiv, symmetrisch und transitiv.

## Lesen & Schreiben

- Liest man: „$x$ ist äquivalent zu $y$“, geschrieben $x \sim y$ statt $(x,y) \in R$
- Symbole: $\sim$, $\equiv$, $=_M$; die drei Eigenschaften als Kurzschrift R-S-T
- Synonyme: Äquivalenz · englisch: equivalence relation
- Nicht verwechseln mit: [[Ordnungsrelation]] — dort steht Antisymmetrie statt Symmetrie

## Definition

> [!abstract] Äquivalenzrelation — Def 1.41
> Sei $R \subset X \times X$ eine homogene Relation. $R$ heißt **Äquivalenzrelation**, wenn sie
> - **reflexiv** ist: $\forall x \in X : (x,x) \in R$,
> - **symmetrisch** ist: $\forall x,y \in X : (x,y) \in R \Rightarrow (y,x) \in R$,
> - **transitiv** ist: $\forall x,y,z \in X : (x,y) \in R \land (y,z) \in R \Rightarrow (x,z) \in R$.
>
> Für Äquivalenzrelationen schreibt man statt $(x,y) \in R$ häufig $x \sim y$.
>
> Bestandteile:
> - Alle drei Eigenschaften gelten auf derselben Grundmenge $X$
> - Reflexivität liefert die Diagonale, Symmetrie die Rückrichtung jedes Paares, Transitivität die Verkettung

> [!info] Varianten
> Die Vorlesung notiert $\sim$ für beliebige Äquivalenzrelationen. Für die Gleichheit $=_M$ schreibt man weiter $=$, weil sie der Prototyp ist.

## Bild

Eine Äquivalenzrelation ist ein **Vergröberungsfilter**: Sie erklärt Elemente für ununterscheidbar, die ein gemeinsames Merkmal teilen — gleicher Rest, gleicher Geburtstag, gleiche Farbe. Reflexiv heißt „jedes Element gleicht sich selbst“, symmetrisch „Gleichheit ist keine Einbahnstraße“, transitiv „gleiche Merkmale verketten sich“. Der Preis: Man verliert Details innerhalb einer Klasse und behält nur das Merkmal.

## Beispiele

> [!example] Kongruenz modulo $m$
> Auf $\mathbb{Z}$ sei $a \equiv b \pmod m :\iff m \mid (a-b)$.
> - Reflexiv: $m \mid 0$, also $a \equiv a$.
> - Symmetrisch: aus $m \mid (a-b)$ folgt $m \mid (b-a)$.
> - Transitiv: aus $a-b = km$ und $b-c = lm$ folgt $a-c = (k+l)m$.
>
> Also ist $\equiv \pmod m$ eine Äquivalenzrelation. Für $m = 3$ gilt $7 \equiv 1$, denn $3 \mid 6$.

> [!example] Gleichheit auf einer Menge
> $=_M = \{(x,x) \mid x \in M\}$ ist reflexiv, symmetrisch und transitiv. Sie ist die feinste Äquivalenzrelation auf $M$: Jede Klasse enthält genau ein Element.

> [!example] Gleicher Rest beim Teilen
> Auf $X = \{0,1,\dots,11\}$ sei $a \sim b :\iff a \bmod 4 = b \bmod 4$. Dann liegen $1, 5, 9$ in einer Klasse, $2, 6, 10$ in einer anderen. Die Merkmalsfunktion $a \mapsto a \bmod 4$ entscheidet über die Zugehörigkeit.

> [!failure] „$\le$“ ist keine Äquivalenzrelation
> Auf $\mathbb{Z}$ ist $\le$ reflexiv und transitiv, aber nicht symmetrisch: $3 \le 5$ gilt, $5 \le 3$ nicht. Die Symmetrie ist genau die Eigenschaft, die eine Ordnung von einer Äquivalenzrelation trennt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Drei Eigenschaften einzeln nachweisen, meist mit einem $\varepsilon$- oder Rest-Argument; jede Eigenschaft braucht einen eigenen Satz.
- **Aufgabentyp:** Entscheiden, ob eine gegebene Relation Äquivalenzrelation ist — ein Gegenbeispiel genügt zum Widerlegen.
- **Falle:** Symmetrie und Antisymmetrie verwechseln. Beide gleichzeitig erfüllen nur Relationen, deren Paare fast alle auf der Diagonalen liegen.
- **Falle:** Reflexivität auf der falschen Menge prüfen. „$x$ hat dieselbe Mutter wie $x$“ ist auf der Menge der Menschen reflexiv, auf der Menge der Mütter nicht sinnvoll.
- **Falle:** Transitivität für selbstverständlich halten. „$x$ ist mit $y$ befreundet“ ist symmetrisch und meist nicht transitiv.

## Selbsttest

> [!question]- Warum reicht ein einziges Gegenbeispiel, um eine Äquivalenzrelation zu widerlegen?
> Weil die Definition Allaussagen enthält. Ein Paar, das die Symmetrie verletzt, macht die Allaussage falsch — die anderen Eigenschaften retten die Definition nicht.

> [!question]- Ist die leere Relation auf einer nichtleeren Menge eine Äquivalenzrelation?
> Nein. Sie ist symmetrisch und transitiv, aber nicht reflexiv, weil kein $(x,x)$ enthalten ist.

> [!question]- Warum ist Gleichheit die feinste Äquivalenzrelation?
> Ihre Klassen sind einelementig. Jede andere Äquivalenzrelation auf derselben Menge fasst zusätzlich Elemente zusammen, hat also gröbere Klassen.

## Verknüpfungen

- Braucht: [[Relation]], [[Menge]]
- Führt zu: [[Äquivalenzklasse]], [[Ordnungsrelation]], [[Modulare Arithmetik]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03a_Relationen.md`

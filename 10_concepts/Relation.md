---
title: "Relation"
aliases: ["relation", "binäre Relation", "binary relation"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03a"
sisyphus: "ws26/MafI1/Vorlesungen/03a_Relationen.md"
requires: ["[[Menge]]", "[[Kartesisches Produkt]]", "[[Tupel]]"]
leads_to: ["[[Äquivalenzrelation]]", "[[Ordnungsrelation]]", "[[Hüllen]]", "[[Abbildung]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03a

# Relation

**In einem Satz.** Eine Relation auf $A$ ist eine Teilmenge von $A \times A$.

## Lesen & Schreiben

- Liest man: „$x$ steht in Relation $R$ zu $y$“, geschrieben $xRy$ oder $(x,y) \in R$
- Symbole: $R \subset M \times N$, $xRy$, $R^{-1} = \{(y,x) \mid (x,y) \in R\}$
- Synonyme: binäre Relation · englisch: relation
- Nicht verwechseln mit: [[Abbildung]] — jede Abbildung ist eine Relation, aber nicht umgekehrt

## Definition

> [!abstract] Relation — Def 1.40
> Seien $M$ und $N$ Mengen. Eine **Relation** $R$ zwischen $M$ und $N$ ist eine Teilmenge des kartesischen Produkts:
> $$R \subset M \times N.$$
> Die Elemente von $R$ sind geordnete Paare $(x,y)$ mit $x \in M$ und $y \in N$. Statt $(x,y) \in R$ schreibt man auch $xRy$.
>
> Bestandteile:
> - **Grundmengen** $M$ und $N$ — ohne sie ist $R$ nur eine Menge von Paaren
> - **homogen**: $M = N$, also $R \subset M \times M$; **heterogen**: $M \neq N$
> - **Stelligkeit**: $R \subset M_1 \times \dots \times M_n$ heißt $n$-stellig; Gegenstand der Vorlesung sind die binären Fälle $n = 2$

> [!info] Varianten
> Manche Texte nennen nur homogene Relationen „Relation auf $A$“ und sprechen sonst von „Relation zwischen $M$ und $N$“. Die Vorlesung trennt das über die Wörter homogen und heterogen.

## Bild

Eine Relation ist ein **Häkchenmuster in einer Tabelle**: Zeilen sind die Elemente von $M$, Spalten die von $N$, und $(x,y) \in R$ bedeutet ein Häkchen in Zeile $x$, Spalte $y$. Die Relation ist die Menge der Häkchen, nicht die Tabelle. Deshalb ist „$<$“ keine Rechenvorschrift, sondern die Menge aller Paare $(x,y)$ mit $x < y$ — unendlich viele, aber festgelegt.

## Beispiele

> [!example] „Kleiner“ auf $\mathbb{Z}$
> $$<_{\mathbb{Z}} \;=\; \{(x,y) \in \mathbb{Z} \times \mathbb{Z} \mid x < y\}.$$
> Es gilt $<_{\mathbb{Z}} \subset \mathbb{Z} \times \mathbb{Z}$, also ist $<_{\mathbb{Z}}$ homogen. Konkret: $(3,5) \in {<_{\mathbb{Z}}}$, aber $(5,3) \notin {<_{\mathbb{Z}}}$. Die übliche Schreibweise $3 < 5$ ist nur eine Abkürzung für $(3,5) \in {<_{\mathbb{Z}}}$.

> [!example] Gleichheit als Relation
> $$=_M \;=\; \{(x,x) \mid x \in M\} \subset M \times M.$$
> Die Gleichheit ist die Menge aller Paare mit identischen Einträgen. Auf $M = \{1,2,3\}$ ist $=_M = \{(1,1),(2,2),(3,3)\}$.

> [!example] Teilbarkeit auf $\{1,\dots,6\}$
> $R = \{(a,b) \mid a \text{ teilt } b\}$ ergibt
> $$R = \{(1,1),(1,2),(1,3),(1,4),(1,5),(1,6),(2,2),(2,4),(2,6),(3,3),(3,6),(4,4),(5,5),(6,6)\}.$$
> Jede Zahl teilt sich selbst, deshalb liegt jedes Diagonalpaar in $R$; $2$ teilt $3$ nicht, also fehlt $(2,3)$.

> [!failure] Relation, aber keine Abbildung
> $R = \{(1,a),(1,b)\} \subset \{1\} \times \{a,b\}$ ist eine wohldefinierte Relation. Als Abbildung scheitert sie, weil dem Element $1$ zwei Bilder zugeordnet sind — es fehlt die Rechtseindeutigkeit.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Relationen auf endlichen Mengen angeben, Paare aufzählen, Eigenschaften (reflexiv, symmetrisch, transitiv, total) nachrechnen, Anzahl bestimmen.
- **Aufgabentyp:** Anzahl aller Relationen auf $|A| = n$: es gibt $2^{n^2}$ Teilmengen von $A \times A$.
- **Falle:** Richtung der Paare. $(x,y) \in R$ ist nicht $(y,x) \in R$; bei Symmetrie wird genau diese Vertauschung gefordert.
- **Falle:** Grundmenge vergessen. Dieselbe Paarmenge kann auf $A$ reflexiv und auf einer größeren Menge $B \supset A$ nicht reflexiv sein.
- **Falle:** „total“ mit „alle Paare enthalten“ verwechseln. Total heißt: je zwei Elemente sind vergleichbar, nicht dass $R = A \times A$.

## Selbsttest

> [!question]- Warum ist eine Relation dasselbe wie eine Menge geordneter Paare?
> Weil $R \subset M \times N$ definiert ist und die Elemente von $M \times N$ genau die Paare $(x,y)$ sind. Die Schreibweise $xRy$ ändert daran nichts.

> [!question]- Was unterscheidet homogen und heterogen?
> Homogen heißt $M = N$, die Relation bleibt in einer Menge. Heterogen heißt $M \neq N$, sie verbindet zwei verschiedene Mengen.

> [!question]- Ist jede Relation eine Abbildung?
> Nein. Eine Abbildung braucht linkstotal und rechtseindeutig; eine Relation darf einem $x$ kein oder mehrere $y$ zuordnen.

## Verknüpfungen

- Braucht: [[Menge]], [[Kartesisches Produkt]], [[Tupel]]
- Führt zu: [[Äquivalenzrelation]], [[Ordnungsrelation]], [[Hüllen]], [[Abbildung]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03a_Relationen.md`

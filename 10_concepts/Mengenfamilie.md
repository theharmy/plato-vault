---
title: "Mengenfamilie"
aliases: ["family of sets", "indizierte Familie", "Indexmenge"]
tags: [math/discrete]
status: draft
source: "MafI1 VL01"
sisyphus: "ws26/MafI1/Vorlesungen/01_Mengen.md"
requires: ["[[Menge]]", "[[Mengenoperation]]"]
leads_to: ["[[Mengengesetze]]", "[[Wahrscheinlichkeitsraum]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL01

# Mengenfamilie

**In einem Satz.** Eine Mengenfamilie ist eine durch eine Indexmenge beschriftete Sammlung von Mengen.

## Lesen & Schreiben

- $(M_i)_{i \in I}$: „Familie der $M_i$ mit Indexmenge $I$“; $i$ heißt Index, $M_i$ das Glied zum Index $i$.
- Verallgemeinerte Operationen: $\bigcup_{i \in I} M_i$ und $\bigcap_{i \in I} M_i$.
- Symbole: $I$, $M_i$, $\bigcup$, $\bigcap$.
- Synonyme: indizierte Familie, Mengensystem (wenn die Reihenfolge keine Rolle spielt) · englisch: family of sets, indexed family
- Nicht verwechseln mit: [[Potenzmenge]] — eine Familie ist eine Auswahl von Mengen, die Potenzmenge sammelt alle Teilmengen einer festen Menge.

## Definition

> [!abstract] Mengenfamilie
> Sei $I$ eine Menge, die **Indexmenge**. Eine Mengenfamilie über $I$ ist eine Zuordnung, die jedem $i \in I$ eine Menge $M_i$ gibt; geschrieben $(M_i)_{i \in I}$. Für sie definiert man
> $$\bigcup_{i \in I} M_i = \{x \mid \exists i \in I : x \in M_i\}, \qquad \bigcap_{i \in I} M_i = \{x \mid \forall i \in I : x \in M_i\}.$$
>
> Bestandteile:
> - **Indexmenge** $I$ — die Beschriftung; sie darf endlich, abzählbar oder überabzählbar sein.
> - **Glieder** $M_i$ — die einzelnen Mengen; sie dürfen sich wiederholen und müssen nicht verschieden sein.
> - **Familie vs. Menge** — bei einer Familie zählt der Index, nicht nur der Wert: $M_i$ und $M_j$ mit $i \neq j$ dürfen gleich sein und bleiben zwei Glieder.

## Bild

Eine Mengenfamilie ist ein Regal mit nummerierten Fächern, in denen je eine Menge liegt. Die Nummer gehört zum Fach, nicht zum Inhalt: Zwei Fächer dürfen dieselbe Menge enthalten, und das Regal bleibt ein Regal mit zwei Fächern. Die verallgemeinerte Vereinigung liest alle Fächer zusammen aus, der verallgemeinerte Schnitt behält nur, was in jedem Fach liegt.

## Beispiele

> [!example] Endliche Familie
> Mit $I = \{1,2,3\}$ und $M_i = \{i\}$ gilt
> $$\bigcup_{i \in I} M_i = \{1,2,3\}, \qquad \bigcap_{i \in I} M_i = \emptyset,$$
> weil kein Element in allen drei einelementigen Mengen liegt.

> [!example] Aufsteigende Familie über $\mathbb{N}$
> Für $M_n = \{0,1,\dots,n\}$ mit $n \in \mathbb{N}$ ist
> $$\bigcup_{n \in \mathbb{N}} M_n = \mathbb{N}, \qquad \bigcap_{n \in \mathbb{N}} M_n = \{0\},$$
> denn $0$ liegt in jedem $M_n$, jede andere Zahl $k$ fehlt ab $M_{k-1}$.

> [!example] Zwei gleiche Glieder
> Mit $I = \{1,2\}$ und $M_1 = M_2 = \{5\}$ ist die Familie $(M_1, M_2)$ von der Menge $\{M_1, M_2\} = \{\{5\}\}$ zu unterscheiden: Die Familie hat zwei Glieder, die Menge der Glieder nur eines.

> [!failure] Kein Beispiel
> „Eine Mengenfamilie ist einfach eine Menge von Mengen“ greift zu kurz: Eine Menge zählt jedes Objekt einmal, eine Familie zählt jeden Index. Bei $\{M_1, M_2\}$ mit $M_1 = M_2$ verschwindet ein Glied, in der Familie nicht.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Verallgemeinerte Vereinigung oder Schnitt ausrechnen; eine Familie explizit als $(M_i)_{i \in I}$ schreiben; Indexmenge passend wählen.
- **Falle:** $\bigcup$ und $\bigcap$ vertauschen. Die Vereinigung sammelt alles, was irgendwo vorkommt, der Schnitt nur, was überall vorkommt.
- **Falle:** Bei $\bigcap_{i \in I} M_i$ einen Index vergessen. Ein einziges $M_i$ ohne $x$ schließt $x$ aus.
- **Falle:** Die Familie mit der Menge ihrer Glieder identifizieren. Bei doppelten Gliedern stimmen die Anzahlen nicht überein.
- **Falle:** Die Indexmenge für Nebensache halten. Sie bestimmt, über welche Mengen tatsächlich läuft — auch bei unendlich vielen.

## Selbsttest

> [!question]- Was ist der Unterschied zwischen $(M_i)_{i \in I}$ und $\{M_i \mid i \in I\}$?
> Die Familie zählt Indizes, die Menge zählt Werte. Bei gleichen Gliedern hat die Familie mehr Einträge als die Menge Elemente.

> [!question]- Warum ist $\bigcap_{i \in \{1,2,3\}} \{i\}$ leer?
> Weil kein Element in allen drei Mengen gleichzeitig liegt. Der Schnitt verlangt Zugehörigkeit zu jedem Glied.

> [!question]- Wozu braucht man eine Indexmenge?
> Zur Beschriftung der Glieder. Sie erlaubt, einzelne Mengen anzusprechen und über sie zu quantifizieren, auch wenn viele Glieder gleich aussehen.

## Verknüpfungen

- Braucht: [[Menge]], [[Mengenoperation]]
- Führt zu: [[Mengengesetze]], [[Wahrscheinlichkeitsraum]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/01_Mengen.md`

---
title: "Menge"
aliases: ["set", "Mengen"]
tags: [math/discrete]
status: draft
source: "MafI1 VL01"
sisyphus: "ws26/MafI1/Vorlesungen/01_Mengen.md"
requires: ["[[Aussage]]"]
leads_to: ["[[Mengenoperation]]", "[[Potenzmenge]]", "[[Kartesisches Produkt]]", "[[Tupel]]", "[[Mengengesetze]]", "[[Mächtigkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL01

# Menge

**In einem Satz.** Eine Menge ist eine Zusammenfassung unterscheidbarer Objekte, ohne Reihenfolge und ohne Mehrfachzählung.

## Lesen & Schreiben

- Liest man: „$x \in M$“ als „$x$ ist Element von $M$“, „$x \notin M$“ als „$x$ ist kein Element von $M$“.
- Aufzählend: $M = \{1,2,3\}$; beschreibend: $M = \{x \in \mathbb{Z} \mid x \ge 0\}$ — „alle $x$ aus $\mathbb{Z}$, für die $x \ge 0$ gilt“.
- Symbole: $\in$, $\notin$, $\emptyset = \{\}$, $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{R}$.
- Synonyme: Sammlung, Kollektion · englisch: set
- Nicht verwechseln mit: [[Tupel]] — dort zählt die Reihenfolge.

## Definition

> [!abstract] Menge — Def 1.1
> Eine Menge $M$ ist eine Zusammenfassung unterscheidbarer Objekte. Für sie gilt:
>
> - Die Reihenfolge der Nennung ist bedeutungslos: $\{1,2\} = \{2,1\}$.
> - Mehrfachnennung zählt einmal: $\{1,1\} = \{1\}$.
> - Für jedes Objekt $x$ ist entschieden, ob es dazugehört: $x \in M$ oder $x \notin M$.
>
> Bestandteile:
> - **Elemente** — die Objekte, aus denen die Menge besteht; auch Mengen dürfen Elemente sein.
> - **Grundmenge** — bei der beschreibenden Schreibweise $\{x \in M \mid P(x)\}$ die Menge, aus der $x$ stammt.
> - **Eigenschaft** $P(x)$ — eine Aussage über $x$, die für jedes $x$ wahr oder falsch ist.

> [!info] Varianten
> Der Kurs schreibt $\subset$ für „Teilmenge“ und lässt $\subseteq$ weg; $\subset$ schließt Gleichheit also ein. Bücher unterscheiden oft $\subseteq$ und $\subsetneq$.

## Bild

Eine Menge ist ein Behältnis ohne Etiketten und ohne Ordnung: Man greift hinein und kann nur fragen, ob ein Objekt darin liegt oder nicht. Zwei Behältnisse mit demselben Inhalt sind derselbe Behälter — deshalb beschreiben $\{1,2,3\}$ und $\{3,2,1,1\}$ dieselbe Menge. Alles Weitere, Reihenfolge und Zahl der Nennungen, ist Schreibweise und nicht Inhalt.

## Beispiele

> [!example] Beschreibend statt aufzählend
> $$\{x \in \mathbb{Z} \mid x^2 = 4\} = \{-2, 2\}.$$
> Die Grundmenge entscheidet mit: Über $\mathbb{N}$ wäre die Lösungsmenge $\{2\}$.

> [!example] Kurzform mit Ausdruck links vom Strich
> $\{2k \mid k \in \mathbb{N}\}$ ist die Menge der geraden natürlichen Zahlen, ausgeschrieben
> $$\{n \in \mathbb{N} \mid \exists k \in \mathbb{N} : n = 2k\}.$$
> Links steht ein Term, keine Variable; gelesen wird „alle $2k$ mit $k \in \mathbb{N}$“.

> [!example] Gleichheit durch gleiche Elemente
> $\{1,2,3\} = \{3,1,2,2\}$, weil beide Mengen genau $1$, $2$ und $3$ enthalten. Reihenfolge und doppelte Nennung sind kein Unterschied.

> [!failure] Kein Beispiel
> $\{x \mid x \notin x\}$ ist ohne Grundmenge keine Menge: Für $A = \{x \mid x \notin x\}$ folgt $A \in A \iff A \notin A$. Die Grundmenge ist Pflicht, nicht Beiwerk.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Elemente einer beschreibenden Menge auflisten; entscheiden, ob $x \in M$ gilt; Gleichheit zweier Mengen über zwei Inklusionen zeigen.
- **Falle:** $\emptyset$ und $\{0\}$ verwechseln. $\emptyset$ hat kein Element, $\{0\}$ hat eines, nämlich $0$; es gilt $\emptyset \subset \{0\}$.
- **Falle:** $\{1,2\}$ als geordnete Liste lesen. Die Reihenfolge ist egal — für Ordnung brauchst du [[Tupel]].
- **Falle:** Bei $\{x \in M \mid P(x)\}$ die Grundmenge weglassen oder falsch wählen; die Lösung hängt an $M$.
- **Falle:** $\{2k \mid k \in \mathbb{N}\}$ als Menge der $k$ lesen. Die Elemente sind die Werte $2k$.

## Selbsttest

> [!question]- Wie viele Elemente hat $\{1,1,2\}$?
> Zwei. Mehrfachnennungen zählen einmal, also $\{1,1,2\} = \{1,2\}$.

> [!question]- Warum ist $\{x \mid x \ge 0\}$ als Mengenangabe problematisch?
> Es fehlt die Grundmenge. Über $\mathbb{N}$ ist die Menge $\{0,1,2,\dots\}$, über $\mathbb{R}$ das Intervall $[0,\infty)$; ohne Grundmenge drohen Paradoxien.

> [!question]- Gilt $\{1,2\} = \{2,1\}$ und $(1,2) = (2,1)$?
> Nur die erste Gleichung. Mengen sind ungeordnet, Tupel geordnet.

## Verknüpfungen

- Braucht: [[Aussage]]
- Führt zu: [[Mengenoperation]], [[Potenzmenge]], [[Kartesisches Produkt]], [[Tupel]], [[Mengengesetze]], [[Mächtigkeit]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/01_Mengen.md`

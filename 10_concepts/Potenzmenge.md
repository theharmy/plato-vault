---
title: "Potenzmenge"
aliases: ["power set", "Teilmengensystem"]
tags: [math/discrete]
status: draft
source: "MafI1 VL01"
sisyphus: "ws26/MafI1/Vorlesungen/01_Mengen.md"
requires: ["[[Menge]]", "[[Mengenoperation]]"]
leads_to: ["[[Mächtigkeit]]", "[[Relation]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL01

# Potenzmenge

**In einem Satz.** Die Potenzmenge von $M$ ist die Menge aller Teilmengen von $M$.

## Lesen & Schreiben

- $\mathcal{P}(M)$: „Potenzmenge von $M$“; manche Texte schreiben $2^{M}$ oder $\mathfrak{P}(M)$.
- Die Elemente von $\mathcal{P}(M)$ sind **Mengen**, nicht die Elemente von $M$.
- Symbole: $\mathcal{P}(M)$, $\subset$, $\emptyset$.
- Synonyme: Teilmengensystem · englisch: power set
- Nicht verwechseln mit: [[Mächtigkeit]] — $\mathcal{P}(M)$ ist eine Menge, $|\mathcal{P}(M)|$ eine Zahl.

## Definition

> [!abstract] Potenzmenge
> Für eine Menge $M$ ist die Potenzmenge
> $$\mathcal{P}(M) = \{A \mid A \subset M\}$$
> die Menge aller Teilmengen von $M$.
>
> Bestandteile:
> - $\emptyset \in \mathcal{P}(M)$ und $M \in \mathcal{P}(M)$ — die leere Menge und $M$ selbst sind immer dabei.
> - Jedes Element von $\mathcal{P}(M)$ ist eine Teilmenge von $M$, also selbst eine Menge.
> - Für endliches $M$ gilt $|\mathcal{P}(M)| = 2^{|M|}$: Jedes Element von $M$ wird unabhängig mit „drin“ oder „nicht drin“ entschieden.

## Bild

Die Potenzmenge macht aus einem Vorrat von Elementen einen Katalog aller möglichen Auswahlen. Jedes Element von $M$ bekommt einen Schalter mit zwei Stellungen, und jede Stellungskombination ist genau eine Teilmenge. Deshalb verdoppelt jedes zusätzliche Element die Anzahl der Teilmengen — der Name „Potenz“menge kommt von $2^{|M|}$.

## Beispiele

> [!example] Zwei Elemente
> Für $M = \{1,2\}$ ist
> $$\mathcal{P}(M) = \{\emptyset, \{1\}, \{2\}, \{1,2\}\},$$
> also $|\mathcal{P}(M)| = 4 = 2^2$. Die Menge $M$ selbst und die leere Menge sind mitgezählt.

> [!example] Leere Menge
> $\mathcal{P}(\emptyset) = \{\emptyset\}$. Die Potenzmenge der leeren Menge ist nicht leer, sondern enthält genau ein Element, nämlich $\emptyset$; damit ist $|\mathcal{P}(\emptyset)| = 2^0 = 1$.

> [!example] Drei Elemente
> Für $M = \{a,b,c\}$ hat $\mathcal{P}(M)$ die acht Teilmengen
> $$\emptyset, \{a\}, \{b\}, \{c\}, \{a,b\}, \{a,c\}, \{b,c\}, \{a,b,c\}.$$
> Sortiert nach Größe: eine mit $0$, drei mit $1$, drei mit $2$, eine mit $3$ Elementen.

> [!failure] Kein Beispiel
> $\mathcal{P}(\{1,2\}) = \{1,2\}$ ist falsch: Dann wäre $1$ ein Element der Potenzmenge, aber $1$ ist keine Teilmenge von $\{1,2\}$. Richtig ist $\{1\} \in \mathcal{P}(\{1,2\})$ und $1 \notin \mathcal{P}(\{1,2\})$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** $\mathcal{P}(M)$ vollständig auflisten; die Mächtigkeit $|\mathcal{P}(M)| = 2^{|M|}$ berechnen; entscheiden, ob $A \in \mathcal{P}(M)$ gilt.
- **Falle:** $\emptyset$ und $\{\emptyset\}$ verwechseln. $\emptyset$ ist Element jeder Potenzmenge, $\{\emptyset\}$ nur dann, wenn $\emptyset$ als Element vorkommt — etwa in $\mathcal{P}(\{\emptyset\})$.
- **Falle:** $2^{|M|}$ mit $2|M|$ verwechseln. Bei $|M| = 3$ sind es $8$, nicht $6$.
- **Falle:** Die Elemente von $M$ in $\mathcal{P}(M)$ suchen. Dort stehen Teilmengen; $1 \in M$, aber $\{1\} \in \mathcal{P}(M)$.
- **Falle:** $\mathcal{P}(\emptyset) = \emptyset$ annehmen. Die Potenzmenge ist nie leer, sie enthält immer mindestens $\emptyset$.

## Selbsttest

> [!question]- Wie viele Teilmengen hat eine Menge mit $4$ Elementen?
> $2^4 = 16$. Jedes der vier Elemente wird unabhängig ein- oder ausgeschlossen.

> [!question]- Ist $\{1\}$ ein Element von $\mathcal{P}(\{1,2\})$?
> Ja. $\{1\}$ ist eine Teilmenge von $\{1,2\}$, und die Potenzmenge sammelt alle Teilmengen.

> [!question]- Warum ist $\mathcal{P}(\emptyset)$ nicht leer?
> Weil $\emptyset$ Teilmenge jeder Menge ist, also auch von $\emptyset$. Damit ist $\emptyset$ das einzige Element von $\mathcal{P}(\emptyset)$.

## Verknüpfungen

- Braucht: [[Menge]], [[Mengenoperation]]
- Führt zu: [[Mächtigkeit]], [[Relation]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/01_Mengen.md`

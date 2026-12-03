---
title: "Mengenoperation"
aliases: ["set operation", "Schnitt", "Vereinigung", "Differenz"]
tags: [math/discrete]
status: draft
source: "MafI1 VL01"
sisyphus: "ws26/MafI1/Vorlesungen/01_Mengen.md"
requires: ["[[Menge]]"]
leads_to: ["[[Mengengesetze]]", "[[Mengenfamilie]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL01

# Mengenoperation

**In einem Satz.** Schnitt, Vereinigung und Differenz verknüpfen Mengen elementweise.

## Lesen & Schreiben

- $A \cap B$: „$A$ geschnitten $B$“; $A \cup B$: „$A$ vereinigt $B$“; $A \setminus B$: „$A$ ohne $B$“.
- Symbole: $\cap$, $\cup$, $\setminus$; einzelne Elemente ohne Klammern: $\mathbb{Z} \setminus 0 := \mathbb{Z} \setminus \{0\}$.
- Synonyme: Durchschnitt (Schnitt), Vereinigungsmenge, Mengendifferenz · englisch: intersection, union, set difference
- Nicht verwechseln mit: [[Mengengesetze]] — dort stehen die Rechenregeln für diese Operatoren.

## Definition

> [!abstract] Mengenoperationen — Def 1.7–1.9
> Für Mengen $A$ und $B$:
>
> - **Schnitt:** $A \cap B = \{x \mid x \in A \text{ und } x \in B\}$
> - **Vereinigung:** $A \cup B = \{x \mid x \in A \text{ oder } x \in B\}$
> - **Differenz:** $A \setminus B = \{x \mid x \in A \text{ und } x \notin B\}$
>
> Bestandteile:
> - Das „oder“ der Vereinigung ist einschließend: Elemente, die in beiden Mengen liegen, gehören dazu.
> - Die Differenz nimmt nur aus $A$ heraus; Elemente von $B$, die nicht in $A$ liegen, ändern nichts.

> [!info] Varianten
> Mit fester Grundmenge $U$ schreibt man das Komplement als $A^{\mathsf{c}} = U \setminus A$. Manche Texte schreiben $A - B$ statt $A \setminus B$.

> [!abstract] Satz 1.11 — Distributivität (VL01, Folie 16)
> Für Mengen $A,B,C$ gilt
> $$A\cap(B\cup C)=(A\cap B)\cup(A\cap C).$$
> Beweis über beide Inklusionen, siehe [[MafI1 UE01]].

## Bild

Schnitt und Vereinigung sind zwei Filter über demselben Vorrat: Der Schnitt behält, was beide Bedingungen erfüllt, die Vereinigung, was mindestens eine erfüllt. Die Differenz ist kein Filter, sondern ein Aussortieren — alles, was in $B$ liegt, fällt aus $A$ heraus, auch wenn es dort nie lag.

## Beispiele

> [!example] Alle drei Operatoren an Zahlenmengen
> Mit $A = \{0,1,2,3\}$ und $B = \{2,3,4,5\}$:
> $$A \cap B = \{2,3\}, \qquad A \cup B = \{0,1,2,3,4,5\}, \qquad A \setminus B = \{0,1\}.$$

> [!example] Vereinigung mit einer Teilmenge
> $\mathbb{N} \cup \{2,3,5,7,\dots\} = \mathbb{N}$, weil die Primzahlen bereits in $\mathbb{N}$ liegen. Die Vereinigung mit einer Teilmenge ändert nichts.

> [!example] Einzelnes Element ausschließen
> $\mathbb{R} \setminus \{0\}$ enthält jede reelle Zahl außer $0$. Die Kurzform $\mathbb{Z} \setminus 0$ ist als $\mathbb{Z} \setminus \{0\}$ zu lesen; sauberer ist die Schreibweise mit Mengenklammern.

> [!failure] Kein Beispiel für Gleichheit
> $\{1,2\} \setminus \{2,3\} = \{1\}$, aber $\{2,3\} \setminus \{1,2\} = \{3\}$. Die Differenz ist nicht symmetrisch, ein Vertauschen der Reihenfolge ändert das Ergebnis.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Ergebnisse elementweise ausrechnen; Mengengleichungen wie $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ über zwei Inklusionen beweisen.
- **Falle:** Die Vereinigung als ausschließendes „entweder oder“ lesen. $2$ liegt in $\{1,2\} \cup \{2,3\}$, obwohl es in beiden Mengen vorkommt.
- **Falle:** $A \setminus B$ und $B \setminus A$ verwechseln. Die Differenz hat keine Symmetrie.
- **Falle:** Klammern sparen. $A \cap B \cup C$ ist ohne Konvention nicht eindeutig; gemeint ist fast immer $A \cap (B \cup C)$ oder $(A \cap B) \cup C$.
- **Falle:** $\mathbb{Z} \setminus 0$ wörtlich als „Zahl minus Zahl“ lesen. Gemeint ist $\mathbb{Z} \setminus \{0\}$, also die Menge ohne die Null.

## Selbsttest

> [!question]- Wie viele Elemente hat $\{1,2,3\} \cap \{2,3,4\}$?
> Zwei, nämlich $2$ und $3$. Elemente zählen einmal, auch wenn sie in beiden Mengen liegen.

> [!question]- Warum ist $\{1,2\} \cup \{2,3\}$ nicht $\{1,3\}$?
> Weil die Vereinigung alles nimmt, was in mindestens einer Menge liegt; $2$ liegt in beiden und bleibt enthalten.

> [!question]- Was bedeutet $\mathbb{Z} \setminus 0$?
> Die Menge der ganzen Zahlen ohne die Null, also $\mathbb{Z} \setminus \{0\}$.

## Verknüpfungen

- Braucht: [[Menge]]
- Führt zu: [[Mengengesetze]], [[Mengenfamilie]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/01_Mengen.md`

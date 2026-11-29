---
title: "Mächtigkeit"
aliases: ["cardinality", "Kardinalität"]
tags: [math/discrete]
status: draft
source: "MafI1 VL01–03"
sisyphus: "ws26/MafI1/Vorlesungen/01_Mengen.md"
requires: ["[[Menge]]", "[[Bijektiv]]"]
leads_to: ["[[Abzählbarkeit]]", "[[Cantors Diagonalargument]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL01–03

# Mächtigkeit

**In einem Satz.** Die Mächtigkeit einer Menge ist die Anzahl ihrer Elemente.

## Lesen & Schreiben

- Symbol: $|M|$ · $\#M$ · $\operatorname{card}(M)$
- Liest man: „Mächtigkeit von $M$“, „die Menge hat $n$ Elemente“
- Zwei Mengen heißen **gleichmächtig**, wenn es eine [[Bijektiv|Bijektion]] zwischen ihnen gibt: $|A| = |B|$
- Englisch: cardinality, size

## Definition

> [!abstract] Mächtigkeit
> Für eine endliche Menge $M$ ist $|M|$ die Anzahl ihrer Elemente.
>
> Für beliebige Mengen definiert man Gleichmächtigkeit durch die Existenz einer Bijektion: $|A| = |B| :\iff$ es gibt eine Bijektion $A \to B$.
>
> Bei unendlichen Mengen ist $|M|$ **keine natürliche Zahl**, sondern eine Kardinalzahl — eine Äquivalenzklasse von Mengen unter Bijektion.

## Bild

Mächtigkeit ist das, was beim Umbenennen von Elementen erhalten bleibt. Zwei Mengen sind gleich mächtig, wenn man sie **paarweise** zur Deckung bringen kann — nicht, wenn eine in der anderen liegt. Bei endlichen Mengen stimmt das mit „gleich viele“ überein; bei unendlichen bricht die Anschauung, siehe [[Hilberts Hotel]].

## Beispiele

> [!example] Endlich
> $|\{a, b, c\}| = 3$, $|\varnothing| = 0$, $|\mathcal{P}(\{1,2\})| = 4$.

> [!example] Gleichmächtig trotz anderer Gestalt
> $|\{1,2,3,\dots\}| = |\{2,4,6,\dots\}|$, denn $n \mapsto 2n$ ist eine Bijektion. Die geraden Zahlen sind eine echte Teilmenge und trotzdem gleich mächtig.

> [!example] Unendlich, aber verschieden
> $|\mathbb{N}| < |\mathbb{R}|$ — beide unendlich, aber nicht gleichmächtig. „Unendlich“ ist keine Kardinalzahl.

> [!failure] Kein Beispiel
> $|\mathbb{N}| = \infty$ ist keine brauchbare Aussage: $\infty$ ist kein Element des Vergleichsbereichs, und $|\mathbb{N}| = |\mathbb{R}|$ wäre falsch. Unendliche Mächtigkeiten vergleicht man über Bijektionen bzw. deren Nichtexistenz.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige $|A| = |B|$“ — eine Bijektion angeben. Für abzählbare Mengen reicht oft eine explizite Formel oder eine Abzählung.
- **Falle:** Von $A \subseteq B$ auf $|A| < |B|$ schließen. Bei unendlichen Mengen falsch; bei endlichen richtig.
- **Falle:** Eine Injektion in eine Richtung als Gleichmächtigkeit verkaufen. Für $|A| \le |B|$ genügt eine Injektion, für Gleichheit braucht man beide Richtungen (Satz von Cantor–Bernstein).
- **Falle:** $|M|$ bei unendlichen Mengen wie eine Zahl addieren. $|\mathbb{N}| + 1 = |\mathbb{N}|$ ist richtig, aber nur über Bijektionen begründet.

## Selbsttest

> [!question]- Sind $\mathbb{N}$ und $\mathbb{Z}$ gleichmächtig?
> Ja. Eine Bijektion ist $0, 1, -1, 2, -2, \dots$ — also $\mathbb{N} \to \mathbb{Z}$ mit geraden/ungeraden Fallunterscheidungen.

> [!question]- Reicht eine Injektion $A \to B$, um $|A| = |B|$ zu zeigen?
> Nein, sie zeigt $|A| \le |B|$. Für Gleichheit braucht man zusätzlich eine Injektion $B \to A$ oder direkt eine Bijektion.

> [!question]- Warum ist „unendlich“ keine Mächtigkeit?
> Weil es verschiedene unendliche Mächtigkeiten gibt. $\mathbb{N}$ und $\mathbb{R}$ sind beide unendlich, aber nicht gleichmächtig.

## Verknüpfungen

- Braucht: [[Menge]], [[Bijektiv]]
- Führt zu: [[Abzählbarkeit]], [[Cantors Diagonalargument]], [[Hilberts Hotel]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/01_Mengen.md`

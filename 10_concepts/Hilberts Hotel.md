---
title: "Hilberts Hotel"
aliases: ["Hilbert's hotel", "Hilberts Hotel"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03 / Logik"
sisyphus: "ws26/MafI1/Vorlesungen/03a_Relationen.md"
requires: ["[[Abzählbarkeit]]", "[[Mächtigkeit]]"]
leads_to: ["[[Cantors Diagonalargument]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03 / Logik

# Hilberts Hotel

**In einem Satz.** Hilberts Hotel zeigt, dass eine unendliche Menge echt zu einer echten Teilmenge gleichmächtig sein kann.

## Lesen & Schreiben

- Liest man: „Hilberts Hotel“, „das Hotel mit unendlich vielen Zimmern“
- Zimmer sind mit $1, 2, 3, \dots$ nummeriert — es gibt kein letztes Zimmer
- Englisch: Hilbert's hotel, infinite hotel paradox

## Definition

> [!abstract] Das Argument
> Ein Hotel habe abzählbar unendlich viele Zimmer, alle belegt.
> - **Ein neuer Gast:** Jeder Gast zieht von Zimmer $n$ nach $n+1$. Zimmer 1 wird frei.
> - **Abzählbar viele neue Gäste:** Jeder Gast zieht von $n$ nach $2n$. Alle ungeraden Zimmer werden frei.
> - **Abzählbar viele Busse mit je abzählbar vielen Gästen:** Nummeriere die Gäste als Paare $(b, s)$ und zähle $\mathbb{N} \times \mathbb{N}$ diagonal ab.
>
> In jedem Fall bleibt die Belegung eine Bijektion auf $\mathbb{N}$.

## Bild

Die Intuition „mehr Gäste brauchen mehr Zimmer“ gilt nur für endliche Hotels. Bei unendlich vielen Zimmern gibt es kein „voll“ im Sinne von „kein Platz mehr“: Man kann immer umnummerieren, weil die Umnummerierung selbst eine Bijektion ist.

Das ist kein Trick, sondern die Definition von Gleichmächtigkeit: $|\mathbb{N}| = |\mathbb{N} \setminus \{1\}| = |2\mathbb{N}|$.

## Beispiele

> [!example] Ein Gast
> $n \mapsto n+1$ ist eine Bijektion $\mathbb{N} \to \mathbb{N}_{\ge 2}$. Zimmer 1 ist frei, niemand hat keinen Platz.

> [!example] Unendlich viele Gäste
> $n \mapsto 2n$ ist eine Bijektion $\mathbb{N} \to \{2,4,6,\dots\}$. Alle ungeraden Zimmer sind frei — abzählbar unendlich viele.

> [!example] Endlich viele Gäste
> $k$ neue Gäste: $n \mapsto n+k$. Dasselbe Muster, endlich oft.

> [!failure] Kein Beispiel
> Ein **endliches** Hotel mit $n$ Zimmern hat nach $n$ Gästen keinen Platz. Wer das Argument auf endliche Hotels überträgt, hat die Voraussetzung „unendlich“ gestrichen — und damit den Satz.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige, dass $\mathbb{N}$ und $M$ gleichmächtig sind“ — eine Umnummerierung angeben, meist $n \mapsto 2n$ oder eine Diagonale.
- **Falle:** „Das Hotel ist voll“ mit „es ist kein Platz“ gleichsetzen. Bei unendlichen Mengen bedeutet „voll“ nur, dass eine Bijektion existiert.
- **Falle:** Glauben, eine echte Teilmenge sei immer kleiner. Bei endlichen Mengen stimmt das, bei unendlichen nicht.
- **Falle:** Überabzählbar viele Gäste. Abzählbar viele Busse gehen; bei überabzählbar vielen ist die Aussage falsch — dann hilft auch keine Umnummerierung.
- **Falle:** Die Umnummerierung als „Verschiebung“ beschreiben, ohne zu prüfen, ob sie bijektiv ist. Genau das ist der Beweis.

## Selbsttest

> [!question]- Warum funktioniert $n \mapsto n+1$ im unendlichen Hotel?
> Weil es kein größtes Zimmer gibt. Jedes $n$ hat ein Bild $n+1$, und jedes Zimmer $\ge 2$ hat ein Urbild $n-1$.

> [!question]- Kann das Hotel abzählbar viele Busse mit abzählbar vielen Gästen aufnehmen?
> Ja. $\mathbb{N} \times \mathbb{N}$ ist abzählbar; man zählt die Paare diagonal ab und weist jedem Paar ein Zimmer zu.

> [!question]- Was zeigt das Hotel über Teilmengen?
> Dass „echte Teilmenge“ bei unendlichen Mengen nicht „kleinere Mächtigkeit“ bedeutet. Die geraden Zahlen sind eine echte Teilmenge von $\mathbb{N}$ und gleichmächtig.

## Verknüpfungen

- Braucht: [[Abzählbarkeit]], [[Mächtigkeit]]
- Führt zu: [[Cantors Diagonalargument]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03a_Relationen.md`

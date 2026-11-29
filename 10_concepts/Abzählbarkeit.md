---
title: "Abzählbarkeit"
aliases: ["countability", "abzählbar", "überabzählbar"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03"
sisyphus: "ws26/MafI1/Vorlesungen/03a_Relationen.md"
requires: ["[[Mächtigkeit]]", "[[Bijektiv]]"]
leads_to: ["[[Cantors Diagonalargument]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03

# Abzählbarkeit

**In einem Satz.** Eine Menge ist abzählbar, wenn sie endlich ist oder sich bijektiv auf die natürlichen Zahlen abbilden lässt.

## Lesen & Schreiben

- „abzählbar“ umfasst in MafI1 auch endliche Mengen; „abzählbar unendlich“ meint $|M| = |\mathbb{N}|$
- Gegenteil: **überabzählbar**
- Englisch: countable, countably infinite, uncountable
- Nicht verwechseln mit: [[Mächtigkeit]] — Abzählbarkeit ist eine Eigenschaft, Mächtigkeit der Vergleich

## Definition

> [!abstract] Abzählbarkeit
> $M$ heißt **abzählbar**, wenn $M$ endlich ist oder eine Bijektion $M \to \mathbb{N}$ existiert. Ist $M$ unendlich und abzählbar, heißt $M$ **abzählbar unendlich**. Sonst heißt $M$ **überabzählbar**.

## Bild

Abzählbar heißt: Man kann alle Elemente in eine Liste schreiben, sodass jedes irgendwann an die Reihe kommt — auch wenn die Liste nie endet. Der Unterschied zu „ich kann sie aufschreiben“ ist entscheidend: Die Liste braucht eine **Regel**, die jedes Element genau einmal trifft.

## Beispiele

> [!example] Ganze Zahlen
> $\mathbb{Z}$ ist abzählbar: $0, 1, -1, 2, -2, \dots$ — jedes Element hat einen endlichen Index.

> [!example] Rationale Zahlen
> $\mathbb{Q}$ ist abzählbar. Man schreibt alle Brüche $p/q$ in ein Gitter (Zeile $p$, Spalte $q$) und läuft die Diagonalen ab; Doppelungen überspringt man. Jeder Bruch wird erreicht.

> [!example] Endliche Produkte
> $\mathbb{N} \times \mathbb{N}$ ist abzählbar (Cantor-Paarung), ebenso $\mathbb{N}^k$ für festes $k$.

> [!failure] Kein Beispiel
> „$\mathbb{R}$ ist abzählbar, weil man zwischen zwei Zahlen immer eine weitere findet“ — das zeigt Dichtheit, nicht Abzählbarkeit. $\mathbb{R}$ ist überabzählbar, siehe [[Cantors Diagonalargument]].

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige, dass $M$ abzählbar ist“ — eine Aufzählung oder eine Bijektion auf $\mathbb{N}$ angeben. Oft hilft: $M$ in ein abzählbares Produkt einbetten.
- **Falle:** „Unendlich“ mit „abzählbar unendlich“ gleichsetzen. $\mathbb{R}$ ist unendlich und nicht abzählbar.
- **Falle:** Eine Aufzählung ohne Regel angeben („und so weiter“). Die Regel muss jedes Element genau einmal erreichen.
- **Falle:** Vergessen, dass abzählbare Vereinigungen abzählbarer Mengen abzählbar sind — das rettet viele Beweise.
- **Falle:** Endliche Mengen ausschließen, obwohl die Definition sie einschließt.
- **Falle:** Bei $\mathbb{Q}$ nur die positiven Brüche aufzählen. Dann fehlen die negativen — die Regel muss die ganze Menge treffen, nicht die anschauliche Hälfte.

## Selbsttest

> [!question]- Ist $\mathbb{N} \cup \{-1\}$ abzählbar?
> Ja: $-1, 0, 1, 2, \dots$ ist eine Aufzählung. Eine abzählbare Menge plus endlich viele Elemente bleibt abzählbar.

> [!question]- Warum ist $\mathbb{Q}$ abzählbar, obwohl es „dicht“ liegt?
> Dichtheit ist eine Ordnungseigenschaft, keine Mächtigkeitsaussage. Die Gitteraufzählung trifft jeden Bruch nach endlich vielen Schritten.

> [!question]- Ist jede Teilmenge von $\mathbb{N}$ abzählbar?
> Ja, endlich oder unendlich; im unendlichen Fall sortiert man aufsteigend und hat eine Bijektion auf $\mathbb{N}$.

## Verknüpfungen

- Braucht: [[Mächtigkeit]], [[Bijektiv]]
- Führt zu: [[Cantors Diagonalargument]], [[Hilberts Hotel]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03a_Relationen.md`

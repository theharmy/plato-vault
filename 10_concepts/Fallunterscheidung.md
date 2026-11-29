---
title: "Fallunterscheidung"
aliases: ["proof by cases", "Beweis durch Fallunterscheidung"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03b, Satz 1.77"
sisyphus: "ws26/MafI1/Vorlesungen/03b_Beweise.md"
requires: ["[[Beweis]]", "[[Direkter Beweis]]"]
leads_to: ["[[Vollständige Induktion]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03b, Satz 1.77

# Fallunterscheidung

**In einem Satz.** Eine Fallunterscheidung beweist eine Aussage, indem sie alle möglichen Fälle abdeckt und jeden einzeln beweist.

## Lesen & Schreiben

- Muster: „**Fall 1:** $A$. … **Fall 2:** $\neg A$. … In beiden Fällen gilt $B$. $\square$“
- Englisch: proof by cases, case distinction
- Nicht verwechseln mit: [[Widerspruchsbeweis]] — dort gibt es keine Fälle, sondern einen Widerspruch

## Definition

> [!abstract] Fallunterscheidung
> Um $(A \lor B) \Rightarrow C$ zu beweisen, genügt es, $A \Rightarrow C$ und $B \Rightarrow C$ getrennt zu zeigen. Allgemein: Zerlegt man die Voraussetzung in Fälle $A_1,\dots,A_k$ mit $A_1 \lor \dots \lor A_k$, und gilt $A_i \Rightarrow C$ für jedes $i$, so gilt $C$.

## Bild

Ein Wegweiser an einer Gabelung: Man muss nicht zeigen, dass jeder Weg zum Ziel führt, sondern nur, dass **jeder mögliche** Weg dorthin führt. Die Fälle müssen den gesamten Raum abdecken — Lücken machen den Beweis ungültig, Überlappungen schaden nicht.

## Beispiele

> [!example] Vereinigung von Teilmengen
> **Behauptung.** Sind $A, B, C$ Mengen mit $A \subseteq C$ und $B \subseteq C$, so gilt $A \cup B \subseteq C$. (Die Vorlesung schreibt $\subset$.)
>
> **Beweis.** Sei $x \in A \cup B$ beliebig. Nach Definition der Vereinigung gilt $x \in A$ oder $x \in B$.
> - **Fall 1:** $x \in A$. Wegen $A \subseteq C$ folgt $x \in C$.
> - **Fall 2:** $x \in B$. Wegen $B \subseteq C$ folgt $x \in C$.
>
> In beiden Fällen ist $x \in C$. Also $A \cup B \subseteq C$. $\square$

> [!example] Vorzeichen
> **Behauptung.** $\forall x \in \mathbb{R} : x^2 \ge 0$.
>
> **Beweis.** Sei $x \in \mathbb{R}$.
> - **Fall 1:** $x \ge 0$. Dann ist $x \cdot x \ge 0$, weil das Produkt zweier nichtnegativer Zahlen nichtnegativ ist.
> - **Fall 2:** $x < 0$. Dann ist $-x > 0$, also $x^2 = (-x)(-x) \ge 0$.
>
> Da $x \ge 0$ oder $x < 0$ gilt, ist $x^2 \ge 0$ in jedem Fall. $\square$

> [!failure] Keine Fallunterscheidung
> Nur den Fall $x \ge 0$ zu behandeln und $x < 0$ auszulassen. Die Fälle müssen **vollständig** sein — eine Lücke ist ein Loch im Beweis, nicht eine Vereinfachung.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Betragsrechnung, Parität ($n$ gerade / ungerade), Vorzeichen, Ordnungsfälle, „falls $x = 0$ / $x \neq 0$“.
- **Falle:** Fälle nicht erschöpfend. Prüfe immer: Gilt wirklich $A_1 \lor \dots \lor A_k$ für alle Objekte?
- **Falle:** „Ohne Einschränkung“ ohne Begründung. WLOG ist nur erlaubt, wenn die anderen Fälle symmetrisch sind — und das muss man sagen.
- **Falle:** Im zweiten Fall die Voraussetzung des ersten weiterbenutzen. Jeder Fall startet nur mit den allgemeinen Voraussetzungen plus seiner Fallannahme.
- **Falle:** Zu viele Fälle. Oft reichen zwei; jede zusätzliche Fallunterscheidung kostet Zeit und Fehlerfläche.

## Selbsttest

> [!question]- Welche zwei Dinge muss eine Fallunterscheidung erfüllen?
> Die Fälle müssen vollständig sein (jedes Objekt liegt in mindestens einem) und in jedem Fall muss die Behauptung bewiesen werden.

> [!question]- Dürfen sich Fälle überschneiden?
> Ja. Ein Objekt darf in mehreren Fällen liegen; man beweist die Behauptung dann mehrfach. Nur Lücken sind fatal.

> [!question]- Warum ist $x \ge 0$ / $x < 0$ eine vollständige Fallunterscheidung über $\mathbb{R}$?
> Weil für jede reelle Zahl genau eine der beiden Aussagen gilt — Trichotomie der Ordnung.

## Verknüpfungen

- Braucht: [[Beweis]], [[Direkter Beweis]]
- Führt zu: [[Vollständige Induktion]], [[Widerspruchsbeweis]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03b_Beweise.md`

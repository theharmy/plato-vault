---
title: "Wohlordnung"
aliases: ["well-ordering", "Wohlordnungsprinzip", "minimales Gegenbeispiel"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03b / DAP1"
sisyphus: "ws26/MafI1/Vorlesungen/03b_Beweise.md"
requires: ["[[Natürliche Zahlen]]", "[[Vollständige Induktion]]"]
leads_to: ["[[Starke Induktion]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03b / DAP1

# Wohlordnung

**In einem Satz.** Das Wohlordnungsprinzip besagt, dass jede nichtleere Menge natürlicher Zahlen ein kleinstes Element hat.

## Lesen & Schreiben

- Liest man: „nach Wohlordnung gibt es ein minimales $m$ mit …“
- Beweismuster heißt **minimales Gegenbeispiel**: Annahme, es gäbe ein Gegenbeispiel; dann gibt es ein kleinstes.
- Englisch: well-ordering principle
- Nicht verwechseln mit: [[Vollständige Induktion]] — äquivalent, aber andere Beweisfigur

## Definition

> [!abstract] Wohlordnung
> Jede nichtleere Teilmenge $M \subseteq \mathbb{N}$ besitzt ein kleinstes Element $\min M$.
>
> Das Prinzip ist zur vollständigen Induktion äquivalent: Aus dem einen folgt das andere.

## Bild

Die natürlichen Zahlen haben keinen unendlichen Abstieg: $5, 4, 3, 2, 1, 0$ — und dann ist Schluss. Deshalb kann man immer „nimm das kleinste Gegenbeispiel“ sagen. Über $\mathbb{Z}$ oder $\mathbb{Q}$ geht das nicht: Dort gibt es Mengen ohne kleinstes Element, etwa $\mathbb{Z}$ selbst oder $\{1/n \mid n \ge 1\}$.

## Beispiele

> [!example] Minimales Gegenbeispiel
> **Behauptung.** Jede natürliche Zahl $n \ge 2$ hat eine Primfaktorzerlegung.
>
> **Beweis.** Angenommen, es gibt ein $n \ge 2$ ohne Zerlegung. Sei $m$ das kleinste solche. $m$ ist nicht prim, also $m = ab$ mit $2 \le a, b < m$. Nach Minimalität haben $a$ und $b$ Zerlegungen; deren Produkt ist eine Zerlegung von $m$ — Widerspruch. $\square$

> [!example] Division mit Rest
> Zu $a \in \mathbb{Z}$ und $b \ge 1$ gibt es $q, r$ mit $a = qb + r$ und $0 \le r < b$.
>
> **Existenz.** Die Menge $M = \{a - qb \mid q \in \mathbb{Z},\ a - qb \ge 0\}$ ist nichtleer (wähle $q$ klein genug). Sei $r = \min M$, etwa $r = a - qb$. Wäre $r \ge b$, dann wäre $r - b = a - (q+1)b \ge 0$ ein kleineres Element von $M$ — Widerspruch. Also $r < b$. $\square$

> [!failure] Kein Wohlordnungsargument
> „Nimm das kleinste $x \in \mathbb{R}$ mit …“ — über $\mathbb{R}$ gibt es kein kleinstes Element. Das Argument funktioniert nur über wohlgeordneten Mengen, in der Praxis über $\mathbb{N}$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Existenzaussagen, die man nicht konstruktiv beweisen will; Eindeutigkeit von Division mit Rest; Abbruch von Algorithmen (jeder Schritt verkleinert eine natürliche Zahl).
- **Falle:** Vergessen zu zeigen, dass die Menge **nichtleer** ist. Ohne Gegenbeispiel gibt es kein minimales.
- **Falle:** Die falsche Ordnung benutzen. „Minimal“ bezieht sich auf $\le$ in $\mathbb{N}$, nicht auf Betrag oder Größe in $\mathbb{R}$.
- **Falle:** Bei ganzen Zahlen den Betrag nehmen und trotzdem „kleinstes“ sagen. $|x|$ ist eine natürliche Zahl — dann argumentiert man über $|x|$, nicht über $x$.

## Selbsttest

> [!question]- Warum hat $\mathbb{Z}$ kein Wohlordnungsprinzip?
> $\mathbb{Z}$ selbst ist nichtleer und hat kein kleinstes Element — zu jeder ganzen Zahl gibt es eine kleinere.

> [!question]- Was ist der erste Schritt eines Minimal-Gegenbeispiel-Beweises?
> Annehmen, dass die Behauptung falsch ist, also die Menge der Gegenbeispiele nichtleer ist. Erst dann liefert Wohlordnung ein kleinstes.

> [!question]- Warum ist Wohlordnung zur Induktion äquivalent?
> Aus Wohlordnung folgt: Ist $A(0)$ wahr und $A(n) \Rightarrow A(n+1)$, so hat die Menge der falschen $n$ kein kleinstes — also ist sie leer. Die Umkehrung zeigt man analog.

## Verknüpfungen

- Braucht: [[Natürliche Zahlen]], [[Vollständige Induktion]]
- Führt zu: [[Starke Induktion]], [[Teilbarkeit]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03b_Beweise.md`

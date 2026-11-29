---
title: "Permutation"
aliases: ["permutation", "Anordnung", "Umordnung"]
tags: [math/discrete]
status: draft
source: "WRUMS / DAP1"
sisyphus: ""
requires: ["[[Abbildung]]", "[[Zählprinzip]]", "[[Produktzeichen]]"]
leads_to: ["[[Kombination]]", "[[Binomialkoeffizient]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS / DAP1

# Permutation

**In einem Satz.** Eine Permutation ist eine Anordnung von $n$ unterscheidbaren Objekten; es gibt $n!$ davon.

## Lesen & Schreiben

- Liest man: „Permutation von $n$ Elementen“, „alle Anordnungen von …“
- Zwei Lesarten, die zusammenfallen: eine **Reihenfolge** der Objekte oder eine **Bijektion** der Menge auf sich selbst.
- Symbol: $n! = 1 \cdot 2 \cdots n$, mit $0! = 1$.
- Englisch: permutation
- Nicht verwechseln mit: [[Kombination]] — dort ist die Reihenfolge egal

## Definition

> [!abstract] Permutation
> Sei $M$ eine Menge mit $|M| = n$.
> - Eine **Permutation** von $M$ ist eine bijektive Abbildung $\pi \colon M \to M$.
> - Als **Anordnung** gelesen ist sie eine Liste $(\pi(1), \dots, \pi(n))$, in der jedes Element genau einmal vorkommt.
>
> Es gibt $n! = n \cdot (n-1) \cdots 1$ Permutationen von $n$ unterscheidbaren Objekten; $0! := 1$.
>
> **Mit Wiederholung:** Kommen $r$ Sorten mit Vielfachheiten $k_1, \dots, k_r$ vor ($k_1 + \dots + k_r = n$), so gibt es
> $$\frac{n!}{k_1! \, k_2! \cdots k_r!}$$
> verschiedene Anordnungen.

## Bild

$n$ Objekte werden auf $n$ Plätze verteilt: Für den ersten Platz gibt es $n$ Kandidaten, für den zweiten nur noch $n-1$, und so weiter. Das [[Zählprinzip]] liefert $n \cdot (n-1) \cdots 1$. Bei gleichen Objekten führen Vertauschungen untereinander zur selben Anordnung — deshalb wird geteilt.

## Beispiele

> [!example] Drei Bücher
> Drei verschiedene Bücher lassen sich in $3! = 6$ Reihenfolgen ins Regal stellen: $123, 132, 213, 231, 312, 321$.

> [!example] Anagramm
> Das Wort OTTO hat vier Buchstaben, davon zweimal O und zweimal T. Anzahl der Anagramme:
> $$\frac{4!}{2! \, 2!} = \frac{24}{4} = 6.$$
> Die Vertauschung der beiden O untereinander ändert das Wort nicht, ebenso bei T.

> [!example] Rundtisch
> $n$ Personen an einem runden Tisch: $n!$ Sitzordnungen, aber Drehungen gelten als gleich. Also $(n-1)!$. Für $n=5$ sind das $24$ statt $120$.

> [!failure] Keine Permutation
> „Aus $10$ Personen ein Team von $3$ wählen: $10 \cdot 9 \cdot 8$“ ist keine Permutation der Auswahl. Die drei Gewählten können in $3! = 6$ Reihenfolgen auftreten, alle meinen dasselbe Team. Die Anzahl ist $\frac{10\cdot9\cdot8}{3!} = 120$, siehe [[Kombination]].

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Anordnungen von Personen oder Gegenständen, Anagramme, Sitzordnungen mit Zusatzbedingungen („zwei Personen nebeneinander“), Verteilen auf nummerierte Plätze.
- **Falle:** $n!$ auf nicht unterscheidbare Objekte anwenden. Bei Wiederholungen muss durch die Fakultäten der Vielfachheiten geteilt werden.
- **Falle:** „Nebeneinander“ ignorieren. Solche Bedingungen fasst man oft zu einem Block zusammen und permutiert dann Block und Innenteil getrennt.
- **Falle:** Rundtisch wie eine Reihe behandeln. Bei gleichwertigen Drehungen fehlt der Faktor $n$.
- **Falle:** $0! = 0$ setzen. Es ist $1$ — sonst wären Formeln wie $\binom{n}{0}=1$ und die leere Anordnung falsch.

## Selbsttest

> [!question]- Wie viele Permutationen hat eine $5$-elementige Menge?
> $5! = 120$.

> [!question]- Wie viele Anagramme hat MISSISSIPPI?
> $11$ Buchstaben: $1$ M, $4$ I, $4$ S, $2$ P. Also $\frac{11!}{1!\,4!\,4!\,2!} = 34650$.

> [!question]- Warum ist die Anzahl beim Ziehen von $3$ aus $10$ nicht $10\cdot9\cdot8$?
> Weil die Reihenfolge der gezogenen Elemente keine Rolle spielt. $10\cdot9\cdot8$ zählt geordnete Tripel; jedes Team erscheint in $3!$ Reihenfolgen.

## Verknüpfungen

- Braucht: [[Abbildung]], [[Zählprinzip]], [[Produktzeichen]]
- Führt zu: [[Kombination]], [[Binomialkoeffizient]]
- In Sisyphus: —

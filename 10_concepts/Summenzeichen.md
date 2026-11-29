---
title: "Summenzeichen"
aliases: ["sigma notation", "Summensymbol", "Summe"]
tags: [math/discrete]
status: draft
source: "MafI1 / DAP1"
sisyphus: ""
requires: ["[[Natürliche Zahlen]]"]
leads_to: ["[[Produktzeichen]]", "[[Indexshift]]", "[[Teleskopsumme]]", "[[Doppelsumme]]", "[[Vollständige Induktion]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 / DAP1

# Summenzeichen

**In einem Satz.** Das Summenzeichen $\sum_{i=1}^{n} a_i$ schreibt die Summe $a_1 + \dots + a_n$ abkürzend.

## Lesen & Schreiben

- Liest man: „Summe über $i$ von $1$ bis $n$ von $a_i$“
- Symbole: $\sum$ · Laufindex $i$ · untere Grenze $m$ · obere Grenze $n$
- Der Laufindex ist **gebunden**: $\sum_{i=1}^{n} a_i$ hängt nicht von $i$ ab. Nach der Summe ist $i$ wieder frei.
- Synonyme: Sigma-Schreibweise · englisch: sigma notation, summation
- Nicht verwechseln mit: [[Produktzeichen]] — dort wird multipliziert statt addiert

## Definition

> [!abstract] Summenzeichen
> Für Zahlen $a_m, \dots, a_n$ und $m \le n$ ist
> $$\sum_{i=m}^{n} a_i := a_m + a_{m+1} + \dots + a_n.$$
> Für $n < m$ ist die Summe **leer** und hat den Wert $0$.
>
> Bestandteile:
> - $i$: Laufindex, beliebig umbenennbar
> - $m$: untere Grenze, $n$: obere Grenze
> - $a_i$: Summand, darf von $i$ abhängen

Daraus folgen die Rechenregeln
$$\sum_{i=m}^{n} (a_i + b_i) = \sum_{i=m}^{n} a_i + \sum_{i=m}^{n} b_i, \qquad \sum_{i=m}^{n} \lambda a_i = \lambda \sum_{i=m}^{n} a_i$$
und für $m \le k < n$ das Aufspalten
$$\sum_{i=m}^{n} a_i = \sum_{i=m}^{k} a_i + \sum_{i=k+1}^{n} a_i.$$

## Bild

Das Summenzeichen ist eine Schleife in einer Zeile: Der Laufindex wandert von der unteren zur oberen Grenze, jeder Wert wird in den Summanden eingesetzt und alles addiert. Die Grenzen gehören zur Summe wie Start und Ende zu einer Wanderung — verschiebt man den Start, verschiebt sich auch das Ende.

## Beispiele

> [!example] Gaußsche Summe
> Mit $\sum_{i=0}^{n} i = \sum_{i=1}^{n} i$ und paarweiser Addition von erstem und letztem Glied:
> $$2\sum_{i=1}^{n} i = \sum_{i=1}^{n} \bigl(i + (n+1-i)\bigr) = \sum_{i=1}^{n} (n+1) = n(n+1).$$
> Also $\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$.

> [!example] Geometrische Summe
> Für $q \neq 1$ gilt $\sum_{i=0}^{n} q^i = \frac{q^{n+1}-1}{q-1}$. Der Beweis ist ein [[Indexshift]]: $(q-1)\sum_{i=0}^{n} q^i = \sum_{i=1}^{n+1} q^i - \sum_{i=0}^{n} q^i = q^{n+1}-1$.

> [!example] Konstante und leere Summe
> $\sum_{i=1}^{n} 1 = n$, denn der Summand hängt nicht von $i$ ab. Und $\sum_{i=5}^{2} a_i = 0$, weil keine Indizes zu durchlaufen sind.

> [!failure] Kein Produkt
> $\sum_{i=1}^{n} a_i b_i \neq \bigl(\sum_{i=1}^{n} a_i\bigr)\bigl(\sum_{i=1}^{n} b_i\bigr)$. Für $a = b = (1,1)$ steht links $2$, rechts $4$. Das Summenzeichen verteilt sich über $+$, nicht über $\cdot$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** geschlossene Formel finden, Induktionsschritt vorbereiten (letzten Term abspalten), Summen abschätzen.
- **Falle:** Beim Umbenennen des Laufindex die Grenzen stehen lassen. Beides gehört zusammen, siehe [[Indexshift]].
- **Falle:** Startindex übersehen. $\sum_{i=1}^{n} i$ und $\sum_{i=0}^{n} i$ unterscheiden sich um den Summanden für $i=0$.
- **Falle:** $\sum_{i=1}^{n} a_i^2$ mit $\bigl(\sum_{i=1}^{n} a_i\bigr)^2$ verwechseln. Quadrieren und Summieren vertauschen sich nicht.
- **Falle:** Den Laufindex nach der Summe weiterverwenden. Er ist dort bereits verbraucht.

## Selbsttest

> [!question]- Warum ist $\sum_{i=1}^{0} a_i = 0$ und nicht undefiniert?
> Weil die obere Grenze kleiner als die untere ist: Es gibt keinen Index zu durchlaufen, die leere Summe ist als $0$ festgelegt. Das ist das neutrale Element der Addition.

> [!question]- Darf man $\sum_{i=1}^{n} a_i$ in $\sum_{k=1}^{n} a_k$ umbenennen?
> Ja. Der Laufindex ist gebunden, sein Name beliebig. Nur die Grenzen und der Summand müssen mitwandern.

> [!question]- Wie spaltet man den letzten Term ab?
> $\sum_{i=1}^{n+1} a_i = \sum_{i=1}^{n} a_i + a_{n+1}$. Genau dieser Schritt steht im Induktionsschritt.

## Verknüpfungen

- Braucht: [[Natürliche Zahlen]]
- Führt zu: [[Produktzeichen]], [[Indexshift]], [[Teleskopsumme]], [[Doppelsumme]], [[Vollständige Induktion]]
- In Sisyphus: —

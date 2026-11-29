---
title: "Produktzeichen"
aliases: ["product notation", "Produktsymbol"]
tags: [math/discrete]
status: draft
source: "MafI1 / DAP1"
sisyphus: ""
requires: ["[[Natürliche Zahlen]]", "[[Summenzeichen]]"]
leads_to: ["[[Permutation]]", "[[Binomialkoeffizient]]", "[[Teleskopsumme]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 / DAP1

# Produktzeichen

**In einem Satz.** Das Produktzeichen $\prod_{i=1}^{n} a_i$ schreibt das Produkt $a_1 \cdots a_n$ abkürzend.

## Lesen & Schreiben

- Liest man: „Produkt über $i$ von $1$ bis $n$ von $a_i$“
- Symbole: $\prod$ · Laufindex $i$ · untere Grenze $m$ · obere Grenze $n$
- Der Laufindex ist gebunden, genau wie bei [[Summenzeichen|$\sum$]].
- Englisch: product notation, product sign
- Nicht verwechseln mit: [[Summenzeichen]] — dort wird addiert, hier multipliziert

## Definition

> [!abstract] Produktzeichen
> Für Zahlen $a_m, \dots, a_n$ und $m \le n$ ist
> $$\prod_{i=m}^{n} a_i := a_m \cdot a_{m+1} \cdots a_n.$$
> Für $n < m$ ist das Produkt **leer** und hat den Wert $1$.
>
> Bestandteile:
> - $i$: Laufindex
> - $m$: untere Grenze, $n$: obere Grenze
> - $a_i$: Faktor

Das leere Produkt ist $1$, weil $1$ das neutrale Element der Multiplikation ist — dieselbe Logik wie bei der leeren Summe und $0$. Rechenregeln:
$$\prod_{i=m}^{n} (a_i b_i) = \Bigl(\prod_{i=m}^{n} a_i\Bigr)\Bigl(\prod_{i=m}^{n} b_i\Bigr), \qquad \prod_{i=m}^{n} \lambda = \lambda^{\,n-m+1}.$$

## Bild

Das Produktzeichen ist dieselbe Schleife wie das Summenzeichen, nur mit Multiplikation statt Addition. Der Unterschied zeigt sich an den neutralen Elementen: Eine leere Summe ist $0$, ein leeres Produkt ist $1$ — wer beides gleich behandelt, verliert die Struktur.

## Beispiele

> [!example] Fakultät
> $\prod_{i=1}^{n} i = n!$. Für $n=0$ ist das Produkt leer und liefert $1 = 0!$ — die Konvention passt zur Definition.

> [!example] Konstante Faktoren
> $\prod_{i=1}^{n} q = q^n$, denn der Faktor hängt nicht von $i$ ab und wird $n$-mal multipliziert. Für $q=2$, $n=3$: $2 \cdot 2 \cdot 2 = 8$.

> [!example] Teleskopierendes Produkt
> $$\prod_{i=2}^{n} \frac{i-1}{i} = \frac{1}{2} \cdot \frac{2}{3} \cdots \frac{n-1}{n} = \frac{1}{n}.$$
> Jeder Zähler kürzt sich gegen den Nenner des Vorgängers; übrig bleibt der erste Zähler und der letzte Nenner. Das ist das multiplikative Gegenstück zur [[Teleskopsumme]].

> [!failure] Kein Distributivgesetz
> $\prod_{i=1}^{n} (a_i + b_i) \neq \prod_{i=1}^{n} a_i + \prod_{i=1}^{n} b_i$. Für $a = b = (1,1)$ steht links $4$, rechts $2$. Das Produktzeichen verteilt sich nicht über Summen.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Fakultäten und Binomialkoeffizienten ausrechnen, Produkte kürzen, Rekurrenzen in Produktform bringen.
- **Falle:** Leeres Produkt als $0$ ansetzen. Es ist $1$; sonst wird jede Formel mit $n=0$ falsch.
- **Falle:** Faktoren falsch gruppieren. $\prod_{i=1}^{n} a_i b_i$ ist nicht $\bigl(\prod a_i\bigr) + \bigl(\prod b_i\bigr)$, sondern das Produkt der beiden Produkte.
- **Falle:** Grenzen nicht mitzählen. $\prod_{i=1}^{n} \lambda = \lambda^n$, nicht $\lambda^{n+1}$ — die Anzahl der Faktoren ist $n$, nicht $n+1$.
- **Falle:** Null als Faktor. Ein einziger Faktor $0$ macht das ganze Produkt $0$, unabhängig von allen anderen.

## Selbsttest

> [!question]- Warum ist $\prod_{i=1}^{0} a_i = 1$?
> Weil das leere Produkt das neutrale Element der Multiplikation sein muss. Nur so gilt $\prod_{i=1}^{n} a_i = \prod_{i=1}^{0} a_i \cdot \prod_{i=1}^{n} a_i$ für alle $n$.

> [!question]- Wie viele Faktoren hat $\prod_{i=m}^{n} a_i$?
> $n-m+1$, sofern $m \le n$. Bei $m=n$ ist es genau ein Faktor.

> [!question]- Was ergibt $\prod_{i=1}^{n} 2$?
> $2^n$. Der Faktor ist konstant, wird aber $n$-mal multipliziert.

## Verknüpfungen

- Braucht: [[Natürliche Zahlen]], [[Summenzeichen]]
- Führt zu: [[Permutation]], [[Binomialkoeffizient]], [[Teleskopsumme]]
- In Sisyphus: —

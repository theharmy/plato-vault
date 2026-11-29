---
title: "Binomialkoeffizient"
aliases: ["binomial coefficient", "n über k"]
tags: [math/discrete]
status: draft
source: "WRUMS / DAP1"
sisyphus: ""
requires: ["[[Kombination]]", "[[Permutation]]"]
leads_to: ["[[Binomische Formeln]]", "[[Inklusion-Exklusion]]", "[[Binomialverteilung]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS / DAP1

# Binomialkoeffizient

**In einem Satz.** Der Binomialkoeffizient $\binom{n}{k}$ zählt die $k$-elementigen Teilmengen einer $n$-elementigen Menge.

## Lesen & Schreiben

- Liest man: „$n$ über $k$“
- Symbol: $\binom{n}{k}$; in Fließtext auch $C(n,k)$
- Rechenweg: $\binom{n}{k} = \frac{n(n-1)\cdots(n-k+1)}{k!}$ — $k$ Faktoren im Zähler, $k$ im Nenner.
- Englisch: binomial coefficient
- Nicht verwechseln mit: [[Kombination]] — die Kombination ist die Auswahl, der Koeffizient ihre Anzahl

## Definition

> [!abstract] Binomialkoeffizient
> Für $n, k \in \mathbb{N}$ ist
> $$\binom{n}{k} := \frac{n!}{k!\,(n-k)!} \quad \text{für } 0 \le k \le n,$$
> und $\binom{n}{k} := 0$ für $k > n$ oder $k < 0$.
>
> Bestandteile und Randfälle:
> - $\binom{n}{0} = \binom{n}{n} = 1$ — die leere bzw. die volle Teilmenge
> - $\binom{n}{1} = n$, $\binom{n}{n-1} = n$
> - $\binom{n}{k} = \binom{n}{n-k}$ — Symmetrie über das Komplement
> - $\binom{n}{k} = 0$, sobald $k$ außerhalb von $\{0,\dots,n\}$ liegt

Zwei tragende Identitäten:
$$\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k} \qquad \text{(Pascal)}$$
$$\sum_{k=0}^{n} \binom{n}{k} = 2^n, \qquad (a+b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k.$$

## Bild

Das Pascal-Dreieck entsteht, indem jede Zahl die Summe der beiden darüber ist. Die $n$-te Zeile enthält $\binom{n}{0}, \dots, \binom{n}{n}$; ihre Summe ist $2^n$, weil jede Teilmenge genau einmal gezählt wird. Der Name kommt aus dem binomischen Lehrsatz: Die Koeffizienten beim Ausmultiplizieren von $(a+b)^n$ sind genau diese Zahlen.

## Beispiele

> [!example] Ausrechnen
> $$\binom{5}{2} = \frac{5 \cdot 4}{2 \cdot 1} = 10.$$
> Die $k$ oberen Faktoren reichen; die restlichen Fakultäten kürzen sich.

> [!example] Binomischer Lehrsatz
> $$(a+b)^3 = \binom{3}{0}a^3 + \binom{3}{1}a^2b + \binom{3}{2}ab^2 + \binom{3}{3}b^3 = a^3 + 3a^2b + 3ab^2 + b^3.$$
> Jeder Term entsteht, indem man aus drei Faktoren $k$-mal $b$ und $(3-k)$-mal $a$ wählt; dafür gibt es $\binom{3}{k}$ Möglichkeiten.

> [!example] Zeilensumme
> $\sum_{k=0}^{4} \binom{4}{k} = 1+4+6+4+1 = 16 = 2^4$. Das zählt alle Teilmengen einer $4$-elementigen Menge nach ihrer Größe.

> [!failure] Kein Binomialkoeffizient
> $\binom{4}{2} = 8$ wäre falsch, auch wenn $\frac{4^2}{2} = 8$ ist. Der Binomialkoeffizient zählt **Teilmengen ohne Reihenfolge und ohne Wiederholung**; $4^2/2$ hat mit diesem Zählproblem nichts zu tun. Richtig ist $\binom{4}{2} = 6$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Anzahlen von Teilmengen, Koeffizienten im binomischen Lehrsatz, Vereinfachen mit Pascal, Wahrscheinlichkeiten in der [[Binomialverteilung]].
- **Falle:** Zähler und Nenner verwechseln. $\binom{n}{k}$ hat $k$ Faktoren im Zähler, beginnend bei $n$, nicht $n!$ ungekürzt hinschreiben und falsch kürzen.
- **Falle:** $k > n$ einsetzen und eine negative Fakultät erhalten. Die Konvention $\binom{n}{k} = 0$ verhindert das.
- **Falle:** $\binom{n}{k}$ mit $\binom{k}{n}$ vertauschen. Die Reihenfolge in der Schreibweise ist nicht symmetrisch.
- **Falle:** Die Symmetrie nur bei $k \le n/2$ vermuten. Sie gilt für alle $0 \le k \le n$.

## Selbsttest

> [!question]- Was ist $\binom{7}{0}$ und was $\binom{7}{7}$?
> Beide sind $1$: die leere Teilmenge und die ganze Menge.

> [!question]- Warum ist $\binom{n}{k} = 0$ für $k > n$?
> Eine $n$-elementige Menge hat keine Teilmenge mit mehr als $n$ Elementen. Die Fakultätsformel wäre dort nicht definiert, die Konvention schließt die Lücke.

> [!question]- Welcher Koeffizient steht bei $a^2b^3$ in $(a+b)^5$?
> $\binom{5}{3} = 10$ — man wählt die drei Faktoren, die $b$ beisteuern (oder die zwei für $a$; die Symmetrie macht es gleich).

## Verknüpfungen

- Braucht: [[Kombination]], [[Permutation]]
- Führt zu: [[Binomische Formeln]], [[Inklusion-Exklusion]], [[Binomialverteilung]]
- In Sisyphus: —

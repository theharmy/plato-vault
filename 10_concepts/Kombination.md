---
title: "Kombination"
aliases: ["combination", "Auswahl ohne Reihenfolge"]
tags: [math/discrete]
status: draft
source: "WRUMS / DAP1"
sisyphus: ""
requires: ["[[Zählprinzip]]", "[[Permutation]]"]
leads_to: ["[[Binomialkoeffizient]]", "[[Inklusion-Exklusion]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS / DAP1

# Kombination

**In einem Satz.** Eine Kombination ist eine Auswahl ohne Reihenfolge; es gibt $\binom{n}{k}$ davon.

## Lesen & Schreiben

- Liest man: „$k$ aus $n$ auswählen“, „$k$-elementige Teilmenge“
- Symbol: $\binom{n}{k}$, gesprochen „$n$ über $k$“
- Vier Fälle sauber trennen: mit/ohne Wiederholung und mit/ohne Reihenfolge.
- Englisch: combination
- Nicht verwechseln mit: [[Permutation]] — dort zählt die Reihenfolge mit

## Definition

> [!abstract] Kombination
> Eine **Kombination** von $k$ aus $n$ Objekten ist eine $k$-elementige Teilmenge einer $n$-elementigen Menge. Ohne Wiederholung gibt es
> $$\binom{n}{k} = \frac{n!}{k!\,(n-k)!}$$
> davon.
>
> **Mit Wiederholung** (jedes Objekt beliebig oft, Reihenfolge egal) gibt es
> $$\binom{n+k-1}{k}$$
> Auswahlen.
>
> Bestandteile:
> - $n$: Anzahl der verfügbaren Objekte
> - $k$: Anzahl der Plätze in der Auswahl, $0 \le k \le n$ ohne Wiederholung
> - $\binom{n}{k} = 0$ für $k > n$ oder $k < 0$

Die vier Zählfälle im Überblick:

| | ohne Wiederholung | mit Wiederholung |
|---|---|---|
| **mit Reihenfolge** | $\frac{n!}{(n-k)!}$ | $n^k$ |
| **ohne Reihenfolge** | $\binom{n}{k}$ | $\binom{n+k-1}{k}$ |

## Bild

Erst ordnen, dann vergessen: Es gibt $\frac{n!}{(n-k)!}$ geordnete Auswahlen. Jede ungeordnete Auswahl tritt dabei in allen $k!$ Reihenfolgen auf, also teilt man durch $k!$. Bei Wiederholung denkt man sich die $k$ Plätze als eine Reihe von Objekten und $n-1$ Trennstriche zwischen den Sorten.

## Beispiele

> [!example] Lotto
> „6 aus 49“ ohne Reihenfolge und ohne Wiederholung:
> $$\binom{49}{6} = \frac{49\cdot48\cdot47\cdot46\cdot45\cdot44}{6!} = 13\,983\,816.$$

> [!example] Team
> Aus $10$ Personen ein Team von $3$ wählen: $\binom{10}{3} = \frac{10\cdot9\cdot8}{3!} = 120$. Die Reihenfolge der Nennung ist irrelevant.

> [!example] Mit Wiederholung
> Drei Kugeln Eis aus fünf Sorten, Reihenfolge egal, Sorten dürfen sich wiederholen: $\binom{5+3-1}{3} = \binom{7}{3} = 35$. Jede Auswahl ist durch die Anzahlen der Sorten festgelegt.

> [!failure] Keine Kombination
> „Ein vierstelliger PIN aus $10$ Ziffern: $\binom{10}{4}$“ ist falsch. Beim PIN zählt die Reihenfolge, und Ziffern dürfen sich wiederholen. Richtig ist $10^4$. Wer Reihenfolge und Wiederholung verwechselt, landet im falschen Feld der Tabelle.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Teams, Ausschüsse, Lottoscheine, Auswahlen aus Sorten; „mindestens ein“ über das Gegenereignis.
- **Falle:** Reihenfolge mitzählen. Wenn $(A,B)$ und $(B,A)$ dasselbe Objekt sind, wird durch $k!$ geteilt.
- **Falle:** Wiederholung übersehen. Dürfen Objekte mehrfach gewählt werden, gilt $\binom{n+k-1}{k}$, nicht $\binom{n}{k}$.
- **Falle:** $n$ und $k$ vertauschen. $\binom{n}{k}$ wählt $k$ aus $n$; $\binom{k}{n}$ ist bei $k<n$ null.
- **Falle:** „Mindestens ein“ direkt zählen. Meist ist das Gegenereignis („kein einziges“) einfacher.

## Selbsttest

> [!question]- Wie viele $5$-elementige Teilmengen hat eine $8$-elementige Menge?
> $\binom{8}{5} = \binom{8}{3} = 56$.

> [!question]- Warum ist $\binom{n}{k} = \binom{n}{n-k}$?
> Eine $k$-elementige Teilmenge ist durch ihr Komplement mit $n-k$ Elementen eindeutig bestimmt. Beide werden gleich oft gezählt.

> [!question]- Ein Eis hat drei Kugeln aus fünf Sorten, Reihenfolge egal, Wiederholung erlaubt. Wie viele Möglichkeiten?
> $\binom{5+3-1}{3} = \binom{7}{3} = 35$.

## Verknüpfungen

- Braucht: [[Zählprinzip]], [[Permutation]]
- Führt zu: [[Binomialkoeffizient]], [[Inklusion-Exklusion]]
- In Sisyphus: —

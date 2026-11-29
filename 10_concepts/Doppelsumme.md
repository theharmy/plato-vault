---
title: "Doppelsumme"
aliases: ["double sum", "Mehrfachsumme"]
tags: [math/discrete]
status: draft
source: "MafI1 / DAP1"
sisyphus: ""
requires: ["[[Summenzeichen]]", "[[Indexshift]]"]
leads_to: ["[[Teleskopsumme]]", "[[Zählprinzip]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 / DAP1

# Doppelsumme

**In einem Satz.** Eine Doppelsumme summiert über zwei Indizes; bei endlichen Grenzen ist die Reihenfolge egal.

## Lesen & Schreiben

- Liest man: „Summe über $i$ und $j$“, „für alle Paare $(i,j)$“
- Form: $\sum_{i=1}^{m} \sum_{j=1}^{n} a_{ij}$ — äußere Summe zuerst, innere Summe im Summanden
- Bei fester äußerer Grenze lässt sich die innere Summe zuerst auswerten.
- Englisch: double sum, multiple sum
- Nicht verwechseln mit: [[Summenzeichen]] — dort nur ein Laufindex

## Definition

> [!abstract] Doppelsumme
> Für endliche Indexmengen $I$ und $J$ ist
> $$\sum_{i \in I} \sum_{j \in J} a_{ij} := \sum_{i \in I} \Bigl( \sum_{j \in J} a_{ij} \Bigr).$$
> Sind beide Grenzen endlich, so gilt
> $$\sum_{i=1}^{m} \sum_{j=1}^{n} a_{ij} = \sum_{j=1}^{n} \sum_{i=1}^{m} a_{ij}.$$
>
> Bestandteile:
> - $a_{ij}$: Summand, hängt von beiden Indizes ab
> - äußere Summe: läuft über $i$, innerer Ausdruck ist selbst eine Summe
> - Vertauschbarkeit: bei **endlichen** Grenzen uneingeschränkt; bei unendlichen Grenzen nicht ohne Konvergenzbedingung

Hängt eine Grenze vom anderen Index ab, ist die Menge der Paare kein Rechteck. Dann beschreibt man das Gebiet zuerst und summiert in der passenden Reihenfolge.

## Bild

Eine Doppelsumme zählt eine Tabelle: Zeilen $i$, Spalten $j$, jeder Eintrag $a_{ij}$ wird einmal mitgenommen. Die Reihenfolge der Summation ist die Reihenfolge des Abzählens — erst zeilenweise, dann spaltenweise. Bei einem vollen Rechteck kommt dasselbe heraus.

## Beispiele

> [!example] Rechteck
> $$\sum_{i=1}^{3} \sum_{j=1}^{4} 1 = 3 \cdot 4 = 12.$$
> Die innere Summe ist $4$, die äußere addiert das dreimal. Allgemein: $\sum_{i=1}^{m}\sum_{j=1}^{n} 1 = mn$.

> [!example] Produktstruktur
> $$\sum_{i=1}^{m} \sum_{j=1}^{n} a_i b_j = \Bigl(\sum_{i=1}^{m} a_i\Bigr)\Bigl(\sum_{j=1}^{n} b_j\Bigr).$$
> Der Summand faktorisiert, also darf man die Summen trennen. Für $a_i = i$, $b_j = 1$ ergibt sich $\frac{m(m+1)}{2} \cdot n$.

> [!example] Dreiecksgebiet
> $$\sum_{i=1}^{n} \sum_{j=1}^{i} 1 = \sum_{i=1}^{n} i = \frac{n(n+1)}{2}.$$
> Die innere Grenze hängt von $i$ ab. Vertauscht man die Reihenfolge naiv, ohne das Gebiet neu zu beschreiben, wird die Summe falsch.

> [!failure] Keine freie Vertauschung
> $\sum_{i=1}^{n} \sum_{j=1}^{i} a_{ij} \neq \sum_{j=1}^{n} \sum_{i=1}^{j} a_{ij}$ im Allgemeinen. Das Gebiet $\{(i,j) : 1 \le j \le i \le n\}$ muss als $\{(i,j) : j \le i \le n\}$ neu geschrieben werden, sonst summiert man über ein anderes Dreieck.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Anzahl von Paaren zählen, Summen mit Produktstruktur trennen, Dreiecksgebiete umschreiben, Laufzeitanalyse verschachtelter Schleifen.
- **Falle:** Vertauschen, obwohl eine Grenze vom anderen Index abhängt. Zuerst das Gebiet skizzieren, dann die neue Grenze ablesen.
- **Falle:** Die innere Summe als Konstante behandeln, obwohl sie von $i$ abhängt.
- **Falle:** Bei unendlichen Reihen vertauschen. Dort braucht man absolute Konvergenz; endliche Grenzen sind der sichere Fall.
- **Falle:** Doppelte Indizes in einer Formel: $\sum_i \sum_j$ ist nicht $\sum_i \cdot \sum_j$ — nur bei faktorisierendem Summanden.

## Selbsttest

> [!question]- Darf man bei $\sum_{i=1}^{3}\sum_{j=1}^{4} a_{ij}$ die Summen vertauschen?
> Ja, beide Grenzen sind endlich und unabhängig. Es sind dieselben $12$ Paare, nur in anderer Reihenfolge addiert.

> [!question]- Wie lautet $\sum_{i=1}^{n}\sum_{j=1}^{i} 1$ in geschlossener Form?
> $\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$.

> [!question]- Warum ist die Vertauschung bei $\sum_{i=1}^{n}\sum_{j=1}^{i} a_{ij}$ nicht einfach?
> Weil die innere obere Grenze von $i$ abhängt. Nach dem Vertauschen muss die äußere Grenze die Bedingung $j \le i \le n$ widerspiegeln, also $\sum_{j=1}^{n}\sum_{i=j}^{n} a_{ij}$.

## Verknüpfungen

- Braucht: [[Summenzeichen]], [[Indexshift]]
- Führt zu: [[Teleskopsumme]], [[Zählprinzip]]
- In Sisyphus: —

---
title: "Inklusion-Exklusion"
aliases: ["inclusion-exclusion", "Siebformel", "Ein- und Ausschluss"]
tags: [math/discrete]
status: draft
source: "WRUMS / DAP1"
sisyphus: ""
requires: ["[[Menge]]", "[[Mengenoperation]]", "[[Mächtigkeit]]"]
leads_to: ["[[Zählprinzip]]", "[[Kombination]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS / DAP1

# Inklusion-Exklusion

**In einem Satz.** Inklusion-Exklusion zählt Vereinigungen, indem Überlappungen abgezogen und mehrfache Überlappungen wieder addiert werden.

## Lesen & Schreiben

- Liest man: „zähle alle, ziehe die Doppelten ab, addiere die Dreifachen wieder“
- Auch **Siebformel** genannt.
- Symbole: $|A \cup B|$, $|A \cap B|$, $|A \cap B \cap C|$
- Englisch: inclusion-exclusion principle
- Nicht verwechseln mit: [[Zählprinzip]] — dort werden disjunkte Fälle addiert, hier überlappende korrigiert

## Definition

> [!abstract] Inklusion-Exklusion
> Für endliche Mengen $A, B, C$ gilt
> $$|A \cup B| = |A| + |B| - |A \cap B|,$$
> $$|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |A \cap C| - |B \cap C| + |A \cap B \cap C|.$$
>
> Allgemein für $A_1, \dots, A_n$:
> $$\Bigl|\bigcup_{i=1}^{n} A_i\Bigr| = \sum_{\varnothing \neq I \subseteq \{1,\dots,n\}} (-1)^{|I|+1} \Bigl|\bigcap_{i \in I} A_i\Bigr|.$$
>
> Bestandteile:
> - Summe über alle nichtleeren Indexmengen $I$
> - Vorzeichen $(-1)^{|I|+1}$: einfach positiv, doppelt negativ, dreifach positiv
> - Jedes Element wird netto genau einmal gezählt

## Bild

Drei sich überlappende Kreise. Wer die Flächen einfach addiert, zählt die Zweifachüberlappungen doppelt und die Dreifachüberlappung dreifach. Das Abziehen der Paare korrigiert die Zweifachen, macht aber die Dreifachen zu oft negativ — deshalb kommt die Dreifachmenge wieder dazu. Das Vorzeichen wechselt mit jeder Stufe.

## Beispiele

> [!example] Zwei Mengen
> Unter den Zahlen $1$ bis $100$: $50$ sind durch $2$ teilbar, $33$ durch $3$, $16$ durch $6$. Also sind
> $$50 + 33 - 16 = 67$$
> Zahlen durch $2$ oder $3$ teilbar.

> [!example] Drei Mengen
> Zahlen $1$ bis $100$, teilbar durch $2$, $3$ oder $5$: $50+33+20 = 103$; Paare: $16$ (durch $6$), $10$ (durch $10$), $6$ (durch $15$); Dreifach: $3$ (durch $30$). Ergebnis $103 - 32 + 3 = 74$.

> [!example] Surjektionen
> Anzahl der surjektiven Abbildungen von einer $4$-Menge auf eine $3$-Menge: $A_i$ sei die Menge der Abbildungen, die den Wert $i$ verfehlen. Dann
> $$3^4 - \binom{3}{1}2^4 + \binom{3}{2}1^4 = 81 - 48 + 3 = 36.$$
> Ohne die letzte Korrektur würde man Abbildungen, die zwei Werte verfehlen, zu oft abziehen.

> [!failure] Kein Inklusion-Exklusion
> $|A \cup B \cup C| = |A|+|B|+|C| - |A\cap B| - |A\cap C| - |B\cap C|$ ist falsch: Elemente in allen drei Mengen werden dreimal addiert und dreimal abgezogen, bleiben also null. Der Term $+|A \cap B \cap C|$ fehlt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „mindestens eines von …“, Teilbarkeiten, Surjektionen, Anzahlen mit verbotenen Eigenschaften.
- **Falle:** Den letzten Term vergessen. Bei drei Mengen gehört $+|A\cap B\cap C|$ dazu, bei vier Mengen abwechselnd weiter.
- **Falle:** Vorzeichen vertauschen. Die Stufe der Überlappung bestimmt das Vorzeichen: ungerade positiv, gerade negativ.
- **Falle:** Überlappungen nicht disjunkt zählen. Die Formel korrigiert genau die Mehrfachzählung; wer einzelne Teile doppelt abzieht, zerstört sie.
- **Falle:** Bei „kein Element in …“ das Gegenereignis vergessen. Oft ist $|M \setminus (A_1 \cup \dots)| = |M| - |A_1 \cup \dots|$ der kürzere Weg.

## Selbsttest

> [!question]- Wie viele Zahlen von $1$ bis $100$ sind durch $2$ oder $3$ teilbar?
> $50 + 33 - 16 = 67$. Die $16$ sind die Vielfachen von $6$.

> [!question]- Warum wird bei drei Mengen die Dreifachmenge wieder addiert?
> Weil sie in der Summe der Einzelmengen dreimal addiert und in der Summe der Paare dreimal abgezogen wurde — netto null. Erst $+1$ macht daraus wieder eins.

> [!question]- Wie zählt man „keine der Eigenschaften“?
> Über das Gegenereignis: $|M| - |A_1 \cup \dots \cup A_n|$, wobei die Vereinigung per Inklusion-Exklusion berechnet wird.

## Verknüpfungen

- Braucht: [[Menge]], [[Mengenoperation]], [[Mächtigkeit]]
- Führt zu: [[Zählprinzip]], [[Kombination]]
- In Sisyphus: —

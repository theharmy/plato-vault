---
title: Kombinatorik zu Wahrscheinlichkeit
aliases: ["combinatorics to probability", "counting probabilities"]
tags: [fundament]
status: draft
source: "WRUMS / MafI1"
sisyphus: ""
requires: ["[[Zählprinzip]]", "[[Kombination]]", "[[Mächtigkeit]]"]
leads_to: ["[[Laplace-Experiment]]", "[[Wahrscheinlichkeitsraum]]", "[[Bedingte Wahrscheinlichkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS / MafI1

# Kombinatorik → Wahrscheinlichkeit

**In einem Satz.** Beim Laplace-Experiment ist Wahrscheinlichkeit nur Zählen: $P(A) = \lvert A \rvert / \lvert \Omega \rvert$.

## Was du schon kennst

[[Zählprinzip]]: Bei $r$ unabhängigen Schritten mit $n_k$ Möglichkeiten ist die Gesamtzahl $\prod_k n_k$. Daraus [[Permutation]]en, [[Kombination]]en und [[Binomialkoeffizient]]en. Das Ergebnis ist immer eine Anzahl $\lvert A \rvert$ — eine Zahl, kein Maß.

## Was daraus wird

Ein [[Laplace-Experiment]] ist ein endlicher [[Wahrscheinlichkeitsraum]], in dem alle Ergebnisse gleich wahrscheinlich sind:

$$
\Omega \text{ endlich}, \qquad P(\{\omega\}) = \frac{1}{\lvert \Omega \rvert}, \qquad P(A) = \frac{\lvert A \rvert}{\lvert \Omega \rvert}.
$$

Jede Wahrscheinlichkeitsaufgabe wird damit zu zwei Zählaufgaben. Die Mengenregeln übertragen sich unmittelbar, weil $P$ ein Maß auf den Teilmengen ist.

## Was genau übernommen wird

| Kombinatorik | Wahrscheinlichkeit | Was es bedeutet |
|---|---|---|
| $\Omega$ endlich | Ergebnismenge | die Grundmenge wird zum Ergebnisraum |
| $A \subseteq \Omega$ | Ereignis | „günstige“ Ausgänge |
| $\lvert A \rvert$ | Anzahl günstiger Ergebnisse | Zähler |
| $\lvert \Omega \rvert$ | Anzahl aller Ergebnisse | Nenner |
| $\lvert A \rvert / \lvert \Omega \rvert$ | $P(A)$ | Quotient der Anzahlen |
| $\lvert A^{\mathsf{c}} \rvert = \lvert \Omega \rvert - \lvert A \rvert$ | $P(A^{\mathsf{c}}) = 1-P(A)$ | Gegenereignis |
| $\lvert A \cup B \rvert$ per Inklusion-Exklusion | $P(A \cup B) = P(A)+P(B)-P(A \cap B)$ | Vereinigung |
| Zählprinzip | Anzahl der Pfade im Ereignisbaum | Konstruktion der Ergebnisse |

## Wo es ohne die Voraussetzung schiefgeht

Die Gleichverteilung ist keine Eigenschaft der Menge, sondern eine Annahme. Zwei Würfel haben $36$ geordnete Ergebnisse, alle gleich wahrscheinlich. Die elf möglichen Augensummen sind es nicht: $P(7) = \frac{6}{36} = \frac16$, aber $P(2) = \frac{1}{36}$. Wer die Summen als Ergebnisse behandelt und $1/11$ rechnet, hat die falsche Grundmenge gewählt.

Dasselbe Problem entsteht beim falschen Zählmodell. „6 aus 49“ ohne Reihenfolge ergibt $\binom{49}{6}$ Ergebnisse; zählt man geordnet, sind es $49 \cdot 48 \cdots 44$, und jede Ziehung wird $6!$-fach gezählt. Zähler und Nenner müssen dasselbe Modell benutzen.

Bei unendlichem $\Omega$ versagt der Quotient endgültig: $\lvert A \rvert$ und $\lvert \Omega \rvert$ sind dann unendlich, ihr Verhältnis erklärt nichts. Dort braucht man ein Maß, nicht eine Anzahl.

## Vorkommen

- **WRUMS:** Laplace-Experiment als Einstieg in die Wahrscheinlichkeit.
- **MafI1:** Zählprinzip, Kombination und Binomialkoeffizient als Werkzeuge.
- **Übungen:** Lotto, Geburtstagsparadox, Ziehen ohne Zurücklegen.
- **[[Bedingte Wahrscheinlichkeit]]:** $P(A \mid B) = \lvert A \cap B \rvert / \lvert B \rvert$ im Laplace-Fall.

## Selbsttest

> [!question]- Warum ist $P(\text{Summe } 7) = \frac16$ und nicht $\frac1{11}$?
> Weil die $36$ geordneten Würfelpaare gleich wahrscheinlich sind, nicht die elf Summen. Die Summe $7$ entsteht auf sechs Arten: $(1,6)$ bis $(6,1)$.

> [!question]- Warum darf man günstige durch alle Ergebnisse teilen?
> Nur bei Gleichverteilung. Dann hat jedes Ergebnis dasselbe Gewicht $1/\lvert \Omega \rvert$, und die Summe über $A$ ergibt $\lvert A \rvert/\lvert \Omega \rvert$. Bei einem gezinkten Würfel gilt das nicht.

> [!question]- Warum benutzt man für Lotto $\binom{49}{6}$ statt $49 \cdot 48 \cdots 44$?
> Weil die Reihenfolge der gezogenen Kugeln keine Rolle spielt. Die geordnete Zählung enthält jede Ziehung $6!$-fach; der Binomialkoeffizient teilt diese Mehrfachzählung heraus.

## Verknüpfungen

- Braucht: [[Zählprinzip]], [[Kombination]], [[Mächtigkeit]]
- Führt zu: [[Laplace-Experiment]], [[Wahrscheinlichkeitsraum]], [[Bedingte Wahrscheinlichkeit]]
- In Sisyphus: —

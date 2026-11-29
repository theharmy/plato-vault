---
title: Menge zu Wahrscheinlichkeitsraum
aliases: ["set to probability space", "events as sets"]
tags: [fundament]
status: draft
source: "MafI1 VL01 / WRUMS"
sisyphus: ""
requires: ["[[Menge]]", "[[Mengenoperation]]", "[[Potenzmenge]]"]
leads_to: ["[[Wahrscheinlichkeitsraum]]", "[[Kolmogorov-Axiome]]", "[[Ereignis]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL01 / WRUMS

# Menge → Wahrscheinlichkeitsraum

**In einem Satz.** Ein Wahrscheinlichkeitsraum ist eine Menge mit einer Ereignisalgebra und einem Maß, das die Mengenoperationen respektiert.

## Was du schon kennst

[[Menge]] — eine Zusammenfassung unterscheidbarer Objekte, ohne Reihenfolge und ohne Mehrfachzählung. Darauf [[Mengenoperation]]en: $A \cup B$, $A \cap B$, $A^{\mathsf{c}} = \Omega \setminus A$, dazu $\varnothing$ und die [[Potenzmenge]] $\mathcal{P}(\Omega)$ als Menge aller Teilmengen. Mehr ist an einer Menge nicht vorhanden: keine Gewichte, keine Wahrscheinlichkeiten.

## Was daraus wird

Ein [[Wahrscheinlichkeitsraum]] ist ein Tripel $(\Omega, \mathcal{F}, P)$:

- $\Omega$ ist die Ergebnismenge, $\omega \in \Omega$ ein einzelnes Ergebnis.
- $\mathcal{F} \subseteq \mathcal{P}(\Omega)$ ist die Ereignisalgebra: $\Omega \in \mathcal{F}$, abgeschlossen unter Komplement und abzählbaren Vereinigungen. Ihre Elemente heißen [[Ereignis]]se.
- $P \colon \mathcal{F} \to [0,1]$ ist ein Maß mit $P(\Omega) = 1$ und $P(A \cup B) = P(A)+P(B)$ für disjunkte $A,B$.

Die Mengensprache bleibt vollständig erhalten; $P$ kommt als zusätzliche Abbildung auf genau die Mengen hinzu, die in $\mathcal{F}$ liegen dürfen.

## Was genau übernommen wird

| Menge | Wahrscheinlichkeitsraum | Was es bedeutet |
|---|---|---|
| Grundmenge $\Omega$ | Ergebnismenge | alle möglichen Ausgänge |
| Teilmenge $A \subseteq \Omega$ | Ereignis $A \in \mathcal{F}$ | „welche Ausgänge gehören dazu“ |
| $\mathcal{P}(\Omega)$ | $\mathcal{F}$ | im Allgemeinen echt kleiner |
| $A \cup B$ | „$A$ oder $B$“ | mindestens eines tritt ein |
| $A \cap B$ | „$A$ und $B$“ | beide treten ein |
| $A^{\mathsf{c}}$ | Gegenereignis | $A$ tritt nicht ein |
| $\varnothing$, $\Omega$ | unmögliches, sicheres Ereignis | $P(\varnothing)=0$, $P(\Omega)=1$ |
| Mächtigkeit $\lvert A \rvert$ | Maß $P(A)$ | Zählen wird zum Messen |

## Wo es ohne die Voraussetzung schiefgeht

Ohne $\mathcal{F}$ gibt es nichts, worauf $P$ definiert sein könnte. Für $\Omega = [0,1]$ mit Gleichverteilung lässt sich nicht jede Teilmenge messen; deshalb ist $\mathcal{F}$ echt kleiner als $\mathcal{P}(\Omega)$. Fehlt die Abgeschlossenheit unter Komplement, ist $P(A^{\mathsf{c}})$ nicht definiert, obwohl $A^{\mathsf{c}}$ als Menge existiert. Fehlt die Abgeschlossenheit unter Vereinigung, ist „$A$ oder $B$“ kein Ereignis.

Auch die Mächtigkeit trägt nicht mehr. Sei $\Omega = [0,1]$ mit Gleichverteilung. Jedes einzelne Ergebnis hat $P(\{\omega\}) = 0$, trotzdem ist $P(\Omega) = 1$. Die Wahrscheinlichkeit sitzt nicht in den Punkten, sondern im Maß; $\lvert A \rvert / \lvert \Omega \rvert$ ist hier sinnlos, weil beide Mächtigkeiten unendlich sind.

## Vorkommen

- **WRUMS:** Wahrscheinlichkeitsraum und Kolmogorov-Axiome.
- **MafI1 VL01:** Mengen und Mengenoperationen als Sprache, in der Ereignisse formuliert werden.
- **Laplace-Experiment:** der endliche Spezialfall, in dem $\mathcal{F} = \mathcal{P}(\Omega)$ gewählt werden kann.

## Selbsttest

> [!question]- Warum ist $\mathcal{F}$ nicht immer die ganze Potenzmenge?
> Weil sich auf $[0,1]$ nicht jede Teilmenge so messen lässt, dass $P$ alle geforderten Eigenschaften behält. $\mathcal{F}$ sammelt genau die messbaren Teilmengen.

> [!question]- Warum ist $P(\varnothing) = 0$?
> Aus $P(\Omega) = P(\Omega \cup \varnothing) = P(\Omega)+P(\varnothing)$ und $P(\Omega)=1$ folgt $P(\varnothing)=0$; die beiden Mengen sind disjunkt.

> [!question]- Wie berechnet man $P(A^{\mathsf{c}})$, und warum geht das?
> $P(A^{\mathsf{c}}) = 1-P(A)$, weil $A$ und $A^{\mathsf{c}}$ disjunkt sind und sich zu $\Omega$ vereinigen. Dafür muss $A^{\mathsf{c}}$ überhaupt in $\mathcal{F}$ liegen.

## Verknüpfungen

- Braucht: [[Menge]], [[Mengenoperation]], [[Potenzmenge]]
- Führt zu: [[Wahrscheinlichkeitsraum]], [[Kolmogorov-Axiome]], [[Ereignis]]
- In Sisyphus: —

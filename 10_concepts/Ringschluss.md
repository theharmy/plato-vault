---
title: "Ringschluss"
aliases: ["cyclic proof of equivalence", "Beweis durch Ringschluss", "Äquivalenzkette"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03b, Baukasten"
sisyphus: "ws26/MafI1/Vorlesungen/03b_Beweise.md"
requires: ["[[Beweis]]", "[[Äquivalenz von Formeln]]"]
leads_to: ["[[Basis]]", "[[Determinante]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03b, Baukasten

# Ringschluss

**In einem Satz.** Ein Ringschluss beweist mehrere äquivalente Aussagen, indem er die Implikationen einmal im Kreis zeigt.

## Lesen & Schreiben

- Muster: „(1) $\Rightarrow$ (2) $\Rightarrow$ (3) $\Rightarrow$ (1)“
- Für $n$ Aussagen braucht man $n$ Implikationen, nicht $n(n-1)$
- Englisch: cyclic proof of equivalence
- Nicht verwechseln mit: [[Vollständige Induktion]] — der Ringschluss ist kein Induktionsbeweis

## Definition

> [!abstract] Ringschluss
> Seien $A_1,\dots,A_n$ Aussagen. Gilt
> $$
> A_1 \Rightarrow A_2 \Rightarrow \dots \Rightarrow A_n \Rightarrow A_1,
> $$
> so sind alle $A_i$ äquivalent.

## Bild

Ein Kreis aus Einbahnstraßen: Von jedem Punkt kommt man zu jedem anderen, weil man einfach im Kreis fährt. Deshalb reichen $n$ Pfeile für $\binom{n}{2}$ Richtungen.

## Beispiele

> [!example] Quadratische Matrix
> Für $A \in \mathbb{R}^{n \times n}$ sind äquivalent:
> 1. $A$ ist invertierbar,
> 2. $\det A \neq 0$,
> 3. $\operatorname{rg} A = n$,
> 4. $\ker A = \{\mathbf{0}\}$,
> 5. die Spalten von $A$ bilden eine [[Basis]] von $\mathbb{R}^n$.
>
> Statt zehn Implikationen zeigt man fünf: (1) $\Rightarrow$ (2) $\Rightarrow$ (3) $\Rightarrow$ (4) $\Rightarrow$ (5) $\Rightarrow$ (1).

> [!example] Metrische Eigenschaften
> Für einen metrischen Raum sind „$x_n \to x$“, „jede Umgebung von $x$ enthält fast alle $x_n$“ und „$d(x_n,x) \to 0$“ äquivalent — ein Ringschluss über drei Definitionen derselben Sache.

> [!failure] Kein Ringschluss
> $A \Rightarrow B$ und $C \Rightarrow B$ zeigen. Das verbindet $A$ und $C$ nicht: Beide können $B$ implizieren, ohne etwas miteinander zu tun zu haben. Der Kreis muss **geschlossen** sein.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige, dass folgende Aussagen äquivalent sind“ — Reihenfolge so wählen, dass jede Implikation machbar ist. Die einfachste Kette gewinnt, nicht die naheliegendste.
- **Falle:** Die Richtung verwechseln. $A \Rightarrow B$ ist nicht $B \Rightarrow A$; im Kreis muss jeder Pfeil einzeln stimmen.
- **Falle:** Eine Implikation doppelt zeigen und eine andere auslassen. Bei $n$ Aussagen sind genau $n$ Pfeile nötig.
- **Falle:** $\Rightarrow$ und $\iff$ mischen. Innerhalb des Ringschlusses genügt $\Rightarrow$; wer $\iff$ schreibt, behauptet mehr, als bewiesen wurde.

## Selbsttest

> [!question]- Wie viele Implikationen braucht ein Ringschluss über 4 Aussagen?
> Vier: $A \Rightarrow B \Rightarrow C \Rightarrow D \Rightarrow A$. Daraus folgen alle 12 gerichteten Implikationen.

> [!question]- Warum reicht der Kreis für alle Richtungen?
> Weil man Implikationen verketten darf: $B \Rightarrow C \Rightarrow D \Rightarrow A$ zeigt $B \Rightarrow A$ in drei Schritten.

> [!question]- Wann ist ein Ringschluss besser als $n(n-1)$ Einzelbeweise?
> Wenn die Aussagen dieselbe Sache in verschiedenen Sprachen beschreiben — dann ist jede Implikation ein kurzer Übersetzungsschritt.

## Verknüpfungen

- Braucht: [[Beweis]], [[Äquivalenz von Formeln]]
- Führt zu: [[Basis]], [[Determinante]], [[Rang]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03b_Beweise.md`

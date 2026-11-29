---
title: "Beweis"
aliases: ["proof", "Beweisbaukasten"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03b, Baukasten für Beweise"
sisyphus: "ws26/MafI1/Vorlesungen/03b_Beweise.md"
requires: ["[[Implikation]]", "[[Äquivalenz von Formeln]]"]
leads_to: ["[[Direkter Beweis]]", "[[Widerspruchsbeweis]]", "[[Vollständige Induktion]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03b, Baukasten für Beweise

# Beweis

**In einem Satz.** Ein Beweis ist eine lückenlose Kette von Schlüssen von den Voraussetzungen zur Behauptung.

## Lesen & Schreiben

- Aufbau: **Voraussetzung** → **Behauptung** → **Beweis**
- „Sei …“ führt eine beliebige Größe ein, „ohne Einschränkung“ erlaubt eine Vereinfachung, „q.e.d.“ / $\square$ beendet
- Englisch: proof
- Nicht verwechseln mit: einem **Beispiel** — ein Beispiel prüft einen Fall, ein Beweis alle

## Definition

> [!abstract] Beweis
> Ein Beweis einer Aussage $B$ aus Voraussetzungen $A_1,\dots,A_n$ ist eine endliche Folge von Schlüssen, in der jede Zeile aus den Voraussetzungen, bereits bewiesenen Sätzen oder früheren Zeilen folgt und die in $B$ endet.

## Bild

Ein Beweis ist ein Weg, kein Ergebnis. Die Beweisfigur hängt von der **Form** der Behauptung ab — nicht vom Thema. Deshalb reicht ein Baukasten:

| zu zeigen | Technik |
|---|---|
| $A \Rightarrow B$ | [[Direkter Beweis]], [[Kontraposition]], [[Widerspruchsbeweis]] |
| $A \iff B$ | beide Richtungen, oder [[Ringschluss]] |
| $\forall x \in M : A(x)$ | „Sei $x \in M$ beliebig“, dann $A(x)$ zeigen |
| $\exists x \in M : A(x)$ | ein konkretes $x$ angeben und nachweisen |
| $\exists! x \in M : A(x)$ | Existenz und Eindeutigkeit getrennt |
| $\neg A$ | $A$ annehmen und zum Widerspruch führen |
| $A \lor B$ | eines der beiden zeigen, oder [[Fallunterscheidung]] |
| $A \land B$ | beide einzeln zeigen |

## Beispiele

> [!example] Direkter Beweis einer Implikation
> **Behauptung.** $\forall x \in \mathbb{R} : x > 2 \Rightarrow x^2 > 4$.
>
> **Beweis.** Sei $x \in \mathbb{R}$ mit $x > 2$. Dann ist $x > 0$, also $x^2 > 2x$. Wegen $x > 2$ ist $2x > 4$. Zusammen: $x^2 > 4$. $\square$

> [!example] Beweis einer Allaussage
> **Behauptung.** $\forall x \in \mathbb{R} : x^2 - 2x + 1 \ge 0$.
>
> **Beweis.** Sei $x \in \mathbb{R}$ beliebig. Dann ist $x^2 - 2x + 1 = (x-1)^2 \ge 0$. $\square$

> [!failure] Kein Beweis
> „Für $n = 3, 5, 7$ ist $n$ ungerade, also sind alle Primzahlen ungerade.“ Das ist eine Stichprobe, kein Beweis — und sie ist falsch, denn $2$ ist prim und gerade.

## Typische Aufgaben & Fallen

- **Falle:** Die Umkehrung beweisen. Aus $A \Rightarrow B$ folgt nicht $B \Rightarrow A$.
- **Falle:** Zirkelschluss. Die Behauptung (oder eine äquivalente Umformung) als Voraussetzung benutzen.
- **Falle:** „Offensichtlich“ statt Begründung. In der Korrektur zählt nur, was dasteht.
- **Falle:** Quantoren vertauschen. $\forall x \exists y$ ist etwas anderes als $\exists y \forall x$.
- **Falle:** Eine Aussage mit einem Beispiel „beweisen“, die eigentlich eine Allaussage ist.

## Selbsttest

> [!question]- Was ist der Unterschied zwischen Voraussetzung und Behauptung?
> Die Voraussetzung darf man benutzen, die Behauptung muss man erreichen. Wer sie verwechselt, beweist die Umkehrung.

> [!question]- Warum ist eine Stichprobe kein Beweis einer Allaussage?
> Weil sie nur endlich viele Fälle abdeckt. Ein einziger Gegenfall genügt, um die Allaussage zu widerlegen.

> [!question]- Was ist ein Zirkelschluss?
> Ein Beweis, der die Behauptung bereits verwendet — oft in umformulierter Gestalt. Er sagt nichts.

## Verknüpfungen

- Braucht: [[Implikation]], [[Äquivalenz von Formeln]]
- Führt zu: [[Direkter Beweis]], [[Fallunterscheidung]], [[Widerspruchsbeweis]], [[Ringschluss]], [[Vollständige Induktion]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03b_Beweise.md`

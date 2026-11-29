---
title: "Direkter Beweis"
aliases: ["direct proof"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03b, Satz 1.68"
sisyphus: "ws26/MafI1/Vorlesungen/03b_Beweise.md"
requires: ["[[Beweis]]", "[[Implikation]]"]
leads_to: ["[[Fallunterscheidung]]", "[[Kontraposition]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03b, Satz 1.68

# Direkter Beweis

**In einem Satz.** Ein direkter Beweis leitet die Behauptung Schritt für Schritt aus den Voraussetzungen ab.

## Lesen & Schreiben

- Muster: „**Sei** $x$ beliebig mit $A$. … **Also** gilt $B$. $\square$“
- Für $\forall x \in M : A(x)$: „Sei $x \in M$ beliebig.“ — nicht „Wähle $x = 3$.“
- Englisch: direct proof

## Definition

> [!abstract] Direkter Beweis
> Um $A \Rightarrow B$ direkt zu beweisen, nimmt man $A$ als gegeben an und leitet durch gültige Schlüsse $B$ ab. Für $\forall x \in M : A(x)$ nimmt man ein **beliebiges** $x \in M$ und zeigt $A(x)$.

## Bild

Der direkte Beweis ist der gerade Weg: von der Voraussetzung zur Behauptung, ohne Umweg über das Gegenteil. Er ist immer der erste Versuch — erst wenn er sich verkeilt, nimmt man Kontraposition oder Widerspruch.

## Beispiele

> [!example] Ungleichung
> **Behauptung.** $\forall x \in \mathbb{R} : x > 2 \Rightarrow x^2 > 4$.
>
> **Beweis.** Sei $x > 2$. Dann ist $x > 0$, also darf man $x > 2$ mit $x$ multiplizieren und erhält $x^2 > 2x$. Wegen $x > 2$ ist $2x > 4$. Also $x^2 > 4$. $\square$

> [!example] Quadratische Ergänzung
> **Behauptung.** $\forall x \in \mathbb{R} : x^2 - 2x + 1 \ge 0$.
>
> **Beweis.** Sei $x \in \mathbb{R}$ beliebig. Dann gilt
> $$
> x^2 - 2x + 1 = (x-1)^2 \ge 0,
> $$
> weil das Quadrat einer reellen Zahl nie negativ ist. $\square$

> [!example] Parität
> **Behauptung.** Ist $n$ ungerade, so ist $n^2$ ungerade.
>
> **Beweis.** Sei $n = 2k+1$ mit $k \in \mathbb{Z}$. Dann
> $$
> n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1,
> $$
> also von der Form $2m+1$ mit $m \in \mathbb{Z}$ — ungerade. $\square$

> [!failure] Kein direkter Beweis
> Wer $x^2 > 4$ annimmt und daraus $x > 2$ folgert, hat die **Umkehrung** bewiesen — und die ist falsch, denn $x = -3$ erfüllt $x^2 > 4$, aber nicht $x > 2$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige $A \Rightarrow B$“ — Voraussetzung hinschreiben, Behauptung als Ziel markieren, dann in Schritten dorthin.
- **Falle:** Mit der Behauptung anfangen und rückwärts rechnen, ohne die Richtungen zu prüfen. Das ist nur erlaubt, wenn jeder Schritt umkehrbar ist.
- **Falle:** Bei Ungleichungen mit einer negativen Zahl multiplizieren, ohne das Zeichen zu drehen.
- **Falle:** „Sei $x$ beliebig“ mit „wähle $x$ geschickt“ verwechseln. Ein Beweis für ein Beispiel beweist keine Allaussage.
- **Falle:** Zwischenschritte ohne Begründung. Jede Zeile braucht einen Grund — Definition, Axiom, bereits bewiesener Satz.

## Selbsttest

> [!question]- Wie beginnt ein direkter Beweis von $\forall x \in \mathbb{R} : x^2 \ge 0$?
> „Sei $x \in \mathbb{R}$ beliebig.“ Danach darf $x$ nicht mehr spezialisiert werden.

> [!question]- Warum ist „$x^2 > 4 \Rightarrow x > 2$“ falsch?
> Gegenbeispiel $x = -3$: $x^2 = 9 > 4$, aber $-3 \not> 2$. Die Umkehrung gilt nur für $x > 0$.

> [!question]- Wann nimmt man statt des direkten Beweises die Kontraposition?
> Wenn $\neg B$ konkreter oder rechnerisch zugänglicher ist als $A$ — etwa bei „$n^2$ gerade $\Rightarrow$ $n$ gerade“.

## Verknüpfungen

- Braucht: [[Beweis]], [[Implikation]]
- Führt zu: [[Fallunterscheidung]], [[Kontraposition]], [[Widerspruchsbeweis]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03b_Beweise.md`

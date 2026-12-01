---
title: Körper zu Vektorraum
aliases: ["field to vector space", "Warum braucht ein Vektorraum einen Körper"]
tags: [math/linalg, fundament]
status: draft
source: "MafI1 VL07, Def 2.23 / VL04, Def 2.12"
sisyphus: "ws26/MafI1/Vorlesungen/VL07_koerper.pdf"
requires: ["[[Körper]]", "[[Gruppe]]"]
leads_to: ["[[Vektorraum]]", "[[Lineare Unabhängigkeit]]", "[[Dimension]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL07, Def 2.23 · VL04, Def 2.12

# Körper → Vektorraum

**In einem Satz.** Ein Vektorraum ist eine abelsche Gruppe mit einer Skalarmultiplikation, deren Skalare aus einem Körper kommen; der Körper liefert genau die Rechenregeln, die man zum Kürzen — und damit für Basisargumente — braucht.

## Was du schon kennst

[[Körper]] — Def 2.23, Axiome (K1)–(K9): $\mathbb{R}$, $\mathbb{Q}$ und $\mathbb{C}$ erfüllen sie, $\mathbb{Z}$ nicht. Der entscheidende Punkt ist (K8): jedes $a \neq 0$ hat ein Inverses $a^{-1}$.

## Was daraus wird

[[Vektorraum]] — Def 2.12, Axiome (V1)–(V8). Zwei Verknüpfungen:

- $+ \colon V \times V \to V$ — auf den Vektoren,
- $\cdot \colon \mathbb{K} \times V \to V$ — zwischen Körper und Vektoren.

Die Vektorraum-Axiome sind keine neue Erfindung, sondern die Körperaxiome, umgeschrieben für eine zweite Menge.

## Was genau übernommen wird

| Körper (K) | Vektorraum (V) | Was es bedeutet |
|---|---|---|
| K1 Assoziativität $+$ | V1 | Klammern egal |
| K2 Kommutativität $+$ | V2 | Reihenfolge egal |
| K3 neutrales Element $0$ | V3 | Nullvektor existiert |
| K4 inverses Element $-a$ | V4 | Gegenvektor existiert |
| K8 inverses Element $\cdot$ | *kein Axiom* | aber die Eigenschaft, die alles trägt |
| K5 Assoziativität $\cdot$ | V5 | $\lambda(\mu\mathbf{v}) = (\lambda\mu)\mathbf{v}$ |
| K7 neutrales Element $1$ | V6 | $1\mathbf{v} = \mathbf{v}$ |
| K9 Distributivität | V7, V8 | zwei Distributivgesetze |

K6 (Kommutativität von $\cdot$) taucht nicht auf: Skalare werden nie mit Vektoren vertauscht.

## Wo es ohne den Körper schiefgeht

Nimm $\mathbb{Z}$ statt eines Körpers. $\mathbb{Z}^2$ mit komponentenweiser Addition und skalarer Multiplikation ist ein $\mathbb{Z}$-Modul, aber kein Vektorraum. Der Grund ist konkret:

$$
2 \cdot (1,0) = (2,0), \qquad \text{aber } \tfrac{1}{2} \cdot (2,0) \text{ existiert nicht.}
$$

Damit fehlt der Schritt, der [[Lineare Unabhängigkeit]] erst nützlich macht: Aus $\lambda \mathbf{v} = \mathbf{0}$ mit $\lambda \neq 0$ folgt über einem Körper $\mathbf{v} = \mathbf{0}$, weil man mit $\lambda^{-1}$ multiplizieren darf. Ohne Inverse kann ein Vielfaches eines Vektors unabhängig aussehen, obwohl es das nicht ist.

Dasselbe Argument zeigt, warum der Körper die [[Dimension]] mitbestimmt: $\{1, \sqrt{2}\}$ ist über $\mathbb{Q}$ linear unabhängig, über $\mathbb{R}$ nicht — dort ist $\sqrt{2} = \sqrt{2}\cdot 1$.

## Vorkommen

- **MafI1 VL04:** Warum (V1)–(V8) genau diese acht Axiome sind.
- **MafI1 VL05:** $\mathbb{C}$ als Körper — dadurch werden komplexe Vektorräume möglich.
- **MafI1 VL06:** (U2) und (U3) fordern Abgeschlossenheit, weil eine Teilmenge sonst die Verknüpfungen verlässt.
- **MafI1 VL07:** (K1)–(K9) als gemeinsame Struktur von $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$.

## Selbsttest

> [!question]- Warum reicht ein Ring nicht?
> Weil ringweise Division fehlt. Ohne Inverse zu jedem $\lambda \neq 0$ lässt sich $\lambda\mathbf{v} = \mathbf{0}$ nicht zu $\mathbf{v} = \mathbf{0}$ kürzen — Basis- und Dimensionsargumente brechen.

> [!question]- Warum steht (K6) nicht in der Tabelle?
> Weil Skalare niemals mit Vektoren vertauscht werden: $\lambda\mathbf{v}$ ist definiert, $\mathbf{v}\lambda$ nicht. Kommutativität der Multiplikation wird nur zwischen Skalaren gebraucht.

> [!question]- Ist $\mathbb{R}$ ein $\mathbb{Q}$-Vektorraum?
> Ja. Die Addition ist die übliche, Skalare sind rational. Er ist unendlich-dimensional über $\mathbb{Q}$ — über $\mathbb{R}$ wäre er eindimensional.

## Verknüpfungen

- Braucht: [[Körper]], [[Gruppe]]
- Führt zu: [[Vektorraum]], [[Lineare Unabhängigkeit]], [[Dimension]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/VL07_koerper.pdf`

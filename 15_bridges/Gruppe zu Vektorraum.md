---
title: Gruppe zu Vektorraum
aliases: ["group to vector space", "abelian group with scalars"]
tags: [fundament]
status: draft
source: "MafI1 VL07 / VL04"
sisyphus: ""
requires: ["[[Gruppe]]", "[[Körper]]"]
leads_to: ["[[Vektorraum]]", "[[Untervektorraum]]", "[[Lineare Abbildung]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL07 / VL04

# Gruppe → Vektorraum

**In einem Satz.** Ein Vektorraum ist zuerst eine abelsche Gruppe, und die Skalarmultiplikation kommt als zweite Struktur hinzu.

## Was du schon kennst

[[Gruppe]] — eine Menge mit einer Verknüpfung $\ast \colon G \times G \to G$, assoziativ, mit neutralem Element $e$ und Inversem $a^{-1}$ zu jedem $a$. Gilt zusätzlich $a \ast b = b \ast a$, heißt die Gruppe abelsch.

## Was daraus wird

[[Vektorraum]] — das Paar $(V,+)$ ist eine abelsche Gruppe, also (V1)–(V4). Dazu kommt eine zweite Verknüpfung von außen:

$$
\cdot \colon \mathbb{K} \times V \to V, \qquad (\lambda,\mathbf{v}) \mapsto \lambda\mathbf{v},
$$

mit (V5)–(V8). Der Körper $\mathbb{K}$ liefert die Skalare, $V$ liefert die Elemente, auf denen addiert wird. Die Gruppenstruktur bleibt erhalten und wird erweitert.

## Was genau übernommen wird

| Gruppe | Vektorraum | Was es bedeutet |
|---|---|---|
| $(G,\ast)$ | $(V,+)$ | eine Verknüpfung bleibt die Addition |
| Assoziativität | (V1) | Klammern egal |
| neutrales Element $e$ | (V3) Nullvektor $\mathbf{0}$ | es gibt eine Null |
| inverses Element $a^{-1}$ | (V4) Gegenvektor $-\mathbf{v}$ | Subtrahieren ist erlaubt |
| abelsch: $a \ast b = b \ast a$ | (V2) | Reihenfolge der Summanden egal |
| — | (V5) $\lambda(\mu\mathbf{v}) = (\lambda\mu)\mathbf{v}$ | Skalare assoziieren |
| — | (V6) $1\mathbf{v} = \mathbf{v}$ | die Eins wirkt |
| — | (V7), (V8) | Ausmultiplizieren in beide Richtungen |

Die letzten drei Zeilen haben kein Gegenstück: Eine Gruppe kennt keinen zweiten Zahlbereich, der von außen wirkt.

## Wo es ohne die Voraussetzung schiefgeht

Die abelsche Gruppe ist notwendig, aber nicht hinreichend. $(\mathbb{Z},+)$ ist eine abelsche Gruppe. Wäre $\mathbb{Z}$ ein $\mathbb{Q}$-Vektorraum, dann müsste $\tfrac12 \cdot 1$ ein $n \in \mathbb{Z}$ mit $2n = 1$ sein; ein solches $n$ gibt es nicht. $\mathbb{Z}$ ist ein $\mathbb{Z}$-Modul, und $\mathbb{Z}$ ist kein Körper.

Auch die Kommutativität fällt nicht aus den übrigen Axiomen. Die symmetrische Gruppe $S_3$ ist eine Gruppe, aber kein $\mathbb{K}$-Vektorraum: (V2) wäre verletzt, und $\lambda\mathbf{v}$ ist für Gruppenelemente gar nicht erklärt.

Umgekehrt vergisst man leicht, was die Gruppe allein nicht sieht. $\mathbb{R}$ als $\mathbb{Q}$-Vektorraum und $\mathbb{R}$ als $\mathbb{R}$-Vektorraum haben dieselbe additive Gruppe, aber verschiedene Dimension. Die Zusatzstruktur, nicht die Gruppe, entscheidet über Dimension und Basis.

## Vorkommen

- **MafI1 VL07:** (K1)–(K4) als Axiome der additiven Gruppe eines Körpers.
- **MafI1 VL04:** (V1)–(V4) als Gruppenaxiome, (V5)–(V8) als Verträglichkeit.
- **MafI1 VL06:** Ein [[Untervektorraum]] ist eine Untergruppe von $(V,+)$, die zusätzlich unter Skalarmultiplikation abgeschlossen ist.
- **MafI1 VL12:** Jede lineare Abbildung ist insbesondere ein Gruppenhomomorphismus von $(V,+)$ nach $(W,+)$.

## Selbsttest

> [!question]- Ist jede abelsche Gruppe ein Vektorraum?
> Nein. $(\mathbb{Z},+)$ ist abelsch, aber kein $\mathbb{Q}$-Vektorraum, weil $\tfrac12 \cdot 1$ nicht in $\mathbb{Z}$ liegt. Es fehlt ein Körper, der passend skalar multipliziert.

> [!question]- Was kommt gegenüber einer Gruppe hinzu?
> Genau die Skalarmultiplikation mit (V5)–(V8). Die Addition und ihre vier Axiome bleiben unverändert; neu ist die Abbildung $\mathbb{K} \times V \to V$ und ihre Verträglichkeit mit $+$.

> [!question]- Warum ist $S_3$ kein Vektorraum?
> $S_3$ ist nicht abelsch, verletzt also (V2). Außerdem ist auf ihren Elementen keine Skalarmultiplikation mit einem Körper erklärt.

## Verknüpfungen

- Braucht: [[Gruppe]], [[Körper]]
- Führt zu: [[Vektorraum]], [[Untervektorraum]], [[Lineare Abbildung]]
- In Sisyphus: —

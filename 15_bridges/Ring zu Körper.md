---
title: Ring zu Körper
aliases: ["ring to field", "when division works"]
tags: [fundament]
status: draft
source: "MafI1 VL07, Def 2.23 (K1–K9) — Ring als Ergänzung"
sisyphus: ""
requires: ["[[Ring]]", "[[Gruppe]]"]
leads_to: ["[[Körper]]", "[[Modulare Arithmetik]]", "[[Vektorraum]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL07, Def 2.23 (K1–K9) — Ring als Ergänzung

# Ring → Körper

**In einem Satz.** Ein Körper ist ein kommutativer Ring, in dem jedes Element außer 0 ein multiplikatives Inverses hat.

## Was du schon kennst

[[Ring]] — $(R,+,\cdot)$ mit $(R,+)$ als abelscher Gruppe, assoziativer Multiplikation und den Distributivgesetzen. Ein kommutativer Ring erfüllt zusätzlich $a\cdot b = b\cdot a$, ein Ring mit Eins hat ein neutrales Element $1$ der Multiplikation. Division ist nicht vorgesehen: $2$ hat in $\mathbb{Z}$ kein Inverses.

## Was daraus wird

[[Körper]] — die Axiome (K1)–(K9). Neu gegenüber dem kommutativen Ring mit Eins ist allein (K8): zu jedem $a \neq 0$ existiert $a^{-1}$ mit $a \cdot a^{-1} = 1$, dazu die Forderung $0 \neq 1$. Damit ist $(K\setminus\{0\},\cdot)$ eine abelsche Gruppe, und die Gleichung $ax = b$ hat für $a \neq 0$ die eindeutige Lösung $x = a^{-1}b$. Genau diese Auflösbarkeit braucht die Skalarmultiplikation.

## Was genau übernommen wird

| Ring | Körper | Was es bedeutet |
|---|---|---|
| $(R,+)$ abelsche Gruppe | (K1)–(K4) | Addition unverändert |
| Assoziativität von $\cdot$ | (K5) | Klammern egal |
| Distributivgesetze | (K9) | Ausmultiplizieren |
| optional (K6) | (K6) gefordert | Multiplikation kommutativ |
| optional (K7) | (K7) gefordert | es gibt eine Eins |
| Einheiten $R^{\times}$ | (K8): $K^{\times} = K\setminus\{0\}$ | jedes Element außer 0 ist invertierbar |
| Nullteiler möglich | keine Nullteiler | aus $ab=0$ folgt $a=0$ oder $b=0$ |
| $0=1$ möglich | $0 \neq 1$ | der Nullring ist kein Körper |

## Wo es ohne die Voraussetzung schiefgeht

$\mathbb{Z}$ erfüllt (K1)–(K7) und (K9), aber nicht (K8): $2$ hat kein Inverses in $\mathbb{Z}$. Deshalb ist $2x = 1$ in $\mathbb{Z}$ unlösbar, und $\mathbb{Z}$ ist kein Körper.

$\mathbb{Z}/6\mathbb{Z}$ zeigt, dass Kommutativität und Eins nicht genügen. Dort ist $2 \cdot 3 = 0$, obwohl $2 \neq 0$ und $3 \neq 0$. Ein Nullteiler kann kein Inverses haben: Aus $2 \cdot 3 = 0$ und $2 \cdot 2^{-1} = 1$ folgte $3 = 0$. Also ist (K8) verletzt.

Die Umkehrung „invertierbar $\Rightarrow$ kommutativ“ gilt ebenfalls nicht. Die Quaternionen $\mathbb{H}$ sind ein Schiefkörper: Jedes Element außer $0$ ist invertierbar, aber $ij = -ji$. (K6) ist eine eigene Forderung, keine Folge von (K8). Für einen Körper braucht man beides.

## Vorkommen

- **MafI1 VL07:** (K1)–(K9) für Körper; der Ringbegriff selbst wird dort nicht definiert.
- **MafI1, Modulare Arithmetik:** $\mathbb{Z}/p\mathbb{Z}$ ist genau dann ein Körper, wenn $p$ prim ist; für $p=6$ scheitert es an den Nullteilern.
- **Lineare Gleichungssysteme:** Der Gauß-Algorithmus dividiert durch Pivotelemente; das setzt einen Körper voraus.
- **Polynomringe:** $\mathbb{K}[x]$ ist kein Körper, weil $x$ kein Inverses hat.

## Selbsttest

> [!question]- Warum ist $\mathbb{Z}/6\mathbb{Z}$ kein Körper?
> Weil $2 \cdot 3 = 0$ gilt und beide Faktoren ungleich null sind. Ein Nullteiler ist nicht invertierbar, also fehlt (K8) für $2$ und $3$.

> [!question]- Sind die Quaternionen ein Körper?
> Nein, nur ein Schiefkörper. Jedes Element außer $0$ ist invertierbar, aber die Multiplikation ist nicht kommutativ; (K6) fehlt.

> [!question]- Folgt aus „kommutativ, mit Eins, keine Nullteiler“ schon „Körper“?
> Nein. $\mathbb{Z}$ erfüllt alles drei und ist kein Körper, weil $2$ nicht invertierbar ist. Endlichkeit wäre eine zusätzliche Bedingung, unter der die Aussage stimmt.

## Verknüpfungen

- Braucht: [[Ring]], [[Gruppe]]
- Führt zu: [[Körper]], [[Modulare Arithmetik]], [[Vektorraum]]
- In Sisyphus: —

---
title: Linearkombination
aliases: ["linear combination", "Linearkombinationen", "Linearkombination von Vektoren"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, 08-lineare-unabhaengigkeit-deck.pdf"
sisyphus: ""
requires: ["[[Vektorraum]]", "[[Vektor]]"]
leads_to: ["[[Spann]]", "[[Lineare Unabhängigkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, 08-lineare-unabhaengigkeit-deck.pdf (in WS26 noch nicht gehalten)

# Linearkombination

**In einem Satz.** Eine Linearkombination von $\mathbf{v}_1,\dots,\mathbf{v}_k$ ist $\lambda_1\mathbf{v}_1 + \dots + \lambda_k\mathbf{v}_k$ mit Skalaren $\lambda_i$.

## Lesen & Schreiben

- Liest man: „$\mathbf{w}$ ist eine Linearkombination der $\mathbf{v}_i$“, „$\mathbf{w}$ liegt in der linearen Hülle“
- Symbole: $\lambda_1\mathbf{v}_1 + \dots + \lambda_r\mathbf{v}_r \in V$ · Koeffizienten $\lambda_i \in \mathbb{K}$ · $\sum_{i=1}^{r}\lambda_i\mathbf{v}_i$
- Die Menge aller Linearkombinationen eines $r$-Tupels ist $L(\mathbf{v}_1,\dots,\mathbf{v}_r)$, siehe [[Spann]]
- Englisch: linear combination
- Nicht verwechseln mit: [[Spann]] — der Spann ist die Menge *aller* Linearkombinationen, eine Linearkombination ist ein einzelner Ausdruck

## Definition

> [!abstract] Linearkombination — Def 3.1
> Sei $V$ ein Vektorraum über $\mathbb{K}$. Seien $\mathbf{v}_1,\dots,\mathbf{v}_r \in V$ (also Vektoren) und $\lambda_1,\dots,\lambda_r \in \mathbb{K}$ (also Skalare). Dann nennt man
> $$ \lambda_1\mathbf{v}_1 + \dots + \lambda_r\mathbf{v}_r \in V $$
> eine **Linearkombination** der Vektoren $\mathbf{v}_1,\dots,\mathbf{v}_r$; die $\lambda_i$ heißen **Koeffizienten**.
>
> Bestandteile:
> - $r = 0$: das $0$-Tupel $()$, die leere Summe; Def 3.2 legt $L() := \{\mathbf{0}\}$ fest
> - alle $\lambda_i = 0$: die **triviale Linearkombination**, sie ergibt immer $\mathbf{0}$
> - $\mathbf{w}$ heißt Linearkombination von $\mathbf{v}_1,\dots,\mathbf{v}_r$, wenn es Koeffizienten mit $\mathbf{w} = \sum_i \lambda_i\mathbf{v}_i$ gibt
> - für eine Menge $S \subseteq V$: endlich viele Vektoren aus $S$ wählen und kombinieren

> [!info] Warum nur endlich viele Summanden
> Ein allgemeiner Vektorraum kennt keinen Grenzwert, also auch keine unendliche Summe. „Linearkombination von $S$“ heißt deshalb immer: eine endliche Auswahl aus $S$, gewichtet mit Skalaren. Die Vorlesung definiert den Begriff für ein $r$-Tupel, also von vornherein für endlich viele Vektoren; genau diese Endlichkeit macht den Spann handhabbar, auch wenn $S$ unendlich ist.

## Bild

Eine Linearkombination ist ein Rezept mit zwei Zutaten: Vektoren, die vorgegeben sind, und Skalare, die frei gewählt werden dürfen. Nur Addition und Streckung sind erlaubt — kein Produkt, keine Potenz, kein Verschieben um einen festen Summanden. Wer $\mathbf{w}$ als Linearkombination der $\mathbf{v}_i$ schreibt, zerlegt $\mathbf{w}$ in die Richtungen der $\mathbf{v}_i$; ob das gelingt und ob die Zerlegung eindeutig ist, entscheiden [[Spann]] und [[Lineare Unabhängigkeit]].

## Beispiele

> [!example] In $\mathbb{R}^2$
> Mit $\mathbf{e}_1 = (1,0)$ und $\mathbf{e}_2 = (0,1)$ ist $(3,5) = 3\mathbf{e}_1 + 5\mathbf{e}_2$. Dieselbe Zahl lässt sich anders zerlegen: $(3,5) = 1\cdot(1,1) + 2\cdot(1,2)$, denn $1+2 = 3$ und $1+4 = 5$. Die Koeffizienten hängen von der gewählten Familie ab, nicht von $\mathbf{w}$ allein.

> [!example] Polynome
> In $P_2$ ist $x^2+2x+1 = 1\cdot x^2 + 2\cdot x + 1\cdot 1$ eine Linearkombination von $x^2, x, 1$ mit Koeffizienten $1, 2, 1$. Auch $3x^2-x$ ist eine: Koeffizient $3$, $-1$ und $0$ — ein Koeffizient darf $0$ sein, der zugehörige Vektor trägt dann nichts bei.

> [!example] Funktionen
> In $M = \{f \colon [-1,1] \to \mathbb{R}\}$ ist $f(x) = 2\cos^2 x - 1$ eine Linearkombination von $\cos^2$ und der konstanten Funktion $1$, mit Koeffizienten $2$ und $-1$. Skalare dürfen negativ sein; „Linearkombination“ verlangt keine Positivität.

> [!failure] Kein Beispiel
> $\sin$ ist keine Linearkombination von $1, x, x^2, x^3, \dots$ — endlich viele Monome ergeben ein Polynom, und ein Polynom, das nicht das Nullpolynom ist, hat nur endlich viele Nullstellen, $\sin$ unendlich viele. Eine unendliche Reihe ist keine Linearkombination, weil der allgemeine Vektorraum keinen Grenzwertbegriff hat.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Stelle $\mathbf{w}$ als Linearkombination der $\mathbf{v}_i$ dar“ — ansetzen als $\sum_i \lambda_i\mathbf{v}_i = \mathbf{w}$, komponentenweise auswerten, lineares Gleichungssystem lösen. Löslich oder nicht entscheidet über $\mathbf{w} \in \operatorname{span}$.
- **Aufgabentyp:** „Ist $\mathbf{w}$ Linearkombination?“ — nicht raten, sondern das Gleichungssystem aufstellen; eine einzige unlösbare Zeile genügt als Gegenbeweis.
- **Falle:** Koeffizienten dürfen nicht von der Stelle abhängen. $\lambda_1(x)\mathbf{v}_1 + \lambda_2(x)\mathbf{v}_2$ mit variablen Vorfaktoren ist keine Linearkombination im Sinn der Definition.
- **Falle:** „Linearkombination“ mit „affiner Kombination“ oder „Konvexkombination“ verwechseln. Dort wird zusätzlich $\sum_i \lambda_i = 1$ beziehungsweise $\lambda_i \ge 0$ gefordert; die Menge aller solchen Ausdrücke ist im Allgemeinen kein Unterraum.
- **Falle:** Das Produkt $\mathbf{v}_1\cdot\mathbf{v}_2$ in eine Linearkombination hineinschreiben. In einem allgemeinen Vektorraum ist das Produkt zweier Vektoren nicht definiert.

## Selbsttest

> [!question]- Ist $\mathbf{0}$ eine Linearkombination von $\mathbf{v}_1,\dots,\mathbf{v}_r$?
> Ja, mit $\lambda_1 = \dots = \lambda_r = 0$. Für $r = 0$ ist $\mathbf{0}$ sogar per Definition die leere Summe. Deshalb liegt der Nullvektor in jedem Spann.

> [!question]- Ist $2\mathbf{v}_1$ eine Linearkombination von $\mathbf{v}_1,\mathbf{v}_2$, obwohl $\mathbf{v}_2$ nicht vorkommt?
> Ja, mit $\lambda_1 = 2$ und $\lambda_2 = 0$. Ein Koeffizient $0$ ist erlaubt; „vorkommen“ heißt nur, dass der Vektor in der gewählten Familie steht.

> [!question]- Wie viele Darstellungen hat $(3,5)$ als Linearkombination von $(1,1)$ und $(1,2)$?
> Genau eine: $\lambda_1+\lambda_2 = 3$ und $\lambda_1+2\lambda_2 = 5$ liefern $\lambda_2 = 2$, $\lambda_1 = 1$. Das System ist eindeutig lösbar, weil $1\cdot 2 - 1\cdot 1 = 1 \neq 0$ ist — die beiden Vektoren sind linear unabhängig, und Satz 3.7 macht die Koeffizienten dann eindeutig.

## Verknüpfungen

- Braucht: [[Vektorraum]], [[Vektor]]
- Führt zu: [[Spann]], [[Lineare Unabhängigkeit]], [[Basis]]
- In Sisyphus: — (VL08 im WS25/26, Deck `08-lineare-unabhaengigkeit-deck.pdf`)

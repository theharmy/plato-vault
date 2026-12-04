---
title: Vektorraum
aliases: ["vector space", "Vektorräume", "K-Vektorraum", "reeller Vektorraum"]
tags: [math/linalg]
status: draft
source: "MafI1 VL04–06"
sisyphus: ""
requires: ["[[Körper]]", "[[Vektor]]", "[[Gruppe]]"]
leads_to: ["[[Untervektorraum]]", "[[Linearkombination]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL04–06

# Vektorraum

**In einem Satz.** Ein Vektorraum ist eine abelsche Gruppe, auf der zusätzlich ein Körper skalar multipliziert, verträglich mit den Körpergesetzen.

## Lesen & Schreiben

- Liest man: „$V$ ist ein $\mathbb{K}$-Vektorraum“, „Vektorraum über $\mathbb{K}$“, „der Nullraum“
- Symbole: $(V,+,\cdot)$ · $+ \colon V\times V \to V$ · $\cdot \colon \mathbb{K}\times V \to V$ · $\mathbf{0}$ · $-\mathbf{v}$
- Synonyme: linearer Raum (veraltet) · englisch: vector space
- Nicht verwechseln mit: [[Gruppe]] — eine Gruppe trägt nur eine Verknüpfung; [[Körper]] — der Körper liefert die Skalare, nicht die Vektoren

## Definition

> [!abstract] Vektorraum — Axiome (V1)–(V8)
> Sei $(\mathbb{K},+,\cdot)$ ein Körper. Ein Tripel $(V,+,\cdot)$ aus einer nichtleeren Menge $V$ und zwei Abbildungen
> $$ + \colon V\times V \to V, \qquad \cdot \colon \mathbb{K}\times V \to V $$
> heißt **Vektorraum über $\mathbb{K}$**, wenn für alle $\mathbf{u},\mathbf{v},\mathbf{w} \in V$ und alle $\lambda,\mu \in \mathbb{K}$ gilt:
>
> - **(V1)** $(\mathbf{u}+\mathbf{v})+\mathbf{w} = \mathbf{u}+(\mathbf{v}+\mathbf{w})$
> - **(V2)** $\mathbf{u}+\mathbf{v} = \mathbf{v}+\mathbf{u}$
> - **(V3)** $\mathbf{v}+\mathbf{0} = \mathbf{v}$
> - **(V4)** $\mathbf{v}+(-\mathbf{v}) = \mathbf{0}$
> - **(V5)** $\lambda(\mu\mathbf{v}) = (\lambda\mu)\mathbf{v}$
> - **(V6)** $1\mathbf{v} = \mathbf{v}$
> - **(V7)** $\lambda(\mathbf{v}+\mathbf{w}) = \lambda\mathbf{v}+\lambda\mathbf{w}$
> - **(V8)** $(\lambda+\mu)\mathbf{v} = \lambda\mathbf{v}+\mu\mathbf{v}$
>
> Bestandteile:
> - (V1)–(V4): $(V,+)$ ist eine abelsche Gruppe: neutral $\mathbf{0}$, invers $-\mathbf{v}$
> - (V5)–(V8): die Skalarmultiplikation ist mit Addition in $V$ und in $\mathbb{K}$ verträglich; Skalar-neutral ist $1$
> - beide Verknüpfungen bilden nach $V$ ab; Abgeschlossenheit ist Teil der Definition, kein eigenes Axiom

> [!info] Zwei Sorten Elemente
> In $V$ wird addiert, in $\mathbb{K}$ wird multipliziert. Die Skalarmultiplikation ist die einzige Brücke zwischen beiden: Sie nimmt einen Skalar von außen und einen Vektor von innen. Deshalb gibt es in einem allgemeinen Vektorraum kein Produkt $\mathbf{v}\cdot\mathbf{w}$ zweier Vektoren.

## Bild

Ein Vektorraum ist eine abelsche Gruppe, die zusätzlich von außen gestreckt und gestaucht werden darf. Die acht Axiome sind keine Merkliste, sondern der Preis dafür, dass Ausdrücke wie $\lambda_1\mathbf{v}_1+\dots+\lambda_k\mathbf{v}_k$ ohne Klammern, ohne Umsortieren und ohne Sonderfälle ausgewertet werden können: (V1) und (V2) erlauben das Umsortieren, (V3) und (V4) das Verschieben und Kürzen, (V5)–(V8) das Rechnen mit den Skalaren. Wer nur $\mathbb{R}^n$ im Kopf hat, hält die Axiome für selbstverständlich; wer Funktionen oder Polynome prüft, sieht, dass jede einzelne Zeile Arbeit ist.

## Beispiele

> [!example] $\mathbb{R}^n$
> Auf $\mathbb{R}^n$ ist $\mathbf{v}+\mathbf{w}$ komponentenweise definiert und $\lambda\mathbf{v} = (\lambda v_1,\dots,\lambda v_n)$. Der Nullvektor ist $(0,\dots,0)$, das Inverse ist $-\mathbf{v} = (-v_1,\dots,-v_n)$. (V6) gilt, weil $1\cdot v_i = v_i$ in $\mathbb{R}$ gilt — komponentenweise.

> [!example] Funktionen auf einem Intervall
> $M = \{f \colon [-1,1] \to \mathbb{R}\}$ mit $(f+g)(x) := f(x)+g(x)$ und $(\lambda f)(x) := \lambda f(x)$. Der Nullvektor ist die Nullfunktion, das Inverse zu $f$ ist $-f$. Jedes Axiom wird auf die entsprechende Rechnung in $\mathbb{R}$ zurückgeführt, punktweise für jedes $x$.

> [!example] Polynome vom Grad höchstens $2$
> $P_2 = \{a_0 + a_1x + a_2x^2 \mid a_i \in \mathbb{R}\}$ mit koeffizientenweiser Addition. Es gilt $(1+x) + x^2 = 1+x+x^2$ und $3(1+x) = 3+3x$. Der Nullvektor ist das Nullpolynom, nicht die Zahl $0$.

> [!failure] Polynome vom Grad genau $2$
> Diese Menge ist kein Vektorraum: $x^2 + (-x^2) = 0$ hat keinen Grad $2$, und $0\cdot x^2 = 0$ ebenso. Die Menge ist weder unter Addition noch unter Skalarmultiplikation abgeschlossen — der Grad „genau $2$“ ist keine stabile Bedingung, „höchstens $2$“ schon.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Ist $(V,+,\cdot)$ ein Vektorraum?“ — die Axiome der Reihe nach prüfen; (V1)–(V4) sind meist geschenkt, (V6) und (V7) brechen am häufigsten.
- **Aufgabentyp:** „Folgt ein Axiom aus den übrigen?“ — $0\mathbf{v} = \mathbf{0}$ ist beweisbar: aus (V8) mit $\lambda = \mu = 0$ folgt $0\mathbf{v} = 0\mathbf{v}+0\mathbf{v}$, Kürzen liefert $\mathbf{0}$. (V6) dagegen ist nicht ableitbar.
- **Falle:** Die acht Axiome suggerieren Unabhängigkeit. Sie sind es nicht: Einige Folgerungen wie $0\mathbf{v} = \mathbf{0}$ oder $(-\lambda)\mathbf{v} = -(\lambda\mathbf{v})$ stehen nicht in der Liste und müssen begründet werden.
- **Falle:** Skalare aus dem falschen Körper. Dieselbe Menge $\mathbb{C}$ ist als $\mathbb{R}$-Vektorraum ein anderes Objekt als als $\mathbb{C}$-Vektorraum; „Vektorraum“ ist immer relativ zum Körper.
- **Falle:** „Vektorraum“ mit „$\mathbb{R}^n$“ gleichsetzen. Funktionen und Polynome sind gleichberechtigte Beispiele, und ein Beweis, der nur (V1)–(V8) benutzt, gilt für alle.

## Selbsttest

> [!question]- Warum ist $0\mathbf{v} = \mathbf{0}$ kein eigenes Axiom?
> Weil es aus (V8) folgt: $0\mathbf{v} = (0+0)\mathbf{v} = 0\mathbf{v}+0\mathbf{v}$. Addiert man auf beiden Seiten $-(0\mathbf{v})$, bleibt $\mathbf{0} = 0\mathbf{v}$. Die Rechnung benutzt (V4) und (V8), kein Wissen über konkrete Vektoren.

> [!question]- Ist $\mathbb{R}^2$ mit $\lambda(x,y) := (\lambda x, 0)$ ein Vektorraum?
> Nein. (V6) scheitert für $y \neq 0$: $1\cdot(x,y) = (x,0) \neq (x,y)$. Die Addition allein ist unverdächtig — der Fehler steckt in der Skalarmultiplikation.

> [!question]- Warum sind Polynome vom Grad höchstens $2$ ein Vektorraum, die vom Grad genau $2$ nicht?
> Bei „höchstens $2$“ bleibt die Summe zweier Polynome und jedes skalare Vielfache wieder in $P_2$, und das Nullpolynom liegt darin. Bei „genau $2$“ verlässt $x^2 + (-x^2) = 0$ die Menge, ebenso $0\cdot x^2$.

## Verknüpfungen

- Braucht: [[Körper]], [[Vektor]], [[Gruppe]]
- Führt zu: [[Untervektorraum]], [[Linearkombination]], [[Basis]]
- Brücke: [[Körper zu Vektorraum]], [[Gruppe zu Vektorraum]]
- In Sisyphus: — (VL04–06)

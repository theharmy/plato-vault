---
title: Lineare Unabhängigkeit
aliases: ["linear independence", "linear unabhängig", "lineare Abhängigkeit", "linear dependent"]
tags: [math/linalg]
status: draft
source: "MafI1 VL08 (WS26/27)"
sisyphus: "ws26/MafI1/Vorlesungen/VL08_lineare-unabhaengigkeit.pdf"
requires: ["[[Linearkombination]]", "[[Vektorraum]]"]
leads_to: ["[[Basis]]", "[[Dimension]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL08 (WS26/27)

# Lineare Unabhängigkeit

**In einem Satz.** Die Vektoren $\mathbf{v}_1,\dots,\mathbf{v}_k$ sind linear unabhängig, wenn $\lambda_1\mathbf{v}_1+\dots+\lambda_k\mathbf{v}_k=\mathbf{0}$ nur mit allen $\lambda_i=0$ gilt.

## Lesen & Schreiben

- Liest man: „das $r$-Tupel $(\mathbf{v}_1,\dots,\mathbf{v}_r)$ ist linear unabhängig“, „die Vektoren sind frei“, „linear abhängig“
- Symbole: $\forall \lambda_1,\dots,\lambda_r:\ \lambda_1\mathbf{v}_1+\dots+\lambda_r\mathbf{v}_r = \mathbf{0} \Rightarrow \lambda_1 = \dots = \lambda_r = 0$
- Sprechweise: „nur trivial kombinierbar“ — die einzige Linearkombination, die $\mathbf{0}$ ergibt, ist die triviale
- Englisch: linearly independent / linearly dependent
- Nicht verwechseln mit: [[Erzeugendensystem]] — Unabhängigkeit ist die *umgekehrte* Forderung: nicht „erreicht alles“, sondern „nichts ist überflüssig“

## Definition

> [!abstract] Lineare Unabhängigkeit — Def 3.4
> Sei $V$ ein Vektorraum über $\mathbb{K}$. Ein $r$-Tupel $(\mathbf{v}_1,\dots,\mathbf{v}_r)$ von Vektoren in $V$ heißt **linear unabhängig**, wenn eine Linearkombination von $\mathbf{v}_1,\dots,\mathbf{v}_r$ nur dann Null sein kann, wenn alle Koeffizienten verschwinden, d.h. wenn aus
> $$ \lambda_1\mathbf{v}_1 + \dots + \lambda_r\mathbf{v}_r = \mathbf{0} \quad\text{stets}\quad \lambda_1 = \dots = \lambda_r = 0 $$
> folgt. Das $0$-Tupel $()$ ist linear unabhängig.
>
> Bestandteile:
> - Ein einzelner Vektor $\mathbf{v}$ ist unabhängig genau dann, wenn $\mathbf{v} \neq \mathbf{0}$
> - Satz 3.5: $(\mathbf{v}_1,\dots,\mathbf{v}_r)$ ist genau dann linear unabhängig, wenn keiner dieser Vektoren Linearkombination der übrigen ist, also $\mathbf{v}_i \notin L(\mathbf{v}_1,\dots,\mathbf{v}_{i-1},\mathbf{v}_{i+1},\dots,\mathbf{v}_r)$ für alle $i$
> - Abhängig heißt: es gibt $\lambda_i$, nicht alle $0$, mit $\sum_i \lambda_i\mathbf{v}_i = \mathbf{0}$; bei $\lambda_i \neq 0$ folgt $\mathbf{v}_i = -\frac{1}{\lambda_i}\sum_{j \neq i}\lambda_j\mathbf{v}_j$
> - Für eine Menge $S \subseteq V$: unabhängig, wenn jedes endliche Teil-Tupel es ist (Ergänzung — die Vorlesung definiert Unabhängigkeit nur für Tupel)

> [!info] Nur bei zwei Vektoren
> Für $r = 2$ ist „linear abhängig“ gleichbedeutend mit „einer ist ein Vielfaches des anderen“. Diese Kurzfassung gilt **nicht** für $r \ge 3$: Dort kann jeder Vektor ein anderer sein als alle Vielfachen der anderen und das Tupel trotzdem abhängig. Satz 3.5 nennt die Bedingung, die für jedes $r$ stimmt: keiner liegt in der Hülle der übrigen.

## Bild

Unabhängigkeit ist die Frage, ob eine Familie Informationen doppelt enthält. Jeder Vektor, der sich aus den übrigen kombinieren lässt, ist Redundanz — er fügt keine neue Richtung hinzu, sondern nur eine weitere Darstellung desselben Punktes. Unabhängig heißt: Jede Linearkombination, die $\mathbf{0}$ ergibt, hat alle Koeffizienten $0$; also lässt sich kein Element durch die anderen ersetzen. Zusammen mit „erzeugt den ganzen Raum“ wird daraus die Basis, und die Anzahl unabhängiger Vektoren wird zur Dimension.

## Beispiele

> [!example] Einheitsvektoren
> $(\mathbf{e}_1,\mathbf{e}_2,\mathbf{e}_3)$ in $\mathbb{R}^3$: Aus $\lambda_1\mathbf{e}_1+\lambda_2\mathbf{e}_2+\lambda_3\mathbf{e}_3 = (\lambda_1,\lambda_2,\lambda_3) = \mathbf{0}$ folgt $\lambda_1 = \lambda_2 = \lambda_3 = 0$. Jede Koordinate erzwingt ihren Koeffizienten.

> [!example] Zwei Vielfache
> $(1,2)$ und $(2,4)$ sind abhängig: $2\cdot(1,2) + (-1)\cdot(2,4) = (0,0)$, und die Koeffizienten $2, -1$ sind nicht beide $0$. Die triviale Kombination ist hier nicht die einzige.

> [!example] Monome
> Im Polynomraum [[Polynom]] ist $(1,x,x^2)$ in $P_2$ unabhängig: Aus $\lambda_0+\lambda_1x+\lambda_2x^2 = 0$ für alle $x$ folgt $\lambda_0 = \lambda_1 = \lambda_2 = 0$, etwa durch Koeffizientenvergleich oder durch Einsetzen von $x = 0, 1, -1$. Ein Polynom ist genau dann die Nullfunktion, wenn alle Koeffizienten verschwinden.

> [!failure] Kein Beispiel
> $(1,0)$, $(0,1)$ und $(1,1)$ in $\mathbb{R}^2$: Keiner ist ein Vielfaches eines anderen, trotzdem sind sie abhängig, denn $(1,1) = 1\cdot(1,0)+1\cdot(0,1)$, also $(1,0)+(0,1)-(1,1) = \mathbf{0}$ mit Koeffizienten $1,1,-1$. Das Vielfachen-Kriterium ist hier blind, Satz 3.5 nicht: $(1,1)$ liegt in $L((1,0),(0,1))$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Sind $\mathbf{v}_1,\dots,\mathbf{v}_r$ unabhängig?“ — $\sum_i \lambda_i\mathbf{v}_i = \mathbf{0}$ ansetzen, komponentenweise auswerten, homogenes Gleichungssystem lösen. Nur die triviale Lösung heißt unabhängig; eine freie Variable heißt abhängig.
- **Aufgabentyp:** „Zeige, dass ein Tupel abhängig ist“ — eine konkrete nichttriviale Kombination angeben, die $\mathbf{0}$ ergibt. Ein Beispiel genügt, ein allgemeines Argument ist nicht nötig.
- **Falle:** „Keiner ist ein Vielfaches des anderen“ als Kriterium benutzen. Das gilt nur für zwei Vektoren; ab drei Vektoren entscheidet allein das Verschwinden aller Koeffizienten.
- **Falle:** Unabhängigkeit an einzelnen Zahlenwerten testen. $\lambda_1 = \lambda_2 = 1$ einzusetzen und $\neq \mathbf{0}$ zu erhalten, beweist nichts — die Aussage betrifft *alle* $\lambda_i$, nicht ein Beispiel.
- **Falle:** Ein Tupel mit $\mathbf{0}$ für unabhängig halten. $1\cdot\mathbf{0} = \mathbf{0}$ ist eine nichttriviale Kombination; der Nullvektor ist nie Teil einer Basis.
- **Falle:** Teil-Tupel und Erweiterung verwechseln: Ist $(\mathbf{v}_1,\mathbf{v}_2,\mathbf{v}_3)$ unabhängig, so ist auch $(\mathbf{v}_1,\mathbf{v}_2)$ unabhängig; die Umkehrung gilt nicht, und eine Erweiterung kann abhängig werden.

## Selbsttest

> [!question]- Warum ist ein Tupel, das $\mathbf{0}$ enthält, immer linear abhängig?
> Weil $1\cdot\mathbf{0} = \mathbf{0}$ eine Linearkombination mit Koeffizient $1 \neq 0$ ist. Die triviale Kombination ist damit nicht die einzige, und genau das ist die Definition von abhängig.

> [!question]- $(\mathbf{v}_1,\mathbf{v}_2,\mathbf{v}_3)$ sei ein linear unabhängiges Tripel von Vektoren in $V$. Ist dann $(\mathbf{v}_1,\mathbf{v}_2)$ unabhängig?
> Ja, stets. Aus $\lambda_1\mathbf{v}_1+\lambda_2\mathbf{v}_2 = \mathbf{0}$ folgt $\lambda_1\mathbf{v}_1+\lambda_2\mathbf{v}_2+0\cdot\mathbf{v}_3 = \mathbf{0}$, und die Unabhängigkeit des Tripels erzwingt $\lambda_1 = \lambda_2 = 0$. Ein Teil-Tupel erbt die Unabhängigkeit.

> [!question]- Sind drei Vektoren in $\mathbb{R}^2$ immer linear abhängig?
> Ja. Die Bedingung $\lambda_1\mathbf{v}_1+\lambda_2\mathbf{v}_2+\lambda_3\mathbf{v}_3 = \mathbf{0}$ ist ein homogenes System aus zwei Gleichungen mit drei Unbekannten; mindestens eine Variable ist frei, es gibt also eine nichttriviale Lösung. Das Argument benutzt nur die Anzahl der Gleichungen, nicht die konkreten Vektoren.

## Verknüpfungen

- Braucht: [[Linearkombination]], [[Vektorraum]]
- Führt zu: [[Basis]], [[Dimension]], [[Austauschsatz]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/VL08_lineare-unabhaengigkeit.pdf`

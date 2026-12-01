---
title: "Bisimulation"
aliases: ["bisimulation", "Bisimilarität", "bisimilar"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. B.3 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_B3_ML-Properties.pdf"
requires: ["[[Kripkestruktur]]", "[[Modallogische Äquivalenz]]"]
leads_to: ["[[Bisimulationsspiel]]", "[[Einfaches Modell]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. B.3 (WS26/27)

# Bisimulation

**In einem Satz.** Eine Bisimulation ist eine Relation zwischen Kripkestrukturen, die Knoten mit denselben modallogischen Eigenschaften verbindet.

## Lesen & Schreiben

- Liest man: „$s_1$ und $s_2$ sind bisimilar“, „$S$ ist eine Bisimulation“, „Hin- und Her-Bedingung“
- Symbole: $S\subseteq W_1\times W_2$, $(s_1,s_2)\in S$, $s_1\sim s_2$
- Synonyme: Bisimilarität, Verhaltensäquivalenz · englisch: bisimulation, bisimilarity
- Nicht verwechseln mit: Isomorphie — Bisimulation darf verschiedene Knoten zusammenlegen; sie ist schwächer als ein Isomorphismus.

## Definition

> [!abstract] Bisimulation
> Seien $\mathcal{K}_1=(W_1,R_1,v_1)$ und $\mathcal{K}_2=(W_2,R_2,v_2)$ Kripkestrukturen. Eine Relation $S\subseteq W_1\times W_2$ heißt **Bisimulation**, wenn für alle $(s_1,s_2)\in S$ gilt:
> - **(Atom)** $v_1(s_1)=v_2(s_2)$.
> - **(Hin)** Für jedes $t_1$ mit $(s_1,t_1)\in R_1$ gibt es ein $t_2$ mit $(s_2,t_2)\in R_2$ und $(t_1,t_2)\in S$.
> - **(Her)** Für jedes $t_2$ mit $(s_2,t_2)\in R_2$ gibt es ein $t_1$ mit $(s_1,t_1)\in R_1$ und $(t_1,t_2)\in S$.
>
> Die Vereinigung aller Bisimulationen zwischen $\mathcal{K}_1$ und $\mathcal{K}_2$ ist wieder eine Bisimulation; sie heißt **maximale Bisimulation** $S_\sim(\mathcal{K}_1,\mathcal{K}_2)$. Gilt $(s_1,s_2)\in S_\sim$, so schreibt man $s_1\sim s_2$.

> [!info] Hennessy–Milner
> Aus $s_1\sim s_2$ folgt $(\mathcal{K}_1,s_1)\models\varphi\iff(\mathcal{K}_2,s_2)\models\varphi$ für alle modallogischen Formeln $\varphi$ (Satz B.3.1). Die Umkehrung gilt für **endliche** Kripkestrukturen (Satz B.3.5). Allgemeiner genügt Bild-Endlichkeit; das ist der Satz von Hennessy–Milner. Ohne diese Endlichkeitsvoraussetzung ist die Umkehrung falsch.

## Bild

Bisimulation ist ein Wechselspiel zweier Strukturen: Jeder Schritt der einen Seite muss durch einen Schritt der anderen Seite beantwortet werden, und die Etiketten müssen übereinstimmen. Zwei bisimilare Welten können verschiedene Namen und verschiedene Umgebungen haben; für die Modallogik sind sie ununterscheidbar. Die maximale Bisimulation ist die größte Relation, die dieses Wechselspiel besteht.

## Beispiele

> [!example] Drei Paare
> In den Strukturen aus B.3 ist $S=\{(1,7),(2,10),(3,8)\}$ eine Bisimulation: Die Etiketten stimmen paarweise überein, und jeder Nachfolger lässt sich auf der anderen Seite beantworten. Zum Beispiel hat 1 den Nachfolger 2, und 7 hat den Nachfolger 10; $(2,10)\in S$. Die übrigen Nachfolger werden analog durch Paare aus $S$ beantwortet.

> [!example] Abwicklung eines Baumes
> Die Abwicklung $T_{\mathcal{K},s}$ sammelt alle endlichen Wege ab $s$ als Welten. Die Relation aus Paaren $(s_k,(s_1,\dots,s_k))$ ist eine Bisimulation zwischen $\mathcal{K}$ und $T_{\mathcal{K},s}$. Deshalb gilt jede modallogische Formel in $s$ genau dann, wenn sie in der Wurzel der Abwicklung gilt.

> [!failure] Gleiche Etiketten sind noch keine Bisimulation
> Ein einzelnes Paar $(s_1,s_2)$ mit $v_1(s_1)=v_2(s_2)$ erfüllt nur die Atom-Bedingung. Die Hin- und Her-Bedingung verlangt zusätzlich, dass **jeder** Nachfolger auf der anderen Seite ein Gegenstück hat, und zwar wieder in $S$. Ohne diese Fortsetzung ist die Relation keine Bisimulation.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Eine Bisimulation angeben oder die maximale Bisimulation berechnen — Etiketten vergleichen, dann Nachfolger systematisch zuordnen.
- **Falle:** Die Hin- und Her-Bedingung ist nicht symmetrisch formuliert, aber gemeinsam symmetrisch in der Wirkung. Beide Richtungen müssen geprüft werden.
- **Falle:** Eine Bisimulation muss nicht total sein. Sie kann nur ein Teil der Welten verbinden; die maximale Bisimulation ist die größte solche Teilrelation.
- **Falle:** Aus modallogischer Äquivalenz folgt nicht in jeder unendlichen Struktur Bisimilarität. Die Umkehrung braucht endliche Bilder.

## Selbsttest

> [!question]- Warum ist die Vereinigung zweier Bisimulationen wieder eine Bisimulation?
> Die Atom-Bedingung überträgt sich auf die Vereinigung. Für Hin und Her: Ein Nachfolger, der in einer der beiden Relationen ein Gegenstück hat, hat es auch in der Vereinigung. Die Vereinigung erfüllt also alle drei Bedingungen.

> [!question]- Was bedeutet $s_1\sim s_2$ für modallogische Formeln?
> Für jede modallogische Formel $\varphi$ gilt $\mathcal{K}_1,s_1\models\varphi$ genau dann, wenn $\mathcal{K}_2,s_2\models\varphi$. Bisimilare Welten sind modallogisch ununterscheidbar.

> [!question]- Warum gilt die Umkehrung nicht ohne Endlichkeit?
> In unendlichen Strukturen können zwei Welten alle endlichen modallogischen Formeln teilen, ohne bisimilar zu sein; die modallogische Sprache sieht nur endlich tief in die Struktur. Hennessy–Milner braucht Bild-Endlichkeit, damit jeder Unterschied durch eine endliche Formel fassbar wird.

## Verknüpfungen

- Braucht: [[Kripkestruktur]], [[Modallogische Äquivalenz]]
- Führt zu: [[Bisimulationsspiel]], [[Einfaches Modell]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_B3_ML-Properties.pdf`

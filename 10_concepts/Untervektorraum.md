---
title: Untervektorraum
aliases: ["subspace", "Unterraum", "UVR", "linearer Teilraum", "linear subspace"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, 06-untervektorraeume-deck.pdf"
sisyphus: ""
requires: ["[[Vektorraum]]", "[[Menge]]"]
leads_to: ["[[Spann]]", "[[Linearkombination]]", "[[Homogenes System]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, 06-untervektorraeume-deck.pdf (in WS26 noch nicht gehalten)

# Untervektorraum

**In einem Satz.** Ein Untervektorraum ist eine Teilmenge eines Vektorraums, die den Nullvektor enthält und unter Addition und Skalarmultiplikation abgeschlossen ist.

## Lesen & Schreiben

- Liest man: „$U$ ist ein Untervektorraum von $V$“, „$U$ ist ein UVR“, „$U$ liegt als Unterraum in $V$“
- Symbole: $U \subset V$ · $\lambda\mathbf{u}+\mu\mathbf{w} \in U$ · $\mathbf{0} \in U$
- Die Vorlesung schreibt $U \subset V$ für „Teilmenge“, nicht für „echte Teilmenge“
- Englisch: subspace, linear subspace · Synonym: Unterraum, linearer Teilraum
- Nicht verwechseln mit: [[Vektorraum]] — jeder Unterraum ist mit den geerbten Verknüpfungen selbst ein Vektorraum; umgekehrt ist eine Teilmenge nur dann Unterraum, wenn sie dieselben Verknüpfungen trägt

## Definition

> [!abstract] Untervektorraum — Def 2.18
> Sei $V$ ein Vektorraum über $\mathbb{K}$. Eine Teilmenge $U \subset V$ heißt **Untervektorraum** von $V$, wenn folgende Axiome gelten:
>
> - **(U1)** $U \neq \varnothing$
> - **(U2)** $\forall \mathbf{u},\mathbf{w} \in U:\ \mathbf{u}+\mathbf{w} \in U$
> - **(U3)** $\forall \lambda \in \mathbb{K}\ \forall \mathbf{u} \in U:\ \lambda\mathbf{u} \in U$
>
> Bestandteile:
> - (U1)–(U3) sind hinreichend: Nach Satz 2.22 ist $U$ ein Vektorraum. (V1), (V2) und (V5)–(V8) gelten in $U$, weil sie in $V$ gelten; (V3) und (V4) liefern Lemma 2.20 und 2.21.
> - Statt $0 \in U$ reicht $U \neq \varnothing$ — so formuliert die Vorlesung (U1). Beide Fassungen sind äquivalent.
> - Kompakt: $\lambda\mathbf{u}+\mu\mathbf{w} \in U$ für alle $\mathbf{u},\mathbf{w} \in U$ und $\lambda,\mu \in \mathbb{K}$.

> [!info] Warum $0 \in U$ folgt (Lemma 2.20)
> Aus (U1) gibt es ein $\mathbf{x} \in U$. Allein mit den Axiomen von $V$ gilt
> $$ \mathbf{0} = 0\mathbf{x}+(-(0\mathbf{x})) = (0+0)\mathbf{x}+(-(0\mathbf{x})) = (0\mathbf{x}+0\mathbf{x})+(-(0\mathbf{x})) = 0\mathbf{x}, $$
> mit (V4), (V8), (V1), (V4) und (V3). Mit $\lambda = 0$ in (U3) folgt $\mathbf{0} \in U$. Lemma 2.21 liefert analog $-\mathbf{x} = (-1)\mathbf{x} \in U$ über (V8) und (V6). Deshalb braucht die Definition weder $\mathbf{0}$ noch $-\mathbf{x}$ als eigenes Axiom.

## Bild

Ein Unterraum ist ein Vektorraum, der in einem größeren liegt und dessen Verknüpfungen erbt — eine Bühne im Bühnenraum. Die drei Bedingungen sagen: Die Teilmenge ist nicht leer, und wer zwei ihrer Punkte addiert oder einen streckt, bleibt in ihr. Über (U3) mit $\lambda = 0$ kommt der Ursprung hinzu, mit $\lambda = -1$ das Inverse. Damit ist $U$ unter allen Linearkombinationen seiner Elemente abgeschlossen, und genau das macht später Spann, Kern und Lösungsmengen zu Unterräumen.

## Beispiele

> [!example] Die $xy$-Ebene in $\mathbb{R}^3$
> $U = \{(x,y,0) \mid x,y \in \mathbb{R}\}$ ist nicht leer. Für $\mathbf{u} = (x_1,y_1,0)$ und $\mathbf{w} = (x_2,y_2,0)$ ist $\mathbf{u}+\mathbf{w} = (x_1+x_2,\ y_1+y_2,\ 0) \in U$ und $\lambda\mathbf{u} = (\lambda x_1,\lambda y_1,0) \in U$.

> [!example] Vollständige Liste für $\mathbb{R}^3$
> Die Untervektorräume von $\mathbb{R}^3$ sind genau: $\{\mathbf{0}\}$, alle Geraden durch den Nullpunkt, alle Ebenen durch den Nullpunkt und $\mathbb{R}^3$. In jedem Vektorraum sind $\{\mathbf{0}\}$ und $V$ die beiden trivialen Unterräume.

> [!example] Lösungsmenge einer homogenen Gleichung
> $U = \{(x,y,z) \mid x+y+z = 0\}$ enthält $\mathbf{0}$, und mit $x_1+y_1+z_1 = 0$ und $x_2+y_2+z_2 = 0$ gilt auch $(x_1+x_2)+(y_1+y_2)+(z_1+z_2) = 0$ sowie $\lambda x_1+\lambda y_1+\lambda z_1 = 0$. Eine Ebene durch den Ursprung.

> [!failure] Kein Unterraum
> $U = \{x \in \mathbb{R}^n \mid x_1 = 1\}$ ist kein Untervektorraum: $\mathbf{0}$ erfüllt $x_1 = 1$ nicht, und nach Lemma 2.20 enthält jeder Unterraum den Nullvektor. Direkt scheitert (U2): $(1,2)+(1,3) = (2,5)$ und $2 \neq 1$. Eine verschobene Gerade ist ein affiner Raum, kein Unterraum.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Ist $U$ ein Untervektorraum?“ — zuerst $0 \in U$ prüfen (Folgerung aus Lemma 2.20); scheitert das, ist $U$ keiner. Danach (U2) und (U3) für beliebige Elemente und Skalare, nicht an einem Zahlenbeispiel.
- **Aufgabentyp:** „Zeige $U \subseteq W$“ — ein beliebiges Element ansetzen und die definierende Bedingung durchrechnen; für $U = W$ beide Inklusionen.
- **Falle:** Nur (U2) prüfen. $\mathbb{Z} \subseteq \mathbb{R}$ ist unter Addition abgeschlossen, aber $\tfrac12\cdot 1 = \tfrac12 \notin \mathbb{Z}$ — (U3) scheitert.
- **Falle:** Die leere Menge übersehen. $U = \varnothing$ erfüllt (U2) und (U3) leer, ist aber kein Vektorraum. Dagegen steht (U1).
- **Falle:** Vereinigung zweier Unterräume. Die Achsen in $\mathbb{R}^2$ enthalten $(1,0)$ und $(0,1)$, aber nicht $(1,1)$; ebenso ist $\{x \mid x_1^2 = x_2^2\}$ die Vereinigung von $x_1 = x_2$ und $x_1 = -x_2$. Der Durchschnitt $U_1 \cap U_2$ ist dagegen immer ein Unterraum, die Vereinigung nur bei $U_1 \subseteq U_2$ oder $U_2 \subseteq U_1$.

## Selbsttest

> [!question]- Warum steht in (U1) $U \neq \varnothing$ und nicht $0 \in U$?
> Weil (U1)–(U3) auch mit der schwächeren Forderung ausreichen: Aus $\mathbf{x} \in U$ folgt $0\mathbf{x} = \mathbf{0}$ mit den Axiomen von $V$, und (U3) liefert $\mathbf{0} \in U$. Die Vorlesung bemerkt ausdrücklich, dass statt $0 \in U$ sogar $U \neq \varnothing$ reicht.

> [!question]- Ist $\mathbb{Z}$ ein Untervektorraum von $\mathbb{R}$?
> Nein. $\mathbb{Z}$ ist nicht leer und unter Addition abgeschlossen, aber nicht unter Skalarmultiplikation: $\tfrac12 \cdot 1 = \tfrac12 \notin \mathbb{Z}$.

> [!question]- Sind $U_1 = \{(x,0)\}$ und $U_2 = \{(0,y)\}$ Unterräume von $\mathbb{R}^2$ — und $U_1 \cup U_2$?
> $U_1$ und $U_2$ sind Unterräume, die Vereinigung nicht: $(1,0)+(0,1) = (1,1) \notin U_1 \cup U_2$. Sie ist nur dann ein Unterraum, wenn einer der beiden im anderen liegt.

## Verknüpfungen

- Braucht: [[Vektorraum]], [[Menge]]
- Führt zu: [[Spann]], [[Linearkombination]], [[Homogenes System]], [[Kern]]
- In Sisyphus: — (VL06 im WS25/26, Deck `06-untervektorraeume-deck.pdf`)

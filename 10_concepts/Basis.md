---
title: "Basis"
aliases: ["basis", "Basis eines Vektorraums", "basis of a vector space"]
tags: [math/linalg]
status: draft
source: "MafI1 VL08 (WS26/27) / VL09, Satz 3.15"
sisyphus: "ws26/MafI1/Vorlesungen/VL08_lineare-unabhaengigkeit.pdf"
requires: ["[[Lineare Unabhängigkeit]]", "[[Erzeugendensystem]]", "[[Spann]]"]
leads_to: ["[[Dimension]]", "[[Koordinaten bezüglich einer Basis]]", "[[Austauschsatz]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL08 (WS26/27)

# Basis

**In einem Satz.** Eine Basis ist ein linear unabhängiges Erzeugendensystem.

## Lesen & Schreiben

- Liest man: „die Basis $B$“, „$\mathbf{b}_1,\dots,\mathbf{b}_n$ bilden eine Basis“, „kanonische Basis“
- Symbole: $B=(\mathbf{b}_1,\dots,\mathbf{b}_n)$ · $\mathcal{B}$ · kanonische Basis $(\mathbf{e}_1,\dots,\mathbf{e}_n)$
- Englisch: basis · Synonyme: Basis eines Vektorraums
- Nicht verwechseln mit: [[Erzeugendensystem]] — jedes Erzeugendensystem spannt, aber nur ein unabhängiges ist eine Basis

## Definition

> [!abstract] Basis — Def 3.6
> Sei $V$ ein Vektorraum über $\mathbb{K}$. Ein $n$-Tupel $(\mathbf{b}_1,\dots,\mathbf{b}_n)$ von Vektoren in $V$ heißt **Basis** von $V$, wenn es linear unabhängig ist und
> $$
> L(\mathbf{b}_1,\dots,\mathbf{b}_n)=V
> $$
> gilt. Die Folie schreibt hier $L(\cdot)$; gleichbedeutend ist $\operatorname{span}(\cdot)$ (Def 3.2).
>
> Bestandteile:
> - **Eindeutigkeit (Satz 3.7):** Ist $(\mathbf{b}_1,\dots,\mathbf{b}_n)$ eine Basis von $V$, so gibt es zu jedem $\mathbf{v}\in V$ genau ein $(\lambda_1,\dots,\lambda_n)\in\mathbb{K}^n$ mit $\mathbf{v}=\lambda_1\mathbf{b}_1+\dots+\lambda_n\mathbf{b}_n$.
> - **Tupel, nicht Menge:** Die Reihenfolge gehört zur Basis. Als Menge geschrieben ändert sie die Basiseigenschaft nicht, wohl aber die Koordinaten.
> - **Endlichkeit:** $n$ ist eine natürliche Zahl; ein Raum ohne solche endliche Basis heißt unendlichdimensional (Ergänzung, VL09 Def 3.15).

## Bild

Eine Basis ist das **Gleichgewicht** zwischen zwei Fehlern: zu wenige Vektoren, und ein Teil des Raums bleibt unerreichbar; zu viele, und mindestens einer ist überflüssig. Beide Bedingungen zusammen sorgen dafür, dass jeder Vektor genau eine Adresse bekommt. Eine Basis ist deshalb kein besonders ausgezeichnetes Objekt, sondern die minimale Menge von Richtungen, aus denen sich der ganze Raum ohne Doppelzählung zusammensetzen lässt.

## Beispiele

> [!example] Kanonische Basis des $\mathbb{R}^3$
> $(\mathbf{e}_1,\mathbf{e}_2,\mathbf{e}_3)$ mit $\mathbf{e}_1=(1,0,0)$, $\mathbf{e}_2=(0,1,0)$, $\mathbf{e}_3=(0,0,1)$.
> $$
> \lambda_1\mathbf{e}_1+\lambda_2\mathbf{e}_2+\lambda_3\mathbf{e}_3=(\lambda_1,\lambda_2,\lambda_3)=\mathbf{0}
> \quad\Longrightarrow\quad \lambda_1=\lambda_2=\lambda_3=0,
> $$
> also linear unabhängig. Und $(x,y,z)=x\mathbf{e}_1+y\mathbf{e}_2+z\mathbf{e}_3$, also ein Erzeugendensystem.

> [!example] Schiefe Basis des $\mathbb{R}^2$
> $B=((1,1),(1,-1))$. Aus $\lambda(1,1)+\mu(1,-1)=(\lambda+\mu,\lambda-\mu)=(0,0)$ folgt durch Addieren $2\lambda=0$ und durch Subtrahieren $2\mu=0$. Für beliebiges $(a,b)$ liefert
> $$
> \lambda=\frac{a+b}{2},\qquad \mu=\frac{a-b}{2}
> $$
> eine Darstellung, also $\operatorname{span}(B)=\mathbb{R}^2$. $B$ ist eine Basis, obwohl die Vektoren nicht senkrecht aufeinander stehen. Ausführlich: [[Zwei Vektoren als Basis]].

> [!example] Polynome vom Grad höchstens 2
> Im Polynomraum [[Polynom]] ist $P_2=\{a_0+a_1x+a_2x^2 \mid a_i\in\mathbb{R}\}$. $(1,x,x^2)$ ist eine Basis: Eine Linearkombination ist das Nullpolynom genau dann, wenn alle Koeffizienten null sind; jedes Element von $P_2$ ist per Definition eine solche Kombination.

> [!failure] Erzeugend, aber nicht unabhängig
> $B=((1,0),(0,1),(1,1))$ spannt $\mathbb{R}^2$, ist aber keine Basis: $(1,0)+(0,1)-(1,1)=\mathbf{0}$ ist eine nichttriviale Relation. Ein einziger überflüssiger Vektor zerstört die Eindeutigkeit der Darstellung.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Ist $B$ eine Basis?“ — beide Bedingungen prüfen. Bei genau $n$ Vektoren in einem $n$-dimensionalen Raum genügt eine von beiden.
- **Aufgabentyp:** eine Basis ergänzen oder austauschen — [[Austauschsatz]].
- **Falle:** Der Nullvektor ist in keiner Basis: $(\mathbf{0})$ ist linear abhängig, weil $1\cdot\mathbf{0}=\mathbf{0}$.
- **Falle:** Eine Basis ist ein Tupel; die Reihenfolge ändert die Eigenschaft nicht, wohl aber die Koordinaten.
- **Falle:** „Basis“ heißt nicht „orthogonal“ oder „normiert“. Das ist eine [[Orthonormalbasis]], ein Spezialfall.
- **Falle:** Im Unendlichdimensionalen sind nur **endliche** Linearkombinationen erlaubt; unendliche Summen sind keine Linearkombinationen.

## Selbsttest

> [!question]- Warum ist $((1,0),(0,1),(1,1))$ keine Basis, obwohl der Spann ganz $\mathbb{R}^2$ ist?
> Weil die drei Vektoren linear abhängig sind. Der Spann ist der richtige, die Darstellung aber nicht eindeutig: $(1,1)$ lässt sich als $(1,0)+(0,1)$ oder als $2(1,1)-(1,0)-(0,1)$ schreiben.

> [!question]- Ist $((1,2))$ eine Basis von $\mathbb{R}^2$?
> Nein. Der eine Vektor ist linear unabhängig, aber sein Spann ist nur die Gerade $\{t(1,2) \mid t\in\mathbb{R}\}$, nicht $\mathbb{R}^2$.

> [!question]- Warum folgt aus „jeder Vektor hat eine Darstellung“ noch nicht, dass $B$ eine Basis ist?
> Die Existenz liefert nur das Erzeugendensystem. Erst die lineare Unabhängigkeit macht die Darstellung eindeutig; ohne sie kann man überflüssige Vektoren mit Koeffizienten hin- und herschieben.

## Verknüpfungen

- Braucht: [[Lineare Unabhängigkeit]], [[Erzeugendensystem]], [[Spann]]
- Führt zu: [[Dimension]], [[Koordinaten bezüglich einer Basis]], [[Basiswechsel]], [[Austauschsatz]]
- Beispiel: [[Zwei Vektoren als Basis]]
- Karte: [[Lineare Algebra]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/VL08_lineare-unabhaengigkeit.pdf`

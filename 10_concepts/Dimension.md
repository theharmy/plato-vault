---
title: "Dimension"
aliases: ["dimension", "dim", "Dimension eines Vektorraums"]
tags: [math/linalg]
status: draft
source: "MafI1 VL09 (WS26/27)"
sisyphus: "ws26/MafI1/Vorlesungen/VL09_der-dimensionsbegriff.pdf"
requires: ["[[Basis]]", "[[Vektorraum]]"]
leads_to: ["[[Rang]]", "[[Rangsatz]]", "[[Koordinaten bezüglich einer Basis]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL09 (WS26/27)

# Dimension

**In einem Satz.** Die Dimension ist die Anzahl der Vektoren in einer Basis.

## Lesen & Schreiben

- Liest man: „die Dimension von $V$“, „$V$ ist $n$-dimensional“, „dimension of $V$“
- Symbole: $\dim V$ · $\dim_{\mathbb{K}} V$ · $\dim U=2$ · $\dim V<\infty$
- Englisch: dimension · Synonyme: Dimension eines Vektorraums
- Nicht verwechseln mit: [[Mächtigkeit]] — $\dim$ zählt Basisvektoren, nicht Elemente des Raums

## Definition

> [!abstract] Dimension — Def 3.12
> Besitzt der Vektorraum $V$ über $\mathbb{K}$ eine Basis $(\mathbf{b}_1,\dots,\mathbf{b}_n)$, so heißt
> $$
> \dim_{\mathbb{K}} V:=n
> $$
> die **Dimension** von $V$ über $\mathbb{K}$. Der Wert ist wohldefiniert, weil je zwei Basen von $V$ nach Satz 3.11 gleich viele Elemente haben.
>
> Bestandteile:
> - **Notation (Ergänzung):** Die Folie schreibt $\dim V$; der Index $\mathbb{K}$ macht den Skalarkörper explizit, was bei $\mathbb{C}$ über $\mathbb{R}$ bzw. $\mathbb{C}$ nötig ist.
> - $\dim\mathbb{K}^n=n$ (Satz 3.13); die kanonische Basis hat $n$ Elemente.
> - Jeder Untervektorraum eines endlichdimensionalen Raums ist endlichdimensional (Satz 3.16), und für $U\subseteq V$ gilt $\dim U\le\dim V$, mit Gleichheit genau dann, wenn $U=V$ (Satz 3.17).
> - Für Untervektorräume $U,W$ gilt die Dimensionsformel
> $$
> \dim(U+W)=\dim U+\dim W-\dim(U\cap W)
> $$
> (Satz 3.20).

> [!info] Unendlichdimensional
> Besitzt $V$ für kein $n$ eine Basis $(\mathbf{b}_1,\dots,\mathbf{b}_n)$, so heißt $V$ **unendlichdimensional**, geschrieben $\dim V=\infty$ (Def 3.15). Der Vektorraum der reellwertigen Funktionen auf $[-1,1]$ ist ein Beispiel.

## Bild

Die Dimension zählt die **unabhängigen Richtungen** eines Raums — genauer: wie viele Zahlen man braucht, um einen Vektor nach Wahl einer Basis festzulegen. Sie ist keine Größe im Sinne von „wie viele Elemente enthält $V$“: $\mathbb{R}$ und $\mathbb{R}^2$ sind beide überabzählbar, haben aber Dimension 1 und 2. Ein Punkt hat Dimension 0, eine Gerade 1, eine Ebene 2. Aus Satz 3.14 folgt außerdem: In einem $n$-dimensionalen Raum sind je $n+1$ Vektoren linear abhängig.

## Beispiele

> [!example] $\mathbb{R}^3$ und eine Ebene darin
> Die kanonische Basis hat drei Elemente, also $\dim\mathbb{R}^3=3$. Für die Ebene $U=\{(x,y,0) \mid x,y\in\mathbb{R}\}$ ist $((1,0,0),(0,1,0))$ eine Basis, also $\dim U=2$.

> [!example] $\mathbb{C}$ über zwei Körpern
> Als $\mathbb{R}$-Vektorraum hat $\mathbb{C}$ die Basis $(1,i)$, also $\dim_{\mathbb{R}}\mathbb{C}=2$. Als $\mathbb{C}$-Vektorraum ist $(1)$ eine Basis, also $\dim_{\mathbb{C}}\mathbb{C}=1$. Derselbe Raum, zwei Dimensionen — der Körper gehört zur Angabe.

> [!example] Der Nullraum
> $V=\{\mathbf{0}\}$ hat die leere Basis $()$: Sie ist linear unabhängig, und ihr Spann ist $\{\mathbf{0}\}$. Damit ist $\dim\{\mathbf{0}\}=0$, nicht 1.

> [!failure] Dimension einer Liste
> „Die drei Vektoren $(1,0),(0,1),(1,1)$ haben Dimension 3“ ist falsch. Dimension ist eine Eigenschaft eines Raums, nicht einer Liste; der Spann dieser drei Vektoren ist $\mathbb{R}^2$ und hat Dimension 2.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Dimension über eine Basis bestimmen: eine Basis angeben und ihre Länge ablesen.
- **Aufgabentyp:** Dimension eines Unterraums über den Rang bestimmen, etwa $\dim\ker A=n-\operatorname{rg}A$.
- **Aufgabentyp:** „Zeige, dass $n$ linear unabhängige Vektoren in einem $n$-dimensionalen Raum eine Basis sind“ — Satz 3.14 und das Dimensionsargument statt zweitem Nachweis.
- **Falle:** $\dim$ ist nicht die Anzahl der Elemente. $\dim_{\mathbb{R}}\mathbb{R}=1$, obwohl $\mathbb{R}$ unendlich viele Elemente hat.
- **Falle:** Der Körper gehört zur Dimension. $\dim_{\mathbb{R}}\mathbb{C}=2$, aber $\dim_{\mathbb{C}}\mathbb{C}=1$.
- **Falle:** $\dim(U+W)=\dim U+\dim W$ gilt nur für $U\cap W=\{\mathbf{0}\}$; sonst muss $\dim(U\cap W)$ abgezogen werden (Satz 3.20).
- **Falle:** Eine Vereinigung von Unterräumen ist im Allgemeinen kein Unterraum, ihre „Dimension“ also nicht die Summe.
- **Falle:** $\dim\{\mathbf{0}\}=0$ mit leerer Basis, nicht $\dim\{\mathbf{0}\}=1$ wegen des einen Elements.

## Selbsttest

> [!question]- Kann ein dreidimensionaler Raum einen vierdimensionalen Unterraum enthalten?
> Nein. Nach Satz 3.17 gilt $\dim U\le\dim V$ für $U\subseteq V$; vier unabhängige Vektoren in einem Raum der Dimension 3 gibt es nach Satz 3.14 nicht.

> [!question]- Warum ist $\dim_{\mathbb{R}}\mathbb{C}=2$?
> $(1,i)$ ist eine Basis: $a+bi=a\cdot1+b\cdot i$ mit $a,b\in\mathbb{R}$, und $a+bi=0$ erzwingt $a=b=0$. Über $\mathbb{C}$ als Skalarkörper ist $(1)$ schon eine Basis, daher $\dim_{\mathbb{C}}\mathbb{C}=1$.

> [!question]- Warum ist die Dimension wohldefiniert, obwohl es viele Basen gibt?
> Satz 3.11 zeigt für zwei Basen $B$ und $C$ beide Ungleichungen $|B|\le|C|$ und $|C|\le|B|$, also $|B|=|C|$. Die Anzahl hängt damit nur von $V$ ab.

## Verknüpfungen

- Braucht: [[Basis]], [[Vektorraum]], [[Untervektorraum]]
- Führt zu: [[Rang]], [[Rangsatz]], [[Koordinaten bezüglich einer Basis]]
- Karte: [[Lineare Algebra]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/VL09_der-dimensionsbegriff.pdf`

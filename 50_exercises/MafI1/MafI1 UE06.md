---
title: "MafI1 UE06"
aliases: ["Übungsblatt 06", "MafI1 UE06", "Blatt 6"]
tags: [math/linalg, uebung]
status: draft
source: "MafI1 Übungsblatt 06 (WS26/27)"
sisyphus: "ws26/MafI1/Uebungen/UE06.pdf"
requires: ["[[Basis]]", "[[Dimension]]", "[[Untervektorraum]]", "[[Lineare Abbildung]]", "[[Rangsatz]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 Übungsblatt 06 (WS26/27). Lösungen sind eigene Rechnungen, keine offizielle Musterlösung.

# Übungsblatt 06 — Basis, Dimension, Homomorphismen

**Worum es geht.** Eine Basis in einem durch Gleichungen gegebenen Unterraum finden, Dimension über Abhängigkeiten steuern, die Dimensionsformel für Schnitte anwenden und lineare Abbildungen von „fast linearen“ unterscheiden.

## Aufgabe 1 — Basis eines Unterraums von $\mathbb{R}^5$

> [!question] Aufgabe 1
> $V = \{(x_1,\dots,x_5) \in \mathbb{R}^5 \mid x_1+x_2+x_3=0,\ x_4-x_5=0\}$. Gib eine Basis an und beweise, dass es eine ist.

> [!example]- Lösung
> Auflösen: $x_1 = -x_2-x_3$ und $x_5 = x_4$. Frei wählbar sind $x_2,x_3,x_4$. Also
> $$
> (x_1,\dots,x_5) = x_2(-1,1,0,0,0) + x_3(-1,0,1,0,0) + x_4(0,0,0,1,1).
> $$
> Setze
> $$v_1=(-1,1,0,0,0),\quad v_2=(-1,0,1,0,0),\quad v_3=(0,0,0,1,1).$$
>
> **Erzeugend:** Jeder Vektor in $V$ ist eine Linearkombination der drei, wie die Rechnung zeigt.
>
> **Unabhängig:** Sei $\alpha v_1+\beta v_2+\gamma v_3=0$. Koordinatenweise:
> $$-\alpha-\beta=0,\quad \alpha=0,\quad \beta=0,\quad \gamma=0,\quad \gamma=0.$$
> Also $\alpha=\beta=\gamma=0$.
>
> Damit ist $(v_1,v_2,v_3)$ eine Basis, und $\dim V = 3$. $\square$

**Konzepte:** [[Basis]], [[Dimension]], [[Lineare Unabhängigkeit]]

## Aufgabe 2 — Dimension des Spanns steuern

> [!question] Aufgabe 2
> Sei $(b_1,b_2,b_3)$ eine Basis von $V$ und $U=L(u_1,u_2,u_3)$.
> **(a)** Gib Eigenschaften der $u_i$ an, sodass $\dim U = 0,1,2,3$.
> **(b)** Für $u_1=b_1+b_2$, $u_2=3b_1+3b_2+b_3$, $u_3=2b_1+2b_2+b_3$: bestimme $\dim U$.

> [!example]- Lösung (a)
> - $\dim U = 0$: $u_1=u_2=u_3=0$.
> - $\dim U = 1$: mindestens ein $u_i \neq 0$, und alle $u_i$ sind Vielfache eines einzigen Vektors.
> - $\dim U = 2$: zwei der $u_i$ sind linear unabhängig, und der dritte liegt im Spann dieser beiden.
> - $\dim U = 3$: $u_1,u_2,u_3$ sind linear unabhängig.
>
> Die Fälle sind erschöpfend, weil $\dim U$ höchstens 3 ist und jede Stufe durch die Anzahl unabhängiger Vektoren festgelegt wird.

> [!example]- Lösung (b)
> In Koordinaten bezüglich $(b_1,b_2,b_3)$:
> $$u_1=(1,1,0),\quad u_2=(3,3,1),\quad u_3=(2,2,1).$$
> Es gilt $u_3 = u_2-u_1$, also sind die drei abhängig. $u_1$ und $u_2$ sind unabhängig, weil $u_2$ keine Vielfache von $u_1$ ist (dritte Koordinate). Damit
> $$\dim U = 2.$$

**Konzepte:** [[Basis]], [[Dimension]], [[Lineare Unabhängigkeit]], [[Spann]]

## Aufgabe 3 — Dimensionsformel für Schnitte

> [!question] Aufgabe 3
> Sei $V=\mathbb{R}^n$ und $U,W \subseteq V$ Untervektorräume.
> **(a)** Beweise $\dim(U \cap W) \ge \dim U + \dim W - n$.
> **(b)** Folgere: $\dim U + \dim W > n \Rightarrow \dim(U \cap W) > 0$.

> [!example]- Lösung
> **(a)** Nach der Dimensionsformel für Summen gilt
> $$\dim(U+W) = \dim U + \dim W - \dim(U \cap W).$$
> Wegen $U+W \subseteq \mathbb{R}^n$ ist $\dim(U+W) \le n$. Einsetzen und umstellen:
> $$\dim(U \cap W) = \dim U + \dim W - \dim(U+W) \ge \dim U + \dim W - n.$$
>
> **(b)** Ist $\dim U + \dim W > n$, so ist die rechte Seite in (a) positiv. Also $\dim(U \cap W) > 0$, und der Schnitt enthält mindestens einen Vektor ungleich 0. $\square$

**Konzepte:** [[Dimension]], [[Rangsatz]], [[Untervektorraum]]

## Aufgabe 4 — Homomorphismen erkennen

> [!question] Aufgabe 4
> Sind diese Abbildungen Homomorphismen?
> (a) $f \colon \mathbb{R}^3 \to \mathbb{R}^2$, $f(x,y,z)=(x+y,\ y+z)$.
> (b) $g \colon \mathbb{R}^2 \to \mathbb{R}^2$, $g(x,y)=(x+1,\ y)$.
> (c) $h \colon \mathbb{C}^2 \to \mathbb{C}^2$, $h(x,y)=(x+y,\ x-y)$.

> [!example]- Lösung
> **(a) Ja.** Die Komponenten sind Linearkombinationen der Eingaben:
> $$f(x,y,z) = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \end{pmatrix}\begin{pmatrix} x \\ y \\ z \end{pmatrix}.$$
> Damit ist $f$ linear.
>
> **(b) Nein.** $g(0,0)=(1,0) \neq (0,0)$. Eine lineare Abbildung muss die 0 auf die 0 abbilden.
>
> **(c) Ja.** $h$ ist die Multiplikation mit $\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ über $\mathbb{C}$, also linear.

**Konzepte:** [[Lineare Abbildung]], [[Darstellungsmatrix]]

## Was man aus dem Blatt mitnimmt

- Gleichungen als Basis: freie Variablen wählen, abhängige ausdrücken — die freien Variablen liefern die Basisvektoren.
- $\dim U$ ist keine Eigenschaft der einzelnen Vektoren, sondern der Abhängigkeiten zwischen ihnen.
- Die Dimensionsformel ist die Brücke zwischen Summe und Schnitt; die Ungleichung ist nur die Abschätzung nach oben.
- „$+1$ in einer Komponente“ zerstört Linearität sofort — der Nulltest ist der schnellste.

## Verknüpfungen

- Braucht: [[Basis]], [[Dimension]], [[Untervektorraum]], [[Lineare Abbildung]], [[Rangsatz]]
- Vorher: UE05 (Scan) · Nächstes: [[MafI1 UE07]]
- In Sisyphus: `ws26/MafI1/Uebungen/UE06.pdf`

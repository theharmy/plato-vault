---
title: "MafI1 UE04"
aliases: ["Übungsblatt 04", "MafI1 UE04", "Blatt 4"]
tags: [math/linalg, uebung]
status: draft
source: "MafI1 Übungsblatt 04 (WS26/27)"
sisyphus: "ws26/MafI1/Uebungen/UE04.pdf"
requires: ["[[Vektorraum]]", "[[Untervektorraum]]", "[[Polynomdivision]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 Übungsblatt 04 (WS26/27). Lösungen sind eigene Rechnungen, keine offizielle Musterlösung.

# Übungsblatt 04 — Vektorräume und Untervektorräume

**Worum es geht.** Der erste echte LA-Stoff: Achseln einzeln nachweisen, Untervektorraum-Kriterium anwenden, Produkträume bauen und vier Mengen darauf prüfen, ob sie Untervektorräume sind.

## Aufgabe 1 — Polynome als Vektorraum

> [!question] Aufgabe 1
> $V = \{ax^4+bx^3+cx^2+dx+e \mid a,b,c,d,e \in \mathbb{R}\}$.
> **(a)** Zeige, dass $V$ ein reeller Vektorraum ist, indem du alle Axiome (V1)–(V8) nachweist.
> **(b)** $U = \{p \in V \mid p(3)=0\}$. Zeige, dass $U$ ein Untervektorraum ist.

> [!example]- Lösung (a)
> Addition und Skalarmultiplikation sind punktweise definiert: $(p+q)(x)=p(x)+q(x)$, $(\lambda p)(x)=\lambda p(x)$.
>
> **Abgeschlossenheit:** Summe und skalares Vielfaches eines Polynoms vom Grad $\le 4$ haben wieder Grad $\le 4$; die Koeffizienten addieren bzw. multiplizieren sich.
>
> **V1–V4** gelten, weil sie für jede einzelne Stelle $x \in \mathbb{R}$ gelten: $(p+q)(x)=p(x)+q(x)$ und $\mathbb{R}$ ist kommutativ und assoziativ. Das Nullelement ist das Nullpolynom $0(x)=0$, das inverse Element $-p$ mit $(-p)(x)=-p(x)$.
>
> **V5–V8** gelten ebenso punktweise:
> $$(\lambda(\mu p))(x)=\lambda\mu p(x)=((\lambda\mu)p)(x), \qquad (1p)(x)=p(x),$$
> $$(\lambda(p+q))(x)=\lambda(p(x)+q(x))=\lambda p(x)+\lambda q(x),$$
> $$((\lambda+\mu)p)(x)=(\lambda+\mu)p(x)=\lambda p(x)+\mu p(x).$$
>
> Damit sind alle acht Axiome erfüllt. $\square$

> [!example]- Lösung (b)
> Nach dem Untervektorraum-Kriterium:
> - $0 \in U$, denn $0(3)=0$.
> - **Abgeschlossen unter $+$:** Für $p,q \in U$ ist $(p+q)(3)=p(3)+q(3)=0+0=0$.
> - **Abgeschlossen unter $\cdot$:** $(\lambda p)(3)=\lambda p(3)=\lambda \cdot 0=0$.
>
> Also ist $U$ ein Untervektorraum. Anschaulich: $U$ ist der Kern der Auswertungsabbildung $p \mapsto p(3)$.

**Konzepte:** [[Vektorraum]], [[Untervektorraum]], [[Kern]]

## Aufgabe 2 — Schnitt und Vereinigung von Untervektorräumen

> [!question] Aufgabe 2
> **(a)** Zeige: $U \cap W$ ist ein Untervektorraum.
> **(b)** Gib $V,U,W$ an, sodass $U \cup W$ kein Untervektorraum ist.
> **(c)** Unter welcher Bedingung ist $U \cup W$ ein Untervektorraum?

> [!example]- Lösung
> **(a)** $0 \in U$ und $0 \in W$, also $0 \in U \cap W$. Für $x,y \in U \cap W$ und $\lambda \in \mathbb{K}$ liegen $x+y$ und $\lambda x$ sowohl in $U$ als auch in $W$, also im Schnitt.
>
> **(b)** $V=\mathbb{R}^2$, $U=\{(t,0) \mid t \in \mathbb{R}\}$ (x-Achse), $W=\{(0,t) \mid t \in \mathbb{R}\}$ (y-Achse). Dann sind $(1,0),(0,1) \in U \cup W$, aber $(1,0)+(0,1)=(1,1) \notin U \cup W$. Also ist die Vereinigung nicht abgeschlossen.
>
> **(c)** $U \cup W$ ist genau dann ein Untervektorraum, wenn $U \subseteq W$ oder $W \subseteq U$. Ist eine der beiden Inklusionen erfüllt, ist die Vereinigung gleich dem größeren der beiden Räume. Andernfalls gibt es $u \in U \setminus W$ und $w \in W \setminus U$; dann liegt $u+w$ in keinem der beiden Räume (wäre $u+w \in U$, so $w=(u+w)-u \in U$; analog für $W$). $\square$

**Konzepte:** [[Untervektorraum]], [[Mengenoperation]]

## Aufgabe 3 — Produkt von Vektorräumen

> [!question] Aufgabe 3
> Seien $V_1,V_2$ Vektorräume über $\mathbb{K}$. Zeige, dass $V_1 \times V_2$ mit
> $$(x_1,x_2)+(y_1,y_2) := (x_1+y_1,\ x_2+y_2), \qquad \lambda(x_1,x_2) := (\lambda x_1,\lambda x_2)$$
> ein Vektorraum ist.

> [!example]- Lösung
> Alle Axiome gelten **komponentenweise**, weil sie in $V_1$ und $V_2$ gelten. Exemplarisch:
> - **V2 (Kommutativität):** $(x_1,x_2)+(y_1,y_2)=(x_1+y_1,x_2+y_2)=(y_1+x_1,y_2+x_2)$.
> - **V3 (Null):** $(0_{V_1},0_{V_2})$ ist neutral.
> - **V4 (Inverses):** $(-x_1,-x_2)$.
> - **V6:** $1(x_1,x_2)=(1x_1,1x_2)=(x_1,x_2)$.
> - **V7:** $\lambda((x_1,x_2)+(y_1,y_2)) = (\lambda(x_1+y_1),\lambda(x_2+y_2)) = \lambda(x_1,x_2)+\lambda(y_1,y_2)$.
>
> Die übrigen Axiome laufen genauso. Der Punkt: Das Produkt erbt die Struktur koordinatenweise, es gibt keine Mischung zwischen den Komponenten. $\square$

**Konzepte:** [[Vektorraum]], [[Kartesisches Produkt]]

## Aufgabe 4 — Vier Untervektorraum-Kandidaten

> [!question] Aufgabe 4
> Wahr oder falsch? Beweise oder Gegenbeispiel.
> (a) $A=\{(a_1,a_2) \in \mathbb{R}^2 \mid a_1^4+a_2^2=0\}$.
> (b) $B=\{(b_1,b_2,b_3) \in \mathbb{R}^3 \mid b_1 \le b_2 \le b_3\}$.
> (c) $C=\{(c_1,c_2) \in \mathbb{C}^2 \mid c_2=0\}$.
> (d) $D_n=\{(d_1,\dots,d_n) \in \mathbb{R}^n \mid d_1+\dots+d_n=0\}$.

> [!example]- Lösung
> **(a) Wahr.** Über $\mathbb{R}$ sind $a_1^4 \ge 0$ und $a_2^2 \ge 0$. Die Summe ist nur dann 0, wenn beide 0 sind. Also $A=\{(0,0)\}$ — der Nullraum, und der ist ein Untervektorraum.
>
> **(b) Falsch.** $B$ ist nicht abgeschlossen unter Skalarmultiplikation mit negativen Skalaren: $(1,2,3) \in B$, aber $-(1,2,3)=(-1,-2,-3) \notin B$, weil $-1 \le -2$ falsch ist.
>
> **(c) Wahr.** $C = \mathbb{C} \times \{0\}$ ist der Kern der Projektion $(c_1,c_2)\mapsto c_2$, also ein Untervektorraum. (Null enthalten, abgeschlossen unter $+$ und $\cdot$.)
>
> **(d) Wahr.** $D_n$ ist der Kern der linearen Abbildung $(d_1,\dots,d_n)\mapsto d_1+\dots+d_n$. Nullvektor: Summe 0. Abgeschlossen: Summe zweier Vektoren mit Summe 0 hat Summe 0; skalares Vielfaches ebenso.

**Konzepte:** [[Untervektorraum]], [[Kern]], [[Lineare Abbildung]]

## Was man aus dem Blatt mitnimmt

- Ein Vektorraum aus Funktionen wird **punktweise** geprüft; man muss die Axiome nicht neu erfinden, nur auf die Auswertung an jeder Stelle zurückführen.
- $p \mapsto p(3)$ ist linear — deshalb ist „Nullstelle bei 3“ automatisch ein Untervektorraum.
- Vereinigung von Untervektorräumen ist fast nie einer; der Schnitt fast immer.
- „Sieht aus wie eine Bedingung“ heißt nicht „ist ein Untervektorraum“: $b_1 \le b_2 \le b_3$ scheitert an negativen Skalaren.

## Verknüpfungen

- Braucht: [[Vektorraum]], [[Untervektorraum]], [[Lineare Abbildung]]
- Vorher: [[MafI1 UE03]] · Nächstes: UE05 (Scan) · UE06 (folgt)
- In Sisyphus: `ws26/MafI1/Uebungen/UE04.pdf`

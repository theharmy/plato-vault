---
title: "MafI1 UE07"
aliases: ["Übungsblatt 07", "MafI1 UE07", "Blatt 7"]
tags: [math/linalg, uebung]
status: draft
source: "MafI1 Übungsblatt 07 (WS26/27)"
sisyphus: "ws26/MafI1/Uebungen/UE07.pdf"
requires: ["[[Lineare Abbildung]]", "[[Darstellungsmatrix]]", "[[Kern]]", "[[Bild]]", "[[Basis]]", "[[Dimension]]", "[[Rangsatz]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 Übungsblatt 07 (WS26/27). Lösungen sind eigene Rechnungen, keine offizielle Musterlösung.

# Übungsblatt 07 — Kern, Bild, Darstellungsmatrix

**Worum es geht.** Eine lineare Abbildung von der Formel über die Einheitsvektoren zur Matrix, dann Kern und Bild berechnen — und die drei Sätze benutzen, die das ohne langes Rechnen erlauben: Rangsatz, Injektivität via Basisbilder, Darstellungsmatrix.

## Aufgabe 1 — $\varphi$ und $\psi$

> [!question] Aufgabe 1
> $\varphi \colon \mathbb{R}^3 \to \mathbb{R}^2$, $\varphi(x_1,x_2,x_3)=(2x_2-x_3,\ x_1-2x_2+7x_3)$.
> (a) Zeige, dass $\varphi$ linear ist. (b) Bestimme $\varphi(\{e_1,e_2,e_3\})$. (c) Bestimme die Matrix $A$ mit $\varphi(x)=Ax$. (d) Gib den Kern an.
>
> Danach $\psi \colon \mathbb{R}^4 \to \mathbb{R}^3$ mit
> $$\psi(x)=\begin{pmatrix}1&1&0&-2\\0&2&3&-1\\4&-2&-9&-5\end{pmatrix}x.$$
> (e) Zeige ohne (g), dass $\dim \ker \psi \ge 1$. (f) Zeige, dass die Zeilen abhängig sind. (g) Bestimme eine Basis des Kerns.

> [!example]- Lösung (a)
> Beide Komponenten sind Linearkombinationen der Eingaben. Für $x,y \in \mathbb{R}^3$ und $\lambda \in \mathbb{R}$:
> $$
> \varphi(x+y) = (2(x_2+y_2)-(x_3+y_3),\ (x_1+y_1)-2(x_2+y_2)+7(x_3+y_3)) = \varphi(x)+\varphi(y),
> $$
> und $\varphi(\lambda x)=\lambda\varphi(x)$ genauso koordinatenweise. Also ist $\varphi$ linear.

> [!example]- Lösung (b)
> $$e_1 \mapsto (0,1), \qquad e_2 \mapsto (2,-2), \qquad e_3 \mapsto (-1,7).$$

> [!example]- Lösung (c)
> Die Bilder der Einheitsvektoren sind die Spalten:
> $$A = \begin{pmatrix} 0 & 2 & -1 \\ 1 & -2 & 7 \end{pmatrix}.$$
> Probe: $A(x_1,x_2,x_3)^{\mathsf T} = (2x_2-x_3,\ x_1-2x_2+7x_3)^{\mathsf T}$.

> [!example]- Lösung (d)
> Löse $2x_2-x_3=0$ und $x_1-2x_2+7x_3=0$. Mit $x_2=t$ ist $x_3=2t$ und $x_1=2t-14t=-12t$. Also
> $$\ker \varphi = \{t(-12,1,2) \mid t \in \mathbb{R}\}, \qquad \dim \ker \varphi = 1.$$

> [!example]- Lösung (e)
> $\psi$ geht von $\mathbb{R}^4$ nach $\mathbb{R}^3$. Nach dem Rangsatz gilt
> $$\dim \ker \psi = 4 - \operatorname{rg}\psi \ge 4-3 = 1.$$
> Der Rang einer Matrix mit drei Zeilen ist höchstens 3.

> [!example]- Lösung (f)
> Seien $r_1,r_2,r_3$ die Zeilen. Dann
> $$4r_1 - 3r_2 = (4,4,0,-8) - (0,6,9,-3) = (4,-2,-9,-5) = r_3.$$
> Also sind die drei Zeilen linear abhängig; der Zeilenrang ist höchstens 2.

> [!example]- Lösung (g)
> Das Gleichungssystem $2x_1-3x_3-3x_4=0$, $2x_2+3x_3-x_4=0$ hat die freien Variablen $x_3,x_4$:
> $$x_1=\frac{3x_3+3x_4}{2}, \qquad x_2=\frac{-3x_3+x_4}{2}.$$
> Wähle $(x_3,x_4)=(2,0)$ und $(0,2)$:
> $$b_1=(3,-3,2,0), \qquad b_2=(3,1,0,2).$$
> Probe in $\psi$: $\psi(b_1)=\psi(b_2)=0$. Die beiden sind unabhängig, also ist $(b_1,b_2)$ eine Basis des Kerns, und $\dim \ker \psi = 2$.

**Konzepte:** [[Lineare Abbildung]], [[Darstellungsmatrix]], [[Kern]], [[Rang]], [[Rangsatz]]

## Aufgabe 2 — Verschiebung um ein Kernelement

> [!question] Aufgabe 2
> Sei $f \colon V \to W$ linear. Beweise beide Richtungen von
> $$f(v+w)=f(v) \iff w \in \ker f,$$
> ohne Lemma 4.2 zu benutzen.

> [!example]- Lösung
> **$\Rightarrow$:** Gelte $f(v+w)=f(v)$. Mit der Additivität ist $f(v)+f(w)=f(v)$, also $f(w)=0$ nach Subtraktion von $f(v)$. Damit $w \in \ker f$.
>
> **$\Leftarrow$ per Kontraposition:** Zeige: $w \notin \ker f \Rightarrow f(v+w) \neq f(v)$.
> Ist $w \notin \ker f$, so ist $f(w) \neq 0$. Aus der Additivität folgt
> $$f(v+w)-f(v) = f(w) \neq 0,$$
> also $f(v+w) \neq f(v)$. $\square$
>
> Anschaulich: Der Kern ist genau die Menge der Verschiebungen, die $f$ nicht sieht.

**Konzepte:** [[Kern]], [[Lineare Abbildung]], [[Kontraposition]]

## Aufgabe 3 — Injektivität über Basisbilder

> [!question] Aufgabe 3
> Sei $(v_1,\dots,v_n)$ eine Basis von $V$ und $f \colon V \to W$ linear. Beweise:
> $$f \text{ injektiv} \iff (f(v_1),\dots,f(v_n)) \text{ linear unabhängig}.$$

> [!example]- Lösung
> **$\Rightarrow$:** Sei $\sum_i \lambda_i f(v_i)=0$. Mit der Linearität ist $f(\sum_i \lambda_i v_i)=0$, also $\sum_i \lambda_i v_i \in \ker f=\{0\}$. Damit $\sum_i \lambda_i v_i=0$, und weil die $v_i$ eine Basis sind, sind alle $\lambda_i=0$.
>
> **$\Leftarrow$:** Sei $f(x)=0$. Schreibe $x=\sum_i \lambda_i v_i$. Dann
> $$0=f(x)=\sum_i \lambda_i f(v_i).$$
> Nach Voraussetzung sind alle $\lambda_i=0$, also $x=0$. Damit ist $\ker f=\{0\}$ und $f$ injektiv. $\square$

**Konzepte:** [[Injektiv]], [[Basis]], [[Lineare Unabhängigkeit]], [[Kern]]

## Aufgabe 4 — Basisvektoren in einem Unterraum

> [!question] Aufgabe 4
> Sei $(u_1,\dots,u_n)$ eine Basis von $U$. Beweise:
> $$\forall i: u_i \in V \iff U \text{ ist Untervektorraum von } V.$$

> [!example]- Lösung
> **$\Rightarrow$:** Liegen alle $u_i$ in $V$ und ist $V$ ein Vektorraum, so liegt jede Linearkombination der $u_i$ in $V$ (Abgeschlossenheit). Wegen $U=L(u_1,\dots,u_n)$ folgt $U \subseteq V$. Als Spann ist $U$ selbst ein Vektorraum, also ein Untervektorraum von $V$.
>
> **$\Leftarrow$:** Ist $U$ ein Untervektorraum von $V$, so liegt jedes Element von $U$ in $V$; insbesondere die Basisvektoren $u_i$. $\square$

**Konzepte:** [[Basis]], [[Untervektorraum]], [[Spann]]

## Aufgabe 5 — Darstellungsmatrix und Isomorphie

> [!question] Aufgabe 5
> $V,W$ dreidimensional mit Basen $(v_1,v_2,v_3)$, $(w_1,w_2,w_3)$, $f(v_i)=a_i w_i$ mit $a_1=2$, $a_2=-5$, $a_3=3$.
> (a) Bestimme die Matrix von $f$ bezüglich der Basen. (b) Ist $f$ ein Isomorphismus?

> [!example]- Lösung (a)
> Die Spalten der Darstellungsmatrix sind die Koordinaten der Bilder bezüglich $(w_1,w_2,w_3)$. Da $f(v_i)=a_i w_i$ schon in dieser Basis steht:
> $$A = \begin{pmatrix} 2 & 0 & 0 \\ 0 & -5 & 0 \\ 0 & 0 & 3 \end{pmatrix}.$$

> [!example]- Lösung (b)
> Ja. Definiere $g \colon W \to V$ durch $g(w_i)=\frac{1}{a_i}v_i$ und setze linear fort. Dann ist
> $$g(f(v_i)) = g(a_i w_i) = a_i \cdot \frac{1}{a_i} v_i = v_i, \qquad f(g(w_i)) = f\Bigl(\frac{1}{a_i}v_i\Bigr) = w_i.$$
> Weil die $v_i$ bzw. $w_i$ Basen sind, folgt $g \circ f = \operatorname{id}_V$ und $f \circ g = \operatorname{id}_W$. Also ist $f$ bijektiv und linear, damit ein Isomorphismus. (Die Determinante $2\cdot(-5)\cdot 3=-30 \neq 0$ sagt dasselbe.)

**Konzepte:** [[Darstellungsmatrix]], [[Isomorphismus]], [[Determinante]]

## Was man aus dem Blatt mitnimmt

- Der Weg Formel → Bilder der Einheitsvektoren → Matrix ist immer derselbe; die Spalten sind die Bilder.
- $\dim \ker = n - \operatorname{rg}$ beantwortet die Dimensionsfrage, bevor man eine einzige Gleichung löst.
- Injektivität ist eine Aussage über die **Bilder einer Basis**, nicht über einzelne Vektoren.
- Eine Diagonalmatrix mit lauter Werten $\neq 0$ ist offensichtlich invertierbar — man muss nur die Umkehrung hinschreiben.

## Verknüpfungen

- Braucht: [[Lineare Abbildung]], [[Darstellungsmatrix]], [[Kern]], [[Bild]], [[Basis]], [[Dimension]], [[Rangsatz]]
- Vorher: [[MafI1 UE06]]
- In Sisyphus: `ws26/MafI1/Uebungen/UE07.pdf`

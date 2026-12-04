---
title: "Testat03-Crunch-Beispiele"
aliases: ["Crunch-Beispiele", "Beispielbank Testat"]
tags: [math/linalg, uebung]
status: draft
source: "eigene Beispielaufgaben zu den Typen aus Testat03-Crunch"
sisyphus: ""
requires: ["[[Testat03-Crunch]]", "[[MafI1 UE05]]", "[[MafI1 UE06]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Beispielbank zum [[Testat03-Crunch]]. Zu jedem Typ zwei bis drei kurze Aufgaben mit direkter Lösung. Erst rechnen, dann aufklappen.

# Testat03 — Beispielbank

**Wie du sie benutzt.** Aufgabe lesen → Typ benennen → Ansatz hinschreiben → rechnen → Lösung aufklappen. Wenn du hängst, steht der Verweis auf den passenden Crunch-Abschnitt dabei.

---

# Teil 1 — UE05

## A1 — Eindeutigkeit

> [!question] Beispiel 1
> Sei $(G,\circ)$ eine Gruppe. Zeige, dass das neutrale Element eindeutig ist.

> [!example]- Lösung
> Seien $e,e'$ neutral. Dann
> $$e=e\circ e'=e'.$$
> Die erste Gleichheit nutzt $e'$ als neutral (für $x=e$), die zweite $e$ (für $x=e'$). Also $e=e'$.

> [!question] Beispiel 2
> Sei $(G,\circ)$ eine Gruppe, $a\in G$. Zeige, dass das Inverse von $a$ eindeutig ist.

> [!example]- Lösung
> Seien $b,c$ invers zu $a$, also $b\circ a=a\circ b=e$ und $c\circ a=a\circ c=e$. Dann
> $$b=b\circ e=b\circ(a\circ c)=(b\circ a)\circ c=e\circ c=c.$$
> Also $b=c$.

**Zurück zum Muster:** [[Testat03-Crunch]] → A1

## A2 — Verknüpfungstafel

> [!question] Beispiel 1
> $M=\{e,a,b\}$ mit $a^2=b$ und $a^3=e$. Vervollständige die Tafel.

> [!example]- Lösung
> $e$ neutral. $a^2=b$, $a^3=e$. Damit:
> $$a\circ b=a\circ a^2=a^3=e,\qquad b\circ a=a^2\circ a=a^3=e,\qquad b^2=a^4=a.$$
> | $\circ$ | $e$ | $a$ | $b$ |
> |---|---|---|---|
> | **$e$** | $e$ | $a$ | $b$ |
> | **$a$** | $a$ | $b$ | $e$ |
> | **$b$** | $b$ | $e$ | $a$ |
>
> Probe: $a^2=b$, $a^3=e$. ✓

> [!question] Beispiel 2
> Warum kann in einer Gruppentafel in einer Zeile dasselbe Element nicht zweimal stehen?

> [!example]- Lösung
> Angenommen, in Zeile $g$ steht zweimal dasselbe: $g\circ x=g\circ y$ mit $x\neq y$. Von links mit $g^{-1}$ multiplizieren:
> $$g^{-1}\circ(g\circ x)=g^{-1}\circ(g\circ y)\;\Longrightarrow\;x=y,$$
> Widerspruch. Also ist jede Zeile eine Permutation. Dasselbe gilt für Spalten.

**Zurück zum Muster:** [[Testat03-Crunch]] → A2

## A3 — Translation

> [!question] Beispiel 1
> Sei $(G,\circ)$ eine Gruppe, $\rho_a(x)=a\circ x$ (Linkstranslation). Zeige: $\rho_a$ ist bijektiv.

> [!example]- Lösung
> **Injektiv:** Aus $a\circ x=a\circ y$ folgt durch Linksmultiplikation mit $a^{-1}$ sofort $x=y$.
> **Surjektiv:** Zu $y$ setze $x:=a^{-1}\circ y$. Dann $\rho_a(x)=a\circ(a^{-1}\circ y)=y$.

> [!question] Beispiel 2
> Sei $(G,\circ)$ eine Gruppe, $\lambda_a(x)=x\circ a$. Zeige: $\lambda_a=\lambda_b\iff a=b$.

> [!example]- Lösung
> **⇒:** Aus $\lambda_a=\lambda_b$ folgt durch Einsetzen von $x=e$:
> $$e\circ a=e\circ b\;\Longrightarrow\;a=b.$$
> **⇐:** Ist $a=b$, dann ist $\lambda_a(x)=x\circ a=x\circ b=\lambda_b(x)$ für alle $x$.

**Zurück zum Muster:** [[Testat03-Crunch]] → A3

## A4 — Körperidentitäten

> [!question] Beispiel 1
> Sei $(K,+,\cdot)$ ein Körper. Zeige $a\cdot0=0$.

> [!example]- Lösung
> Mit K3 rückwärts ($0=0+0$):
> $$a\cdot0=a\cdot(0+0)\overset{K9}{=}a\cdot0+a\cdot0.$$
> Addiere $-(a\cdot0)$ auf beiden Seiten (K1, K3, K4): $0=a\cdot0$.

> [!question] Beispiel 2
> Zeige im Körper: $(-a)b=-(ab)$.

> [!example]- Lösung
> $$(-a)b+ab\overset{K6}{=}b(-a)+ba\overset{K9}{=}b\bigl((-a)+a\bigr)\overset{K2,K4}{=}b\cdot0\overset{\text{oben}}{=}0.$$
> Also ist $(-a)b$ invers zu $ab$; **Satz 2.24(3)** liefert $(-a)b=-(ab)$.

> [!question] Beispiel 3
> Zeige im Körper: $(-1)(-1)=1$.

> [!example]- Lösung
> Mit der bekannten Identität $(-x)y=-(xy)$ für $x=1$, $y=-1$:
> $$(-1)(-1)=-\bigl(1\cdot(-1)\bigr)\overset{K6,K7}{=}-(-1).$$
> Und $-(-1)=1$ nach A4(c) bzw. Satz 2.24(3).

**Zurück zum Muster:** [[Testat03-Crunch]] → A4

## A5 — $S^1$

> [!question] Beispiel 1
> Sei $S^1=\{z\in\mathbb{C}:|z|=1\}$. Zeige: Für $z_1,z_2\in S^1$ gilt $z_1z_2\in S^1$.

> [!example]- Lösung
> $$|z_1z_2|=|z_1|\,|z_2|=1\cdot1=1.$$
> Also liegt $z_1z_2$ auf dem Einheitskreis.

> [!question] Beispiel 2
> Zeige: Für $z\in S^1$ gilt $1/z\in S^1$.

> [!example]- Lösung
> Wegen $|z|=1$ ist $z\neq0$, also
> $$\left|\frac1z\right|=\frac1{|z|}=1.$$
> Damit ist $1/z\in S^1$. (Äquivalent: $1/z=\bar z$ und $|\bar z|=1$.)

> [!question] Beispiel 3
> Ist $i\in S^1$? Berechne $i^{-1}$.

> [!example]- Lösung
> $|i|=1$, also $i\in S^1$. Das Inverse ist
> $$i^{-1}=\bar i=-i,$$
> denn $i\cdot(-i)=-i^2=1$.

**Zurück zum Muster:** [[Testat03-Crunch]] → A5

---

# Teil 2 — UE06

## B1 — Basis

> [!question] Beispiel 1
> $V=\{(x,y,z)\in\mathbb{R}^3:x-2y=0\}$. Gib eine Basis an.

> [!example]- Lösung
> $x=2y$, also
> $$(x,y,z)=(2y,y,z)=y(2,1,0)+z(0,0,1).$$
> Basis: $(2,1,0)$, $(0,0,1)$; $\dim V=2$.

> [!question] Beispiel 2
> $V=\{(x_1,x_2,x_3,x_4):x_1+x_2+x_3+x_4=0\}$. Gib eine Basis an.

> [!example]- Lösung
> $x_4=-x_1-x_2-x_3$, also
> $$(x_1,x_2,x_3,x_4)=x_1(1,0,0,-1)+x_2(0,1,0,-1)+x_3(0,0,1,-1).$$
> Basis: $(1,0,0,-1)$, $(0,1,0,-1)$, $(0,0,1,-1)$; $\dim V=3$.

**Zurück zum Muster:** [[Testat03-Crunch]] → B1

## B2 — Dimension, Spann, Schnitt

> [!question] Beispiel 1
> $v_1=(1,2,3)$, $v_2=(2,4,6)$. Bestimme $\dim L(v_1,v_2)$.

> [!example]- Lösung
> $v_2=2v_1$, also sind die beiden abhängig. $v_1\neq0$ ist unabhängig. Damit $\dim L(v_1,v_2)=1$.

> [!question] Beispiel 2
> $U,W\subseteq\mathbb{R}^5$ mit $\dim U=3$, $\dim W=4$. Was folgt für $\dim(U\cap W)$?

> [!example]- Lösung
> $$\dim(U\cap W)\ge\dim U+\dim W-5=3+4-5=2.$$
> Der Schnitt ist mindestens zweidimensional.

> [!question] Beispiel 3
> $v_1=(1,1,0)$, $v_2=(1,0,1)$, $v_3=(0,1,-1)$. Bestimme $\dim L(v_1,v_2,v_3)$.

> [!example]- Lösung
> $v_1-v_2=(0,1,-1)=v_3$, also sind die drei abhängig. $v_1,v_2$ sind unabhängig (erste bzw. zweite Koordinate). Damit $\dim=2$.

**Zurück zum Muster:** [[Testat03-Crunch]] → B2

## B3 — Lineare Abbildung

> [!question] Beispiel 1
> $f\colon\mathbb{R}^2\to\mathbb{R}^2$, $f(x,y)=(x+y,2x)$. Ist $f$ linear? Bestimme Kern und Rang.

> [!example]- Lösung
> $f(\mathbf{v})=A\mathbf{v}$ mit $A=\begin{pmatrix}1&1\\2&0\end{pmatrix}$, also linear.
> Kern: $x+y=0$ und $2x=0$ ⇒ $x=0$, $y=0$. Also $\ker f=\{0\}$ und $\operatorname{rg}f=2$.

> [!question] Beispiel 2
> $g\colon\mathbb{R}^2\to\mathbb{R}^2$, $g(x,y)=(x+1,y)$. Ist $g$ linear?

> [!example]- Lösung
> Nein: $g(0,0)=(1,0)\neq(0,0)$. Eine lineare Abbildung muss $0$ auf $0$ abbilden (Lemma 4.2).

> [!question] Beispiel 3
> $h\colon\mathbb{R}^3\to\mathbb{R}^2$, $h(x,y,z)=(x-y,\ y+z)$. Bestimme Kern, Bild und Rang.

> [!example]- Lösung
> Matrix $A=\begin{pmatrix}1&-1&0\\0&1&1\end{pmatrix}$.
> **Kern:** $x-y=0$, $y+z=0$ ⇒ $x=y$, $z=-y$; $\ker h=\{t(1,1,-1)\}$, $\dim\ker=1$.
> **Bild:** Die Spalten $(1,0)$, $(-1,1)$, $(0,1)$ spannen $\mathbb{R}^2$ auf; $\operatorname{rg}h=2$.
> **Probe:** $1+2=3=\dim\mathbb{R}^3$. ✓

**Zurück zum Muster:** [[Testat03-Crunch]] → B3

---

## Wenn du merkst, du brauchst mehr

- **Typ nicht erkannt?** [[Testat03-Crunch]] → „Erkennen“-Zeile.
- **Ansatz fehlt?** [[Testat03-Crunch]] → ausführlicher Ansatz.
- **Rechnung hängt?** [[MafI1 UE05]] / [[MafI1 UE06]] → gleiche Aufgabe mit vollständiger Kette.
- **Zeit übrig?** [[Testat03-Mock-2]] mit Notizen, 75 Minuten.

## Verknüpfungen

- Crunch-Blatt: [[Testat03-Crunch]]
- Hub: [[Testat03]] · Mocks: [[Testat03-Mock]] · [[Testat03-Mock-2]]

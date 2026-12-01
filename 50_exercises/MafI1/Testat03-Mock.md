---
title: "Testat03-Mock"
aliases: ["Testat Mock", "Mock Testat 3"]
tags: [math/linalg, uebung]
status: draft
source: "eigene Varianten zu MafI1 Blatt 05–06"
sisyphus: ""
requires: ["[[Testat03]]", "[[Gruppe]]", "[[Körper]]", "[[Basis]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Eigene Übungsvarianten, keine Originalaufgaben. 60 Minuten, ohne Notizen.

# Testat03 — Mock

**Regeln.** 60 Minuten, nur Stift und Papier. Lösungen sind gefaltet — erst nach der Zeit öffnen.

## 1. Gruppe: Inverse von $a\circ b$

> [!question] Sei $(M,\circ)$ eine Gruppe. Zeige $(a\circ b)^{-1}=b^{-1}\circ a^{-1}$.

> [!example]- Lösung
> $$ (a\circ b)\circ(b^{-1}\circ a^{-1}) = a\circ(b\circ b^{-1})\circ a^{-1} = a\circ a^{-1}=e. $$
> Analog $(b^{-1}\circ a^{-1})\circ(a\circ b)=e$. Da das Inverse eindeutig ist, folgt die Behauptung. $\square$

## 2. Verknüpfungstafel $C_4$

> [!question] $M=\{e,a,b,c\}$ mit $a^2=b$, $a^3=c$, $a^4=e$. Vervollständige die Tafel.
>
> | $\circ$ | $e$ | $a$ | $b$ | $c$ |
> |---|---|---|---|---|
> | **$e$** | $e$ | | | |
> | **$a$** | | $b$ | | |
> | **$b$** | | | | |
> | **$c$** | | | | $e$ |

> [!example]- Lösung
> | $\circ$ | $e$ | $a$ | $b$ | $c$ |
> |---|---|---|---|---|
> | **$e$** | $e$ | $a$ | $b$ | $c$ |
> | **$a$** | $a$ | $b$ | $c$ | $e$ |
> | **$b$** | $b$ | $c$ | $e$ | $a$ |
> | **$c$** | $c$ | $e$ | $a$ | $b$ |
>
> Begründung: $e$ neutral, $a^2=b$, $a^3=c$, $a^4=e$; die übrigen Zellen folgen aus dem Lateinischen Quadrat.

## 3. Linkstranslation

> [!question] Sei $(M,\circ)$ eine Gruppe, $\rho_a(x)=a\circ x$. Zeige: $\rho_a$ ist bijektiv.

> [!example]- Lösung
> Injektiv: $a\circ x=a\circ y$ ⇒ von links mit $a^{-1}$ multiplizieren ⇒ $x=y$.
> Surjektiv: zu $y$ wähle $x=a^{-1}\circ y$; dann $\rho_a(x)=y$. $\square$

## 4. Körper: $0\cdot a=0$ und $(-a)b=-(ab)$

> [!question] Beweise im Körper $K$: (a) $0\cdot a=0$. (b) $(-a)b=-(ab)$.

> [!example]- Lösung
> (a) $0\cdot a=(0+0)\cdot a=0\cdot a+0\cdot a$. Subtrahiere $0\cdot a$ auf beiden Seiten (K4): $0=0\cdot a$.
>
> (b) $(-a)b+ab=((-a)+a)b=0\cdot b=0$ mit (a). Also ist $(-a)b$ invers zu $ab$; Eindeutigkeit ⇒ $(-a)b=-(ab)$. $\square$

## 5. $S^1$: Quotient

> [!question] Zeige: Für $z_1,z_2\in S^1$ gilt $z_1/z_2\in S^1$.

> [!example]- Lösung
> $|z_1/z_2|=|z_1|/|z_2|=1/1=1$. Also liegt der Quotient auf dem Einheitskreis. (Äquivalent: $z_2^{-1}=\bar z_2\in S^1$ und Abgeschlossenheit.) $\square$

## 6. Basis in $\mathbb{R}^4$

> [!question] $V=\{(x_1,x_2,x_3,x_4)\mid x_1+x_2=0,\ x_3-2x_4=0\}$. Gib eine Basis an und begründe sie.

> [!example]- Lösung
> $x_2=-x_1$, $x_3=2x_4$. Also
> $$ V = \{x_1(-1,1,0,0)+x_4(0,0,2,1)\}. $$
> Basis: $b_1=(-1,1,0,0)$, $b_2=(0,0,2,1)$.
> Erzeugend: obige Darstellung. Unabhängig: $\alpha b_1+\beta b_2=0$ ⇒ $-\alpha=0$, $\alpha=0$, $2\beta=0$, $\beta=0$. $\dim V=2$.

## 7. Dimension eines Spanns

> [!question] $v_1=(1,0,1)$, $v_2=(0,1,1)$, $v_3=(1,1,2)$. Bestimme $\dim L(v_1,v_2,v_3)$.

> [!example]- Lösung
> $v_3=v_1+v_2$, also sind die drei abhängig. $v_1,v_2$ sind unabhängig (zweite bzw. erste Koordinate). Damit $\dim=2$.

## 8. Schnitt-Dimension

> [!question] $U,W\subseteq\mathbb{R}^4$ mit $\dim U=\dim W=3$. Was folgt für $\dim(U\cap W)$?

> [!example]- Lösung
> $$ \dim(U\cap W)\ge \dim U+\dim W-4=6-4=2. $$
> Also ist der Schnitt mindestens zweidimensional.

## 9. Homomorphismen

> [!question] Welche sind linear? (a) $f(x,y)=(x-y,2x)$. (b) $g(x,y)=(x+1,y)$. (c) $h(x,y)=(xy,0)$.

> [!example]- Lösung
> (a) **linear**: $f=\begin{pmatrix}1&-1\\2&0\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}$.
> (b) **nicht linear**: $g(0,0)=(1,0)\neq(0,0)$.
> (c) **nicht linear**: $h((1,0)+(0,1))=h(1,1)=(1,0)$, aber $h(1,0)+h(0,1)=(0,0)$. Additivität scheitert.

## Auswertung

- 7–9 richtig: Testat sitzt.
- 4–6: die verpassten Typen in [[Testat03]] nachlesen und die Originalaufgabe in [[MafI1 UE05]]/[[MafI1 UE06]] nochmal.
- 0–3: erst die Musteranfänge, dann den Mock wiederholen.

## Verknüpfungen

- Hub: [[Testat03]] · Blätter: [[MafI1 UE05]], [[MafI1 UE06]]

---
title: "Testat03-Mock-2"
aliases: ["Testat Mock 2", "Mock Testat 3 mit Notizen"]
tags: [math/linalg, uebung]
status: draft
source: "eigene Varianten zu MafI1 Blatt 05–06, zweiter Durchgang"
sisyphus: ""
requires: ["[[Testat03]]", "[[MafI1 UE05]]", "[[MafI1 UE06]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Eigene Varianten, keine Originalaufgaben. **Mit Notizen erlaubt** — Ziel ist Typ erkennen und Muster anwenden, nicht Tempo. 75 Minuten.

# Testat03 — Mock 2 (mit Notizen)

**Regeln.** 75 Minuten, Notizen offen. Erst rechnen, dann die Lösung aufklappen. Die Notiz-Anker stehen bei jeder Aufgabe.

> [!info] So arbeitest du
> 1. Aufgabe lesen, Typ bestimmen ([[Testat03]]).
> 2. Notiz-Anker öffnen, Musteranfang abschreiben.
> 3. Selbst rechnen — erst danach die Lösung aufklappen.
> 4. Falsch? Typ in der Notiz markieren und den Mock später wiederholen.

## 1. Gruppe: Inverse und Kürzen

> [!question] Sei $(M,\circ)$ eine Gruppe, $a,b\in M$.
> (a) Zeige $(a^{-1})^{-1}=a$.
> (b) Zeige: $a\circ b=e\Rightarrow b=a^{-1}$.

**Notiz:** [[Gruppe]] · [[MafI1 UE05]] A1

> [!tip]- Schubser
> (a) $a$ ist ein Inverses von $a^{-1}$ — Eindeutigkeit. (b) Von links mit $a^{-1}$ multiplizieren.

> [!example]- Lösung
> (a) Es gilt $a^{-1}\circ a=e$ und $a\circ a^{-1}=e$. Also ist $a$ invers zu $a^{-1}$; da das Inverse eindeutig ist, folgt $a=(a^{-1})^{-1}$.
>
> (b) Aus $a\circ b=e$ folgt
> $$ b=e\circ b=(a^{-1}\circ a)\circ b=a^{-1}\circ(a\circ b)=a^{-1}\circ e=a^{-1}. $$
> Genutzt: (G3), (G4), (G1). $\square$

## 2. Verknüpfungstafel $V_4$

> [!question] $M=\{e,a,b,c\}$ mit $a^2=b^2=c^2=e$ und $a\circ b=c$. Vervollständige die Tafel.
>
> | $\circ$ | $e$ | $a$ | $b$ | $c$ |
> |---|---|---|---|---|
> | **$e$** | $e$ | | | |
> | **$a$** | | $e$ | $c$ | |
> | **$b$** | | | $e$ | |
> | **$c$** | | | | $e$ |

**Notiz:** [[MafI1 UE05]] A2 · [[Gruppe]]

> [!tip]- Schubser
> Nutze $c=a\circ b$ und Assoziativität; jede Zeile/Spalte ist eine Permutation.

> [!example]- Lösung
> | $\circ$ | $e$ | $a$ | $b$ | $c$ |
> |---|---|---|---|---|
> | **$e$** | $e$ | $a$ | $b$ | $c$ |
> | **$a$** | $a$ | $e$ | $c$ | $b$ |
> | **$b$** | $b$ | $c$ | $e$ | $a$ |
> | **$c$** | $c$ | $b$ | $a$ | $e$ |
>
> Begründung: $e$ neutral; $a^2=b^2=c^2=e$; $a\circ b=c$ vorgegeben. Daraus $b\circ a=c$ (Lateinisches Quadrat), $a\circ c=a\circ(a\circ b)=b$, $b\circ c=b\circ(a\circ b)=(b\circ a)\circ b=c\circ b=(a\circ b)\circ b=a$. Die übrigen Zellen folgen aus der Permutationseigenschaft. Probe: $a\circ b=c$, $a^2=b^2=c^2=e$. ✓

## 3. Translationen als Umkehrung

> [!question] Sei $(M,\circ)$ eine Gruppe, $\lambda_a(x)=x\circ a$. Zeige
> $$\lambda_a\circ\lambda_{a^{-1}}=\mathrm{id}_M,\qquad \lambda_{a^{-1}}\circ\lambda_a=\mathrm{id}_M.$$
> Was folgt für $\lambda_a^{-1}$?

**Notiz:** [[MafI1 UE05]] A3 · [[Umkehrabbildung]]

> [!tip]- Schubser
> Einsetzen und umklammern; die Reihenfolge der Komposition beachten.

> [!example]- Lösung
> Für alle $x\in M$:
> $$ (\lambda_a\circ\lambda_{a^{-1}})(x)=\lambda_a(x\circ a^{-1})=(x\circ a^{-1})\circ a=x\circ(a^{-1}\circ a)=x\circ e=x. $$
> Genauso $(\lambda_{a^{-1}}\circ\lambda_a)(x)=(x\circ a)\circ a^{-1}=x$. Also sind die beiden Abbildungen zueinander invers, und
> $$\lambda_a^{-1}=\lambda_{a^{-1}}. \qquad\square$$

## 4. Körper: doppeltes Minus

> [!question] Sei $(K,+,\cdot)$ ein Körper. Bekannt sei $a(-b)=-(ab)$ und $(-a)b=-(ab)$. Zeige:
> (a) $-(-a)=a$.
> (b) $(-a)(-b)=ab$.

**Notiz:** [[Körper#Sätze|Körper]] (Satz 2.24(3)) · [[MafI1 UE05]] A4

> [!tip]- Schubser
> (a) Zeige $(-a)+a=0$; dann Eindeutigkeit. (b) Wende $(-x)y=-(xy)$ auf $x=a$, $y=-b$ an.

> [!example]- Lösung
> (a) $(-a)+a\overset{K2}{=}a+(-a)\overset{K4}{=}0$. Also ist $a$ invers zu $-a$; **Satz 2.24(3)** liefert $a=-(-a)$.
>
> (b) Mit $(-x)y=-(xy)$ für $x=a$, $y=-b$:
> $$ (-a)(-b)=-\bigl(a(-b)\bigr)\overset{\text{bekannt}}{=}-\bigl(-(ab)\bigr)\overset{(a)}{=}ab. \qquad\square$$

## 5. $S^1$: Inverse sind Konjugierte

> [!question] Sei $S^1=\{z\in\mathbb{C}:|z|=1\}$. Zeige für $z\in S^1$:
> $$ z^{-1}=\bar z \quad\text{und}\quad \bar z\in S^1. $$
> Folgere: $S^1$ ist unter Inversen abgeschlossen.

**Notiz:** [[Komplexe Zahlen]] · [[MafI1 UE05]] A5

> [!tip]- Schubser
> $z\bar z=|z|^2$; auf $S^1$ ist $|z|=1$.

> [!example]- Lösung
> Für $z\in S^1$ gilt $|z|=1$, also
> $$ z\bar z=|z|^2=1. $$
> Damit ist $\bar z$ ein Inverses von $z$; da das Inverse in $\mathbb{C}$ eindeutig ist, folgt $z^{-1}=\bar z$.
>
> Außerdem $|\bar z|=|z|=1$, also $\bar z\in S^1$. Somit ist $z^{-1}\in S^1$. $\square$

## 6. Basis einer Ebene in $\mathbb{R}^3$

> [!question] $V=\{(x,y,z)\in\mathbb{R}^3:x+y+z=0\}$. Gib eine Basis an und begründe $\dim V=2$.

**Notiz:** [[Basis]] · [[Dimension]] · [[MafI1 UE06]] A1

> [!tip]- Schubser
> Löse nach einer Variablen auf; die freien Variablen geben die Basisvektoren.

> [!example]- Lösung
> Aus $x+y+z=0$ folgt $z=-x-y$. Also
> $$ (x,y,z)=x(1,0,-1)+y(0,1,-1). $$
> Basis: $b_1=(1,0,-1)$, $b_2=(0,1,-1)$.
>
> **Erzeugend:** obige Darstellung für jedes $x,y$. **Unabhängig:** $\alpha b_1+\beta b_2=(\alpha,\beta,-\alpha-\beta)=0$ ⇒ $\alpha=\beta=0$. Also $\dim V=2$. $\square$

## 7. Lineare Abbildung: Kern, Bild, Rang

> [!question] $f\colon\mathbb{R}^3\to\mathbb{R}^2$, $f(x,y,z)=(x+y,\ y-z)$.
> (a) Zeige, dass $f$ linear ist.
> (b) Bestimme $\ker f$, $\operatorname{im} f$ und $\operatorname{rg} f$.
> (c) Prüfe die Dimensionsformel.

**Notiz:** [[Lineare Abbildung]] · [[Kern]] · [[Bild]] · [[Rangsatz]] · [[MafI1 UE06]] A4

> [!tip]- Schubser
> (a) Matrix hinschreiben. (b) Kern: beide Komponenten $0$; Bild: Spalten der Matrix. (c) $\dim\ker+\dim\operatorname{im}=3$.

> [!example]- Lösung
> (a) $f(\mathbf{v})=A\mathbf{v}$ mit
> $$ A=\begin{pmatrix}1&1&0\\0&1&-1\end{pmatrix}, $$
> also linear (Matrixabbildung).
>
> (b) **Kern:** $x+y=0$ und $y-z=0$. Mit $y=t$ folgt $x=-t$, $z=t$:
> $$ \ker f=\{t(-1,1,1):t\in\mathbb{R}\},\qquad \dim\ker f=1. $$
> **Bild:** Die Spalten $(1,0)$, $(1,1)$, $(0,-1)$ spannen $\mathbb{R}^2$ auf (die ersten beiden sind unabhängig), also $\operatorname{im} f=\mathbb{R}^2$ und $\operatorname{rg} f=2$.
>
> (c) $\dim\ker f+\operatorname{rg} f=1+2=3=\dim\mathbb{R}^3$. ✓ $\square$

## 8. Lemma 4.2

> [!question] Sei $f\colon V\to W$ linear. Zeige:
> $$ f(0)=0,\qquad f(x-y)=f(x)-f(y)\ \text{für alle }x,y\in V. $$

**Notiz:** [[Lineare Abbildung]] (Lemma 4.2) · [[MafI1 UE06]]

> [!tip]- Schubser
> Additivität auf $0+0$ bzw. $x+(-y)$ anwenden; $f(-y)=-f(y)$ aus der Homogenität.

> [!example]- Lösung
> **Null:** $f(0)=f(0+0)=f(0)+f(0)$. Subtrahiere $f(0)$ in $W$: $0=f(0)$.
>
> **Minus:** Mit $x-y=x+(-y)$ und $(-1)y=-y$:
> $$ f(x-y)=f\bigl(x+(-y)\bigr)=f(x)+f(-y)=f(x)+f\bigl((-1)y\bigr)=f(x)+(-1)f(y)=f(x)-f(y). \qquad\square$$

## Auswertung

- **7–8:** sitzt. Tempo üben, nicht mehr Inhalt.
- **5–6:** die verpassten Typen in [[Testat03]] nachlesen und die Originalaufgabe in [[MafI1 UE05]]/[[MafI1 UE06]] wiederholen.
- **0–4:** erst die Musteranfänge in [[Aufgaben-Decoder]], dann diesen Mock erneut.

## Verknüpfungen

- Hub: [[Testat03]] · erster Mock: [[Testat03-Mock]]
- Blätter: [[MafI1 UE05]] · [[MafI1 UE06]]

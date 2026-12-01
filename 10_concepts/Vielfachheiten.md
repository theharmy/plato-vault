---
title: Vielfachheiten
aliases: ["algebraic and geometric multiplicity", "algebraische und geometrische Vielfachheit", "multiplicity"]
tags: [math/linalg]
status: draft
source: "MafI1 VL26 (WS25)"
sisyphus: "ws26/MafI1/Vorlesungen/WS25/VL26_Eigenwerte-und-Eigenvektoren.pdf"
requires: ["[[Charakteristisches Polynom]]", "[[Eigenwert]]", "[[Kern]]"]
leads_to: ["[[Diagonalisierbarkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL26 (WS25) (in WS26 noch nicht gehalten)

# Vielfachheiten

**In einem Satz.** Die algebraische Vielfachheit ist die Nullstellenordnung im charakteristischen Polynom, die geometrische die Dimension des Eigenraums.

## Lesen & Schreiben

- Liest man: „algebraische Vielfachheit $\mu(\lambda)$“, „geometrische Vielfachheit $\gamma(\lambda)$“
- Symbole: $\mu_f(\lambda)$, $\gamma_f(\lambda) = \dim E_\lambda = \dim \ker(f - \lambda \operatorname{id}_V)$
- Englisch: algebraic and geometric multiplicity · Nicht verwechseln mit: [[Dimension]] eines Vektorraums — $\gamma$ ist die Dimension eines **bestimmten** Eigenraums
- Die geometrische Vielfachheit ist in VL26 definiert (Def 9.5); die algebraische wird dort nicht eigens eingeführt

## Definition

> [!abstract] Algebraische und geometrische Vielfachheit
> Sei $V$ ein $n$-dimensionaler $\mathbb{K}$-Vektorraum, $f \colon V \to V$ ein Endomorphismus und $\lambda$ ein Eigenwert von $f$.
> - Die **geometrische Vielfachheit** ist die Dimension des Eigenraums:
>   $$ \gamma(\lambda) := \dim E_\lambda = \dim \ker(f - \lambda \operatorname{id}_V). $$
>   Das ist Definition 9.5 aus VL26.
> - Die **algebraische Vielfachheit** $\mu(\lambda)$ ist die Ordnung der Nullstelle $\lambda$ im charakteristischen Polynom $\chi_f$, also die größte Zahl $k$, für die $(t - \lambda)^k$ das Polynom $\chi_f(t)$ teilt.
>
> Für jeden Eigenwert gilt
> $$ 1 \le \gamma(\lambda) \le \mu(\lambda). $$
>
> Zerfällt $\chi_f$ über $\mathbb{K}$ in Linearfaktoren — über $\mathbb{C}$ ist das immer der Fall —, so ist $f$ genau dann diagonalisierbar, wenn $\gamma(\lambda) = \mu(\lambda)$ für **alle** Eigenwerte gilt. Gleichwertig ist $\dim V = \sum_i \gamma(\lambda_i)$ über die verschiedenen Eigenwerte (Korollar 9.9).

> [!info] Herkunft der Begriffe
> VL26 führt nur die geometrische Vielfachheit ein und prüft Diagonalisierbarkeit über $\dim V = \sum_i \gamma(\lambda_i)$. Die algebraische Vielfachheit ist hier als Standardbegriff ergänzt; sie macht den Vergleich „$\gamma$ gegen $\mu$“ möglich, den die Vorlesung über die Dimensionssumme formuliert.

## Bild

Zwei Zählweisen für dieselbe Sache. Die algebraische Vielfachheit zählt, wie oft $\lambda$ im charakteristischen Polynom als Faktor auftaucht — sie ist eine Eigenschaft des Polynoms. Die geometrische Vielfachheit zählt, wie viele unabhängige Richtungen tatsächlich zum Eigenwert gehören — sie ist eine Eigenschaft der Abbildung. Im Normalfall stimmen beide überein. Weicht die geometrische nach unten ab, fehlen Eigenrichtungen: Die Abbildung muss in den übrigen Richtungen zusätzlich scheren, und es entstehen Jordankästchen.

## Beispiele

> [!example] Diagonalmatrix
> $A = \operatorname{diag}(2,2,3)$ hat $\chi_A(\lambda) = (2-\lambda)^2(3-\lambda)$. Also $\mu(2) = 2$ und $\mu(3) = 1$. Die Eigenräume sind $E_2 = \operatorname{span}(\mathbf{e}_1,\mathbf{e}_2)$ und $E_3 = \operatorname{span}(\mathbf{e}_3)$, folglich $\gamma(2) = 2$ und $\gamma(3) = 1$. Beide Vielfachheiten stimmen überein.

> [!example] Jordankästchen
> $A = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ hat $\chi_A(\lambda) = (2-\lambda)^2$, also $\mu(2) = 2$. Wegen $A - 2E_2 = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ ist $\ker(A-2E_2) = \operatorname{span}(\mathbf{e}_1)$, also $\gamma(2) = 1$. Die Defizienz $\mu - \gamma = 1$ ist der Grund für die fehlende Diagonalisierbarkeit.

> [!example] Identität
> $A = E_3$ hat $\chi_A(\lambda) = (1-\lambda)^3$ und $E_1 = \mathbb{R}^3$. Damit ist $\mu(1) = 3 = \gamma(1)$. Ein einziger Eigenwert schließt Diagonalisierbarkeit nicht aus.

> [!failure] Aus $\mu = 2$ folgen nicht zwei Eigenvektoren
> Beim Jordankästchen $\begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ ist die algebraische Vielfachheit $2$, der Eigenraum aber nur eindimensional. Die zweite Richtung ist keine Eigenrichtung; sie wird zusätzlich verschoben. Wer aus der Nullstellenordnung direkt auf die Anzahl unabhängiger Eigenvektoren schließt, übersieht genau diesen Fall.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Entscheide, ob $A$ diagonalisierbar ist“ — $\chi_A$ faktorisieren, $\mu$ ablesen, für jeden Eigenwert $\dim \ker(A-\lambda E_n)$ berechnen und vergleichen.
- **Falle:** $\gamma(\lambda) \ge 1$ gilt nur für Eigenwerte. Für ein $\lambda$, das keine Nullstelle von $\chi_A$ ist, ist $\ker(A-\lambda E_n) = \{\mathbf{0}\}$ und $\gamma = 0$.
- **Falle:** $\gamma(\lambda) > \mu(\lambda)$ ist unmöglich. Wer das ausrechnet, hat sich bei $\mu$ oder beim Kern verrechnet.
- **Falle:** Die Summe der algebraischen Vielfachheiten ist über $\mathbb{C}$ genau $n$; über $\mathbb{R}$ kann sie kleiner sein, wenn Nullstellen fehlen.
- **Falle:** $\mu(\lambda) = 1$ erzwingt $\gamma(\lambda) = 1$ und damit einen eindimensionalen Eigenraum. Probleme entstehen nur bei mehrfachen Nullstellen.

## Selbsttest

> [!question]- Warum gilt immer $\gamma(\lambda) \le \mu(\lambda)$?
> Der Eigenraum $E_\lambda$ ist ein Unterraum von $V$ der Dimension $\gamma$. Wählt man eine Basis von $E_\lambda$ und ergänzt sie zu einer Basis von $V$, so hat die Darstellungsmatrix in dieser Basis einen Block $\lambda E_\gamma$. Damit ist $(\lambda - t)^\gamma$ ein Teiler von $\chi_f$, also $\gamma \le \mu$.

> [!question]- Was bedeutet $\gamma(\lambda) < \mu(\lambda)$ anschaulich?
> Es gibt weniger unabhängige Eigenrichtungen, als der Eigenwert im Polynom oft vorkommt. Die fehlenden Richtungen werden geschert; die Matrix lässt sich nicht vollständig diagonalisieren.

> [!question]- Reicht $\gamma(\lambda) = \mu(\lambda)$ für einen Eigenwert?
> Nein, die Gleichheit muss für **alle** Eigenwerte gelten. Ein einziger Eigenwert mit $\gamma < \mu$ verhindert die Diagonalisierbarkeit.

## Verknüpfungen

- Braucht: [[Charakteristisches Polynom]], [[Eigenwert]], [[Kern]]
- Führt zu: [[Diagonalisierbarkeit]]
- In Sisyphus: —
- Vorlesung: `20_Projects/WS25_MaFI1/Files/MAFI_VL26 (WS25).pdf`

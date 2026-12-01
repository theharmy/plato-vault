---
title: Eigenvektor
aliases: ["eigenvector", "Eigenvektoren", "Eigenraum"]
tags: [math/linalg]
status: draft
source: "MafI1 VL26 (WS25)"
sisyphus: "ws26/MafI1/Vorlesungen/WS25/VL26_Eigenwerte-und-Eigenvektoren.pdf"
requires: ["[[Eigenwert]]", "[[Lineare Unabhängigkeit]]", "[[Kern]]"]
leads_to: ["[[Diagonalisierbarkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL26 (WS25) (in WS26 noch nicht gehalten)

# Eigenvektor

**In einem Satz.** Ein Eigenvektor zu $\lambda$ ist ein Vektor $\mathbf{v} \neq \mathbf{0}$ mit $A\mathbf{v} = \lambda\mathbf{v}$.

## Lesen & Schreiben

- Liest man: „Eigenvektor von $f$ zum Eigenwert $\lambda$“, „$\mathbf{v}$ wird von $f$ auf ein Vielfaches abgebildet“
- Symbole: $\mathbf{v} \in V$, $\mathbf{v} \neq \mathbf{0}$, $f(\mathbf{v}) = \lambda\mathbf{v}$, Eigenraum $E_\lambda = \ker(f - \lambda \operatorname{id}_V)$
- Englisch: eigenvector · Nicht verwechseln mit: [[Eigenwert]] — der Eigenvektor ist ein Vektor, der Eigenwert ein Skalar
- Der Nullvektor ist **nie** Eigenvektor, auch wenn er die Gleichung formal erfüllt

## Definition

> [!abstract] Eigenvektor und Eigenraum — Def 9.1, Def 9.5
> Sei $V$ ein $\mathbb{K}$-Vektorraum, $f \colon V \to V$ ein Endomorphismus und $\lambda \in \mathbb{K}$. Ein Vektor $\mathbf{v} \in V$ heißt **Eigenvektor** von $f$ zum Eigenwert $\lambda$, wenn
> $$ \mathbf{v} \neq \mathbf{0} \qquad \text{und} \qquad f(\mathbf{v}) = \lambda\mathbf{v}. $$
> Im Matrixfall $V = \mathbb{K}^n$, $f(\mathbf{x}) = A\mathbf{x}$ lautet die Bedingung $A\mathbf{v} = \lambda\mathbf{v}$.
>
> Ist $\lambda$ Eigenwert von $f$, so heißt
> $$ E_\lambda(f) := \ker(f - \lambda \operatorname{id}_V) = \{\mathbf{v} \in V \mid f(\mathbf{v}) = \lambda\mathbf{v}\} $$
> der **Eigenraum** von $f$ zum Eigenwert $\lambda$. Er ist ein [[Untervektorraum]] und wird von den Eigenvektoren zum Eigenwert $\lambda$ aufgespannt. Seine Dimension heißt geometrische [[Vielfachheiten|Vielfachheit]].
>
> Ist $\mathbf{v}$ Eigenvektor zum Eigenwert $\lambda$, so ist $\lambda$ eindeutig bestimmt: Aus $\lambda\mathbf{v} = \mu\mathbf{v}$ mit $\mathbf{v} \neq \mathbf{0}$ folgt $\lambda = \mu$.

> [!info] Nullvektor im Eigenraum
> VL26 betont beide Seiten: Der Eigenraum enthält den Nullvektor, obwohl dieser kein Eigenvektor ist. „Eigenraum“ und „Menge der Eigenvektoren“ sind also nicht dasselbe — der Eigenraum ist der Unterraum, die Eigenvektoren sind seine nichttrivialen Elemente.

## Bild

Eine Abbildung kann Richtungen verbiegen. Ein Eigenvektor zeigt eine Richtung, die unverändert bleibt — nur ihre Länge ändert sich, um den Faktor $\lambda$. Alle Vielfachen eines Eigenvektors zeigen dieselbe Richtung und sind wieder Eigenvektoren, sofern das Vielfache nicht null ist. Der Eigenraum sammelt die gesamte Richtung: eine Gerade durch den Ursprung, bei mehrfachen Eigenwerten auch eine Ebene oder ein höherdimensionaler Unterraum.

## Beispiele

> [!example] Diagonalmatrix
> Für $A = \operatorname{diag}(2,3)$ ist $A\mathbf{e}_1 = 2\mathbf{e}_1$ und $A\mathbf{e}_2 = 3\mathbf{e}_2$. Also ist $\mathbf{e}_1$ Eigenvektor zu $2$, $\mathbf{e}_2$ Eigenvektor zu $3$, und $E_2 = \operatorname{span}(\mathbf{e}_1)$, $E_3 = \operatorname{span}(\mathbf{e}_2)$.

> [!example] Scherung
> $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ erfüllt $A\binom{x}{y} = \binom{x+y}{y}$. Für $\lambda = 1$ folgt $y = 0$, also $E_1 = \operatorname{span}(\mathbf{e}_1)$. Der Vektor $\mathbf{e}_2$ ist **kein** Eigenvektor, weil $A\mathbf{e}_2 = \mathbf{e}_1 + \mathbf{e}_2 \neq \lambda\mathbf{e}_2$ für jedes $\lambda$.

> [!example] Vielfaches der Identität
> Für $A = 2E_3$ gilt $A\mathbf{v} = 2\mathbf{v}$ für jedes $\mathbf{v}$. Jeder Vektor $\mathbf{v} \neq \mathbf{0}$ ist Eigenvektor zum Eigenwert $2$, und $E_2 = \mathbb{R}^3$.

> [!failure] Der Nullvektor zählt nicht
> $\mathbf{v} = \mathbf{0}$ erfüllt $f(\mathbf{0}) = \lambda\mathbf{0}$ für **jedes** $\lambda$. Würde man ihn zulassen, wäre jeder Skalar Eigenwert jeder Abbildung, und der Begriff wäre nutzlos. Deshalb verlangt Def 9.1 ausdrücklich $\mathbf{v} \neq \mathbf{0}$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Bestimme alle Eigenvektoren zu $\lambda$“ — $(A - \lambda E_n)\mathbf{v} = \mathbf{0}$ lösen, also den Kern berechnen und eine Basis des Eigenraums angeben.
- **Falle:** Der Eigenraum ist ein Unterraum und enthält $\mathbf{0}$; die Eigenvektoren sind nur die **nichttrivialen** Elemente darin. „Eigenraum“ und „Menge der Eigenvektoren“ sind also nicht dasselbe.
- **Falle:** Ein Eigenvektor gehört zu genau einem Eigenwert. Zwei verschiedene Eigenwerte können nicht denselben Eigenvektor haben.
- **Falle:** Eigenvektoren zu paarweise verschiedenen Eigenwerten sind linear unabhängig (Lemma 9.7). Das gilt für die ganze Familie, nicht nur für zwei.
- **Falle:** Ein Eigenvektor bleibt nach Skalierung mit $c \neq 0$ Eigenvektor zum selben Eigenwert; die Länge ist nicht normiert und spielt keine Rolle.

## Selbsttest

> [!question]- Warum ist der Nullvektor ausgeschlossen?
> Ohne die Bedingung $\mathbf{v} \neq \mathbf{0}$ wäre $f(\mathbf{0}) = \lambda\mathbf{0}$ für alle $\lambda$ erfüllt. Der Eigenwert wäre nicht mehr durch den Vektor bestimmt, und jede Abbildung hätte jedes $\lambda$ als Eigenwert.

> [!question]- Ist die Summe zweier Eigenvektoren zum selben Eigenwert wieder Eigenvektor?
> Ja, sofern sie nicht $\mathbf{0}$ ergibt: $f(\mathbf{v}+\mathbf{w}) = \lambda\mathbf{v} + \lambda\mathbf{w} = \lambda(\mathbf{v}+\mathbf{w})$. Der Eigenraum ist genau deshalb ein Unterraum.

> [!question]- Kann $\mathbf{e}_2$ bei der Scherung $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ Eigenvektor sein?
> Nein. $A\mathbf{e}_2 = \binom{1}{1}$ ist kein Vielfaches von $\binom{0}{1}$. Die einzige feste Richtung ist die $x$-Achse.

## Verknüpfungen

- Braucht: [[Eigenwert]], [[Lineare Unabhängigkeit]], [[Kern]]
- Führt zu: [[Diagonalisierbarkeit]]
- In Sisyphus: —
- Vorlesung: `20_Projects/WS25_MaFI1/Files/MAFI_VL26 (WS25).pdf`

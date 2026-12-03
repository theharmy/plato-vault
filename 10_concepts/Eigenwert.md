---
title: Eigenwert
aliases: ["eigenvalue", "Eigenwerte", "Spektrum"]
tags: [math/linalg]
status: draft
source: "MafI1 VL26 / VL27 (WS25), Satz 9.10, Korollar 9.17"
sisyphus: "ws26/MafI1/Vorlesungen/WS25/VL26_Eigenwerte-und-Eigenvektoren.pdf"
requires: ["[[Matrix]]", "[[Lineare Abbildung]]", "[[Kern]]"]
leads_to: ["[[Eigenvektor]]", "[[Charakteristisches Polynom]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL26 (WS25) (in WS26 noch nicht gehalten)

# Eigenwert

**In einem Satz.** Ein Eigenwert von $A$ ist ein $\lambda$, für das $A\mathbf{v} = \lambda\mathbf{v}$ mit $\mathbf{v} \neq \mathbf{0}$ gilt.

## Lesen & Schreiben

- Liest man: „$\lambda$ ist Eigenwert von $f$“, „$\lambda$ liegt im Spektrum von $A$“
- Symbole: $\lambda \in \mathbb{K}$, $\det(f - \lambda \operatorname{id}_V) = 0$, $\det(A - \lambda E_n) = 0$
- Englisch: eigenvalue · Nicht verwechseln mit: [[Eigenvektor]] — der Eigenwert ist der Skalar, der Eigenvektor die Richtung
- Die Vorlesung definiert beides gemeinsam am Endomorphismus $f \colon V \to V$; die Matrixversion ist der Fall $V = \mathbb{K}^n$, $f(\mathbf{x}) = A\mathbf{x}$

## Definition

> [!abstract] Eigenwert — Def 9.1
> Sei $V$ ein $\mathbb{K}$-Vektorraum und $f \colon V \to V$ ein Endomorphismus. Ein Skalar $\lambda \in \mathbb{K}$ heißt **Eigenwert** von $f$, wenn es einen Vektor $\mathbf{v} \in V$ gibt mit
> $$ \mathbf{v} \neq \mathbf{0} \qquad \text{und} \qquad f(\mathbf{v}) = \lambda \mathbf{v}. $$
> Für $A \in \mathbb{K}^{n \times n}$ bedeutet das $A\mathbf{v} = \lambda\mathbf{v}$.
>
> Äquivalent dazu (Satz 9.10):
> - $\ker(f - \lambda \operatorname{id}_V) \neq \{\mathbf{0}\}$, das System hat eine nichttriviale Lösung;
> - $\det(f - \lambda \operatorname{id}_V) = 0$, im Matrixfall $\det(A - \lambda E_n) = 0$;
> - $f - \lambda \operatorname{id}_V$ ist nicht invertierbar.
>
> $\lambda = 0$ ist ausdrücklich zugelassen; dann ist $f$ nicht invertierbar.

> [!info] Varianten
> Über $\mathbb{R}$ kann eine reelle Matrix keinen reellen Eigenwert besitzen; über $\mathbb{C}$ hat jedes $A \in \mathbb{C}^{n \times n}$ nach dem Fundamentalsatz der Algebra mindestens einen (Korollar 9.17). Ohne den Körper ist die Aussage unvollständig.

## Bild

Eine lineare Abbildung zerrt, schert und dreht. Ein Eigenwert ist ein Faktor, bei dem eine bestimmte Richtung **nur gestreckt oder gestaucht** wird, ohne seitliche Ablenkung. Der Eigenvektor zeigt diese Richtung, $\lambda$ sagt, um welchen Faktor. Bei $\lambda > 0$ bleibt die Richtung, bei $\lambda < 0$ dreht sie um $180^\circ$, bei $\lambda = 0$ wird sie auf die Null zusammengedrückt. Eine Drehung in der Ebene um $90^\circ$ lässt keine reelle Richtung fest — deshalb gibt es dort keinen reellen Eigenwert.

## Beispiele

> [!example] Diagonalmatrix
> Für $A = \operatorname{diag}(2,-1,3)$ gilt $A\mathbf{e}_1 = 2\mathbf{e}_1$, $A\mathbf{e}_2 = -\mathbf{e}_2$, $A\mathbf{e}_3 = 3\mathbf{e}_3$. Die Eigenwerte sind $2$, $-1$ und $3$, also genau die Diagonaleinträge.

> [!example] Nilpotente Matrix
> $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ erfüllt $A^2 = 0$. Aus $A\mathbf{v} = \lambda\mathbf{v}$ folgt $\lambda^2\mathbf{v} = \mathbf{0}$ und wegen $\mathbf{v} \neq \mathbf{0}$ dann $\lambda = 0$. Also ist $0$ der einzige Eigenwert — das ist das Standardbeispiel für $\lambda = 0$.

> [!example] Drehung
> $R = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ dreht um $90^\circ$. Dann ist $\det(R - \lambda E_2) = \lambda^2 + 1$, über $\mathbb{R}$ ohne Nullstelle. Über $\mathbb{C}$ sind $\pm i$ die Eigenwerte.

> [!failure] Diagonaleinträge sind keine Eigenwerte
> Bei $A = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ sind beide Diagonaleinträge $1$, die Eigenwerte aber $2$ und $0$. Die Diagonale hilft nur bei Dreiecksmatrizen; im Allgemeinen sagt sie nichts über das Spektrum.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Bestimme alle Eigenwerte“ — $\det(A - \lambda E_n) = 0$ lösen oder die Matrix auf Dreiecksform bringen und die Diagonale ablesen.
- **Falle:** $\lambda = 0$ ist ein zulässiger Eigenwert. Er tritt genau dann auf, wenn $A$ singulär ist.
- **Falle:** Die Bedingung $\mathbf{v} \neq \mathbf{0}$ ist wesentlich. Ohne sie wäre jedes $\lambda$ Eigenwert, weil $f(\mathbf{0}) = \lambda\mathbf{0}$ immer gilt.
- **Falle:** Eigenwerte hängen vom Körper ab. Über $\mathbb{R}$ kann die Liste leer sein, über $\mathbb{C}$ nicht.
- **Falle:** Ein Endomorphismus eines $n$-dimensionalen Raums hat höchstens $n$ verschiedene Eigenwerte (Korollar 9.8). Mehr lassen sich nicht paarweise unabhängig unterbringen.

## Selbsttest

> [!question]- Warum ist $\lambda = 0$ genau dann Eigenwert, wenn $\det(A) = 0$?
> $A\mathbf{v} = 0 \cdot \mathbf{v} = \mathbf{0}$ mit $\mathbf{v} \neq \mathbf{0}$ heißt $\ker(A) \neq \{\mathbf{0}\}$. Nach dem Rangsatz ist dann $\operatorname{rg}(A) < n$, also $A$ nicht invertierbar und $\det(A) = 0$.

> [!question]- Hat jede reelle $2 \times 2$-Matrix einen reellen Eigenwert?
> Nein. Die Drehung um $90^\circ$ hat das charakteristische Polynom $\lambda^2 + 1$ ohne reelle Nullstelle. Erst über $\mathbb{C}$ treten $\pm i$ auf.

> [!question]- Kann eine Matrix mehr Eigenwerte als Zeilen haben?
> Nein. Das charakteristische Polynom hat Grad $n$ und damit höchstens $n$ verschiedene Nullstellen; über $\mathbb{C}$ sind es mit Vielfachheit genau $n$.

## Verknüpfungen

- Braucht: [[Matrix]], [[Lineare Abbildung]], [[Kern]]
- Führt zu: [[Eigenvektor]], [[Charakteristisches Polynom]]
- In Sisyphus: —
- Vorlesung: `20_Projects/WS25_MaFI1/Files/MAFI_VL26 (WS25).pdf`

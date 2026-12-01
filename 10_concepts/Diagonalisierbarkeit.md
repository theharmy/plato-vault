---
title: Diagonalisierbarkeit
aliases: ["diagonalizability", "diagonalisierbar", "Diagonalisierung einer Matrix"]
tags: [math/linalg]
status: draft
source: "MafI1 VL26 (WS25)"
sisyphus: "ws26/MafI1/Vorlesungen/WS25/VL26_Eigenwerte-und-Eigenvektoren.pdf"
requires: ["[[Eigenvektor]]", "[[Vielfachheiten]]", "[[Basis]]"]
leads_to: ["[[Darstellungsmatrix]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL26 (WS25) (in WS26 noch nicht gehalten)

# Diagonalisierbarkeit

**In einem Satz.** Eine Matrix ist diagonalisierbar, wenn sie eine Basis aus Eigenvektoren besitzt.

## Lesen & Schreiben

- Liest man: „$f$ ist diagonalisierbar“, „$A$ ist ähnlich zu einer Diagonalmatrix“, „$S^{-1}AS = D$“
- Symbole: $S \in \mathbb{K}^{n \times n}$ invertierbar, $D = \operatorname{diag}(\lambda_1,\dots,\lambda_n)$, $A = S D S^{-1}$
- Englisch: diagonalizable · Nicht verwechseln mit: [[Diagonalisierung]] (dem Verfahren aus der Logik/Informatik) und mit „$A$ ist diagonal“ — das ist nur der Spezialfall $S = E_n$

## Definition

> [!abstract] Diagonalisierbarkeit — Def 9.3
> Sei $V$ ein $n$-dimensionaler $\mathbb{K}$-Vektorraum und $f \colon V \to V$ ein Endomorphismus. $f$ heißt **diagonalisierbar**, wenn $V$ eine [[Basis]] aus Eigenvektoren von $f$ besitzt.
>
> Für eine Matrix $A \in \mathbb{K}^{n \times n}$ heißt das: Es gibt eine invertierbare Matrix $S$ und eine Diagonalmatrix $D$ mit
> $$ S^{-1} A S = D \qquad \text{bzw.} \qquad A = S D S^{-1}. $$
> Die Spalten von $S$ sind die Eigenvektoren, die Diagonaleinträge von $D$ die zugehörigen Eigenwerte.
>
> Nach Korollar 9.9 ist $f$ genau dann diagonalisierbar, wenn
> $$ \dim V = \sum_{i=1}^{k} \gamma(\lambda_i), $$
> wobei $\lambda_1,\dots,\lambda_k$ die verschiedenen Eigenwerte und $\gamma(\lambda_i)$ ihre geometrischen [[Vielfachheiten]] sind. Gleichwertig ist $\gamma(\lambda) = \mu(\lambda)$ für alle Eigenwerte.

> [!info] Varianten
> Def 9.3 formuliert zuerst für Endomorphismen; weil Matrizen als Endomorphismen von $\mathbb{K}^n$ aufgefasst werden, ist die Matrixversion derselbe Begriff. Die Reihenfolge der Eigenvektoren in $S$ legt die Reihenfolge der Eigenwerte in $D$ fest.

## Bild

Eine Basis ist eine Wahl von Koordinatenachsen. Ist jede dieser Achsen eine Eigenrichtung, wirkt die Abbildung in diesem Koordinatensystem nur noch als Streckung oder Stauchung entlang der Achsen — die Matrix wird diagonal. Diagonalisierbarkeit ist deshalb die Frage, ob man die passenden Achsen finden kann. Bei einer Scherung gibt es nur eine feste Richtung; eine zweite unabhängige fehlt, und keine Basiswahl macht die Scherung zu einer reinen Streckung.

## Beispiele

> [!example] Zwei verschiedene Eigenwerte
> $A = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ hat $\chi_A(\lambda) = (\lambda-3)(\lambda+1)$. Eigenvektoren: $\binom{1}{1}$ zu $3$ und $\binom{1}{-1}$ zu $-1$. Mit
> $$ S = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}, \qquad D = \begin{pmatrix} 3 & 0 \\ 0 & -1 \end{pmatrix} $$
> gilt $S^{-1}AS = D$. Die Spalten von $S$ sind linear unabhängig, also ist $S$ invertierbar.

> [!example] Bereits diagonal
> $A = \operatorname{diag}(2,2,3)$ ist diagonalisierbar mit $S = E_3$ und $D = A$. Die Basis aus Eigenvektoren ist die Standardbasis; zum Eigenwert $2$ gehören zwei unabhängige Richtungen. Die Summe der geometrischen Vielfachheiten ist $2+1=3=\dim \mathbb{R}^3$.

> [!example] Dreiecksmatrix mit zwei Eigenwerten
> $A = \begin{pmatrix} 2 & 5 \\ 0 & 3 \end{pmatrix}$ hat die Eigenwerte $2$ und $3$. Zu $2$ gehört $\binom{1}{0}$, zu $3$ gehört $\binom{5}{1}$. Beide sind unabhängig, also ist $A$ diagonalisierbar, obwohl $A$ selbst nicht diagonal ist.

> [!failure] „Nicht diagonal“ heißt nicht „nicht diagonalisierbar“
> Eine Matrix muss nicht diagonal **sein**, um diagonalisierbar zu sein. $A = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ ist voll besetzt und dennoch ähnlich zu $\operatorname{diag}(3,-1)$. Diagonalisierbarkeit erlaubt einen Basiswechsel; „diagonal“ verlangt ihn nicht.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Ist $A$ diagonalisierbar? Gib $S$ und $D$ an.“ — Eigenwerte und Eigenräume bestimmen, dann prüfen, ob die Eigenvektoren eine Basis bilden.
- **Falle:** $S$ muss invertierbar sein. Ein Satz linear abhängiger Eigenvektoren ergibt keine Basis und keine zulässige Transformationsmatrix.
- **Falle:** Die Reihenfolge der Spalten von $S$ muss zur Reihenfolge der Diagonaleinträge von $D$ passen. Vertauscht man nur eine Seite, stimmt $S^{-1}AS = D$ nicht mehr.
- **Falle:** $n$ verschiedene Eigenwerte sind **hinreichend**, aber nicht notwendig. $E_n$ hat einen einzigen Eigenwert und ist diagonalisierbar.
- **Falle:** Über $\mathbb{R}$ kann eine Matrix mit komplexen Eigenwerten nicht reell diagonalisierbar sein; über $\mathbb{C}$ kann sie es sein. Der Körper gehört zur Aussage.

## Selbsttest

> [!question]- Warum wird $A$ durch $S^{-1}AS$ diagonal, wenn die Spalten von $S$ Eigenvektoren sind?
> Ist $S = (\mathbf{s}_1,\dots,\mathbf{s}_n)$ und $A\mathbf{s}_i = \lambda_i \mathbf{s}_i$, so ist $AS = SD$ spaltenweise. Multiplikation von links mit $S^{-1}$ liefert $S^{-1}AS = D$.

> [!question]- Warum ist die Scherung $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ nicht diagonalisierbar?
> Sie hat nur den Eigenwert $1$ und $E_1 = \operatorname{span}(\mathbf{e}_1)$, also nur einen unabhängigen Eigenvektor. Zwei sind für eine Basis des $\mathbb{R}^2$ nötig.

> [!question]- Reichen zwei verschiedene Eigenwerte bei einer $2 \times 2$-Matrix?
> Ja. Eigenvektoren zu verschiedenen Eigenwerten sind linear unabhängig; zwei davon bilden bereits eine Basis. Allgemein gilt: $n$ verschiedene Eigenwerte sichern die Diagonalisierbarkeit (Lemma 9.7).

## Verknüpfungen

- Braucht: [[Eigenvektor]], [[Vielfachheiten]], [[Basis]]
- Führt zu: [[Darstellungsmatrix]]
- In Sisyphus: —
- Vorlesung: `20_Projects/WS25_MaFI1/Files/MAFI_VL26 (WS25).pdf`

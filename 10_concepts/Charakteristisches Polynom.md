---
title: Charakteristisches Polynom
aliases: ["characteristic polynomial", "charakteristisches Polynom", "χA"]
tags: [math/linalg]
status: draft
source: "MafI1 VL27 (WS25)"
sisyphus: "ws26/MafI1/Vorlesungen/WS25/VL27_Charakteristisches-Polynom.pdf"
requires: ["[[Determinante]]", "[[Eigenwert]]"]
leads_to: ["[[Vielfachheiten]]", "[[Diagonalisierbarkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL27 (WS25) (in WS26 noch nicht gehalten)

# Charakteristisches Polynom

**In einem Satz.** Das charakteristische Polynom ist $\det(A - \lambda I)$; seine Nullstellen sind die Eigenwerte.

## Lesen & Schreiben

- Liest man: „charakteristisches Polynom von $f$“, „$\chi$ von $A$“
- Symbole: $\chi_f(\lambda) = \det(f - \lambda \operatorname{id}_V)$, $\chi_A(\lambda) = \det(A - \lambda E_n)$, $\deg \chi_A = n$
- Englisch: characteristic polynomial · Nicht verwechseln mit: [[Determinante]] — $\det(A)$ ist eine Zahl, $\chi_A$ ein Polynom in $\lambda$
- Die Variable heißt in der Vorlesung $\lambda$; manchmal wird $t$ oder $x$ verwendet

## Definition

> [!abstract] Charakteristisches Polynom — Def 9.14
> Sei $V$ ein $n$-dimensionaler $\mathbb{K}$-Vektorraum und $f \colon V \to V$ ein Endomorphismus. Dann heißt
> $$ \chi_f(\lambda) := \det(f - \lambda \operatorname{id}_V) $$
> das **charakteristische Polynom** von $f$. Wird $f$ bezüglich einer Basis durch $A \in \mathbb{K}^{n \times n}$ beschrieben, so ist
> $$ \chi_A(\lambda) = \det(A - \lambda E_n); $$
> nach Satz 9.11 hängt das Polynom nicht von der gewählten Basis ab.
>
> Nach Satz 9.13 ist $\chi_A$ ein Polynom vom Grad **genau** $n$ mit Leitkoeffizient $(-1)^n$. Für $n = 2$ gilt
> $$ \chi_A(\lambda) = \lambda^2 - (\operatorname{tr} A)\,\lambda + \det(A). $$
>
> Nach Korollar 9.15 sind die Eigenwerte genau die Nullstellen von $\chi_A$; das ist die Umformulierung von Satz 9.10.

> [!info] Varianten
> Die Definition $\det(\lambda E_n - A)$ unterscheidet sich nur um den Faktor $(-1)^n$; die Nullstellen sind dieselben. Beim Ablesen von Leitkoeffizient und Vorzeichen die verwendete Konvention prüfen. MafI1 schreibt $E_n$ statt $I_n$.

## Bild

Das charakteristische Polynom verpackt das gesamte Spektrum in einen einzigen Ausdruck. Seine Koeffizienten sind die elementarsymmetrischen Funktionen der Eigenwerte: Die Spur ist die Summe, die Determinante das Produkt. Ähnliche Matrizen haben dasselbe Polynom, weil sich Basiswechsel in der Determinante herauskürzen. Über $\mathbb{C}$ zerfällt jedes solche Polynom nach dem Fundamentalsatz der Algebra (Satz 9.16) in $n$ Linearfaktoren — deshalb besitzt dort jede Matrix $n$ Eigenwerte mit Vielfachheit.

## Beispiele

> [!example] $2 \times 2$
> Für $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ ist
> $$ \chi_A(\lambda) = (1-\lambda)(4-\lambda) - 6 = \lambda^2 - 5\lambda - 2. $$
> Die Eigenwerte sind $\lambda_{1,2} = \frac{5 \pm \sqrt{33}}{2}$. Kontrolle: Summe $5 = \operatorname{tr}(A)$, Produkt $-2 = \det(A)$.

> [!example] Dreiecksmatrix
> Für $A = \begin{pmatrix} 2 & 5 & 1 \\ 0 & 3 & 7 \\ 0 & 0 & 4 \end{pmatrix}$ ist
> $$ \chi_A(\lambda) = (2-\lambda)(3-\lambda)(4-\lambda). $$
> Die Determinante einer Dreiecksmatrix ist das Produkt der Diagonaleinträge, hier also direkt ablesbar. Eigenwerte: $2,3,4$.

> [!example] Drehung
> $R = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ liefert $\chi_R(\lambda) = \lambda^2 + 1$. Über $\mathbb{R}$ gibt es keine Nullstelle, über $\mathbb{C}$ sind $\pm i$ die Eigenwerte. Das Polynom hängt also vom zugrunde liegenden Körper ab, seine Koeffizienten nicht.

> [!failure] $\det(A) - \lambda$ ist nicht $\chi_A$
> Für $A = \operatorname{diag}(2,3)$ wäre $\det(A) - \lambda = 6 - \lambda$, tatsächlich ist $\chi_A(\lambda) = (2-\lambda)(3-\lambda) = \lambda^2 - 5\lambda + 6$. Nur der konstante Term stimmt überein; die $\lambda$-Abhängigkeit steckt in **allen** Diagonaleinträgen.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Bestimme Eigenwerte und Eigenvektoren“ — zuerst $\chi_A$ aufstellen, Nullstellen berechnen, dann für jede Nullstelle den Kern von $A - \lambda E_n$ bestimmen.
- **Falle:** $\chi_A$ ist ein Polynom, keine Zahl. Wer nur $\det(A)$ ausrechnet, hat einen Koeffizienten, nicht das Spektrum.
- **Falle:** Bei $3 \times 3$ ist $\det(A - \lambda E_n)$ nicht einfach „Diagonale minus $\lambda$“, sofern die Matrix nicht dreieckig ist.
- **Falle:** Über $\mathbb{R}$ kann $\chi_A$ weniger als $n$ Nullstellen haben oder gar keine. Die Aussage „$n$ Eigenwerte“ gilt über $\mathbb{C}$ mit Vielfachheit.
- **Falle:** Ähnliche Matrizen haben dasselbe charakteristische Polynom, aber nicht jede Matrix mit demselben Polynom ist ähnlich. Das Polynom ist eine Invariante, keine vollständige Klassifikation.

## Selbsttest

> [!question]- Warum ist $\chi_A(0) = \det(A)$?
> Setze $\lambda = 0$ in $\det(A - \lambda E_n)$ ein. Es bleibt $\det(A)$. Damit ist die Determinante der konstante Term des Polynoms.

> [!question]- Warum hat $\chi_A$ den Grad $n$?
> In der Summenformel der Determinante steht in jeder Permutation genau ein Produkt von $n$ Einträgen. Genau die Identitätspermutation liefert das Produkt der Diagonaleinträge $(a_{ii} - \lambda)$ und damit den Term $(-\lambda)^n$; alle anderen Produkte enthalten höchstens $n-1$ Faktoren mit $\lambda$. VL27 führt diesen Gradbeweis per Induktion über die Entwicklung nach der ersten Zeile.

> [!question]- Kann eine reelle $3 \times 3$-Matrix keinen reellen Eigenwert haben?
> Nein. Ein reelles Polynom ungeraden Grades hat mindestens eine reelle Nullstelle. Bei geradem Grad ist das nicht garantiert, wie die Drehung in $\mathbb{R}^2$ zeigt.

## Verknüpfungen

- Braucht: [[Determinante]], [[Eigenwert]]
- Führt zu: [[Vielfachheiten]], [[Diagonalisierbarkeit]]
- In Sisyphus: —
- Vorlesung: `20_Projects/WS25_MaFI1/Files/MAFI_VL27 (WS25).pdf`

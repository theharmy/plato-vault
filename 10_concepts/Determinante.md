---
title: Determinante
aliases: ["determinant", "Determinante einer Matrix", "det"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25, VL16 (GTUW-Notiz, wird neu geschrieben)"
sisyphus: ""
provenance: GodTierUniWork/20_Projects/WS25_MaFI1/Vorlesung/VL16_Determinante.md
requires: ["[[Matrix]]", "[[Lineare Abbildung]]"]
leads_to: ["[[Entwicklungssatz]]", "[[Determinantenregeln]]", "[[Inverse Matrix]]", "[[Eigenwert]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25, VL16 (GTUW-Notiz, wird neu geschrieben)

# Determinante

**In einem Satz.** Die Determinante ist diejenige Zahl, die angibt, ob eine quadratische Matrix invertierbar ist und wie sie das Volumen skaliert.

## Lesen & Schreiben

- Liest man: „Determinante von $A$“, „det von $A$“
- Symbole: $\det(A)$, $A \in \mathbb{K}^{n \times n}$, $E_n$ für die Einheitsmatrix (andere Texte schreiben $I_n$)
- Englisch: determinant · Nicht verwechseln mit: [[Betrag]] ($|x|$) und [[Mächtigkeit]] ($|M|$) — drei Bedeutungen, ein senkrechter Strich
- $\det$ ist nur für **quadratische** Matrizen definiert und liefert einen Skalar

## Definition

> [!abstract] Determinante
> Die Determinante ist die eindeutige Abbildung $\det \colon \mathbb{K}^{n \times n} \to \mathbb{K}$ mit drei Eigenschaften:
> 1. **Multilinear:** Sie ist linear in jeder Spalte, wenn die übrigen Spalten fest bleiben.
> 2. **Alternierend:** Vertauschen zweier Spalten ändert das Vorzeichen; zwei gleiche Spalten erzwingen $\det(A) = 0$.
> 3. **Normiert:** $\det(E_n) = 1$.
>
> Aus der Eindeutigkeit folgt $\det(A^{\mathsf{T}}) = \det(A)$; daher gelten alle Spaltenaussagen auch für Zeilen.
>
> Für $n = 1$ ist $\det(a) = a$, für $n = 2$
> $$ \det \begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc. $$
> Für $n \ge 3$ wird $\det$ rekursiv durch die Laplace-Entwicklung nach einer Zeile oder Spalte definiert (siehe [[Entwicklungssatz]]):
> $$ \det(A) = \sum_{j=1}^{n} (-1)^{i+j}\, a_{ij} \det(A_{ij}). $$
> Gleichwertig ist die Leibniz-Formel
> $$ \det(A) = \sum_{\sigma \in S_n} \operatorname{sign}(\sigma)\, a_{1\sigma(1)} \cdots a_{n\sigma(n)}. $$
>
> Für $A \in \mathbb{K}^{n \times n}$ gilt:
> $$ \det(A) \neq 0 \iff A \text{ invertierbar} \iff \text{Spalten linear unabhängig} \iff \operatorname{rg}(A) = n. $$

> [!info] Varianten
> VL17 stellt drei Berechnungswege gegenüber: rekursiv (Laplace, gut bei vielen Nullen), Leibniz (theoretisch wichtig, $n!$ Summanden) und Gauß (Triangulierung, $\mathcal{O}(n^3)$). MafI1 schreibt $E_n$; die Bedeutung ist dieselbe wie $I_n$.

## Bild

Die Spalten von $A$ spannen ein Parallelotop auf. Sein Volumen ist $|\det(A)|$ — im $\mathbb{R}^2$ eine Fläche, im $\mathbb{R}^3$ ein Spatvolumen. Das Vorzeichen sagt, ob die Abbildung die Orientierung erhält oder umkehrt. Ist $\det(A) = 0$, wird das Parallelotop plattgedrückt: Die Spalten sind linear abhängig, verschiedene Richtungen fallen zusammen, und die Abbildung ist nicht umkehrbar.

## Beispiele

> [!example] $2 \times 2$
> $$ \det \begin{pmatrix} 2 & 1 \\ 3 & 4 \end{pmatrix} = 2 \cdot 4 - 1 \cdot 3 = 5 \neq 0. $$
> Die Matrix ist invertierbar, die beiden Spalten sind linear unabhängig.

> [!example] Dreiecksmatrix
> Für $A = \begin{pmatrix} 2 & 7 & -1 \\ 0 & -3 & 5 \\ 0 & 0 & 4 \end{pmatrix}$ ist $\det(A) = 2 \cdot (-3) \cdot 4 = -24$. In der Summenformel enthalten alle Produkte außer der Identitätspermutation eine Null unterhalb der Diagonale.

> [!example] Volumen
> $A = \operatorname{diag}(2,3)$ bildet das Einheitsquadrat auf $[0,2] \times [0,3]$ ab. Der Flächeninhalt ist $6 = |\det(A)|$; wegen $\det(A) > 0$ bleibt die Orientierung erhalten.

> [!failure] Kein Beispiel für Additivität
> $\det(A+B) = \det(A) + \det(B)$ gilt **nicht**. Mit $A = E_2$ und $B = -E_2$ ist $\det(A) = 1$, $\det(B) = 1$, aber $A+B = 0$ und $\det(A+B) = 0 \neq 2$. Die Determinante ist nur in jeder einzelnen Spalte linear.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Für welche $\lambda$ ist $A$ singulär?“ — $\det(A) = 0$ setzen und die Gleichung lösen.
- **Falle:** $\det(A) = 0$ heißt „nicht invertierbar“, nicht „$A$ ist die Nullmatrix“. Die Nullmatrix ist nur ein Spezialfall.
- **Falle:** Die Determinante ist der **orientierte** Volumenfaktor. Das Volumen ist $|\det(A)|$; das Vorzeichen gehört zur Orientierung.
- **Falle:** $\det$ ist für rechteckige Matrizen nicht definiert. „Quadratisch“ ist keine Bequemlichkeit, sondern Voraussetzung der Definition.
- **Falle:** $\det(A^{\mathsf{T}}) = \det(A)$ ist richtig, $\det(A+B) = \det(A)+\det(B)$ nicht. Die Transponierte darf man kostenlos einsetzen, die Summe nicht.

## Selbsttest

> [!question]- Warum ist die Determinante nur für quadratische Matrizen definiert?
> Die Leibniz-Summe braucht eine Permutation der Zeilen- und Spaltenindizes, also gleich viele Zeilen wie Spalten. Geometrisch vergleicht sie das Volumen im Definitionsraum mit dem im Zielraum; ohne gleiche Dimension gibt es keinen sinnvollen Faktor.

> [!question]- Was bedeutet $\det(A) = 0$ anschaulich?
> Das Bild des Einheitswürfels hat kein $n$-dimensionales Volumen mehr. Mindestens eine Richtung wird plattgedrückt, die Spalten sind linear abhängig, und $A$ ist nicht umkehrbar.

> [!question]- Gilt $\det(A+B) = \det(A) + \det(B)$?
> Nein. Die Determinante ist multilinear, aber nicht additiv in der ganzen Matrix. Gegenbeispiel: $A = E_2$, $B = -E_2$.

## Verknüpfungen

- Braucht: [[Matrix]], [[Lineare Abbildung]]
- Führt zu: [[Entwicklungssatz]], [[Determinantenregeln]], [[Inverse Matrix]], [[Eigenwert]]
- In Sisyphus: —
- Vorlesung: `GodTierUniWork/20_Projects/WS25_MaFI1/Vorlesung/VL16_Determinante.md`

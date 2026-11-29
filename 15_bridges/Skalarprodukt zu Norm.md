---
title: Skalarprodukt zu Norm
aliases: ["inner product to norm", "length from dot product"]
tags: [fundament]
status: draft
source: "MafI1 WS25/26, MAFI_VL23_skalarprodukte.pdf / VL24"
sisyphus: ""
requires: ["[[Skalarprodukt]]", "[[Vektorraum]]"]
leads_to: ["[[Norm]]", "[[Orthogonalität]]", "[[Orthonormalbasis]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL20 / VL24

# Skalarprodukt → Norm

**In einem Satz.** Eine Norm entsteht aus einem Skalarprodukt durch $\lVert \mathbf{v} \rVert = \sqrt{\langle \mathbf{v},\mathbf{v}\rangle}$.

## Was du schon kennst

[[Skalarprodukt]] — eine Abbildung $\langle \cdot,\cdot\rangle \colon V \times V \to \mathbb{R}$ mit (S1) Bilinearität, (S2) Symmetrie und (S3) positiver Definitheit: $\langle \mathbf{v},\mathbf{v}\rangle \ge 0$, und $=0$ nur für $\mathbf{v} = \mathbf{0}$. Das Produkt liefert eine Zahl, die Länge und Winkel gemeinsam kodiert.

## Was daraus wird

[[Norm]] — die Länge eines Vektors:

$$
\lVert \mathbf{v} \rVert := \sqrt{\langle \mathbf{v},\mathbf{v}\rangle}.
$$

Die Wurzel ist wohldefiniert, weil (S3) den Radikanden nichtnegativ macht. Die Norm erbt vier Eigenschaften: Positivität, Definitheit, Homogenität $\lVert \lambda\mathbf{v}\rVert = \lvert \lambda \rvert\,\lVert \mathbf{v}\rVert$ und die Dreiecksungleichung. Der Abstand wird $d(\mathbf{v},\mathbf{w}) = \lVert \mathbf{w}-\mathbf{v}\rVert$; der Winkel folgt aus $\cos\theta = \langle \mathbf{v},\mathbf{w}\rangle / (\lVert \mathbf{v}\rVert\,\lVert \mathbf{w}\rVert)$.

## Was genau übernommen wird

| Skalarprodukt | Norm | Was es bedeutet |
|---|---|---|
| (S1) Bilinearität | $\lVert \lambda\mathbf{v}\rVert = \lvert \lambda \rvert\,\lVert \mathbf{v}\rVert$ | Streckung wird zum Betrag |
| (S1) Additivität | $\lVert \mathbf{v}+\mathbf{w}\rVert^2 = \lVert \mathbf{v}\rVert^2 + 2\langle \mathbf{v},\mathbf{w}\rangle + \lVert \mathbf{w}\rVert^2$ | binomische Formel |
| (S2) Symmetrie | gemischter Term ist reell | $\langle \mathbf{v},\mathbf{w}\rangle = \langle \mathbf{w},\mathbf{v}\rangle$ |
| (S3) $\langle \mathbf{v},\mathbf{v}\rangle \ge 0$ | $\lVert \mathbf{v}\rVert \ge 0$ | Radikand nichtnegativ |
| (S3) $=0 \iff \mathbf{v}=\mathbf{0}$ | Definitheit | nur der Nullvektor hat Länge 0 |
| Cauchy-Schwarz | Dreiecksungleichung | $\lVert \mathbf{v}+\mathbf{w}\rVert \le \lVert \mathbf{v}\rVert+\lVert \mathbf{w}\rVert$ |
| — | Parallelogrammgleichung | Kennzeichen von Skalarprodukt-Normen |

## Wo es ohne die Voraussetzung schiefgeht

Nicht jede Norm kommt von einem Skalarprodukt. Die Summennorm $\lVert \mathbf{v}\rVert_1 = \sum_i \lvert v_i \rvert$ erfüllt alle vier Normeigenschaften, aber nicht die Parallelogrammgleichung

$$
\lVert \mathbf{u}+\mathbf{v}\rVert^2 + \lVert \mathbf{u}-\mathbf{v}\rVert^2 = 2\lVert \mathbf{u}\rVert^2 + 2\lVert \mathbf{v}\rVert^2.
$$

Für $\mathbf{u}=(1,0)$, $\mathbf{v}=(0,1)$ steht links $4+4=8$, rechts $2+2=4$. Es gibt also kein Skalarprodukt, das diese Norm erzeugt.

Umgekehrt reicht eine Bilinearform ohne (S3) nicht. Auf $\mathbb{R}^2$ mit $\langle \mathbf{v},\mathbf{w}\rangle = v_1w_1 - v_2w_2$ ist $\langle (0,1),(0,1)\rangle = -1$; die Wurzel wäre nicht reell. Fehlt nur die Definitheit, kann ein Vektor der Länge 0 existieren, obwohl er nicht der Nullvektor ist — dann ist $\lVert \cdot \rVert$ keine Norm.

## Vorkommen

- **MafI1, Skalarprodukt:** (S1)–(S3) als Axiome; Cauchy-Schwarz als zentrales Lemma.
- **MafI1, Orthogonalität:** $\mathbf{v} \perp \mathbf{w} \iff \langle \mathbf{v},\mathbf{w}\rangle = 0$; Pythagoras $\lVert \mathbf{v}+\mathbf{w}\rVert^2 = \lVert \mathbf{v}\rVert^2+\lVert \mathbf{w}\rVert^2$.
- **MafI1, Gram-Schmidt:** Orthonormalisierung braucht die Norm, um Vektoren zu normieren.
- **Übungen:** „Ist das eine Norm?“ — erst die vier Eigenschaften, dann die Parallelogrammgleichung.

## Selbsttest

> [!question]- Warum folgt die Dreiecksungleichung aus Cauchy-Schwarz?
> Aus $\lvert \langle \mathbf{v},\mathbf{w}\rangle\rvert \le \lVert \mathbf{v}\rVert\,\lVert \mathbf{w}\rVert$ wird $\lVert \mathbf{v}+\mathbf{w}\rVert^2 \le \lVert \mathbf{v}\rVert^2 + 2\lVert \mathbf{v}\rVert\lVert \mathbf{w}\rVert + \lVert \mathbf{w}\rVert^2 = (\lVert \mathbf{v}\rVert+\lVert \mathbf{w}\rVert)^2$. Wurzelziehen liefert die Behauptung.

> [!question]- Kommt jede Norm von einem Skalarprodukt?
> Nein. Die $1$-Norm und die Maximumsnorm verletzen die Parallelogrammgleichung. In endlichdimensionalen reellen Räumen ist die Gleichung genau dann erfüllt, wenn ein passendes Skalarprodukt existiert.

> [!question]- Was passiert bei $\langle \mathbf{v},\mathbf{v}\rangle < 0$?
> Die Wurzel ist nicht reell, $\lVert \mathbf{v}\rVert$ also nicht definiert. (S3) ist keine technische Zusatzbedingung, sondern sichert die Existenz der Norm.

## Verknüpfungen

- Braucht: [[Skalarprodukt]], [[Vektorraum]]
- Führt zu: [[Norm]], [[Orthogonalität]], [[Orthonormalbasis]]
- In Sisyphus: —

---
title: "Norm"
aliases: ["norm", "euklidische Norm", "Länge eines Vektors", "Euclidean norm"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, MAFI_VL23_skalarprodukte.pdf"
sisyphus: ""
requires: ["[[Skalarprodukt]]", "[[Betrag]]"]
leads_to: ["[[Orthogonalität]]", "[[Orthonormalbasis]]", "[[Projektion]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, MAFI_VL23_skalarprodukte.pdf (in WS26 noch nicht gehalten)

# Norm

**In einem Satz.** Die Norm eines Vektors ist seine Länge.

## Lesen & Schreiben

- Liest man: „Norm von $\mathbf{v}$“, „Länge von $\mathbf{v}$“, „$\lVert \mathbf{v}\rVert$“
- Symbole: $\lVert \mathbf{v}\rVert$ · $\lVert \mathbf{v}\rVert_2$ · $d(\mathbf{v},\mathbf{w}) = \lVert \mathbf{w}-\mathbf{v}\rVert$
- Englisch: norm, length · Nicht verwechseln mit: [[Betrag]] — der Betrag ist die Norm einer reellen Zahl, die Norm verallgemeinert ihn auf Vektoren
- Das Ergebnis ist eine nichtnegative reelle Zahl

## Definition

> [!abstract] Norm — Def 8.3
> Sei $V$ ein euklidischer Vektorraum. Die Norm eines Vektors $\mathbf{v} \in V$ ist
> $$
> \lVert \mathbf{v}\rVert := \sqrt{\langle \mathbf{v},\mathbf{v}\rangle}.
> $$
> Nach Satz 8.6 gilt:
> - **(i) Positivität:** $\lVert \mathbf{v}\rVert \ge 0$
> - **(ii) Definitheit:** $\lVert \mathbf{v}\rVert = 0 \iff \mathbf{v} = \mathbf{0}$
> - **(iii) Homogenität:** $\lVert \lambda\mathbf{v}\rVert = \lvert \lambda\rvert\,\lVert \mathbf{v}\rVert$
> - **(iv) Dreiecksungleichung:** $\lVert \mathbf{v}+\mathbf{w}\rVert \le \lVert \mathbf{v}\rVert + \lVert \mathbf{w}\rVert$
>
> Die Wurzel ist wohldefiniert, weil $\langle \mathbf{v},\mathbf{v}\rangle \ge 0$ nach (S3) gilt.

> [!info] Strecke und Abstand
> Die Länge der Strecke von $\mathbf{a}$ nach $\mathbf{b}$ ist $\lVert \mathbf{b}-\mathbf{a}\rVert$ (Def 8.7). Damit wird der Abstand in jedem euklidischen Vektorraum definiert, auch ohne räumliche Anschauung.

## Bild

Die Norm ist der Abstand eines Pfeils vom Ursprung. Im $\mathbb{R}^2$ ist das der Satz des Pythagoras: Die Komponenten $v_1$ und $v_2$ sind die Katheten, $\lVert \mathbf{v}\rVert$ ist die Hypotenuse. Der Abstand zweier Vektoren ist die Norm ihrer Differenz — Länge ist also nur ein Sonderfall von Abstand.

## Beispiele

> [!example] Pythagoras
> $\lVert(3,4)\rVert = \sqrt{3^2+4^2} = \sqrt{25} = 5$. Im $\mathbb{R}^3$ ist $\lVert(3,0,4)\rVert$ ebenfalls $5$.

> [!example] Normieren
> $\mathbf{v} = (1,1,1)$ hat $\lVert \mathbf{v}\rVert = \sqrt{3}$. Der Vektor $\frac{1}{\sqrt{3}}(1,1,1)$ hat dann Länge 1.

> [!example] Abstand als Streckenlänge
> Der Abstand zwischen $(1,2)$ und $(4,6)$ ist $\lVert(4,6)-(1,2)\rVert = \lVert(3,4)\rVert = 5$.

> [!failure] Keine Norm
> $\lVert(3,4)\rVert = 3+4 = 7$ ist falsch. Die Summe der Beträge der Komponenten ist die $1$-Norm, nicht die euklidische Norm. Diese entsteht aus der Wurzel der Quadratsumme.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Einheitsvektor bilden: $\mathbf{u} = \frac{\mathbf{v}}{\lVert \mathbf{v}\rVert}$ für $\mathbf{v} \neq \mathbf{0}$.
- **Falle:** Die Wurzel vergessen. $\lVert \mathbf{v}\rVert^2 = \langle \mathbf{v},\mathbf{v}\rangle$, aber $\lVert \mathbf{v}\rVert \neq \langle \mathbf{v},\mathbf{v}\rangle$ außer bei Norm $0$ oder $1$.
- **Falle:** $\lVert \mathbf{v}+\mathbf{w}\rVert = \lVert \mathbf{v}\rVert + \lVert \mathbf{w}\rVert$ gilt nur, wenn die Vektoren in dieselbe Richtung zeigen, also $\mathbf{w} = \lambda\mathbf{v}$ mit $\lambda \ge 0$.
- **Falle:** Die Norm ist ein Skalar. $\lVert \mathbf{v}\rVert$ ist keine Komponente und kein Vektor.

## Selbsttest

> [!question]- Warum ist $\lVert \mathbf{v}\rVert = 0$ nur für $\mathbf{v} = \mathbf{0}$ möglich?
> Die Summe der Quadrate ist genau dann null, wenn jeder Summand null ist. Alle Komponenten verschwinden also.

> [!question]- Gilt $\lVert 2\mathbf{v}\rVert = 2\lVert \mathbf{v}\rVert$?
> Ja, das ist die Homogenität mit $\lambda = 2$. Allgemein gilt $\lVert \lambda\mathbf{v}\rVert = \lvert \lambda\rvert\,\lVert \mathbf{v}\rVert$, also auch für negative $\lambda$.

> [!question]- Was besagt Cauchy-Schwarz anschaulich?
> Das Skalarprodukt zweier Vektoren ist betragsmäßig nie größer als das Produkt ihrer Längen (Satz 8.4). Gleichheit gilt genau bei linearer Abhängigkeit.

## Verknüpfungen

- Braucht: [[Skalarprodukt]], [[Betrag]]
- Führt zu: [[Orthogonalität]], [[Orthonormalbasis]], [[Projektion]]
- In Sisyphus: —

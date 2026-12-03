---
title: "Lineare Abbildung"
aliases: ["linear map", "lineare Funktion", "Vektorraumhomomorphismus", "Homomorphismus"]
tags: [math/linalg]
status: draft
source: "MafI1 VL10 (WS26/27)"
sisyphus: "ws26/MafI1/Vorlesungen/VL10_lineare-abbildungen.pdf"
requires: ["[[Vektorraum]]", "[[Abbildung]]"]
leads_to: ["[[Darstellungsmatrix]]", "[[Kern]]", "[[Bild]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL10 (WS26/27)

# Lineare Abbildung

**In einem Satz.** Eine lineare Abbildung ist eine Abbildung zwischen Vektorräumen, die Addition und Skalarmultiplikation erhält.

## Lesen & Schreiben

- Liest man: „$f$ ist linear“, „$f$ vertauscht mit Addition und Skalarmultiplikation“, „$f$ ist ein Homomorphismus“
- Symbole: $f \colon V \to W$ · $f(\mathbf{u}+\mathbf{v}) = f(\mathbf{u}) + f(\mathbf{v})$ · $f(\lambda\mathbf{v}) = \lambda f(\mathbf{v})$ · $\operatorname{Hom}(V,W)$ für alle linearen Abbildungen
- Englisch: linear map, linear transformation · Nicht verwechseln mit: [[Abbildung]] — linear ist eine Zusatzforderung, nicht jede Abbildung erfüllt sie

## Definition

> [!abstract] Lineare Abbildung — Def 4.1
> Seien $V$ und $W$ Vektorräume über demselben Körper $\mathbb{K}$. Eine Abbildung $f \colon V \to W$ heißt **linear** oder **Homomorphismus**, wenn für alle $\mathbf{u},\mathbf{v} \in V$ und alle $\lambda \in \mathbb{K}$ gilt:
> $$ f(\mathbf{u}+\mathbf{v}) = f(\mathbf{u}) + f(\mathbf{v}), \qquad f(\lambda\mathbf{v}) = \lambda f(\mathbf{v}). $$
>
> Bestandteile:
> - Beide Gleichungen zusammen sind äquivalent zu $f(\lambda\mathbf{u} + \mu\mathbf{v}) = \lambda f(\mathbf{u}) + \mu f(\mathbf{v})$.
> - Notwendig gilt $f(\mathbf{0}_V) = \mathbf{0}_W$ und $f(-\mathbf{v}) = -f(\mathbf{v})$ (Lemma 4.2).
> - Eine lineare Abbildung ist durch die Bilder einer Basis eindeutig festgelegt (Satz 4.16).
> - Die Menge $\operatorname{Hom}(V,W)$ aller linearen Abbildungen ist mit punktweiser Addition und Skalarmultiplikation selbst ein Vektorraum (Satz 4.6).
> - Für endlichdimensionale Räume hat jede lineare Abbildung nach Wahl von Basen die Form $\mathbf{v} \mapsto A\mathbf{v}$, siehe [[Darstellungsmatrix]].
> - $\ker f$ und $\operatorname{im} f$ sind Untervektorräume.

> [!abstract] Lemma 4.2 — Null und Minus (VL10, Folie 5)
> Sei $f\in\operatorname{Hom}(V,W)$. Dann gilt
> $$f(x-y)=f(x)-f(y)\quad\text{für alle }x,y\in V,\qquad f(0)=0.$$

## Bild

Eine lineare Abbildung ist ein verzerrender Projektor, der den Ursprung festhält: Geraden bleiben Geraden, Gitterlinien bleiben parallel und gleichabständig, nur Abstände und Winkel ändern sich. Quadrate werden zu Parallelogrammen, nie zu Kreisen oder Bögen. Deshalb genügt es, das Bild der Basisvektoren zu kennen — der Rest folgt aus den beiden Regeln.

## Beispiele

> [!example] Matrixabbildung
> $f \colon \mathbb{R}^2 \to \mathbb{R}^2$, $f(\mathbf{v}) = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}\mathbf{v}$. Dann ist $f(1,1)^{\mathsf{T}} = (2,1)^{\mathsf{T}}$; die erste Achse wird gestreckt, die zweite bleibt. Die Linearität folgt aus den Rechenregeln des Matrixprodukts.

> [!example] Ableitung
> Auf dem Raum der Polynome vom Grad $\le 2$ ist $D(p) = p'$ linear: $(p+q)' = p' + q'$ und $(\lambda p)' = \lambda p'$. Zum Beispiel $D(3x^2 + x) = 6x + 1$. Der Kern besteht aus den konstanten Polynomen.

> [!example] Projektion
> $f \colon \mathbb{R}^2 \to \mathbb{R}^2$, $f(x,y) = (x,0)$, ist linear. Es gilt $f(\mathbf{u}+\mathbf{v}) = f(\mathbf{u})+f(\mathbf{v})$, weil nur die erste Koordinate durchgereicht wird. Der Kern ist die $y$-Achse, das Bild die $x$-Achse.

> [!failure] Kein Beispiel
> $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = x+1$, ist nicht linear: $f(0) = 1 \neq 0$ und $f(1+2) = 4 \neq f(1)+f(2) = 5$. Die Verschiebung um $1$ ist affin, nicht linear. Ebenso scheitert $f(x) = x^2$ an $f(2) = 4 \neq 2f(1) = 2$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Linearität nachweisen — beide Regeln für beliebige Vektoren und Skalare zeigen, nicht an Beispielen testen.
- **Aufgabentyp:** Abbildung aus den Bildern der Basisvektoren konstruieren — die Bilder vorgeben, auf Linearkombinationen fortsetzen und auf Wohldefiniertheit achten.
- **Falle:** $f(\mathbf{0}) = \mathbf{0}$ ist nur eine notwendige Bedingung. Aus ihr folgt keine Linearität; $f(x) = x^2$ erfüllt sie und ist trotzdem nicht linear.
- **Falle:** „Linear“ aus der Schule meint den Graphen einer Geraden, also $x \mapsto mx+b$. Linear im Sinne der linearen Algebra ist nur $b = 0$.
- **Falle:** Definitions- und Zielraum gehören zur Abbildung. Dieselbe Vorschrift kann linear sein oder nicht, je nachdem, welchen Körper man zugrunde legt: Die komplexe Konjugation ist $\mathbb{R}$-linear, aber nicht $\mathbb{C}$-linear.
- **Falle:** Additivität allein genügt nicht. Es gibt additive, aber nicht $\mathbb{R}$-lineare Abbildungen; beide Regeln gehören zur Definition.

## Selbsttest

> [!question]- Warum folgt aus der Linearität $f(\mathbf{0}) = \mathbf{0}$?
> Es gilt $f(\mathbf{0}) = f(0\cdot\mathbf{0}) = 0\cdot f(\mathbf{0}) = \mathbf{0}$. Der zweite Schritt nutzt die Regel für Skalare, der dritte die Rechnung $0\lambda = 0$ im Zielraum.

> [!question]- Ist $f(x,y) = (x+y, 2x)$ linear?
> Ja. Für $\mathbf{u} = (x_1,y_1)$ und $\mathbf{v} = (x_2,y_2)$ ist $f(\mathbf{u}+\mathbf{v}) = (x_1+x_2+y_1+y_2, 2x_1+2x_2) = f(\mathbf{u})+f(\mathbf{v})$, und die Skalarregel folgt genauso komponentenweise. Die Matrix ist $\begin{pmatrix} 1 & 1 \\ 2 & 0 \end{pmatrix}$.

> [!question]- Reicht es, die Bilder der Basisvektoren zu kennen?
> Ja, weil jeder Vektor eine Linearkombination der Basis ist und die Linearität die Abbildung auf Linearkombinationen festlegt: $f(\sum \lambda_i \mathbf{b}_i) = \sum \lambda_i f(\mathbf{b}_i)$. Ohne Basis ist die Aussage für unendlichdimensionale Räume nur mit Zusatzbedingungen richtig.

## Verknüpfungen

- Braucht: [[Vektorraum]], [[Abbildung]]
- Führt zu: [[Darstellungsmatrix]], [[Kern]], [[Bild]]
- In Sisyphus: —

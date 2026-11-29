---
title: "Bild"
aliases: ["image", "Bildraum", "Wertemenge", "Bild einer linearen Abbildung"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, 10-lineare-abbildungen-deck.pdf"
sisyphus: ""
requires: ["[[Lineare Abbildung]]", "[[Untervektorraum]]"]
leads_to: ["[[Rang]]", "[[Surjektiv]]", "[[Rangsatz]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, 10-lineare-abbildungen-deck.pdf (in WS26 noch nicht gehalten)

# Bild

**In einem Satz.** Das Bild einer linearen Abbildung ist die Menge aller Werte, die tatsächlich angenommen werden.

## Lesen & Schreiben

- Liest man: „Bild von $f$“, „$\operatorname{im} f$“, „Wertebereich“, „Spaltenraum von $A$“
- Symbole: $\operatorname{im} f = \{f(\mathbf{v}) \mid \mathbf{v} \in V\}$ · $\operatorname{im} A = \{A\mathbf{x} \mid \mathbf{x} \in \mathbb{K}^n\}$
- Das Bild ist eine Teilmenge des **Zielraums** $W$, nicht des Definitionsraums
- Englisch: image, range · Nicht verwechseln mit: [[Bild und Urbild]] — dort geht es um Mengen unter einer beliebigen Abbildung, hier um den Wertebereich einer linearen

## Definition

> [!abstract] Bild — Def 4.7
> Sei $f \colon V \to W$ linear. Das **Bild** von $f$ ist
> $$ \operatorname{im} f = \{f(\mathbf{v}) \mid \mathbf{v} \in V\} \subseteq W. $$
>
> Bestandteile:
> - $\operatorname{im} f$ ist ein [[Untervektorraum]] von $W$ (Satz 4.8): Es enthält $\mathbf{0}_W$ und ist unter Addition und Skalarmultiplikation abgeschlossen.
> - Sind $\mathbf{b}_1,\dots,\mathbf{b}_n$ eine Basis von $V$, so ist $\operatorname{im} f = \operatorname{span}\{f(\mathbf{b}_1),\dots,f(\mathbf{b}_n)\}$.
> - $f$ ist genau dann surjektiv, wenn $\operatorname{im} f = W$ gilt (Satz 4.10).
> - Für $f(\mathbf{v}) = A\mathbf{v}$ ist $\operatorname{im} A$ der Spann der Spalten von $A$, also der Spaltenraum.

## Bild

Das Bild ist das, was am Ende tatsächlich herauskommt. Der Zielraum $W$ ist der Vorrat an möglichen Ergebnissen, das Bild die tatsächlich benutzte Teilmenge. Bei einer Projektion auf die $x$-Achse ist der Zielraum die ganze Ebene, das Bild nur eine Gerade — die $y$-Richtung wird nie erreicht. Surjektiv heißt: Der Vorrat wird vollständig ausgeschöpft.

## Beispiele

> [!example] Projektion
> $f \colon \mathbb{R}^2 \to \mathbb{R}^2$, $f(x,y) = (x,0)$. Dann ist $\operatorname{im} f = \{(x,0) \mid x \in \mathbb{R}\}$, also die $x$-Achse. Das Bild ist eindimensional, der Zielraum zweidimensional; $f$ ist nicht surjektiv.

> [!example] Spaltenraum
> $A = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$. Die zweite Spalte ist das Doppelte der ersten, also ist $\operatorname{im} A = \operatorname{span}\{(1,2)^{\mathsf{T}}\}$. Jeder Wert von $A\mathbf{x}$ liegt auf dieser Geraden.

> [!example] Ableitung
> Auf den Polynomen vom Grad $\le 2$ ist $\operatorname{im} D = \operatorname{span}\{1, x\}$, also die Menge aller Polynome vom Grad $\le 1$. Konstante Polynome entstehen als Ableitung von $x$, lineare als Ableitung von $x^2$; quadratische Terme treten nie als Bild auf.

> [!failure] Kein Beispiel
> Das Bild ist nicht der Zielraum. Für $f(x,y) = (x,0)$ ist $\operatorname{im} f$ die $x$-Achse, nicht $\mathbb{R}^2$; nur weil $W = \mathbb{R}^2$ heißt, wird nicht jeder Punkt erreicht. Surjektivität ist eine Eigenschaft der Abbildung, keine Selbstverständlichkeit des Ziels.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Bild berechnen — Bilder einer Basis bestimmen und deren Spann angeben; bei Matrizen die Spalten auf Unabhängigkeit prüfen.
- **Aufgabentyp:** Surjektivität entscheiden — $\operatorname{im} f = W$ nachweisen, etwa durch $\dim \operatorname{im} f = \dim W$.
- **Falle:** Das Bild liegt im Zielraum. Bei $f \colon \mathbb{R}^2 \to \mathbb{R}^3$ ist $\operatorname{im} f$ eine Teilmenge von $\mathbb{R}^3$, auch wenn die Vorschrift nur zwei Koordinaten verwendet.
- **Falle:** $\operatorname{im} f$ und $\ker f$ verwechseln. Das Bild sammelt die Ausgaben, der Kern die Eingaben, die zu $\mathbf{0}$ werden.
- **Falle:** Die Bilder der Basisvektoren erzeugen das Bild, sind aber nicht automatisch eine Basis. Erst nach Entfernen abhängiger Vektoren entsteht eine Basis.
- **Falle:** „Bild von $A$“ ist der Spaltenraum, nicht der Zeilenraum. Beide haben denselben Rang, sind aber verschiedene Unterräume, oft in verschiedenen Räumen.

## Selbsttest

> [!question]- Warum ist $\operatorname{im} f$ ein Unterraum von $W$?
> Wegen $f(\mathbf{0}) = \mathbf{0}$ liegt $\mathbf{0}$ im Bild. Sind $\mathbf{w}_1 = f(\mathbf{v}_1)$ und $\mathbf{w}_2 = f(\mathbf{v}_2)$, so ist $\mathbf{w}_1+\mathbf{w}_2 = f(\mathbf{v}_1+\mathbf{v}_2)$ und $\lambda\mathbf{w}_1 = f(\lambda\mathbf{v}_1)$ wieder im Bild.

> [!question]- Wie berechnet man das Bild einer Matrix?
> Man nimmt die Spalten der Matrix und bestimmt ihren Spann. Praktisch bringt man $A^{\mathsf{T}}$ auf Stufenform; die Nichtnullzeilen bilden eine Basis des Spaltenraums von $A$.

> [!question]- Warum sind $\operatorname{im} f$ und der Spann der Bilder einer Basis gleich?
> Jeder Vektor ist Linearkombination der Basis, also ist $f(\mathbf{v}) = \sum_i \lambda_i f(\mathbf{b}_i)$ im Spann. Umgekehrt liegt jedes $f(\mathbf{b}_i)$ im Bild, und mit diesen Vektoren auch jede Linearkombination. Beide Inklusionen ergeben die Gleichheit.

## Verknüpfungen

- Braucht: [[Lineare Abbildung]], [[Untervektorraum]]
- Führt zu: [[Rang]], [[Surjektiv]], [[Rangsatz]]
- In Sisyphus: —

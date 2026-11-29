---
title: "Rangsatz"
aliases: ["rank-nullity theorem", "Dimensionssatz", "Rang-Nullität-Satz"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, 10-lineare-abbildungen-deck.pdf"
sisyphus: ""
requires: ["[[Kern]]", "[[Bild]]", "[[Rang]]"]
leads_to: ["[[Isomorphismus]]", "[[Lösungsmenge]]", "[[Homogenes System]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, 10-lineare-abbildungen-deck.pdf (in WS26 noch nicht gehalten)

# Rangsatz

**In einem Satz.** Der Rangsatz besagt $\dim V = \dim \ker f + \dim \operatorname{im} f$.

## Lesen & Schreiben

- Liest man: „Dimensionsformel“, „Rang plus Nullität gleich Dimension“, „rank-nullity“
- Symbole: $\dim V = \dim \ker f + \dim \operatorname{im} f$ · für $A \in \mathbb{K}^{m \times n}$: $n = \dim \ker A + \operatorname{rg} A$
- Nullität ist $\dim \ker f$; der Satz verbindet sie mit dem Rang
- Englisch: rank-nullity theorem · Nicht verwechseln mit: [[Rang]] — der Rang ist eine Zahl, der Rangsatz eine Gleichung zwischen drei Zahlen

## Definition

> [!abstract] Rangsatz — Satz 4.21 (Dimensionsformel)
> Sei $f \colon V \to W$ linear und $V$ endlichdimensional. Dann gilt
> $$ \dim V = \dim \ker f + \dim \operatorname{im} f. $$
>
> Bestandteile:
> - Die Gleichung zählt Dimensionen im Definitionsraum: Was im Kern verschwindet, fehlt im Bild, und umgekehrt.
> - Für $f(\mathbf{v}) = A\mathbf{v}$ mit $A \in \mathbb{K}^{m \times n}$ lautet sie $n = \dim \ker A + \operatorname{rg} A$.
> - Beweisidee: Eine Basis des Kerns wird zu einer Basis von $V$ ergänzt; die Bilder der ergänzten Vektoren bilden eine Basis des Bildes.
> - Folgerung (Satz 4.22): Haben $V$ und $W$ dieselbe endliche Dimension, so ist $f$ genau dann surjektiv, wenn $f$ injektiv ist.

## Bild

Der Rangsatz ist eine Buchhaltung über Dimensionen: Jede Dimension des Definitionsraums landet entweder im Kern oder im Bild, keine geht verloren und keine wird doppelt gezählt. Deshalb lässt sich aus zweien der drei Zahlen die dritte berechnen. Bei quadratischen Matrizen folgt daraus die wichtigste Abkürzung der linearen Algebra: Ist $\dim V = \dim W$, so genügt Injektivität für Bijektivität — der Rang muss dann beide Räume füllen.

## Beispiele

> [!example] Projektion
> $f \colon \mathbb{R}^2 \to \mathbb{R}^2$, $f(x,y) = (x,0)$. Es ist $\dim \ker f = 1$ (die $y$-Achse) und $\dim \operatorname{im} f = 1$ (die $x$-Achse). Also $2 = 1 + 1$.

> [!example] Matrix mit zwei Zeilen
> $A = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix} \in \mathbb{R}^{2 \times 3}$. Nach dem Gauß-Verfahren ist $\operatorname{rg} A = 2$, also $\dim \ker A = 3 - 2 = 1$. Tatsächlich ist $\ker A = \operatorname{span}\{(-1,-1,1)^{\mathsf{T}}\}$.

> [!example] Quadratisch, aber nicht invertierbar
> $A = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$ hat $\operatorname{rg} A = 1$ und $\dim \ker A = 1$. Die Gleichung $2 = 1 + 1$ zeigt: Der eine verlorene Freiheitsgrad sitzt im Kern, das Bild ist nur eine Gerade. Weil $\operatorname{rg} A < 2$, ist $A$ nicht invertierbar.

> [!failure] Kein Beispiel
> $\dim W = \dim \ker f + \dim \operatorname{im} f$ gilt nicht. Für $f \colon \mathbb{R}^2 \to \mathbb{R}^3$, $f(x,y) = (x,y,0)$, ist $\dim W = 3$, aber $\dim \ker f = 0$ und $\dim \operatorname{im} f = 2$. Die Bilanz bezieht sich auf den Definitionsraum, nicht auf den Zielraum.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Kerndimension aus dem Rang berechnen — $n - \operatorname{rg} A$; bei einer $m \times n$-Matrix ist $n$ die Spaltenzahl.
- **Aufgabentyp:** Surjektivität oder Injektivität entscheiden — Rang mit $\dim V$ beziehungsweise $\dim W$ vergleichen.
- **Falle:** Die falsche Dimension einsetzen. Rechts steht $\dim V$, die Dimension des Definitionsraums; $\dim W$ ist nur bei quadratischen Abbildungen gleich groß.
- **Falle:** Der Satz setzt Endlichkeit voraus. Für unendlichdimensionale Räume ist die Gleichung im Sinne Kardinalzahlen zu lesen und nicht als Rechnung mit endlichen Zahlen.
- **Falle:** Aus $\dim \ker f = 0$ allein auf Bijektivität schließen. Das liefert nur Injektivität; für die Surjektivität muss der Rang $\dim W$ erreichen.
- **Falle:** $\dim \ker A$ ist die Anzahl der freien Variablen im homogenen System, nicht die Anzahl der Gleichungen.

## Selbsttest

> [!question]- Wie groß ist der Kern einer $4 \times 6$-Matrix mit Rang 4?
> $\dim \ker A = 6 - 4 = 2$. Die Bilanz zählt die sechs Spalten; zwei Freiheitsgrade bleiben im Kern, das Bild füllt den ganzen $\mathbb{R}^4$.

> [!question]- Warum folgt bei $\dim V = \dim W$ aus Injektivität die Bijektivität?
> Aus $\ker f = \{\mathbf{0}\}$ folgt $\operatorname{rg} f = \dim V$. Mit $\dim V = \dim W$ ist $\operatorname{rg} f = \dim W$, also ist das Bild der ganze Zielraum und $f$ surjektiv.

> [!question]- Kann eine lineare Abbildung $\mathbb{R}^3 \to \mathbb{R}^3$ Rang 2 und Kern $\{\mathbf{0}\}$ haben?
> Nein. Der Rangsatz verlangt $3 = 0 + 2$, was falsch ist. Bei Rang 2 muss der Kern die Dimension 1 haben.

## Verknüpfungen

- Braucht: [[Kern]], [[Bild]], [[Rang]]
- Führt zu: [[Isomorphismus]], [[Lösungsmenge]], [[Homogenes System]]
- In Sisyphus: —

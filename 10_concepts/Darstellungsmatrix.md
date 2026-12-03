---
title: "Darstellungsmatrix"
aliases: ["representation matrix", "Abbildungsmatrix", "Matrix einer linearen Abbildung"]
tags: [math/linalg]
status: draft
source: "MafI1 VL11a (WS26/27), Def 4.32 / VL12, Satz 5.8"
sisyphus: "ws26/MafI1/Vorlesungen/VL11a_matrizen.pdf"
requires: ["[[Lineare Abbildung]]", "[[Basis]]", "[[Koordinaten bezüglich einer Basis]]"]
leads_to: ["[[Basiswechsel]]", "[[Matrizenmultiplikation]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL11a (WS26/27), Def 4.32

# Darstellungsmatrix

**In einem Satz.** Die Darstellungsmatrix einer linearen Abbildung enthält die Bilder der Basisvektoren als Spalten.

## Lesen & Schreiben

- Liest man: „die Matrix von $f$ bezüglich $B$ und $C$“, „$M$ von $B$ nach $C$“
- Symbole: $M_B^C(f) \in \mathbb{K}^{m \times n}$ · Spalten sind $[f(\mathbf{b}_j)]_C$ · $[f(\mathbf{v})]_C = M_B^C(f)\,[\mathbf{v}]_B$
- $B$ ist die Basis des Definitionsraums, $C$ die des Zielraums; die Indizes stehen für genau diese Reihenfolge
- Englisch: representation matrix · Nicht verwechseln mit: [[Basiswechsel]] — dort wird dieselbe Abbildung in anderen Basen beschrieben, hier wird eine Abbildung überhaupt erst in Matrizen übersetzt

## Definition

> [!abstract] Darstellungsmatrix — Def 4.32
> Sei $f \colon V \to W$ linear, $B = (\mathbf{b}_1,\dots,\mathbf{b}_n)$ eine Basis von $V$ und $C = (\mathbf{c}_1,\dots,\mathbf{c}_m)$ eine Basis von $W$. Die **Darstellungsmatrix** $M_B^C(f) \in \mathbb{K}^{m \times n}$ hat als $j$-te Spalte den Koordinatenvektor von $f(\mathbf{b}_j)$ bezüglich $C$:
> $$ M_B^C(f) = \begin{pmatrix} \big[ f(\mathbf{b}_1) \big]_C & \cdots & \big[ f(\mathbf{b}_n) \big]_C \end{pmatrix}. $$
>
> Bestandteile:
> - Die $j$-te Spalte beantwortet: Wohin geht der $j$-te Basisvektor, ausgedrückt in der Zielbasis?
> - Für jedes $\mathbf{v} \in V$ gilt $[f(\mathbf{v})]_C = M_B^C(f)\,[\mathbf{v}]_B$.
> - Das kommutative Diagramm $\Phi_C \circ f = M_B^C(f) \circ \Phi_B$ benutzt den kanonischen Basisisomorphismus $\Phi_B \colon V \to \mathbb{K}^n$ (Def 4.31).
> - Bei $V = \mathbb{K}^n$, $W = \mathbb{K}^m$ und den Standardbasen ist $M_B^C(f)$ genau die Matrix aus $f(\mathbf{v}) = A\mathbf{v}$.
> - Für die Komposition gilt $M_B^D(g \circ f) = M_C^D(g)\, M_B^C(f)$ (Satz 5.8).

## Bild

Die Darstellungsmatrix ist ein Übersetzungsbüro. Der Vektor lebt in $V$, seine Koordinaten in $\mathbb{K}^n$; das Ergebnis lebt in $W$, seine Koordinaten in $\mathbb{K}^m$. Die Matrix nimmt Koordinaten entgegen und gibt Koordinaten zurück — sie kennt nur Zahlen. Wer Basis und Koordinaten verwechselt, übersetzt aus der falschen Sprache.

## Beispiele

> [!example] Standardbasen
> $f \colon \mathbb{R}^2 \to \mathbb{R}^2$, $f(x,y) = (x+y,\, 2y)$. Mit den Standardbasen ist $M = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$: Die erste Spalte ist $f(1,0) = (1,0)$, die zweite $f(0,1) = (1,2)$.

> [!example] Andere Basis im Definitionsraum
> Für $f(x,y) = (x+y,\,y)$ sei $B = (\mathbf{b}_1,\mathbf{b}_2)$ mit $\mathbf{b}_1 = (1,1)$, $\mathbf{b}_2 = (1,0)$ und $C$ die Standardbasis. Dann ist $f(\mathbf{b}_1) = (2,1)$ und $f(\mathbf{b}_2) = (1,0)$, also $M_B^C(f) = \begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix}$. Für $\mathbf{v} = (2,1) = \mathbf{b}_1 + \mathbf{b}_2$ ist $[\mathbf{v}]_B = (1,1)^{\mathsf{T}}$ und $M_B^C(f)[\mathbf{v}]_B = (3,1)^{\mathsf{T}} = [f(\mathbf{v})]_C$.

> [!example] Ableitung
> Auf dem Raum der Polynome vom Grad $\le 2$ mit Basis $(1,x,x^2)$ ist $D(1) = 0$, $D(x) = 1$, $D(x^2) = 2x$. Also ist $M_{(1,x,x^2)}^{(1,x,x^2)}(D) = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{pmatrix}$.

> [!failure] Kein Beispiel
> Eine Darstellungsmatrix ohne Angabe der Basen gibt es nicht. Zu $f(x,y) = (x+y,y)$ gehören je nach Basis verschiedene Matrizen, etwa $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ und $\begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix}$. Wer nur „die Matrix von $f$“ sagt, hat die Hälfte der Information weggelassen.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Matrix aufstellen — jeden Basisvektor abbilden, das Bild in der Zielbasis darstellen, die Koordinaten als Spalte eintragen.
- **Aufgabentyp:** Matrix anwenden — zuerst $[\mathbf{v}]_B$ berechnen, dann multiplizieren, das Ergebnis als Koordinaten in $C$ lesen.
- **Falle:** Die Spalten sind keine Vektoren aus $W$, sondern Koordinatentupel in $\mathbb{K}^m$. Ein Eintrag ist ein Skalar, kein Pfeil.
- **Falle:** Reihenfolge der Basen. $M_B^C(f)$ ist nicht $M_C^B(f)$; die Rollen von Definitions- und Zielraum lassen sich nicht tauschen.
- **Falle:** $M[\mathbf{v}]_B$ ist definiert, $M\mathbf{v}$ mit dem Vektor selbst meist nicht — der Vektor lebt in $V$, nicht in $\mathbb{K}^n$.
- **Falle:** Bei Komposition von rechts nach links multiplizieren: Erst $f$, dann $g$, also $M(g)M(f)$.

## Selbsttest

> [!question]- Welche Dimension hat $M_B^C(f)$ für $\dim V = 3$ und $\dim W = 2$?
> $2 \times 3$: zwei Zeilen für die Zielbasis $C$, drei Spalten für die drei Basisvektoren von $B$. Die Anzahl der Spalten ist $\dim V$, die der Zeilen $\dim W$.

> [!question]- Warum ist die Darstellungsmatrix bei Standardbasen genau $A$?
> Für $f(\mathbf{v}) = A\mathbf{v}$ ist $f(\mathbf{e}_j)$ die $j$-te Spalte von $A$. Diese Spalte ist bereits der Koordinatenvektor bezüglich der Standardbasis, also steht sie unverändert in der Darstellungsmatrix.

> [!question]- Wie ändert sich $M_B^C(f)$, wenn im Zielraum die Basis gewechselt wird?
> Die Spalten werden mit der Basiswechselmatrix umgerechnet: $M_B^{C'}(f) = S_C^{C'} M_B^C(f)$, wobei $S_C^{C'}$ die Koordinaten von $C$ nach $C'$ übersetzt. Die Abbildung bleibt dieselbe, nur ihre Beschreibung ändert sich.

## Verknüpfungen

- Braucht: [[Lineare Abbildung]], [[Basis]], [[Koordinaten bezüglich einer Basis]]
- Führt zu: [[Basiswechsel]], [[Matrizenmultiplikation]]
- In Sisyphus: —

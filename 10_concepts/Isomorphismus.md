---
title: "Isomorphismus"
aliases: ["isomorphism", "Vektorraumisomorphismus", "isomorphe Räume"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, 10-lineare-abbildungen-deck.pdf"
sisyphus: ""
requires: ["[[Lineare Abbildung]]", "[[Bijektiv]]"]
leads_to: ["[[Darstellungsmatrix]]", "[[Dimension]]", "[[Basiswechsel]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, 10-lineare-abbildungen-deck.pdf (in WS26 noch nicht gehalten)

# Isomorphismus

**In einem Satz.** Ein Isomorphismus ist eine bijektive lineare Abbildung.

## Lesen & Schreiben

- Liest man: „$f$ ist ein Isomorphismus“, „$V$ ist isomorph zu $W$“, „$V$ und $W$ sind strukturell gleich“
- Symbole: $f \colon V \to W$ bijektiv und linear · $V \cong W$ · Umkehrung $f^{-1} \colon W \to V$
- Vokabeln (Def 4.11): Monomorphismus = injektiv, Epimorphismus = surjektiv, Isomorphismus = bijektiv, Endomorphismus = $V = W$, Automorphismus = bijektiv mit $V = W$
- Englisch: isomorphism · Nicht verwechseln mit: [[Bijektiv]] — Bijektivität allein genügt nicht, die Linearität kommt hinzu

## Definition

> [!abstract] Isomorphismus — Def 4.11 und Def 4.14
> Sei $f \colon V \to W$ linear. $f$ heißt **Isomorphismus**, wenn $f$ bijektiv ist. Gibt es einen solchen Isomorphismus, heißen $V$ und $W$ **isomorph**, geschrieben $V \cong W$.
>
> Bestandteile:
> - Bijektiv heißt injektiv und surjektiv; jedes $\mathbf{w} \in W$ hat genau ein Urbild.
> - Die Umkehrabbildung $f^{-1} \colon W \to V$ ist dann automatisch linear (Satz 4.13).
> - Die Verkettung zweier Isomorphismen ist wieder ein Isomorphismus (Satz 4.12).
> - $f$ ist genau dann ein Isomorphismus, wenn das Bild einer Basis von $V$ eine Basis von $W$ ist (Satz 4.16).
> - Über demselben Körper gilt für endlichdimensionale Räume $V \cong W \iff \dim V = \dim W$ (Satz 4.18); insbesondere ist jeder $n$-dimensionale Raum über $\mathbb{K}$ isomorph zu $\mathbb{K}^n$ (Satz 4.17).

## Bild

Ein Isomorphismus ist eine Umbenennung, die die Struktur mitnimmt: Addition und Skalarmultiplikation bleiben an denselben Stellen, nur die Namen der Elemente ändern sich. Deshalb darf man einen abstrakten Vektorraum mit seinen Koordinaten in $\mathbb{K}^n$ verwechseln, ohne etwas zu verlieren. Der Preis ist die Wahl einer Basis — der Isomorphismus hängt von ihr ab, die Dimension nicht.

## Beispiele

> [!example] Ebene und komplexe Zahlen
> $f \colon \mathbb{R}^2 \to \mathbb{C}$, $f(x,y) = x + iy$, ist $\mathbb{R}$-linear und bijektiv, mit Umkehrung $a + bi \mapsto (a,b)$. Also sind $\mathbb{R}^2$ und $\mathbb{C}$ als $\mathbb{R}$-Vektorräume isomorph, beide haben Dimension 2.

> [!example] Koordinaten
> Sei $V$ endlichdimensional mit Basis $B$. Die Abbildung $\Phi_B \colon V \to \mathbb{K}^n$, $\mathbf{v} \mapsto [\mathbf{v}]_B$, ist linear und bijektiv: Jeder Vektor hat eindeutige Koordinaten, und jede Koordinatenliste gehört zu genau einem Vektor. Das ist der kanonische Basisisomorphismus.

> [!example] Polynome
> Der Raum der Polynome vom Grad $\le 2$ ist isomorph zu $\mathbb{R}^3$ vermöge $a + bx + cx^2 \mapsto (a,b,c)$. Addition und Skalarmultiplikation entsprechen der komponentenweisen Rechnung; eine Basis aus drei Polynomen wird zu einer Basis aus drei Tupeln.

> [!failure] Kein Beispiel
> $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = x^3$, ist bijektiv, aber nicht linear: $f(1+1) = 8 \neq f(1)+f(1) = 2$. Bijektivität allein macht keinen Isomorphismus; ohne Linearität bleiben Geraden nicht Geraden.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Isomorphie nachweisen — eine lineare Abbildung angeben und Bijektivität zeigen, oder bei endlicher Dimension nur die Dimensionen vergleichen.
- **Aufgabentyp:** Umkehrung bestimmen — $f^{-1}$ ausrechnen und prüfen, ob sie linear ist; bei Isomorphismen ist das automatisch der Fall.
- **Falle:** „isomorph“ heißt nicht „gleich“. $V \cong W$ sagt, dass eine strukturerhaltende Bijektion existiert, nicht dass die Elemente dieselben sind.
- **Falle:** Die Dimension entscheidet nur über demselben Körper. $\mathbb{R}$ und $\mathbb{C}$ sind als $\mathbb{R}$-Vektorräume nicht isomorph, weil ihre Dimensionen 1 und 2 sind; als $\mathbb{C}$-Vektorräume ist $\mathbb{C}$ eindimensional, aber $\mathbb{R}$ ist gar keiner.
- **Falle:** $\mathbb{R}^2$ und $\mathbb{C}$ sind als $\mathbb{R}$-Vektorräume isomorph, aber $\mathbb{C}$ trägt zusätzlich eine Multiplikation. Isomorphie von Vektorräumen erhält nur die Vektorraumstruktur, nicht jede Zusatzstruktur.
- **Falle:** Aus $V \cong W$ folgt nicht, dass eine konkrete Abbildung ein Isomorphismus ist. Die Schreibweise behauptet nur die Existenz einer geeigneten Abbildung.

## Selbsttest

> [!question]- Ist $f(x,y) = (x+y,\, x-y)$ ein Isomorphismus?
> Ja. Die Matrix $\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ hat Determinante $-2 \neq 0$, also ist $f$ bijektiv und linear. Die Umkehrung ist $f^{-1}(u,v) = \big((u+v)/2,\, (u-v)/2\big)$.

> [!question]- Warum ist die Umkehrabbildung eines Isomorphismus linear?
> Seien $\mathbf{w}_1,\mathbf{w}_2 \in W$ mit Urbildern $\mathbf{v}_1,\mathbf{v}_2$. Dann ist $f(\mathbf{v}_1+\mathbf{v}_2) = \mathbf{w}_1+\mathbf{w}_2$, also $f^{-1}(\mathbf{w}_1+\mathbf{w}_2) = \mathbf{v}_1+\mathbf{v}_2 = f^{-1}(\mathbf{w}_1)+f^{-1}(\mathbf{w}_2)$. Die Skalarregel folgt genauso.

> [!question]- Sind alle zweidimensionalen $\mathbb{R}$-Vektorräume isomorph?
> Ja, nach Satz 4.17. Jeder hat eine Basis aus zwei Vektoren und ist damit isomorph zu $\mathbb{R}^2$. Der Isomorphismus ist die Koordinatenabbildung bezüglich dieser Basis.

## Verknüpfungen

- Braucht: [[Lineare Abbildung]], [[Bijektiv]]
- Führt zu: [[Darstellungsmatrix]], [[Dimension]], [[Basiswechsel]]
- In Sisyphus: —

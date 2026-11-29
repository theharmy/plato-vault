---
title: "Gram-Schmidt"
aliases: ["Gram-Schmidt process", "Gram-Schmidt-Verfahren", "Erhard Schmidtsches Orthonormalisierungsverfahren"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, MAFI_VL24_Orthogonale_Vektoren.pdf"
sisyphus: ""
requires: ["[[Orthonormalbasis]]", "[[Projektion]]", "[[Lineare Unabhängigkeit]]"]
leads_to: ["[[Orthogonale Matrix]]", "[[Projektion]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, MAFI_VL24_Orthogonale_Vektoren.pdf (in WS26 noch nicht gehalten)

# Gram-Schmidt

**In einem Satz.** Gram-Schmidt erzeugt aus einer Basis schrittweise eine Orthonormalbasis.

## Lesen & Schreiben

- Liest man: „Erhard Schmidtsches Orthonormalisierungsverfahren“, „Gram-Schmidt-Verfahren“, „schrittweise orthogonalisieren“
- Symbole: $\mathbf{w}_i$ (orthogonaler Zwischenvektor) · $\mathbf{e}_i = \frac{\mathbf{w}_i}{\lVert \mathbf{w}_i\rVert}$ · $\langle \mathbf{v}_i,\mathbf{e}_j\rangle$
- Englisch: Gram-Schmidt process · Nicht verwechseln mit: [[Projektion]] — die Projektion ist der Baustein, Gram-Schmidt die Iteration
- Das Verfahren verändert den Spann nicht

## Definition

> [!abstract] Gram-Schmidt — Satz 8.17
> Sei $(\mathbf{v}_1,\dots,\mathbf{v}_k)$ ein linear unabhängiges Tupel in einem euklidischen Vektorraum $V$. Setze rekursiv für $i = 1,\dots,k$
> $$
> \mathbf{w}_i := \mathbf{v}_i - \sum_{j=1}^{i-1}\langle \mathbf{v}_i,\mathbf{e}_j\rangle\,\mathbf{e}_j, \qquad \mathbf{e}_i := \frac{\mathbf{w}_i}{\lVert \mathbf{w}_i\rVert}.
> $$
> Bestandteile:
> - Für $i=1$ ist die Summe leer, also $\mathbf{w}_1 = \mathbf{v}_1$.
> - $\mathbf{w}_i$ ist $\mathbf{v}_i$ minus seine Projektion auf den bereits aufgespannten Raum $\operatorname{span}(\mathbf{e}_1,\dots,\mathbf{e}_{i-1})$.
> - $\mathbf{w}_i \perp \mathbf{e}_j$ für alle $j < i$, also ist $\mathbf{w}_i$ orthogonal zu allen früheren Richtungen.
> - Es gilt $\operatorname{span}(\mathbf{e}_1,\dots,\mathbf{e}_i) = \operatorname{span}(\mathbf{v}_1,\dots,\mathbf{v}_i)$ für jedes $i$.
> - Ist $(\mathbf{v}_1,\dots,\mathbf{v}_n)$ eine Basis von $V$, so ist $(\mathbf{e}_1,\dots,\mathbf{e}_n)$ eine ONB von $V$.

## Bild

Man baut die neue Richtung aus dem nächsten Basisvektor, indem man alles abzieht, was schon in den früheren Richtungen steckt. Übrig bleibt der senkrechte Rest. Anschließend wird dieser Rest auf Länge 1 gestreckt. Nach $n$ Schritten steht ein rechtwinkliges, normiertes Gerüst für denselben Raum.

## Beispiele

> [!example] $\mathbb{R}^3$
> $\mathbf{v}_1 = (1,1,0)$, $\mathbf{v}_2 = (1,2,0)$. Dann $\mathbf{e}_1 = \frac{1}{\sqrt{2}}(1,1,0)$ und
> $$
> \mathbf{w}_2 = (1,2,0) - \frac{3}{\sqrt{2}}\cdot\frac{1}{\sqrt{2}}(1,1,0) = \left(-\tfrac{1}{2},\tfrac{1}{2},0\right),
> $$
> also $\mathbf{e}_2 = \frac{1}{\sqrt{2}}(-1,1,0)$.

> [!example] Bereits orthogonale Basis
> Für $\mathbf{v}_1 = (2,0)$, $\mathbf{v}_2 = (0,3)$ ist nichts zu subtrahieren: $\mathbf{w}_1 = (2,0)$, $\mathbf{w}_2 = (0,3)$. Normieren liefert $\mathbf{e}_1 = (1,0)$, $\mathbf{e}_2 = (0,1)$.

> [!failure] Falsche Subtraktion
> Nur $\langle \mathbf{v}_i,\mathbf{e}_1\rangle\mathbf{e}_1$ abzuziehen genügt nicht. Der neue Vektor muss die Projektion auf **alle** bereits konstruierten Richtungen verlieren, sonst bleibt er zu $\mathbf{e}_2,\dots,\mathbf{e}_{i-1}$ nicht orthogonal.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Aus drei gegebenen Vektoren eine ONB bauen — die Formel der Reihe nach anwenden und jeden Schritt normieren.
- **Falle:** Erst normieren und dann subtrahieren ist erlaubt, aber unübersichtlich. Wer die Reihenfolge vertauscht und den Nenner vergisst, verliert die Orthogonalität.
- **Falle:** Bei linear abhängigen Eingaben wird irgendwann $\mathbf{w}_i = \mathbf{0}$, und die Division durch $\lVert \mathbf{w}_i\rVert$ scheitert. Gram-Schmidt setzt lineare Unabhängigkeit voraus.
- **Falle:** Das Ergebnis hängt von der Reihenfolge der Basisvektoren ab; jede Reihenfolge liefert eine ONB, aber eine andere.

## Selbsttest

> [!question]- Warum ist $\mathbf{w}_2$ orthogonal zu $\mathbf{e}_1$?
> Es gilt $\langle \mathbf{w}_2,\mathbf{e}_1\rangle = \langle \mathbf{v}_2,\mathbf{e}_1\rangle - \langle \mathbf{v}_2,\mathbf{e}_1\rangle\langle \mathbf{e}_1,\mathbf{e}_1\rangle = 0$, weil $\lVert \mathbf{e}_1\rVert = 1$.

> [!question]- Was passiert, wenn die Eingabevektoren linear abhängig sind?
> Dann liegt $\mathbf{v}_i$ im Spann der früheren Vektoren, also wird $\mathbf{w}_i = \mathbf{0}$. Die Normierung ist nicht definiert.

> [!question]- Bleibt der aufgespannte Raum in jedem Schritt gleich?
> Ja. Jeder Schritt ersetzt $\mathbf{v}_i$ durch $\mathbf{v}_i$ plus eine Linearkombination früherer Vektoren; das ändert den Spann nicht.

## Verknüpfungen

- Braucht: [[Orthonormalbasis]], [[Projektion]], [[Lineare Unabhängigkeit]]
- Führt zu: [[Orthogonale Matrix]], [[Projektion]]
- In Sisyphus: —

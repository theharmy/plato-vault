---
title: "Austauschsatz"
aliases: ["Steinitz exchange lemma", "Austauschlemma", "Basisergänzungssatz"]
tags: [math/linalg]
status: draft
source: "MafI1 VL09 (WS26/27)"
sisyphus: "ws26/MafI1/Vorlesungen/VL09_der-dimensionsbegriff.pdf"
requires: ["[[Erzeugendensystem]]", "[[Lineare Unabhängigkeit]]", "[[Basis]]"]
leads_to: ["[[Dimension]]", "[[Basis]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL09 (WS26/27)

# Austauschsatz

**In einem Satz.** Der Austauschsatz besagt, dass man Vektoren eines Erzeugendensystems gegen linear unabhängige Vektoren austauschen kann, ohne die Erzeugendeneigenschaft zu verlieren.

## Lesen & Schreiben

- Liest man: „Austauschsatz“, „Austauschlemma“, „Basisergänzungssatz“, „Steinitz exchange lemma“
- Die Vorlesung nennt Satz 3.10 **Austauschlemma**; einen Satz namens „Austauschsatz“ gibt es im Deck nicht.
- Symbole: $B=(\mathbf{b}_1,\dots,\mathbf{b}_n)$ · $C=(\mathbf{c}_1,\dots,\mathbf{c}_m)$ · $k\le m$
- Englisch: Steinitz exchange lemma · Synonym: Austauschlemma (Satz 3.10); verwandt: Basisergänzungssatz (Satz 3.9)
- Nicht verwechseln mit: [[Basiswechsel]] — dort tauscht man eine ganze Basis gegen eine andere, hier einzelne Vektoren

## Definition

> [!abstract] Austauschlemma — Satz 3.10
> Seien $B=(\mathbf{b}_1,\dots,\mathbf{b}_n)$ und $C=(\mathbf{c}_1,\dots,\mathbf{c}_m)$ Basen eines Vektorraums $V$ über $\mathbb{K}$. Zu jedem $\mathbf{b}_i$ gibt es ein $\mathbf{c}_j$, sodass
> $$
> (\mathbf{b}_1,\dots,\mathbf{b}_{i-1},\mathbf{c}_j,\mathbf{b}_{i+1},\dots,\mathbf{b}_n)
> $$
> wieder eine Basis von $V$ ist.
>
> Verwandte Aussagen:
> - **Basisergänzungssatz (Satz 3.9):** Sei $(\mathbf{v}_1,\dots,\mathbf{v}_r)$ linear unabhängig und $L(\mathbf{v}_1,\dots,\mathbf{v}_r,\mathbf{w}_1,\dots,\mathbf{w}_s)=V$. Dann lässt es sich durch eventuelle Hinzunahme geeigneter Vektoren aus $(\mathbf{w}_1,\dots,\mathbf{w}_s)$ zu einer Basis von $V$ ergänzen.
> - **Allgemeine Form (Ergänzung):** Ist $M=\{\mathbf{w}_1,\dots,\mathbf{w}_m\}$ ein Erzeugendensystem und sind $\mathbf{v}_1,\dots,\mathbf{v}_k$ linear unabhängig, so gilt $k\le m$, und nach Umnummerierung ist $\{\mathbf{v}_1,\dots,\mathbf{v}_k,\mathbf{w}_{k+1},\dots,\mathbf{w}_m\}$ ein Erzeugendensystem.
> - **Satz 3.11:** Je zwei Basen von $V$ haben gleich viele Elemente.

## Bild

Der Austauschsatz beschreibt ein **Wechselspiel im Team**: Das Erzeugendensystem deckt das Spielfeld ab, die unabhängigen Vektoren bringen neue Richtungen mit. Jeder neue Vektor erlaubt es, einen alten zu ersetzen, der durch ihn und die übrigen darstellbar ist — die Abdeckung bleibt erhalten. Mehr neue als alte Vektoren kann es nicht geben, sonst müsste mindestens eine neue Richtung doppelt besetzt sein. Genau dieses Zählen liefert die [[Dimension]].

## Beispiele

> [!example] Ein Vektor in $\mathbb{R}^2$
> Sei $B=(\mathbf{e}_1,\mathbf{e}_2)$ und $C=((1,1),(1,-1))$. Wegen $\mathbf{c}_1=\mathbf{e}_1+\mathbf{e}_2$ ist $\mathbf{e}_1$ durch $\mathbf{c}_1$ und $\mathbf{e}_2$ darstellbar:
> $$
> \mathbf{e}_1=\mathbf{c}_1-\mathbf{e}_2.
> $$
> Also ist $((1,1),\mathbf{e}_2)$ wieder eine Basis; wegen $\det\begin{pmatrix}1&0\\1&1\end{pmatrix}=1$ ist das direkt nachgerechnet.

> [!example] Zwei Vektoren in $\mathbb{R}^3$
> $B=(\mathbf{e}_1,\mathbf{e}_2,\mathbf{e}_3)$ und $\mathbf{c}_1=(1,1,0)$, $\mathbf{c}_2=(0,1,1)$. Die beiden sind unabhängig, und
> $$
> \det\begin{pmatrix}1&0&0\\1&1&0\\0&1&1\end{pmatrix}=1\neq0,
> $$
> also ist $((1,1,0),(0,1,1),\mathbf{e}_3)$ eine Basis. Nach Satz 3.14 können vier Vektoren in $\mathbb{R}^3$ nie unabhängig sein.

> [!example] Beweisidee zu Satz 3.11
> Angenommen $n<m$. Nach dem Austauschlemma ersetzt man alle $\mathbf{b}_1,\dots,\mathbf{b}_n$ durch $n$ Vektoren aus $C$ und erhält wieder eine Basis. Da $C$ mehr als $n$ Vektoren hat, gibt es ein $\mathbf{c}^*$, das nicht zu diesen $n$ Basisvektoren gehört. Als Vektor des aufgespannten Raums ist $\mathbf{c}^*$ eine Linearkombination der $n$ Basisvektoren, also gibt es eine nichttriviale Relation unter den Vektoren von $C$ — Widerspruch zur linearen Unabhängigkeit. Also $n=m$; die vertauschten Rollen liefern die andere Ungleichung.

> [!failure] Abhängige Vektoren austauschen
> In $\mathbb{R}^2$ seien $\mathbf{e}_1,\mathbf{e}_2$ gegen $(1,1)$ und $(2,2)$ getauscht. Die beiden neuen Vektoren sind Vielfache voneinander, also abhängig, und ihr Spann ist nur eine Gerade. Die Voraussetzung „linear unabhängig“ ist keine Folgerung, sondern eine Bedingung.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige $k\le\dim V$ für linear unabhängige $\mathbf{v}_1,\dots,\mathbf{v}_k$“ — Austauschsatz mit einer Basis als Erzeugendensystem.
- **Aufgabentyp:** aus einem Erzeugendensystem eine Basis konstruieren, indem abhängige Vektoren entfernt werden.
- **Aufgabentyp:** eine unabhängige Menge zu einer Basis ergänzen — Basisergänzungssatz.
- **Falle:** Der Satz sagt nicht, **welche** $\mathbf{b}_j$ entfernt werden. Eine falsche Wahl kann das Erzeugen zerstören; die Existenz der richtigen Wahl ist Teil der Aussage.
- **Falle:** Das Ergebnis der allgemeinen Form ist im Allgemeinen nur ein Erzeugendensystem, keine Basis. Erst wenn $k=m$ gilt oder man anschließend Abhängigkeiten entfernt, entsteht eine Basis.
- **Falle:** $k\le m$ gilt für **endliche** Erzeugendensysteme. Im Unendlichdimensionalen braucht die Aussage eine Kardinalitätsfassung.
- **Falle:** „Austauschsatz“ und „Basiswechsel“ verwechseln. Der Basiswechsel rechnet Koordinaten um, der Austauschsatz zählt und konstruiert.

## Selbsttest

> [!question]- Warum kann es in $\mathbb{R}^3$ keine vier linear unabhängigen Vektoren geben?
> $(\mathbf{e}_1,\mathbf{e}_2,\mathbf{e}_3)$ ist ein Erzeugendensystem mit $m=3$. Der Austauschsatz verlangt $k\le m$ für unabhängige Vektoren, also $k\le3$.

> [!question]- Warum folgt aus dem Austauschsatz, dass alle Basen gleich groß sind?
> Sind $B$ und $C$ Basen, so ist $C$ ein Erzeugendensystem und $B$ unabhängig, also $|B|\le|C|$. Die Rollen vertauscht geben $|C|\le|B|$, zusammen $|B|=|C|$.

> [!question]- Warum darf man nicht einfach die ersten $k$ Vektoren von $B$ entfernen?
> Weil der neue Vektor $\mathbf{c}_i$ nicht in jeder der alten Richtungen einen Anteil hat. Entfernt man einen Vektor, dessen Koeffizient in der Darstellung von $\mathbf{c}_i$ null ist, bleibt dessen Richtung unerreichbar; das Austauschlemma wählt gezielt einen Vektor mit Koeffizient $\neq0$.

## Verknüpfungen

- Braucht: [[Erzeugendensystem]], [[Lineare Unabhängigkeit]], [[Basis]]
- Führt zu: [[Dimension]], [[Basis]]
- Karte: [[Lineare Algebra]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/VL09_der-dimensionsbegriff.pdf`

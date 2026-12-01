---
title: "Basiswechsel"
aliases: ["change of basis", "Basiswechselmatrix", "Übergangsmatrix"]
tags: [math/linalg]
status: draft
source: "MafI1 VL11a (WS26/27)"
sisyphus: "ws26/MafI1/Vorlesungen/VL11a_matrizen.pdf"
requires: ["[[Basis]]", "[[Koordinaten bezüglich einer Basis]]", "[[Matrix]]"]
leads_to: ["[[Darstellungsmatrix]]", "[[Lineare Abbildung]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL11a (WS26/27) (in WS26 noch nicht gehalten)

# Basiswechsel

**In einem Satz.** Ein Basiswechsel rechnet Koordinaten von einer Basis in eine andere um.

## Lesen & Schreiben

- Liest man: „Basiswechsel von $B$ nach $C$“, „Übergangsmatrix“, „change of basis“
- Symbole: $T_B^C$ · $[\mathbf{v}]_C=T_B^C[\mathbf{v}]_B$ · $M_B^C(\operatorname{id})$
- Englisch: change of basis · Synonyme: Übergangsmatrix, Transformationsmatrix
- Nicht verwechseln mit: [[Darstellungsmatrix]] einer beliebigen linearen Abbildung — hier ist die Abbildung die Identität

## Definition

> [!abstract] Basiswechsel
> Seien $B=(\mathbf{b}_1,\dots,\mathbf{b}_n)$ und $C=(\mathbf{c}_1,\dots,\mathbf{c}_n)$ Basen von $V$. Die **Basiswechselmatrix** $T_B^C$ hat die Koordinaten der alten Basisvektoren bezüglich der neuen Basis als Spalten:
> $$
> T_B^C=\bigl([\mathbf{b}_1]_C \mid \dots \mid [\mathbf{b}_n]_C\bigr)\in\mathbb{K}^{n\times n}.
> $$
> Für jedes $\mathbf{v}\in V$ gilt dann
> $$
> [\mathbf{v}]_C=T_B^C\,[\mathbf{v}]_B.
> $$
>
> Bestandteile:
> - **Richtung:** $T_B^C$ bildet $B$-Koordinaten auf $C$-Koordinaten ab; unten steht die Quelle, oben das Ziel.
> - **Darstellungsmatrix:** $T_B^C=M_B^C(\operatorname{id})$ ist die Matrix der Identität bezüglich $B$ und $C$; nach Definition 4.48 hängt sie von der Wahl beider Basen ab.
> - **Invertierbarkeit:** $T_B^C$ ist invertierbar, und $(T_B^C)^{-1}=T_C^B$.
> - **Verkettung:** Für drei Basen $B,C,D$ gilt $T_B^D=T_C^D\,T_B^C$.

## Bild

Ein Basiswechsel ist ein **Übersetzer** zwischen zwei Sprachen für dasselbe Objekt. Der Vektor bleibt unverändert, nur seine Beschreibung wechselt. Die Matrix ist die Identitätsabbildung, einmal in der alten und einmal in der neuen Basis aufgeschrieben — deshalb quadratisch und invertierbar. Wer die Richtung verwechselt, übersetzt rückwärts und bekommt plausibel aussehende, aber falsche Zahlen.

## Beispiele

> [!example] Von der schiefen Basis zur Standardbasis
> Sei $E$ die Standardbasis des $\mathbb{R}^2$ und $B=((1,1),(1,-1))$. Die Spalten von $T_B^E$ sind die Basisvektoren selbst:
> $$
> T_B^E=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
> $$
> Für $\mathbf{v}=(3,1)$ mit $[\mathbf{v}]_B=(2,1)^{\mathsf{T}}$ liefert das Produkt
> $$
> T_B^E\begin{pmatrix}2\\1\end{pmatrix}=\begin{pmatrix}3\\1\end{pmatrix}=[\mathbf{v}]_E.
> $$

> [!example] Die Umkehrung
> Wegen $\begin{pmatrix}1&1\\1&-1\end{pmatrix}^2=2I_2$ ist
> $$
> T_E^B=(T_B^E)^{-1}=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
> $$
> Probe: $\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}3\\1\end{pmatrix}=\begin{pmatrix}2\\1\end{pmatrix}=[\mathbf{v}]_B$.

> [!example] Gestreckte Basis
> Für $C=((2,0),(0,3))$ ist $T_C^E=\begin{pmatrix}2&0\\0&3\end{pmatrix}$ und $T_E^C=\begin{pmatrix}1/2&0\\0&1/3\end{pmatrix}$. Die Koordinaten halbieren sich in der ersten und dritteln sich in der zweiten Komponente.

> [!failure] Matrix auf den Vektor statt auf seine Koordinaten
> Wer $\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ direkt auf $(3,1)$ anwendet, erhält $(4,2)$. Das ist $[\mathbf{v}]_E$ für einen anderen Vektor, nicht $[\mathbf{v}]_B$; die Matrix erwartet $B$-Koordinaten als Eingabe.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** $T_B^C$ aufstellen — jeden alten Basisvektor in der neuen Basis darstellen, die Koeffizienten als Spalten eintragen.
- **Aufgabentyp:** $T_C^B$ über die inverse Matrix oder durch Lösen der Gleichung $T_B^C\mathbf{x}=[\mathbf{v}]_C$ bestimmen.
- **Aufgabentyp:** Probe mit einem konkreten Vektor, dessen Koordinaten in beiden Basen bekannt sind.
- **Falle:** Richtung. $T_B^C$ geht von $B$ nach $C$, nicht umgekehrt; die Merkregel „unten Quelle, oben Ziel“ ist willkürlich, aber konsequent.
- **Falle:** Zeilen statt Spalten. Die Basiswechselmatrix enthält die alten Basisvektoren in den **Spalten**; eine Matrix mit ihnen in den Zeilen ist im Allgemeinen eine andere Matrix.
- **Falle:** Reihenfolge der Basisvektoren. Eine Permutation der Basis permutiert die Spalten von $T$ und die Koordinaten entsprechend.
- **Falle:** Existenz. $T_B^C$ gibt es nur, weil beide Mengen Basen desselben Raums sind; ist eine Menge keine Basis, ist die Matrix nicht invertierbar oder gar nicht quadratisch.

## Selbsttest

> [!question]- Warum ist $T_B^C$ invertierbar?
> Weil $T_B^C$ die lineare Abbildung $\mathbf{v}\mapsto\mathbf{v}$ in zwei Basen darstellt. Diese Abbildung ist bijektiv, also ist die Matrix invertierbar, und die inverse Matrix gehört zum umgekehrten Basiswechsel.

> [!question]- Welche Spalten hat $T_B^C$?
> Die Koordinatenvektoren $[\mathbf{b}_1]_C,\dots,[\mathbf{b}_n]_C$. Setzt man $[\mathbf{v}]_B=\mathbf{e}_j$, also $\mathbf{v}=\mathbf{b}_j$, so muss $T_B^C\mathbf{e}_j=[\mathbf{b}_j]_C$ gelten — das ist genau die $j$-te Spalte.

> [!question]- Was passiert bei drei Basen $B,C,D$?
> Zweimal übersetzen ist einmal übersetzen: $[\mathbf{v}]_D=T_C^D[\mathbf{v}]_C=T_C^D T_B^C[\mathbf{v}]_B$, also $T_B^D=T_C^D T_B^C$. Die Reihenfolge ist nicht vertauschbar.

## Verknüpfungen

- Braucht: [[Basis]], [[Koordinaten bezüglich einer Basis]], [[Matrix]]
- Führt zu: [[Darstellungsmatrix]], [[Lineare Abbildung]]
- Karte: [[Lineare Algebra]]
- In Sisyphus: noch nichts

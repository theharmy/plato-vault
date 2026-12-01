---
title: "Koordinaten bezüglich einer Basis"
aliases: ["coordinates relative to a basis", "Koordinatenvektor", "Koordinaten"]
tags: [math/linalg]
status: draft
source: "MafI1 VL08, Satz 3.7 / VL11a, Def 4.31"
sisyphus: "ws26/MafI1/Vorlesungen/VL08_lineare-unabhaengigkeit.pdf"
requires: ["[[Basis]]", "[[Linearkombination]]"]
leads_to: ["[[Basiswechsel]]", "[[Darstellungsmatrix]]", "[[Isomorphismus]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL08 (WS26/27)

# Koordinaten bezüglich einer Basis

**In einem Satz.** Die Koordinaten eines Vektors bezüglich einer Basis sind die eindeutigen Skalare, mit denen er als Linearkombination der Basisvektoren dargestellt wird.

## Lesen & Schreiben

- Liest man: „die Koordinaten von $\mathbf{v}$ bezüglich $B$“, „$[\mathbf{v}]_B$“, „Koordinatenvektor“
- Symbole: $[\mathbf{v}]_B=\begin{pmatrix}\lambda_1\\ \vdots\\ \lambda_n\end{pmatrix}$ · $\mathbf{v}=\sum_{i=1}^{n}\lambda_i\mathbf{b}_i$
- Englisch: coordinates relative to a basis · Synonyme: Koordinatenvektor, Koordinatentupel
- Nicht verwechseln mit: dem Vektor selbst — $[\mathbf{v}]_B$ lebt in $\mathbb{K}^n$, $\mathbf{v}$ in $V$

## Definition

> [!abstract] Koordinaten bezüglich einer Basis — Satz 3.7
> Sei $B=(\mathbf{b}_1,\dots,\mathbf{b}_n)$ eine Basis von $V$ und $\mathbf{v}\in V$. Dann gibt es genau ein $n$-Tupel $(\lambda_1,\dots,\lambda_n)\in\mathbb{K}^n$ mit
> $$
> \mathbf{v}=\lambda_1\mathbf{b}_1+\dots+\lambda_n\mathbf{b}_n.
> $$
> Es heißt der **Koordinatenvektor** von $\mathbf{v}$ bezüglich $B$:
> $$
> [\mathbf{v}]_B := \begin{pmatrix}\lambda_1\\ \vdots\\ \lambda_n\end{pmatrix}.
> $$
>
> Bestandteile:
> - **Existenz** der Koeffizienten: $B$ ist ein Erzeugendensystem.
> - **Eindeutigkeit:** $B$ ist linear unabhängig.
> - **Koordinatenabbildung:** $\mathbf{v}\mapsto[\mathbf{v}]_B$ ist linear und bijektiv, also ein [[Isomorphismus]] $V\to\mathbb{K}^n$.
> - **Einordnung (Ergänzung):** VL08 (Satz 3.7) liefert nur Existenz und Eindeutigkeit der Koeffizienten. Die Schreibweise $[\mathbf{v}]_B$ und der kanonische Basisisomorphismus $\Phi_B \colon \mathbb{K}^n \to V$ werden erst in VL11a (Def 4.31) eingeführt; $\mathbf{v}\mapsto[\mathbf{v}]_B$ ist seine Umkehrung.
> - Die Reihenfolge der Basisvektoren gehört zur Definition; eine andere Reihenfolge permutiert die Koordinaten.

## Bild

Eine Basis ist ein **Adresssystem**, der Vektor das Haus. Dieselbe Wohnung hat je nach Straßennetz eine andere Hausnummer, aber sie zieht nicht um. Wer $[\mathbf{v}]_B$ mit $\mathbf{v}$ verwechselt, hält die Hausnummer für das Gebäude. Der Nutzen der Koordinaten liegt genau darin, dass Rechnungen in $V$ zu Rechnungen mit Zahlen in $\mathbb{K}^n$ werden — Linearkombinationen, lineare Abbildungen, Gleichungssysteme.

## Beispiele

> [!example] Standardbasis
> Für $B=E_2=(\mathbf{e}_1,\mathbf{e}_2)$ und $\mathbf{v}=(3,-1)$ gilt
> $$
> \mathbf{v}=3\mathbf{e}_1+(-1)\mathbf{e}_2 \quad\Longrightarrow\quad [\mathbf{v}]_{E_2}=\begin{pmatrix}3\\-1\end{pmatrix}.
> $$
> Bezüglich der Standardbasis sind die Koordinaten also die Komponenten.

> [!example] Schiefe Basis
> Sei $B=((1,1),(1,-1))$ und $\mathbf{v}=(3,1)$. Der Ansatz
> $$
> \lambda(1,1)+\mu(1,-1)=(\lambda+\mu,\lambda-\mu)=(3,1)
> $$
> liefert $\lambda=2$, $\mu=1$. Also $[\mathbf{v}]_B=(2,1)^{\mathsf{T}}$, und die Probe ergibt $2(1,1)+1(1,-1)=(3,1)$.

> [!example] Polynombasis
> Für $p(x)=2+3x-x^2$ und $B=(1,x,x^2)$ ist $[p]_B=(2,3,-1)^{\mathsf{T}}$. Die Koordinaten sind hier direkt die Koeffizienten, weil die Basis bereits nach Grad sortiert ist.

> [!failure] Koordinaten mit Komponenten verwechselt
> Für $\mathbf{v}=(3,1)$ und $B=((1,1),(1,-1))$ ist $(3,1)$ **nicht** $[\mathbf{v}]_B$: $3(1,1)+1(1,-1)=(4,2)\neq(3,1)$. $(3,1)$ sind die Koordinaten bezüglich der Standardbasis, nicht bezüglich $B$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** $[\mathbf{v}]_B$ berechnen — Linearkombination ansetzen und das entstehende lineare Gleichungssystem lösen.
- **Aufgabentyp:** Linearität nachweisen: $[\lambda\mathbf{v}+\mu\mathbf{w}]_B=\lambda[\mathbf{v}]_B+\mu[\mathbf{w}]_B$.
- **Falle:** Die Reihenfolge der Basisvektoren. Vertauscht man $\mathbf{b}_1$ und $\mathbf{b}_2$, vertauschen sich auch $\lambda_1$ und $\lambda_2$.
- **Falle:** Zeilen- statt Spaltenschreibweise. $[\mathbf{v}]_B$ ist ein Spaltenvektor; in Fließtext ist $(2,1)$ oft als Zeile notiert, was beim Matrixprodukt nicht passt.
- **Falle:** Ohne Basis keine Koordinaten. Ist $B$ nur ein Erzeugendensystem, sind die Koeffizienten nicht eindeutig; ist $B$ nur unabhängig, gibt es für manche $\mathbf{v}$ keine Darstellung.
- **Falle:** Der Koordinatenvektor ändert sich beim Basiswechsel, der Vektor nicht — siehe [[Basiswechsel]].

## Selbsttest

> [!question]- Bestimme $[(5,1)]_B$ für $B=((1,1),(1,-1))$.
> Aus $\lambda+\mu=5$ und $\lambda-\mu=1$ folgt $\lambda=3$, $\mu=2$, also $[(5,1)]_B=(3,2)^{\mathsf{T}}$.

> [!question]- Warum sind die Koeffizienten eindeutig?
> Aus zwei Darstellungen folgt $\sum(\lambda_i-\mu_i)\mathbf{b}_i=\mathbf{0}$. Die lineare Unabhängigkeit der Basis erzwingt $\lambda_i-\mu_i=0$ für alle $i$.

> [!question]- Ist die Koordinatenabbildung $\mathbf{v}\mapsto[\mathbf{v}]_B$ linear?
> Ja. Aus $\mathbf{v}=\sum\lambda_i\mathbf{b}_i$ und $\mathbf{w}=\sum\mu_i\mathbf{b}_i$ folgt $\alpha\mathbf{v}+\beta\mathbf{w}=\sum(\alpha\lambda_i+\beta\mu_i)\mathbf{b}_i$, also $[\alpha\mathbf{v}+\beta\mathbf{w}]_B=\alpha[\mathbf{v}]_B+\beta[\mathbf{w}]_B$.

## Verknüpfungen

- Braucht: [[Basis]], [[Linearkombination]], [[Lineare Unabhängigkeit]]
- Führt zu: [[Basiswechsel]], [[Darstellungsmatrix]], [[Isomorphismus]]
- Karte: [[Lineare Algebra]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/VL08_lineare-unabhaengigkeit.pdf`

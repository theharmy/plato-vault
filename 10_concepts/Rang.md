---
title: "Rang"
aliases: ["rank", "Spaltenrang", "Zeilenrang", "Rang einer Matrix"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, 10-lineare-abbildungen-deck.pdf / VL13_Rang_einer_Matrix.md"
sisyphus: ""
requires: ["[[Bild]]", "[[Matrix]]"]
leads_to: ["[[Rangsatz]]", "[[Inverse Matrix]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, 10-lineare-abbildungen-deck.pdf / VL13_Rang_einer_Matrix.md (in WS26 noch nicht gehalten)

# Rang

**In einem Satz.** Der Rang einer Matrix ist die Dimension ihres Bildes.

## Lesen & Schreiben

- Liest man: „Rang von $A$“, „$\operatorname{rg} A$“, „Spaltenrang“, „Zeilenzahl der Stufenform“
- Symbole: $\operatorname{rg} A = \dim \operatorname{im} A$ · $\operatorname{rg} f = \dim \operatorname{im} f$ · $0 \le \operatorname{rg} A \le \min(m,n)$
- Der Rang ist eine Zahl, kein Unterraum; er misst die Größe des Bildes
- Englisch: rank · Nicht verwechseln mit: [[Determinante]] — der Rang sagt, wie viele Dimensionen übrig bleiben, die Determinante nur, ob keine verloren geht

## Definition

> [!abstract] Rang — Def 4.19
> Sei $f \colon V \to W$ linear und $V$ endlichdimensional. Dann heißt
> $$ \operatorname{rg} f = \dim \operatorname{im} f $$
> der **Rang** von $f$. Für $A \in \mathbb{K}^{m \times n}$ ist $\operatorname{rg} A = \operatorname{rg} f_A = \dim \operatorname{span}\{\text{Spalten von } A\}$.
>
> Bestandteile:
> - $\operatorname{rg} A$ ist die maximale Anzahl linear unabhängiger Spalten von $A$ (Spaltenrang).
> - Ebenso ist $\operatorname{rg} A$ die maximale Anzahl linear unabhängiger Zeilen: Zeilenrang gleich Spaltenrang (Hauptsatz aus VL13).
> - Der Rang bleibt unter elementaren Zeilen- und Spaltenumformungen unverändert; er ist die Anzahl der Nichtnullzeilen in der Dreiecksform.
> - $\operatorname{rg} A = 0$ genau dann, wenn $A$ die Nullmatrix ist.
> - $A \in \mathbb{K}^{n \times n}$ ist invertierbar genau dann, wenn $\operatorname{rg} A = n$.

## Bild

Der Rang zählt, wie viele Dimensionen die Abbildung übrig lässt. Eine Projektion der Ebene auf eine Gerade hat Rang 1: Von zwei Richtungen überlebt eine, die andere fällt in den Kern. Eine Drehung hat Rang 2: Nichts fällt weg. Der Rang ist damit der Gegenbegriff zur Kerndimension — was nicht im Kern verschwindet, erscheint im Bild.

## Beispiele

> [!example] Abhängige Spalten
> $A = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$. Die zweite Spalte ist das Doppelte der ersten, also ist $\operatorname{rg} A = 1$. Das Bild ist die Gerade durch $(1,2)^{\mathsf{T}}$.

> [!example] Stufenform
> $A = \begin{pmatrix} 1 & 2 & 3 \\ 0 & 1 & 4 \\ 0 & 0 & 1 \end{pmatrix}$ ist bereits in Stufenform mit drei Nichtnullzeilen; also ist $\operatorname{rg} A = 3$ und $A$ invertierbar.

> [!example] Rang eins
> Für $\mathbf{u} = (1,2)^{\mathsf{T}}$ und $\mathbf{v} = (3,1)^{\mathsf{T}}$ ist $A = \mathbf{u}\mathbf{v}^{\mathsf{T}} = \begin{pmatrix} 3 & 1 \\ 6 & 2 \end{pmatrix}$. Jede Spalte ist ein Vielfaches von $\mathbf{u}$, also ist $\operatorname{rg} A = 1$, obwohl kein Eintrag null ist.

> [!failure] Kein Beispiel
> Der Rang ist nicht die Anzahl der Einträge ungleich null. $A = \begin{pmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \end{pmatrix}$ hat sechs von null verschiedene Einträge, aber Rang 1, weil alle Spalten gleich sind. Ebenso hat $\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ zwei Nichtnulleinträge und Rang 1.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Rang bestimmen — $A$ auf Stufenform bringen und die Nichtnullzeilen zählen; die Umformungen ändern den Rang nicht.
- **Aufgabentyp:** Rang aus Parametern — die Stufenform in Abhängigkeit von $\lambda$ bilden und die Fälle unterscheiden, in denen eine Zeile verschwindet.
- **Falle:** Zeilen- und Spaltenrang sind gleich, aber die zugehörigen Unterräume sind es nicht. Der Spaltenraum liegt in $\mathbb{K}^m$, der Zeilenraum in $\mathbb{K}^n$.
- **Falle:** $\operatorname{rg}(AB) \le \min(\operatorname{rg} A, \operatorname{rg} B)$; Gleichheit ist nicht garantiert. Produkte können Rang verlieren.
- **Falle:** $\operatorname{rg}(A+B)$ ist nicht $\operatorname{rg} A + \operatorname{rg} B$. Zwei Rang-1-Matrizen können sich zu einer Rang-2-Matrix addieren oder zu null.
- **Falle:** Bei $m \times n$ ist der Rang höchstens $\min(m,n)$. Ein „Rang 3“ bei einer $2 \times 3$-Matrix ist unmöglich.

## Selbsttest

> [!question]- Warum ist der Rang einer $3 \times 5$-Matrix höchstens 3?
> Das Bild liegt in $\mathbb{K}^3$, hat also Dimension höchstens 3. Außerdem kann es höchstens so viele unabhängige Spalten geben, wie es Spalten gibt; die kleinere der beiden Schranken gewinnt.

> [!question]- Was bedeutet $\operatorname{rg} A = n$ für $A \in \mathbb{K}^{n \times n}$?
> Die Spalten sind linear unabhängig und bilden eine Basis von $\mathbb{K}^n$. Damit ist $f_A$ bijektiv, $A$ invertierbar und $\det A \neq 0$. Alle vier Aussagen sind äquivalent.

> [!question]- Kann eine Matrix mit Rang 1 zwei linear unabhängige Zeilen haben?
> Nein. Rang 1 heißt Zeilenrang 1, also sind alle Zeilen Vielfache einer einzigen Zeile. Zwei unabhängige Zeilen ergäben Rang mindestens 2.

## Verknüpfungen

- Braucht: [[Bild]], [[Matrix]]
- Führt zu: [[Rangsatz]], [[Inverse Matrix]]
- In Sisyphus: —

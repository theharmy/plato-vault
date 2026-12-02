---
title: "Elementare Umformung"
aliases: ["elementary operation", "Zeilenumformung", "Spaltenumformung", "elementare Zeilenumformung"]
tags: [math/linalg]
status: draft
source: "MafI1 VL14 (WS26/27)"
sisyphus: "ws26/MafI1/Vorlesungen/VL14_elementare-umformungen.pdf"
requires: ["[[Matrix]]", "[[Rang]]"]
leads_to: ["[[Elementarmatrix]]", "[[Gauß-Verfahren]]", "[[Determinante]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL14 (WS26/27)

# Elementare Umformung

**In einem Satz.** Eine elementare Umformung ist das Vertauschen von Zeilen oder Spalten, die Multiplikation mit einem Skalar ungleich 0 oder die Addition eines Vielfachen einer Zeile zu einer anderen.

## Lesen & Schreiben

- Liest man: „wir vertauschen $Z_1$ und $Z_2$“, „wir multiplizieren $Z_1$ mit $\tfrac13$“, „wir ziehen $Z_1$ von $Z_3$ ab“
- Symbole: $Z_i \leftrightarrow Z_j$ · $Z_i \leftarrow \lambda Z_i$ · $Z_j \leftarrow Z_j + \lambda Z_i$
- Spalten analog: $S_i \leftrightarrow S_j$, $S_i \leftarrow \lambda S_i$, $S_j \leftarrow S_j + \lambda S_i$
- Englisch: elementary row/column operation
- Nicht verwechseln mit: [[Elementarmatrix]] — die ist die *Matrix*, die eine solche Umformung bewirkt

## Definition

> [!abstract] Elementare Umformung — Def 5.20
> Sei $A \in \mathbb{K}^{m \times n}$. Es gibt drei Typen elementarer **Zeilenumformungen**:
> 1. **Vertauschen** zweier Zeilen: $Z_i \leftrightarrow Z_j$ mit $i \neq j$.
> 2. **Skalieren** einer Zeile: $Z_i \leftarrow \lambda Z_i$ mit $\lambda \in \mathbb{K}$, $\lambda \neq 0$.
> 3. **Addieren** eines Vielfachen: $Z_j \leftarrow Z_j + \lambda Z_i$ mit $i \neq j$.
>
> **Spaltenumformungen** sind analog definiert. „Elementare Umformung“ meint eine Zeilen- **oder** Spaltenumformung.

> [!info] Satz 5.21 — Ranginvarianz
> Elementare Umformungen ändern den **Rang** einer Matrix nicht:
> $$ \operatorname{rg}(A) = \operatorname{rg}(A') $$
> für jede Matrix $A'$, die durch elementare Umformungen aus $A$ entsteht.

## Bild

Eine Zeilenumformung ist ein **Basiswechsel im Zeilenraum**, keine Veränderung des Inhalts. Deshalb bleibt der Rang gleich: Der Rang misst, wie viele unabhängige Richtungen die Zeilen aufspannen, und ein Basiswechsel ändert diese Zahl nicht.

Der Grund, warum die Typen genau so aussehen: Jede Umformung ist **umkehrbar**. Vertauschen ist zu sich selbst invers, Skalieren mit $\lambda \neq 0$ mit $\lambda^{-1}$, Addieren mit $-\lambda$ in der Gegenrichtung. Nur deshalb darf man sie in einem Beweis oder Algorithmus anwenden, ohne Information zu verlieren.

## Beispiele

> [!example] Rang bleibt gleich
> $$ A = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}, \qquad \operatorname{rg} A = 1. $$
> Mit $Z_2 \leftarrow Z_2 - 2Z_1$ wird
> $$ A' = \begin{pmatrix} 1 & 2 \\ 0 & 0 \end{pmatrix}, \qquad \operatorname{rg} A' = 1. $$

> [!example] Vertauschen und Skalieren
> $Z_1 \leftrightarrow Z_2$ und $Z_1 \leftarrow 3Z_1$ ändern den Rang nicht. Die Matrix sieht anders aus, der Zeilenraum ist derselbe (bis auf die Reihenfolge der Erzeuger).

> [!example] Spaltenumformung
> $S_2 \leftarrow S_2 - 2S_1$ macht aus $A$ die Matrix $\begin{pmatrix}1&0\\2&0\end{pmatrix}$ — ebenfalls Rang 1. Der **Spaltenraum** bleibt erhalten.

> [!failure] Keine elementare Umformung
> $Z_1 \leftarrow 0 \cdot Z_1$ ist **keine** elementare Umformung, weil $\lambda = 0$ ausgeschlossen ist: Die Zeile wird zerstört, die Umformung ist nicht umkehrbar, und der Rang kann fallen. Ebenso ist $Z_1 \leftarrow Z_1 + Z_1$ kein Typ 3 (dort steht $i \neq j$), sondern Typ 2 mit $\lambda = 2$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Rang bestimmen, indem man die Matrix durch Zeilen- und Spaltenumformungen auf Stufenform bringt. Erlaubt ist beides, weil der Rang unter beiden invariant ist.
- **Falle:** **Zeilen- und Spaltenumformungen verwechseln, wenn ein LGS gelöst wird.** Zeilenumformungen der erweiterten Matrix ändern die Lösungsmenge nicht; Spaltenumformungen entsprechen einer Variablentransformation und **ändern** die Lösungsmenge.
- **Falle:** „Rang invariant“ mit „Determinante invariant“ gleichsetzen. Ein Zeilentausch dreht das Vorzeichen der Determinante, Skalieren multipliziert sie mit $\lambda$; nur das Addieren eines Vielfachen lässt sie unverändert.
- **Falle:** $\lambda = 0$ zulassen. Dann ist die Umformung nicht invertierbar.
- **Falle:** Annehmen, jede Umformung erhalte die Matrix „im Wesentlichen“. Sie erhält den Rang (und bei Zeilen den Zeilenraum), aber nicht die Einträge, nicht die Determinante und nicht die Lösungsmenge bei Spaltenumformungen.

## Selbsttest

> [!question]- Warum ist $\lambda = 0$ verboten?
> Weil die Zeile dann zu null wird und die Umformung nicht mehr rückgängig gemacht werden kann. Der Rang kann dabei sinken — die Information ist verloren.

> [!question]- Ändert $Z_1 \leftrightarrow Z_2$ den Rang?
> Nein. Der Zeilenraum ist derselbe, nur die Reihenfolge der Erzeuger ändert sich. Die Determinante wechselt allerdings das Vorzeichen.

> [!question]- Warum darf man beim Lösen von $Ax=b$ keine Spaltenumformungen machen?
> Weil eine Spaltenumformung die Unbekannten mischt: Sie entspricht einer Variablentransformation. Die Lösungsmenge des umgeformten Systems ist die transformierte Lösungsmenge, nicht die ursprüngliche. Zeilenumformungen der erweiterten Matrix sind dagegen äquivalent.

## Verknüpfungen

- Braucht: [[Matrix]], [[Rang]]
- Führt zu: [[Elementarmatrix]], [[Gauß-Verfahren]], [[Determinante]], [[Lineares Gleichungssystem]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/VL14_elementare-umformungen.pdf`

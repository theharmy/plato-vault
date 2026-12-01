---
title: "Lineares Gleichungssystem"
aliases: ["system of linear equations", "LGS", "lineares Gleichungssystem"]
tags: [math/linalg]
status: draft
source: "MafI1 VL19 (WS25)"
sisyphus: "ws26/MafI1/Vorlesungen/WS25/VL19_Lineare-Gleichungssysteme.pdf"
requires: ["[[Linearkombination]]", "[[Matrix]]"]
leads_to: ["[[Gauß-Verfahren]]", "[[Lösungsmenge]]", "[[Homogenes System]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL19 (WS25) (in WS26 noch nicht gehalten)

# Lineares Gleichungssystem

**In einem Satz.** Ein lineares Gleichungssystem ist eine Menge linearer Gleichungen in denselben Unbekannten.

## Lesen & Schreiben

- Liest man: „LGS“, „Gleichungssystem mit $m$ Gleichungen und $n$ Unbekannten“, „$A\mathbf{x}=\mathbf{b}$“
- Symbole: $a_{ij}$ · $x_j$ · $b_i$ · $A\in\mathbb{K}^{m\times n}$ · $(A\mid\mathbf{b})$ · $\operatorname{Lös}(A,\mathbf{b})$
- Englisch: system of linear equations · Synonyme: lineares Gleichungssystem, LGS
- Nicht verwechseln mit: einer einzelnen Gleichung — die Lösungsmenge ist der Schnitt aller Gleichungen

## Definition

> [!abstract] Lineares Gleichungssystem — Def 7.1
> Sei $A\in\mathbb{K}^{m\times n}$ und $\mathbf{b}\in\mathbb{K}^m$. Dann heißt
> $$
> A\mathbf{x}=\mathbf{b}
> $$
> beziehungsweise ausgeschrieben
> $$
> \begin{aligned}
> a_{11}x_1+\dots+a_{1n}x_n &= b_1,\\
> &\vdots\\
> a_{m1}x_1+\dots+a_{mn}x_n &= b_m
> \end{aligned}
> $$
> ein **lineares Gleichungssystem**. Die $x_1,\dots,x_n$ heißen **Unbekannte**. Ist $\mathbf{b}=\mathbf{0}$, so heißt das System **homogen**, sonst **inhomogen**.
>
> Bestandteile:
> - **Koeffizientenmatrix** $A$ und **rechte Seite** $\mathbf{b}$.
> - **Erweiterte Matrix** $(A\mid\mathbf{b})$, entstanden durch Anhängen von $\mathbf{b}$ als weitere Spalte (Def 7.3).
> - **Lösungsmenge** $\operatorname{Lös}(A,\mathbf{b})=\{\mathbf{x}\in\mathbb{K}^n \mid A\mathbf{x}=\mathbf{b}\}$.
> - **Lösbarkeit (Satz 7.4):** $A\mathbf{x}=\mathbf{b}$ ist lösbar genau dann, wenn $\operatorname{rg}(A)=\operatorname{rg}(A\mid\mathbf{b})$ gilt.

## Bild

Jede einzelne Gleichung beschreibt eine Hyperebene: im $\mathbb{R}^2$ eine Gerade, im $\mathbb{R}^3$ eine Ebene. Die Lösung ist der **Schnitt** aller dieser Hyperebenen. Zwei Geraden können sich in einem Punkt schneiden, deckungsgleich sein oder parallel liegen — dieselben drei Fälle bleiben in jeder Dimension als leer, Punkt oder größerer affiner Unterraum erhalten. „Linear“ heißt: jede Unbekannte kommt nur in der ersten Potenz vor und nie als Produkt mit einer anderen.

## Beispiele

> [!example] Eindeutige Lösung
> $$
> \begin{aligned}
> x+y &= 3,\\
> x-y &= 1.
> \end{aligned}
> $$
> Addieren ergibt $2x=4$, also $x=2$; Einsetzen liefert $y=1$. Die Lösungsmenge ist $\operatorname{Lös}(A,\mathbf{b})=\{(2,1)\}$.

> [!example] Ein freier Parameter
> $$
> \begin{aligned}
> x+2y+z &= 3,\\
> 2x+4y+3z &= 7.
> \end{aligned}
> $$
> Zweite Zeile minus das Zweifache der ersten ergibt $z=1$. Dann ist $x=3-2y-1=2-2y$, und
> $$
> \operatorname{Lös}(A,\mathbf{b})=\{(2-2t,\ t,\ 1) \mid t\in\mathbb{R}\}.
> $$
> Eine Gleichung weniger als Unbekannte, aber das System ist lösbar; die Lösung ist eine Gerade.

> [!example] Leere Lösungsmenge
> $$
> \begin{aligned}
> x+y &= 1,\\
> x+y &= 2.
> \end{aligned}
> $$
> Subtrahieren ergibt $0=1$, einen Widerspruch. Kein Paar $(x,y)$ erfüllt beide Gleichungen, also $\operatorname{Lös}(A,\mathbf{b})=\emptyset$.

> [!failure] Zwei Gleichungen, zwei Unbekannte, eine Lösung
> Diese Faustregel ist falsch. $x+y=1$ und $2x+2y=2$ sind dieselbe Gleichung in anderer Form; die Lösungsmenge ist die ganze Gerade $\{(1-t,t)\mid t\in\mathbb{R}\}$. Bei $x+y=1$ und $x+y=2$ ist sie leer.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Textaufgabe in ein LGS übersetzen — jede Bedingung wird eine Zeile, jede Unbekannte eine Spalte.
- **Aufgabentyp:** Matrixform aufstellen und mit dem [[Gauß-Verfahren]] lösen.
- **Aufgabentyp:** Lösbarkeit über $\operatorname{rg}(A)=\operatorname{rg}(A\mid\mathbf{b})$ entscheiden, ohne zu lösen.
- **Falle:** $m=n$ bedeutet nicht eindeutig lösbar. Entscheidend ist der Rang, nicht die Anzahl der Gleichungen.
- **Falle:** Auch $m<n$ kann unlösbar sein, etwa wenn eine Zeile $0=1$ enthält. Umgekehrt kann $m>n$ eindeutig lösbar sein, wenn die überzähligen Gleichungen redundant sind.
- **Falle:** Nichtlineare Gleichungen wie $x^2=1$, $xy=1$ oder $\sin x=0$ sind keine linearen Gleichungen, auch wenn sie nur eine Unbekannte haben.
- **Falle:** Die Lösung lebt in $\mathbb{K}^n$, nicht in $\mathbb{K}^m$: $n$ ist die Zahl der Unbekannten, $m$ die Zahl der Gleichungen.
- **Falle:** Der Körper gehört zur Aufgabe. $x^2+1=0$ hat über $\mathbb{R}$ keine Lösung, über $\mathbb{C}$ zwei.

## Selbsttest

> [!question]- Wie viele Lösungen kann ein LGS mit zwei Unbekannten haben?
> Entweder keine, genau eine oder unendlich viele — die Lösung ist leer, ein Punkt oder eine Gerade beziehungsweise ganz $\mathbb{R}^2$. Endlich viele Lösungen mit mehr als einer gibt es nicht.

> [!question]- Warum ist $x+y=1$, $2x+2y=2$ kein Widerspruch?
> Die zweite Gleichung ist das Zweifache der ersten. Beide beschreiben dieselbe Gerade; das System enthält nur eine unabhängige Bedingung.

> [!question]- Was bedeutet „lösbar“ in Matrixschreibweise?
> Es gibt ein $\mathbf{x}$ mit $A\mathbf{x}=\mathbf{b}$, also liegt $\mathbf{b}$ im Bild der Abbildung $\mathbf{x}\mapsto A\mathbf{x}$. Nach Satz 7.4 ist das äquivalent zu $\operatorname{rg}(A)=\operatorname{rg}(A\mid\mathbf{b})$.

## Verknüpfungen

- Braucht: [[Linearkombination]], [[Matrix]]
- Führt zu: [[Gauß-Verfahren]], [[Lösungsmenge]], [[Homogenes System]]
- Karte: [[Lineare Algebra]]
- In Sisyphus: noch nichts

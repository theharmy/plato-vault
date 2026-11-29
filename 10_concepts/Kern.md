---
title: "Kern"
aliases: ["kernel", "Nullraum", "Kern einer linearen Abbildung"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, 10-lineare-abbildungen-deck.pdf"
sisyphus: ""
requires: ["[[Lineare Abbildung]]", "[[Untervektorraum]]"]
leads_to: ["[[Rang]]", "[[Rangsatz]]", "[[Injektiv]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, 10-lineare-abbildungen-deck.pdf (in WS26 noch nicht gehalten)

# Kern

**In einem Satz.** Der Kern einer linearen Abbildung ist die Menge der Vektoren, die auf den Nullvektor abgebildet werden.

## Lesen & Schreiben

- Liest man: „Kern von $f$“, „$\ker f$“, „Nullraum von $A$“
- Symbole: $\ker f = \{\mathbf{v} \in V \mid f(\mathbf{v}) = \mathbf{0}_W\}$ · $\ker A = \{\mathbf{x} \in \mathbb{K}^n \mid A\mathbf{x} = \mathbf{0}\}$
- Der Kern ist eine Teilmenge des **Definitionsraums** $V$, nicht des Zielraums
- Englisch: kernel, null space · Nicht verwechseln mit: [[Bild]] — der Kern liegt in $V$, das Bild in $W$

## Definition

> [!abstract] Kern — Def 4.7
> Sei $f \colon V \to W$ linear. Der **Kern** von $f$ ist
> $$ \ker f = \{\mathbf{v} \in V \mid f(\mathbf{v}) = \mathbf{0}_W\} = f^{-1}(\{\mathbf{0}_W\}). $$
>
> Bestandteile:
> - $\ker f$ ist ein [[Untervektorraum]] von $V$ (Satz 4.8): $\mathbf{0}_V$ liegt darin, und mit $\mathbf{u},\mathbf{v}$ auch $\mathbf{u}+\mathbf{v}$ und $\lambda\mathbf{v}$.
> - $f$ ist genau dann injektiv, wenn $\ker f = \{\mathbf{0}_V\}$ gilt (Satz 4.9).
> - Für $f(\mathbf{v}) = A\mathbf{v}$ ist $\ker A$ die Lösungsmenge des homogenen Systems $A\mathbf{x} = \mathbf{0}$.
> - Der Kern ist nie leer: Der Nullvektor wird immer auf den Nullvektor abgebildet.

## Bild

Der Kern sammelt alles, was die Abbildung auslöscht. Bei einer Projektion auf die $x$-Achse ist das die gesamte $y$-Achse: Jeder Punkt darüber verschwindet im Ursprung. Je größer der Kern, desto mehr Information geht verloren — und desto weniger Vektoren bleiben unterscheidbar. Enthält der Kern nur den Nullvektor, geht nichts verloren, und die Abbildung ist injektiv.

## Beispiele

> [!example] Projektion
> $f \colon \mathbb{R}^2 \to \mathbb{R}^2$, $f(x,y) = (x,0)$. Dann ist $\ker f = \{(0,y) \mid y \in \mathbb{R}\}$, also die $y$-Achse. Sie ist eindimensional; die Abbildung ist nicht injektiv, weil $(0,1)$ und $(0,2)$ beide auf $\mathbf{0}$ gehen.

> [!example] Matrix mit abhängigen Spalten
> $A = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$. Die Gleichung $A\mathbf{x} = \mathbf{0}$ liefert $x_1 + 2x_2 = 0$, also $\ker A = \operatorname{span}\{(2,-1)^{\mathsf{T}}\}$. Der Kern ist eindimensional, obwohl $A$ zwei Spalten hat.

> [!example] Ableitung
> Auf den Polynomen vom Grad $\le 2$ ist $\ker D$ die Menge der konstanten Polynome: $D(p) = 0$ genau dann, wenn $p(x) = c$ gilt. Der Kern ist eindimensional, mit Basis $(1)$.

> [!failure] Kein Beispiel
> $\ker f$ ist nicht die Menge der Vektoren, die **nicht** getroffen werden. Diese Menge liegt im Zielraum und ist im Allgemeinen kein Unterraum. Der Kern liegt im Definitionsraum: Er enthält die Vektoren, die auf $\mathbf{0}$ abgebildet werden.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Kern berechnen — $A\mathbf{x} = \mathbf{0}$ mit dem Gauß-Verfahren lösen, freie Variablen ablesen, eine Basis des Kerns angeben.
- **Aufgabentyp:** Injektivität prüfen — $\ker f = \{\mathbf{0}\}$ nachweisen oder einen Vektor $\neq \mathbf{0}$ im Kern finden.
- **Falle:** Der Kern liegt im Definitionsraum. Bei $f \colon \mathbb{R}^3 \to \mathbb{R}^2$ ist $\ker f$ eine Teilmenge von $\mathbb{R}^3$, auch wenn die Matrix nur zwei Zeilen hat.
- **Falle:** $\ker f = \{\mathbf{0}\}$ heißt nicht „leer“. Die Menge enthält immer den Nullvektor; entscheidend ist, ob noch etwas anderes darin liegt.
- **Falle:** Den Kern mit der Lösungsmenge eines inhomogenen Systems verwechseln. $A\mathbf{x} = \mathbf{b}$ mit $\mathbf{b} \neq \mathbf{0}$ ist kein Unterraum und nicht der Kern.
- **Falle:** Bei mehr Spalten als Zeilen ist der Kern automatisch nichttrivial — aber weil der Rang höchstens die Zeilenzahl ist, nicht weil die Spalten schon abhängig aussehen.

## Selbsttest

> [!question]- Warum ist $\ker f$ ein Unterraum?
> Es gilt $f(\mathbf{0}) = \mathbf{0}$, also liegt $\mathbf{0}$ im Kern. Für $\mathbf{u},\mathbf{v} \in \ker f$ ist $f(\mathbf{u}+\mathbf{v}) = f(\mathbf{u})+f(\mathbf{v}) = \mathbf{0}$ und $f(\lambda\mathbf{u}) = \lambda f(\mathbf{u}) = \mathbf{0}$; damit ist der Kern unter beiden Operationen abgeschlossen.

> [!question]- Was ist der Kern der Nullabbildung $f(\mathbf{v}) = \mathbf{0}$?
> Der ganze Definitionsraum $V$. Jeder Vektor wird auf $\mathbf{0}$ abgebildet, also ist $\ker f = V$. Die Abbildung ist genau dann injektiv, wenn $V = \{\mathbf{0}\}$ ist.

> [!question]- Bestimme $\ker A$ für $A = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix}$.
> Aus $x_1 + x_3 = 0$ und $x_2 + x_3 = 0$ folgt $x_1 = x_2 = -x_3$. Also ist $\ker A = \operatorname{span}\{(-1,-1,1)^{\mathsf{T}}\}$, eindimensional. Die Abbildung $\mathbb{R}^3 \to \mathbb{R}^2$ ist nicht injektiv.

## Verknüpfungen

- Braucht: [[Lineare Abbildung]], [[Untervektorraum]]
- Führt zu: [[Rang]], [[Rangsatz]], [[Injektiv]]
- In Sisyphus: —

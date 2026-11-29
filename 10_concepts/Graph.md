---
title: "Graph"
aliases: ["graph", "ungerichteter Graph", "gerichteter Graph"]
tags: [math/discrete]
status: draft
source: "RvS / DAP1"
sisyphus: ""
requires: ["[[Menge]]", "[[Kartesisches Produkt]]"]
leads_to: ["[[Grad]]", "[[Weg und Zyklus]]", "[[Baum]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RvS / DAP1

# Graph

**In einem Satz.** Ein Graph besteht aus Knoten und Kanten zwischen ihnen.

## Lesen & Schreiben

- Notation: $G = (V, E)$; $V$ Knotenmenge, $E$ Kantenmenge
- Ungerichtet: $E \subseteq \binom{V}{2}$ — Mengen $\{u,v\}$; gerichtet: $E \subseteq V \times V$ — Paare $(u,v)$
- Englisch: graph, vertices, edges; deutsch: Knoten, Kanten
- Nicht verwechseln mit: dem **Graphen einer Funktion** — das ist eine Teilmenge von $\mathbb{R}^2$, kein Netzwerk

## Definition

> [!abstract] Graph
> Ein **ungerichteter Graph** ist ein Paar $G = (V,E)$ mit einer endlichen Menge $V$ und einer Menge $E$ von zweielementigen Teilmengen von $V$. Ein **gerichteter Graph** hat stattdessen $E \subseteq V \times V$; dann heißt $(u,v)$ Kante von $u$ nach $v$.
>
> Ein Graph heißt **einfach**, wenn es keine Schleifen $(v,v)$ und keine Mehrfachkanten gibt.

## Bild

Ein Graph ist ein Straßennetz: Knoten sind Orte, Kanten sind Straßen. Ob die Straßen Einbahnstraßen sind, entscheidet gerichtet oder ungerichtet. Alles Weitere — Wege, Bäume, Kürzeste Wege — sind Fragen an dieses Netz.

## Beispiele

> [!example] Dreieck
> $V = \{1,2,3\}$, $E = \{\{1,2\},\{2,3\},\{1,3\}\}$. Drei Knoten, drei Kanten, jeder mit jedem verbunden: der vollständige Graph $K_3$.

> [!example] Pfad
> $V = \{1,2,3,4\}$, $E = \{\{1,2\},\{2,3\},\{3,4\}\}$. Eine Kette ohne Verzweigung: der Pfad $P_4$.

> [!example] Gerichtet
> $V = \{s,a,b\}$, $E = \{(s,a),(s,b),(a,b)\}$. Die Kante $(a,b)$ führt nur von $a$ nach $b$; von $b$ kommt man nicht zurück.

> [!failure] Kein Graph
> $E = \{\{1,2\},\{1,3\},\{1,2\}\}$ ist als Menge dieselbe wie $\{\{1,2\},\{1,3\}\}$ — die „doppelte“ Kante verschwindet. Für Mehrfachkanten braucht man einen Multigraphen, nicht die obige Definition.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Graph aus einer Beschreibung bauen, Nachbarschaften angeben, Anzahl der Kanten bestimmen.
- **Falle:** Gerichtet und ungerichtet mischen. Bei gerichteten Graphen ist $(u,v)$ nicht $(v,u)$.
- **Falle:** Maximalzahl der Kanten. Ein einfacher ungerichteter Graph auf $n$ Knoten hat höchstens $\binom{n}{2} = \frac{n(n-1)}{2}$ Kanten.
- **Falle:** Schleifen. In einfachen Graphen gibt es keine Kante $\{v,v\}$; wer sie zulässt, ändert Grad und Zyklenbegriff.
- **Falle:** „Graph“ mit „Funktionsgraph“ verwechseln. Gemeinsam ist nur das Wort.

## Selbsttest

> [!question]- Wie viele Kanten hat der vollständige Graph $K_5$?
> $\binom{5}{2} = 10$. Jedes der 5 Knotenpaare ist genau eine Kante.

> [!question]- Ist $\{(1,2),(2,1)\}$ in einem ungerichteten Graphen eine oder zwei Kanten?
> Eine: $\{1,2\}$ und $\{2,1\}$ sind dieselbe zweielementige Menge. In einem gerichteten Graphen wären es zwei verschiedene Kanten.

> [!question]- Warum braucht ein Multigraph eine andere Definition?
> Weil eine Menge keine doppelten Elemente kennt. Mehrfachkanten brauchen eine Multimenge oder eine Kantenmenge mit Bezeichnern.

## Verknüpfungen

- Braucht: [[Menge]], [[Kartesisches Produkt]]
- Führt zu: [[Grad]], [[Weg und Zyklus]], [[Baum]], [[Zusammenhang]]
- In Sisyphus: —

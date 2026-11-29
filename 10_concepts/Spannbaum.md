---
title: "Spannbaum"
aliases: ["spanning tree", "aufspannender Baum", "minimaler Spannbaum"]
tags: [math/discrete]
status: draft
source: "RvS / DAP1"
sisyphus: ""
requires: ["[[Baum]]", "[[Graph]]"]
leads_to: ["[[Kürzeste Wege]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RvS / DAP1

# Spannbaum

**In einem Satz.** Ein Spannbaum ist ein Baum, der alle Knoten des Graphen enthält.

## Lesen & Schreiben

- Englisch: spanning tree; mit Gewichten: minimum spanning tree (MST)
- Ein Spannbaum ist ein **Teilgraph** von $G$ mit derselben Knotenmenge
- Nicht verwechseln mit: [[Baum]] — jeder Baum ist ein Graph, ein Spannbaum ist ein Teilgraph eines vorgegebenen Graphen

## Definition

> [!abstract] Spannbaum
> Sei $G = (V,E)$ ein zusammenhängender Graph. Ein **Spannbaum** von $G$ ist ein Teilgraph $T = (V, E')$ mit $E' \subseteq E$, der ein Baum ist.
>
> Existiert genau dann, wenn $G$ zusammenhängend ist. Jeder Spannbaum hat $|V| - 1$ Kanten.

## Bild

Ein Spannbaum ist das minimale Gerüst, das alle Orte verbindet: alle Knoten bleiben, unnötige Straßen fallen weg. Bei gewichteten Graphen sucht man das billigste Gerüst — den MST — mit Kruskal (Kanten aufsteigend, Zyklus vermeiden) oder Prim (vom Start aus wachsen).

## Beispiele

> [!example] Dreieck
> $K_3$ hat drei Spannbäume, je zwei der drei Kanten. Alle haben $3-1 = 2$ Kanten.

> [!example] Vollständiger Graph
> $K_n$ hat nach Cayley $n^{n-2}$ Spannbäume. Für $n = 4$ sind das $16$.

> [!example] MST
> Gewichtete Kante mit kleinstem Gewicht gehört zu jedem MST, wenn die Gewichte paarweise verschieden sind. Kruskal nimmt sie zuerst; ein Zyklus entsteht nie, weil man Kanten mit beiden Enden in derselben Komponente überspringt.

> [!failure] Kein Spannbaum
> Ein unzusammenhängender Graph hat keinen Spannbaum: Ein Baum müsste alle Knoten verbinden, aber zwischen Komponenten existiert keine Kante. Man bekommt nur einen **Spannwald**, einen Baum pro Komponente.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Spannbaum konstruieren (BFS/DFS), Anzahl bestimmen, MST mit Kruskal oder Prim berechnen.
- **Falle:** Kanten hinzufügen, die nicht in $E$ sind. Ein Spannbaum darf nur vorhandene Kanten benutzen.
- **Falle:** „minimaler Spannbaum“ mit „kürzester Weg“ verwechseln. Der MST minimiert die Summe der Kantengewichte, nicht den Abstand zweier Knoten.
- **Falle:** Eindeutigkeit annehmen. Bei gleichen Gewichten kann es mehrere MST geben; bei paarweise verschiedenen ist er eindeutig.
- **Falle:** Knoten weglassen. Ein Spannbaum enthält **alle** Knoten, auch isolierte — nur bei zusammenhängenden Graphen gibt es überhaupt einen.

## Selbsttest

> [!question]- Wie viele Kanten hat ein Spannbaum von $K_{10}$?
> $10 - 1 = 9$. Unabhängig davon, welchen Spannbaum man wählt.

> [!question]- Warum hat ein unzusammenhängender Graph keinen Spannbaum?
> Weil ein Baum zusammenhängend ist. Ein Teilgraph kann keine Verbindung zwischen Komponenten herstellen, die im Original fehlt.

> [!question]- Ist der MST immer ein kürzester Weg zwischen zwei Knoten?
> Nein. Der MST minimiert die Gesamtsumme. Der kürzeste Weg zwischen zwei Knoten kann über andere Kanten laufen und ist eine andere Fragestellung.

## Verknüpfungen

- Braucht: [[Baum]], [[Graph]]
- Führt zu: [[Kürzeste Wege]], [[Zusammenhang]]
- In Sisyphus: —

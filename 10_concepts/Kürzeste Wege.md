---
title: "Kürzeste Wege"
aliases: ["shortest paths", "Dijkstra", "Bellman-Ford", "BFS"]
tags: [math/discrete]
status: draft
source: "RvS / DAP1"
sisyphus: ""
requires: ["[[Weg und Zyklus]]", "[[Graph]]"]
leads_to: ["[[Spannbaum]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RvS / DAP1

# Kürzeste Wege

**In einem Satz.** Kürzeste Wege berechnen den minimalen Abstand zwischen Knoten, etwa mit dem Algorithmus von Dijkstra.

## Lesen & Schreiben

- Abstand: $d(u,v) := \min\{\text{Länge eines Weges von } u \text{ nach } v\}$; $d(u,v) = \infty$, wenn kein Weg existiert
- Verfahren: **BFS** (ungewichtet), **Dijkstra** (nichtnegative Gewichte), **Bellman-Ford** (negative Kanten)
- Englisch: shortest path, single-source shortest paths
- Nicht verwechseln mit: [[Spannbaum]] — der minimiert die Summe aller Kanten, nicht einen Abstand

## Definition

> [!abstract] Kürzester Weg
> Sei $G = (V,E)$ mit Kantengewichten $w \colon E \to \mathbb{R}$. Die **Länge** eines Weges ist die Summe seiner Kantengewichte. Der **Abstand** $d(u,v)$ ist das Minimum über alle Wege von $u$ nach $v$.
>
> Dijkstra berechnet alle $d(s,v)$ für nichtnegative Gewichte; Bellman-Ford auch für negative, solange kein negativer Zyklus erreichbar ist.

## Bild

Kürzeste Wege sind das Navigationsproblem: Man kennt die Fahrzeiten jeder Straße und sucht die schnellste Route. BFS zählt Schritte (jede Kante gleich teuer), Dijkstra arbeitet mit einer Prioritätswarteschlange und „entspannt“ Kanten, Bellman-Ford wiederholt alle Kanten so oft, dass auch negative Umwege erfasst werden.

## Beispiele

> [!example] Konkreter Graph
> $s \to a$ (1), $s \to b$ (4), $a \to b$ (2), $b \to c$ (1), $a \to c$ (5). Dann
> $$
> d(s,s)=0,\quad d(s,a)=1,\quad d(s,b)=3,\quad d(s,c)=4.
> $$
> Der direkte Weg $s \to b$ kostet 4, über $a$ nur 3. Der kürzeste Weg ist nicht der mit den wenigsten Kanten.

> [!example] BFS
> Ohne Gewichte liefert BFS die Abstände in Kanten. Die Reihenfolge, in der Knoten entdeckt werden, ist bereits die Reihenfolge nach Abstand.

> [!example] Dijkstra
> Dijkstra wählt wiederholt den unbesuchten Knoten mit kleinstem vorläufigem Abstand, markiert ihn als fertig und entspannt seine Nachbarn. Bei nichtnegativen Gewichten ist ein fertiger Knoten endgültig.

> [!failure] Dijkstra mit negativen Kanten
> $s \to a$ (1), $s \to b$ (2), $b \to a$ ($-2$). Dijkstra besucht zuerst $a$ mit Abstand 1 und markiert ihn. Danach findet er über $b$ den Wert $0$ — aber $a$ ist schon fertig. Ergebnis: 1 statt 0. Dijkstra ist hier falsch, nicht ungenau.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Abstände von einer Quelle berechnen, kürzesten Weg rekonstruieren (Vorgängerzeiger), negative Kanten erkennen.
- **Falle:** Dijkstra bei negativen Gewichten. Schon eine negative Kante zerstört die Endgültigkeit.
- **Falle:** Negativer Zyklus. Dann ist der „kürzeste“ Weg unbeschränkt klein — es gibt keinen. Bellman-Ford erkennt das an einer weiteren Verbesserung in der $n$-ten Runde.
- **Falle:** Unerreichbar mit 0 verwechseln. Kein Weg heißt $d = \infty$, nicht $0$.
- **Falle:** Weg und Pfad. Bei negativen Zyklen kann ein kürzester **Weg** existieren, aber kein kürzester **Pfad**; bei nichtnegativen Gewichten stimmen beide überein.

## Selbsttest

> [!question]- Warum funktioniert BFS nur ohne Gewichte?
> BFS exploriert in Schichten und behandelt jede Kante als gleich teuer. Sobald Kanten unterschiedlich teuer sind, ist die Schichtnummer nicht mehr der Abstand.

> [!question]- Was passiert bei Dijkstra, wenn zwei Knoten denselben vorläufigen Abstand haben?
> Es ist egal, welchen man zuerst nimmt — beide sind gleich gut. Die Endgültigkeit hängt nur daran, dass kein späterer Knoten einen kleineren Abstand haben kann.

> [!question]- Wie erkennt Bellman-Ford einen negativen Zyklus?
> Nach $|V|-1$ Runden sind alle kürzesten Pfade gefunden. Verbessert eine weitere Runde noch einen Abstand, existiert ein erreichbarer negativer Zyklus.

## Verknüpfungen

- Braucht: [[Weg und Zyklus]], [[Graph]]
- Führt zu: [[Spannbaum]], [[O-Notation]]
- In Sisyphus: —

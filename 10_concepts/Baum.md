---
title: "Baum"
aliases: ["tree", "Baum (Graph)", "Wald"]
tags: [math/discrete]
status: draft
source: "RvS / DAP1"
sisyphus: ""
requires: ["[[Graph]]", "[[Weg und Zyklus]]", "[[Zusammenhang]]"]
leads_to: ["[[Spannbaum]]", "[[Strukturelle Induktion]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RvS / DAP1

# Baum

**In einem Satz.** Ein Baum ist ein zusammenhängender Graph ohne Zyklus.

## Lesen & Schreiben

- Englisch: tree; ein Graph ohne Zyklus heißt **Wald** (forest), auch wenn er nicht zusammenhängend ist
- Charakterisierung: zusammenhängend, $n-1$ Kanten, eindeutiger Pfad zwischen je zwei Knoten
- Nicht verwechseln mit: [[Spannbaum]] — der ist ein Teilgraph eines größeren Graphen

## Definition

> [!abstract] Baum
> Ein Graph $G = (V,E)$ heißt **Baum**, wenn er zusammenhängend ist und keinen Zyklus enthält.
>
> Äquivalent sind:
> 1. $G$ ist zusammenhängend und azyklisch,
> 2. $G$ ist zusammenhängend und hat $|V| - 1$ Kanten,
> 3. $G$ ist azyklisch und hat $|V| - 1$ Kanten,
> 4. zwischen je zwei Knoten gibt es genau einen Pfad.

## Bild

Ein Baum ist ein Netz ohne jede Alternative: Zwischen zwei Orten gibt es genau eine Route. Deshalb ist er maximal sparsam — jede Kante mehr erzeugt einen Zyklus, jede Kante weniger trennt das Netz. Das ist der Grund, warum Bäume in der Informatik überall dort auftauchen, wo Redundanz verboten ist.

## Beispiele

> [!example] Kleine Bäume
> Ein einzelner Knoten ist ein Baum ($0$ Kanten $= 1-1$). $P_4$ ist ein Baum. Der Stern $K_{1,3}$ mit einem Zentrum und drei Blättern ist ein Baum.

> [!example] Eindeutiger Pfad
> In $P_4$ gibt es zwischen $1$ und $4$ genau den Pfad $1,2,3,4$. Eine zweite Route würde einen Zyklus erfordern.

> [!example] Kante hinzufügen
> Verbindet man zwei Knoten eines Baums zusätzlich, entsteht genau ein Zyklus: der neue Weg plus der bereits eindeutige Pfad.

> [!failure] Kein Baum
> Das Dreieck $C_3$ ist zusammenhängend, hat aber einen Zyklus. Zwei isolierte Knoten sind azyklisch, aber nicht zusammenhängend. Und ein Dreieck plus isoliertem Knoten hat $4$ Knoten und $3$ Kanten — also $n-1$ — ist aber weder zusammenhängend noch azyklisch.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Ist das ein Baum?“ — Zusammenhängend und azyklisch prüfen, oder $n-1$ Kanten plus eine der beiden Eigenschaften.
- **Aufgabentyp:** Anzahl der Kanten bestimmen; Blätter zählen; zeigen, dass ein Graph ein Blatt hat (jeder Baum mit $n \ge 2$ hat mindestens zwei Blätter).
- **Falle:** Nur $n-1$ Kanten prüfen. Das reicht nicht allein; das Gegenbeispiel Dreieck plus isolierter Knoten zeigt es.
- **Falle:** Baum und Wald verwechseln. Ein Wald ist azyklisch, aber nicht notwendig zusammenhängend; er hat $n - c$ Kanten bei $c$ Komponenten.
- **Falle:** Wurzel und Blatt mit „Start“ und „Ende“ gleichsetzen. In einem ungerichteten Baum gibt es keine Richtung; erst eine Wurzel macht ihn zu einem Wurzelbaum.

## Selbsttest

> [!question]- Hat ein Baum mit 10 Knoten wie viele Kanten?
> Genau $9$. Die Kantenzahl ist bei Bäumen durch $|V|$ festgelegt.

> [!question]- Warum hat jeder Baum mit mindestens zwei Knoten ein Blatt?
> Wähle einen längsten Pfad. Beide Endknoten haben keinen Nachbarn außerhalb des Pfades — sonst gäbe es einen längeren Pfad oder einen Zyklus. Also haben sie Grad 1.

> [!question]- Ist ein Wald mit 6 Knoten und 2 Komponenten ein Baum?
> Nein, er ist nicht zusammenhängend. Er hat $6-2 = 4$ Kanten; jeder Baum auf 6 Knoten hätte 5.

## Verknüpfungen

- Braucht: [[Graph]], [[Weg und Zyklus]], [[Zusammenhang]]
- Führt zu: [[Spannbaum]], [[Strukturelle Induktion]]
- In Sisyphus: —

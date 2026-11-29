---
title: "Grad"
aliases: ["degree", "Knotengrad"]
tags: [math/discrete]
status: draft
source: "RvS / DAP1"
sisyphus: ""
requires: ["[[Graph]]"]
leads_to: ["[[Weg und Zyklus]]", "[[Baum]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RvS / DAP1

# Grad

**In einem Satz.** Der Grad eines Knotens ist die Anzahl der Kanten, die ihn berühren.

## Lesen & Schreiben

- Notation: $\deg(v)$; gerichtet: $\deg^+(v)$ (ausgehend), $\deg^-(v)$ (eingehend)
- Englisch: degree, in-degree, out-degree
- Nicht verwechseln mit: dem Grad eines Polynoms — gleiches Wort, anderes Objekt

## Definition

> [!abstract] Grad
> Sei $G = (V,E)$ ein ungerichteter Graph ohne Schleifen. Der **Grad** von $v \in V$ ist
> $$
> \deg(v) := |\{e \in E \mid v \in e\}|.
> $$
> Im gerichteten Graphen ist $\deg^+(v)$ die Zahl der Kanten mit Start $v$, $\deg^-(v)$ die Zahl der Kanten mit Ziel $v$.

## Bild

Der Grad zählt die Straßen, die an einem Ort anstoßen. Ein Knoten mit Grad 0 ist isoliert, mit Grad 1 ein Endpunkt, mit hohem Grad ein Kreuzungspunkt. Über alle Knoten zusammengezählt, wird jede Kante zweimal gezählt — einmal an jedem Ende.

## Beispiele

> [!example] Vollständiger Graph
> In $K_n$ hat jeder Knoten Grad $n-1$: jeder ist mit allen anderen verbunden.

> [!example] Pfad
> In $P_4$ haben die Endknoten Grad 1, die inneren Grad 2. Summe $= 6 = 2 \cdot 3$ Kanten.

> [!example] Handshake-Lemma
> Für jeden ungerichteten Graphen gilt
> $$
> \sum_{v \in V} \deg(v) = 2|E|.
> $$
> Deshalb ist die Summe aller Grade immer gerade — und die Anzahl der Knoten mit ungeradem Grad ebenfalls.

> [!failure] Kein Graph
> Die Gradfolge $(2,1,0)$ auf drei Knoten ist unmöglich: Summe $3$ ist ungerade, müsste aber $2|E|$ sein. Auch $(3,1,1)$ scheitert, weil der Knoten mit Grad 3 mit beiden anderen verbunden sein müsste — dann hätte keiner Grad 1.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Gradfolge prüfen, Handshake-Lemma anwenden, Anzahl ungerader Knoten bestimmen.
- **Falle:** Gradfolgen ohne Prüfung übernehmen. Zwei Bedingungen sind sofort nötig: Summe gerade, größter Grad $\le n-1$.
- **Falle:** Schleifen zählen doppelt (in Definitionen, die sie zulassen). Wer sie wie normale Kanten zählt, verletzt das Handshake-Lemma.
- **Falle:** Bei gerichteten Graphen $\deg^+$ und $\deg^-$ verwechseln. Die Summe der Ausgangsgrade ist $|E|$, nicht $2|E|$.
- **Falle:** „Grad“ mit „Anzahl Nachbarn“ gleichsetzen. Bei Mehrfachkanten ist der Grad größer als die Zahl der Nachbarn.

## Selbsttest

> [!question]- Kann es einen Graphen mit genau drei Knoten ungeraden Grades geben?
> Nein. Die Summe der Grade ist gerade, also ist die Anzahl ungerader Grade gerade.

> [!question]- Wie viele Kanten hat ein Graph, in dem alle 6 Knoten Grad 3 haben?
> $\sum \deg = 18 = 2|E|$, also $|E| = 9$.

> [!question]- Was ist $\deg^+(v) - \deg^-(v)$ anschaulich?
> Der Netto-Ausfluss am Knoten: wie viele Kanten mehr hinaus- als hineinführen. Summiert über alle Knoten ist er 0.

## Verknüpfungen

- Braucht: [[Graph]]
- Führt zu: [[Weg und Zyklus]], [[Baum]], [[Zusammenhang]]
- In Sisyphus: —

---
title: "Zusammenhang"
aliases: ["connectivity", "zusammenhängend", "Komponente", "stark zusammenhängend"]
tags: [math/discrete]
status: draft
source: "RvS / DAP1"
sisyphus: ""
requires: ["[[Weg und Zyklus]]", "[[Graph]]"]
leads_to: ["[[Baum]]", "[[Spannbaum]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RvS / DAP1

# Zusammenhang

**In einem Satz.** Ein Graph ist zusammenhängend, wenn zwischen je zwei Knoten ein Weg existiert.

## Lesen & Schreiben

- Englisch: connected; **Komponente**: maximale zusammenhängende Teilmenge von $V$
- Gerichtet: **stark** zusammenhängend (Wege in beide Richtungen), **schwach** (der zugrunde liegende ungerichtete Graph ist zusammenhängend)
- Nicht verwechseln mit: [[Graph]] vollständig — dort gibt es **direkte** Kanten zwischen allen Paaren

## Definition

> [!abstract] Zusammenhang
> Ein ungerichteter Graph $G = (V,E)$ heißt **zusammenhängend**, wenn für alle $u, v \in V$ ein Weg von $u$ nach $v$ existiert.
>
> Ein gerichteter Graph heißt **stark zusammenhängend**, wenn für alle $u,v$ ein gerichteter Weg $u \to v$ und einer $v \to u$ existiert; **schwach zusammenhängend**, wenn der ungerichtete Graph mit denselben Kanten zusammenhängend ist.

## Bild

Zusammenhang fragt, ob das Netz eine einzige Insel ist oder mehrere. Jede Komponente ist eine Insel; innerhalb einer Insel kommt man überall hin. Vollständig ist der stärkere Fall: Dort führt von jedem Ort eine direkte Straße zu jedem anderen — Zusammenhang erlaubt Umwege.

## Beispiele

> [!example] Pfad
> $P_4$ ist zusammenhängend: Von $1$ nach $4$ gibt es den Weg $1,2,3,4$.

> [!example] Zwei Komponenten
> $V = \{1,2,3,4\}$, $E = \{\{1,2\},\{3,4\}\}$. Die Komponenten sind $\{1,2\}$ und $\{3,4\}$; der Graph ist nicht zusammenhängend.

> [!example] Gerichtet
> $s \to a$, $a \to b$, $b \to s$ ist stark zusammenhängend. $s \to a$, $s \to b$ ist nur schwach zusammenhängend: Von $a$ kommt man nicht nach $b$.

> [!failure] Kein Zusammenhang
> Ein einzelner isolierter Knoten ist eine eigene Komponente. Ein Graph mit einem isolierten Knoten und einem zusammenhängenden Rest ist nicht zusammenhängend, egal wie viele Kanten der Rest hat.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Komponenten zählen, Zusammenhang prüfen (BFS/DFS von einem Startknoten), starken Zusammenhang testen.
- **Falle:** Zusammenhang mit Vollständigkeit verwechseln. Der Pfad $P_4$ ist zusammenhängend, aber nicht vollständig.
- **Falle:** Bei gerichteten Graphen nur eine Richtung prüfen. „Von $s$ erreicht man alle“ ist nicht stark zusammenhängend.
- **Falle:** Komponenten als beliebige Teilmengen zählen. Komponenten sind **maximal**: Man kann keinen weiteren Knoten hinzufügen, ohne den Zusammenhang zu verlieren.
- **Falle:** Ein Graph mit $n-1$ Kanten ist nicht automatisch zusammenhängend — wohl aber, wenn er zusätzlich azyklisch ist.

## Selbsttest

> [!question]- Wie viele Komponenten hat ein Graph mit 5 Knoten und keiner Kante?
> Fünf. Jeder Knoten ist allein; ein isolierter Knoten ist eine einelementige Komponente.

> [!question]- Ist ein stark zusammenhängender Graph auch schwach zusammenhängend?
> Ja. Starker Zusammenhang impliziert Wege in beide Richtungen, also erst recht einen ungerichteten Weg.

> [!question]- Warum reicht ein BFS von einem Knoten, um Zusammenhang zu prüfen?
> Erreicht BFS alle $n$ Knoten, gibt es von diesem Knoten zu jedem einen Weg — und damit zwischen je zwei Knoten einen Weg über ihn.

## Verknüpfungen

- Braucht: [[Weg und Zyklus]], [[Graph]]
- Führt zu: [[Baum]], [[Spannbaum]]
- In Sisyphus: —

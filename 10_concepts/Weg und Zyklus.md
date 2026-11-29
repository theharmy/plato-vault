---
title: "Weg und Zyklus"
aliases: ["path and cycle", "Weg", "Pfad", "Zyklus", "Kreis"]
tags: [math/discrete]
status: draft
source: "RvS / DAP1"
sisyphus: ""
requires: ["[[Graph]]", "[[Grad]]"]
leads_to: ["[[Baum]]", "[[Zusammenhang]]", "[[Kürzeste Wege]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RvS / DAP1

# Weg und Zyklus

**In einem Satz.** Ein Weg ist eine Folge benachbarter Knoten, ein Zyklus ein Weg, der zum Start zurückkehrt.

## Lesen & Schreiben

- Weg: $v_0, e_1, v_1, \dots, e_k, v_k$ mit $e_i = \{v_{i-1}, v_i\}$; **Länge** $= k$ (Anzahl der Kanten)
- **Pfad**: Weg ohne wiederholte Knoten; **Zyklus**: geschlossener Pfad mit mindestens drei Knoten
- Englisch: walk, path, cycle
- Nicht verwechseln mit: [[Kürzeste Wege]] — dort wird die Länge minimiert, hier nur die Existenz beschrieben

## Definition

> [!abstract] Weg, Pfad, Zyklus
> Ein **Weg** der Länge $k$ von $v_0$ nach $v_k$ ist eine Folge $v_0, v_1, \dots, v_k$ mit $\{v_{i-1}, v_i\} \in E$ für alle $i$.
>
> Ein **Pfad** ist ein Weg, in dem kein Knoten mehrfach vorkommt. Ein **Zyklus** ist ein Pfad $v_0, \dots, v_k$ mit $v_0 = v_k$, $k \ge 3$ und $v_1,\dots,v_{k-1}$ paarweise verschieden.

## Bild

Ein Weg ist eine Route durch das Netz, ein Pfad eine Route ohne Umweg über schon besuchte Orte. Ein Zyklus ist eine Rundfahrt, die zum Start zurückkommt, ohne unterwegs einen Ort zu wiederholen. Die Länge zählt **Kanten**, nicht Knoten — der häufigste Zählfehler.

## Beispiele

> [!example] Pfad
> In $P_4$ ist $1,2,3,4$ ein Pfad der Länge 3. Derselbe Weg rückwärts, $4,3,2,1$, ist ein anderer Weg im Sinne der Folge, aber derselbe Pfad als Menge von Kanten.

> [!example] Zyklus
> In $C_4$ mit Kanten $\{1,2\},\{2,3\},\{3,4\},\{4,1\}$ ist $1,2,3,4,1$ ein Zyklus der Länge 4.

> [!example] Geschlossener Weg, kein Zyklus
> $1,2,1$ ist ein geschlossener Weg der Länge 2, aber kein Zyklus: In einem einfachen Graphen gibt es keine Kante $\{1,1\}$, und ein Zyklus braucht drei verschiedene Knoten.

> [!failure] Kein Pfad
> $1,2,3,2,4$ ist ein Weg, aber kein Pfad: Knoten $2$ kommt zweimal vor. Wer ihn als Pfad bezeichnet, verliert die Eigenschaft, die Pfade für Beweise brauchbar macht.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Wege und Zyklen finden, Längen vergleichen, zeigen, dass ein Graph einen Zyklus enthält.
- **Falle:** Länge mit Knotenzahl verwechseln. Ein Pfad mit $k$ Knoten hat $k-1$ Kanten.
- **Falle:** Weg und Pfad gleichsetzen. Der Unterschied (Wiederholung erlaubt oder nicht) entscheidet in vielen Beweisen.
- **Falle:** Bei gerichteten Graphen die Richtung ignorieren. Ein Zyklus muss die Kanten in Pfeilrichtung durchlaufen.
- **Falle:** Eulerkreis und Hamiltonkreis verwechseln. Eulerkreis: jede **Kante** genau einmal; Hamiltonkreis: jeder **Knoten** genau einmal.

## Selbsttest

> [!question]- Wie lang ist der Weg $1,2,3,4$?
> Drei Kanten, also Länge 3. Vier Knoten, aber die Länge zählt die Schritte.

> [!question]- Kann ein Graph ohne Zyklus trotzdem einen geschlossenen Weg haben?
> In einem einfachen Graphen nein: Jeder geschlossene Weg enthält einen Zyklus (nach Entfernen von Wiederholungen). Ein geschlossener Weg der Länge 2 ist nur bei Mehrfachkanten möglich.

> [!question]- Warum verlangt die Definition eines Zyklus mindestens drei Knoten?
> Weil in einem einfachen Graphen eine Kante nicht zu sich selbst zurückführt. Zwei Knoten können nur über dieselbe Kante hin und zurück, und das ist kein Zyklus.

## Verknüpfungen

- Braucht: [[Graph]], [[Grad]]
- Führt zu: [[Baum]], [[Zusammenhang]], [[Kürzeste Wege]]
- In Sisyphus: —

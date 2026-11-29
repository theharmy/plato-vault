---
title: "Diagonalisierung"
aliases: ["diagonal argument", "Cantorsches Diagonalverfahren", "Diagonaltrick"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03 / Logik"
sisyphus: "ws26/MafI1/Vorlesungen/03a_Relationen.md"
requires: ["[[Widerspruchsbeweis]]", "[[Abzählbarkeit]]"]
leads_to: ["[[Cantors Diagonalargument]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03 / Logik

# Diagonalisierung

**In einem Satz.** Diagonalisierung konstruiert ein Objekt, das sich von jedem Element einer abzählbaren Liste in mindestens einer Stelle unterscheidet.

## Lesen & Schreiben

- Liest man: „Cantorsches Diagonalargument“, „diagonalisieren“
- Das neue Objekt $s$ ist definiert durch $s(n) := 1 - s_n(n)$ — die $n$-te Stelle von $s$ ist das Gegenteil der $n$-ten Stelle des $n$-ten Elements
- Englisch: diagonal argument
- Nicht verwechseln mit: [[Widerspruchsbeweis]] — Diagonalisierung ist eine **Konstruktion**, die im Widerspruch endet

## Definition

> [!abstract] Diagonalisierung
> Sei $S = \{s_1, s_2, s_3, \dots\}$ eine abzählbare Liste von Objekten, die jeweils eine Folge von Werten $s_i(1), s_i(2), \dots$ sind. Definiert man ein neues Objekt $s$ durch
> $$
> s(n) := \text{„anderer Wert als } s_n(n)\text{“},
> $$
> so gilt $s \neq s_k$ für jedes $k$, denn $s(k) \neq s_k(k)$.

## Bild

Schreibe die Objekte als Zeilen, die Stellen als Spalten. Die Diagonale läuft von links oben nach rechts unten. Man ändert **jede** Diagonaleintragung — und hat damit eine Zeile gebaut, die in keiner Zeile der Liste stehen kann.

```
       1  2  3  4  ...
s_1 [ 0  1  1  0  ... ]
s_2 [ 1  0  1  1  ... ]
s_3 [ 0  0  1  0  ... ]
s_4 [ 1  1  0  1  ... ]
        ↓  ↓  ↓  ↓
s   [ 1  1  0  0  ... ]   ← jedes Diagonalelement geflippt
```

## Beispiele

> [!example] Überabzählbarkeit der 0-1-Folgen
> **Behauptung.** Die Menge $S$ aller unendlichen Folgen aus $\{0,1\}$ ist nicht abzählbar.
>
> **Beweis.** Angenommen, $S = \{s_1, s_2, \dots\}$ wäre eine vollständige Liste. Definiere $s$ durch $s(n) := 1 - s_n(n)$. Dann ist $s$ eine 0-1-Folge, also $s \in S$. Für jedes $k$ gilt aber $s(k) \neq s_k(k)$, also $s \neq s_k$. Damit steht $s$ in keiner Zeile — Widerspruch zur Vollständigkeit der Liste. $\square$

> [!example] Halteproblem
> Dasselbe Muster zeigt in der Berechenbarkeit: Es gibt kein Programm, das für jedes Programm entscheidet, ob es anhält. Man nimmt an, es gäbe eines, und baut daraus ein Programm, das sich selbst diagonalisiert.

> [!failure] Keine Diagonalisierung
> „Ich kann keine vollständige Liste aller reellen Zahlen angeben, also sind sie überabzählbar.“ Das ist kein Beweis. Die Diagonalisierung muss gegen **jede** behauptete Liste funktionieren — auch gegen eine, die man selbst nicht kennt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige, dass $S$ nicht abzählbar ist“ — eine beliebige Aufzählung annehmen und ein Element konstruieren, das fehlt.
- **Falle:** Nur eine Stelle ändern. Das neue Objekt muss sich an **jeder** Stelle $n$ vom $n$-ten Listeneintrag unterscheiden.
- **Falle:** Das neue Objekt verlässt die Menge. Bei 0-1-Folgen bleibt $1 - s_n(n)$ in $\{0,1\}$; bei Dezimalzahlen muss man die $0{,}999\ldots$-Mehrdeutigkeit vermeiden (deshalb nimmt man Binärfolgen).
- **Falle:** Die Liste als endlich behandeln. Die Konstruktion läuft über alle $n \in \mathbb{N}$.
- **Falle:** Die Vollständigkeit der Liste nicht ausnutzen. Der Widerspruch entsteht erst dadurch, dass die Liste **alle** Elemente enthalten sollte.

## Selbsttest

> [!question]- Warum reicht es, eine Stelle zu ändern?
> Nicht eine — man ändert an jeder Stelle $n$ den Eintrag von $s_n$. Dadurch unterscheidet sich $s$ von **jedem** $s_n$ an dessen eigener Position.

> [!question]- Warum nimmt man 0-1-Folgen statt Dezimalzahlen?
> Weil bei Dezimalzahlen $0{,}999\ldots = 1{,}000\ldots$ gilt. Dann könnte das konstruierte Objekt trotz anderer Ziffern dieselbe Zahl sein. Binärfolgen haben dieses Problem nicht.

> [!question]- Was ist der Widerspruch genau?
> $s$ ist als 0-1-Folge in $S$, aber $s$ ist in der als vollständig angenommenen Liste nicht enthalten. Beides zusammen ist unmöglich.

## Verknüpfungen

- Braucht: [[Widerspruchsbeweis]], [[Abzählbarkeit]]
- Führt zu: [[Cantors Diagonalargument]], [[Mächtigkeit]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03a_Relationen.md`

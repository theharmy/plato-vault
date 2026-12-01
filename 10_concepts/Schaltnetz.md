---
title: "Schaltnetz"
aliases: ["combinational circuit", "combinational logic", "Schaltnetz"]
tags: [rs]
status: draft
source: "RS, VL03 (WS26/27)"
sisyphus: "ws26/RS/Vorlesungen/VL03.pdf"
requires: ["[[Gatter]]", "[[Wahrheitstabelle]]"]
leads_to: ["[[Addierer]]", "[[Karnaugh-Veitch-Diagramm]]", "[[Schaltwerk]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RS, VL03 (WS26/27)

# Schaltnetz

**In einem Satz.** Ein Schaltnetz ist eine Schaltung aus Gattern, deren Ausgänge eindeutig durch die aktuellen Eingänge bestimmt sind.

## Lesen & Schreiben

- Liest man: „Schaltnetz für $f$“, „das Netz hat Tiefe 3“, „Fan-In des ODER-Gatters“
- Symbole: $f \colon B^n \to B^m$, Gatter, Verbindungen; $B = \{0,1\}$
- Englisch: combinational circuit · logic network
- Nicht verwechseln mit: [[Schaltwerk]] — dort gibt es Rückkopplung und einen Zustand

## Definition

> [!abstract] Schaltnetz — Kap. 4
> Ein Schaltnetz entsteht durch gerichtetes Verbinden von Gattern. Jeder Gattereingang wird mit einer Variablen, einer Konstanten oder dem Ausgang eines anderen Gatters belegt. Die Verdrahtung ist kreisfrei: Kein gerichteter Weg führt von einem Gatterausgang zurück zu einem Eingang desselben Gatters.
>
> Damit ist der Ausgangsvektor eine boolesche Funktion der aktuellen Eingaben allein:
> $$
> \mathbf{y} = f(\mathbf{x}), \qquad f \colon B^n \to B^m.
> $$
> Es gibt keinen inneren Zustand. Die Ausgabe hängt nicht davon ab, welche Eingaben früher angelegen haben.
>
> Bewertet wird ein Schaltnetz durch:
> - **Größe** — Anzahl der Gatter, bestimmt Kosten und Verlustleistung,
> - **Tiefe** — Länge des längsten gerichteten Wegs von einem Eingang zu einem Ausgang, bestimmt die Schaltzeit,
> - **Fan-In** — Anzahl der Eingänge eines Gatters,
> - **Fan-Out** — Anzahl der Eingänge, die ein Gatterausgang treibt, also der ausgehenden Verbindungen.

> [!info] Varianten
> Die Vorlesung zeichnet Schaltnetze von links nach rechts oder von oben nach unten. Die Kreisfreiheit bezieht sich auf die gerichteten Wege, nicht auf die Zeichnung.

## Bild

Ein Schaltnetz ist ein gerichteter azyklischer Graph: Signale laufen nur vorwärts, nie im Kreis. Die Tiefe ist die längste Kette, die ein Signal durchlaufen muss; sie begrenzt die Geschwindigkeit. Die Größe ist die Summe der Bauteile; sie begrenzt die Kosten. Beide Ziele widerstreiten sich, denn eine sehr flache Realisierung braucht oft viele Gatter.

## Beispiele

> [!example] Zweistufige DNF
> Für $f(x,y) = \neg x \land y \lor x \land \neg y$ liefert die DNF direkt ein Netz: erste Ebene negiert $x$ und $y$, zweite Ebene bildet die beiden Minterme, dritte Ebene disjungiert sie. Bei unbeschränktem Fan-In hat das Netz die Tiefe 3. Die Größe wächst mit der Zahl der Minterme, nicht mit der Zahl der Variablen.

> [!example] 2:1-Multiplexer
> Ein 2:1-Multiplexer wählt mit $s$ zwischen $x_0$ und $x_1$:
> $$
> y = (\neg s \land x_0) \lor (s \land x_1).
> $$
> Das sind ein Negationsgatter, zwei UND-Gatter und ein ODER-Gatter. Zählt man die Negation als eigene Ebene, ist die Tiefe 3; steht $\neg s$ bereits zur Verfügung, sind es 2. Der Aufbau ist ein kleines Schaltnetz, weil $y$ allein von $s, x_0, x_1$ abhängt.

> [!failure] Flimmerschaltung
> Wird der Ausgang eines ODER-Gatters über ein NICHT-Gatter auf seinen eigenen Eingang zurückgeführt, entsteht ein Kreis. Der Ausgang kann sich dann bei konstanten Eingaben ständig ändern; er ist keine eindeutige Funktion der Eingaben. Eine solche Schaltung ist kein Schaltnetz, sondern ein Schaltwerk mit unkontrolliertem Verhalten.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Aus einer DNF oder KNF ein Schaltnetz zeichnen und Größe sowie Tiefe bestimmen.
- **Aufgabentyp:** Prüfen, ob eine gegebene Schaltung ein Schaltnetz ist — dazu jeden Weg auf Rückführung untersuchen.
- **Falle:** Du verwechselst Tiefe und Größe. Die Tiefe ist der längste Pfad, nicht die Anzahl aller Gatter; ein Netz mit 20 Gattern kann Tiefe 4 haben.
- **Falle:** Du zählst Fan-In und Fan-Out des gesamten Netzes. Beide Begriffe gehören zu einem einzelnen Gatter beziehungsweise einem Ausgang.
- **Falle:** Du übersiehst eine Rückkopplung, weil sie im Schaltbild versteckt ist. Ein einziger gerichteter Kreis genügt, um die Zustandsfreiheit zu zerstören.
- **Falle:** Du hältst die DNF-Realisierung für automatisch klein. Sie ist immer möglich, aber ihre Breite wächst exponentiell mit der Zahl der Einsen.

## Selbsttest

> [!question]- Warum darf ein Schaltnetz keinen Kreis enthalten?
> Weil der Ausgang sonst von sich selbst abhinge. Bei realen Gatterlaufzeiten entsteht ein Schwingen, und der Ausgang ist keine Funktion der aktuellen Eingaben mehr.

> [!question]- Hat ein Netz mit 7 Gattern und Tiefe 4 auf dem längsten Weg genau 7 Gatter?
> Nein. Die Tiefe zählt die Gatter auf dem längsten gerichteten Weg; die übrigen Gatter liegen auf kürzeren Wegen.

> [!question]- Ist jede boolesche Funktion als Schaltnetz realisierbar?
> Ja, etwa über ihre DNF. Bei unbeschränktem Fan-In genügen drei Ebenen: Negation, Konjunktion der Minterme, Disjunktion.

## Verknüpfungen

- Braucht: [[Gatter]], [[Wahrheitstabelle]]
- Führt zu: [[Addierer]], [[Karnaugh-Veitch-Diagramm]], [[Schaltwerk]]
- In Sisyphus: `ws26/RS/Vorlesungen/VL03.pdf`

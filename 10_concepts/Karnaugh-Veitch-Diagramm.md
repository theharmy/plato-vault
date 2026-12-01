---
title: "Karnaugh-Veitch-Diagramm"
aliases: ["Karnaugh map", "KV-Diagramm", "KV map"]
tags: [rs]
status: draft
source: "RS, VL05 (WS26/27)"
sisyphus: "ws26/RS/Vorlesungen/VL05.pdf"
requires: ["[[Wahrheitstabelle]]", "[[Schaltnetz]]"]
leads_to: ["[[Quine-McCluskey]]", "[[Programmierbare Bausteine]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RS, VL05 (WS26/27)

# Karnaugh-Veitch-Diagramm

**In einem Satz.** Ein Karnaugh-Veitch-Diagramm ist eine tabellarische Anordnung der Wahrheitstabelle, in der benachbarte Einsen zu Blöcken zusammengefasst werden.

## Lesen & Schreiben

- Liest man: „KV-Diagramm für $f$“, „Block der Größe 4“, „die Ränder sind benachbart“
- Symbole: Zellen für Belegungen, Einsen für $f = 1$, leere Zellen für $f = 0$, „$-$“ oder „$*$“ für Don't-care
- Englisch: Karnaugh map · KV map · prime implicant
- Nicht verwechseln mit: [[Wahrheitstabelle]] — dort ist die Zeilenreihenfolge binär, hier Gray-Code

## Definition

> [!abstract] Karnaugh-Veitch-Diagramm — Kap. 6
> Für $f \colon B^n \to B$ mit $n \le 4$ werden die $2^n$ Belegungen in ein Rechteck geschrieben. Bei $n = 4$ ist das eine $4 \times 4$-Matrix: Die Spalten sind mit Belegungen von $x_1x_2$, die Zeilen mit Belegungen von $x_3x_4$ beschriftet. Bei $n = 3$ entfallen zwei Zeilen, bei $n = 2$ zwei Spalten.
>
> Die Beschriftung folgt dem **Gray-Code**: Benachbarte Spalten und benachbarte Zeilen unterscheiden sich in genau einem Bit. Die Nachbarschaft ist **zyklisch** — die erste und die letzte Spalte sind benachbart, ebenso die erste und die letzte Zeile.
>
> In die Zellen werden die Funktionswerte eingetragen. Gesucht werden Rechtecke aus Einsen, deren Seitenlängen Zweierpotenzen sind, also 1, 2 oder 4. Ein solcher Block entspricht einer Konjunktion der Literale, die in allen Zellen des Blocks konstant sind. Die Disjunktion der Blockterme ist ein Polynom für $f$; je größer die Blöcke, desto weniger Literale bleiben übrig.
>
> Don't-care-Zellen dürfen wie Einsen verwendet werden, müssen aber nicht überdeckt werden.

> [!info] Varianten
> Das Verfahren ist für mehr als vier Variablen prinzipiell möglich, wird aber unübersichtlich. Deshalb dient es vor allem als anschauliches Werkzeug; für viele Variablen übernimmt [[Quine-McCluskey]] die systematische Berechnung.

## Bild

Das KV-Diagramm ist eine Landkarte der Einsen, auf der Nachbarschaft „fast gleiche Belegung“ bedeutet. Zwei benachbarte Einsen lassen sich zu einem Term zusammenfassen, in dem eine Variable wegfällt; ein Block aus vier Einsen lässt zwei Variablen weg. Ziel ist, alle Einsen mit möglichst wenigen, möglichst großen Blöcken zu überdecken.

## Beispiele

> [!example] Drei Variablen, Block der Größe 4
> Für $f(x,y,z) = \sum m(0,1,4,5)$ steht in den Zellen $000, 001, 100, 101$ eine Eins. In der Anordnung mit Zeilen $x = 0,1$ und Spalten $yz = 00,01,11,10$ bilden diese vier Zellen ein $2 \times 2$-Rechteck über beide Zeilen und die ersten beiden Spalten. In ihm ist $y = 0$ konstant, $x$ und $z$ variieren. Der Block liefert den Term $\neg y$, also $f = \neg y$.

> [!example] Vier Variablen, zyklische Ecken
> Für $f(w,x,y,z) = \sum m(0,2,8,10)$ sind die Zellen $(wx,yz) = (00,00), (00,10), (10,00), (10,10)$ belegt. Das sind die vier Ecken des Diagramms. Weil erste und letzte Spalte sowie erste und letzte Zeile benachbart sind, bilden sie einen zusammenhängenden $2 \times 2$-Block. Konstant sind $x = 0$ und $z = 0$, also $f = \neg x \land \neg z$.

> [!example] Block der Größe 2
> Stehen nur die Zellen $011$ und $111$ auf Eins, unterscheiden sie sich allein in $x$. Der Block der Größe 2 liefert $y \land z$, weil $y = 1$ und $z = 1$ in beiden Zellen gelten. Die Variable $x$ fällt weg.

> [!failure] Diagonale Nachbarn
> Die Zellen $0000$ und $0011$ liegen diagonal und unterscheiden sich in zwei Bits. Sie sind keine Nachbarn. Wer sie dennoch zu einem Block zusammenfasst, streicht zwei Variablen und erhält einen Term, der auch $0001$ und $0010$ überdeckt — Zellen, die möglicherweise 0 sind. Das Ergebnis ist dann keine Darstellung von $f$ mehr.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** DNF in ein KV-Diagramm eintragen und daraus ein Minimalpolynom ablesen.
- **Aufgabentyp:** Prüfen, ob ein gegebener Block zulässig ist, und sein Literalprodukt angeben.
- **Falle:** Du behandelst nur waagerechte und senkrechte Nachbarn. Auch die Ränder sind zyklisch verbunden; Ecken können zusammengehören.
- **Falle:** Du bildest Blöcke mit drei Zellen. Zulässig sind nur Seitenlängen 1, 2, 4; eine Dreiergruppe ist kein Block.
- **Falle:** Du überdeckst Einsen mehrfach, obwohl ein größerer Block sie schon abdeckt. Überlappungen sind erlaubt, aber unnötige Blöcke kosten Gatter.
- **Falle:** Du zählst die Zeilen in Binärreihenfolge. Die Spalten- und Zeilenbeschriftung muss Gray-Code sein, sonst stimmt die Nachbarschaft nicht.
- **Falle:** Du nutzt Don't-cares als zwingende Einsen. Sie dürfen helfen, müssen aber nicht überdeckt werden.

## Selbsttest

> [!question]- Warum sind im KV-Diagramm erste und letzte Spalte benachbart?
> Weil ihre Beschriftungen sich im Gray-Code nur in einem Bit unterscheiden. Die Nachbarschaft ist zyklisch definiert; der Rand ist keine Trennlinie.

> [!question]- Wie viele Literale hat der Term eines Blocks mit 4 Zellen bei 4 Variablen?
> Zwei. Ein Block halbiert die Zahl der freien Variablen pro Verdopplung: Aus 4 Variablen werden bei 4 Zellen $4 - \log_2 4 = 2$ Literale.

> [!question]- Darf ein KV-Block aus einer einzigen Eins bestehen?
> Ja. Einzelne Einsen sind Blöcke der Größe 1 und liefern einen Minterm mit allen Variablen; das ist nötig, wenn keine Nachbarin verfügbar ist.

## Verknüpfungen

- Braucht: [[Wahrheitstabelle]], [[Schaltnetz]]
- Führt zu: [[Quine-McCluskey]], [[Programmierbare Bausteine]]
- In Sisyphus: `ws26/RS/Vorlesungen/VL05.pdf`

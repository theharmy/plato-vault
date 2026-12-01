---
title: "Bistabile Kippstufe"
aliases: ["flip-flop", "Latch", "bistable multivibrator", "RS-Flipflop", "D-Flipflop"]
tags: [rs]
status: draft
source: "RS, VL07 (WS26/27)"
sisyphus: "ws26/RS/Vorlesungen/VL07.pdf"
requires: ["[[Gatter]]", "[[Schaltnetz]]"]
leads_to: ["[[Schaltwerk]]", "[[Zustandsautomat]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RS, VL07 (WS26/27)

# Bistabile Kippstufe

**In einem Satz.** Eine bistabile Kippstufe ist eine Schaltung mit zwei stabilen Zuständen, die ein Bit speichert.

## Lesen & Schreiben

- Liest man: „NAND-Kippstufe“, „RS-Flip-Flop“, „D-Flip-Flop“, „Latch“, „der Zustand wird gehalten“
- Symbole: Setzen $S$, Rücksetzen $R$, Daten $D$, Takt $T$ oder $\mathrm{Clk}$, Ausgang $Q$, invertierter Ausgang $\overline{Q}$
- Englisch: bistable multivibrator · latch · flip-flop
- Nicht verwechseln mit: [[Schaltwerk]] — die Kippstufe ist ein Baustein, das Schaltwerk die Gesamtschaltung

## Definition

> [!abstract] Bistabile Kippstufe — Kap. 8
> Eine bistabile Kippstufe besteht aus zwei rückgekoppelten Gattern, meist zwei NAND- oder zwei NOR-Gattern. Sie hat zwei stabile Zustände, die als 0 und 1 interpretiert werden; durch geeignete Eingaben lässt sich zwischen ihnen wechseln, durch Halteeingaben bleibt der Zustand erhalten.
>
> **NAND-Kippstufe.** Mit den Eingängen $R,S$ und den Ausgängen $P,Q$ gilt:
>
> | $R$ | $S$ | $P$ | $Q$ | Bedeutung |
> |---|---|---|---|---|
> | 0 | 1 | 1 | 0 | setzen |
> | 1 | 0 | 0 | 1 | rücksetzen |
> | 1 | 1 | $P$ | $Q$ | halten |
> | 0 | 0 | 1 | 1 | verboten |
>
> **RS-Flip-Flop.** Werden $R$ und $S$ über NAND-Gatter mit dem Takt $T$ geführt, ist der Zustandswechsel getaktet. Die Zustandstabelle lautet dann:
>
> | $R$ | $S$ | $Q$ | Bedeutung |
> |---|---|---|---|
> | 0 | 0 | $Q$ | halten |
> | 0 | 1 | 1 | setzen |
> | 1 | 0 | 0 | rücksetzen |
> | 1 | 1 | — | verboten |
>
> **D-Flip-Flop.** Ein einziger Dateneingang $D$; der Ausgang übernimmt den Wert zeitversetzt: $Q' = D$. Der Buchstabe D steht für englisch *delay*.
>
> **JK-Flip-Flop.** Bei $J = K = 0$ wird gehalten, bei $01$ rückgesetzt, bei $10$ gesetzt, bei $11$ invertiert. Das **T-Flip-Flop** hat nur einen Eingang: $T = 0$ hält, $T = 1$ invertiert.

> [!info] Varianten
> Die Vorlesung nennt die ungetaktete Kippstufe auch *Latch*; getaktete Varianten heißen *Flip-Flop*. Ein Latch ist pegelgesteuert und durchlässig, solange der Takt aktiv ist; ein Flip-Flop übernimmt den Wert an einer Flanke. Die digital-logische Ebene abstrahiert von diesem technischen Unterschied.

## Bild

Zwei invertierende Gatter, die sich gegenseitig speisen, verstärken jede kleine Unsymmetrie, bis einer der beiden stabilen Zustände erreicht ist. Deshalb „kippt“ die Schaltung und bleibt dann stehen. Der gespeicherte Wert ist die Rückkopplung selbst: Es gibt keinen separaten Speicherkondensator, nur die stabile Selbstbestätigung des Kreises.

## Beispiele

> [!example] Setzen und Halten
> Die NAND-Kippstufe befinde sich im Zustand $P = 0$, $Q = 1$. Mit $(R,S) = (0,1)$ wird $P = 1$ und $Q = 0$; die Schaltung ist gesetzt. Wechselt man anschließend auf $(R,S) = (1,1)$, bleiben $P = 1$ und $Q = 0$ erhalten. Der Zustand wird also ohne weitere Eingabe gespeichert.

> [!example] RS-Flip-Flop mit Takt
> Bei aktivem Takt setzt $(R,S) = (0,1)$ den Ausgang auf 1 und $(1,0)$ auf 0. Die Eingabe $(0,0)$ lässt den Ausgang unverändert. Die Eingabe $(1,1)$ ist gesperrt, weil sie beide internen NAND-Gatter freigibt und den Zustand unbestimmt macht.

> [!example] D-Flip-Flop als Verzögerung
> Liegt $D = 1$ an, übernimmt der Ausgang nach dem nächsten Takt $Q = 1$; bei $D = 0$ wird $Q = 0$. Der Ausgang zeigt also den vorherigen Eingabewert. Hintereinandergeschaltete D-Flip-Flops bilden ein Schieberegister, weil jedes Bit um einen Takt weitergereicht wird.

> [!failure] Vertauschte Verbote
> Bei der ungetakteten NAND-Kippstufe ist $(R,S) = (0,0)$ verboten, weil beide Ausgänge auf 1 gehen. Beim getakteten RS-Flip-Flop ist dagegen $(R,S) = (1,1)$ verboten. Die beiden Tabellen sehen ähnlich aus, gehören aber zu unterschiedlichen Schaltungen; ein Vertauschen führt zu falschen Halte- und Setzbedingungen.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Zustandstabelle einer Kippstufe aufstellen und daraus Setzen, Rücksetzen und Halten ablesen.
- **Aufgabentyp:** D-, JK- oder T-Flip-Flop aus einem RS-Flip-Flop herleiten.
- **Falle:** Du verwechselst das Verbot der NAND-Kippstufe mit dem des RS-Flip-Flops. Bei der NAND-Kippstufe ist $00$ verboten, beim getakteten RS-Flip-Flop $11$.
- **Falle:** Du hältst $Q$ und $\overline{Q}$ für unabhängig. Sie sind komplementär; beide zugleich 1 ist genau der verbotene Zustand.
- **Falle:** Du liest das D-Flip-Flop als kombinatorische Verbindung $Q = D$. Der Ausgang folgt erst mit dem nächsten Takt, deshalb *delay*.
- **Falle:** Du behandelst ein Latch wie ein flankengesteuertes Flip-Flop. Ein Latch ist durchlässig, solange der Taktpegel aktiv ist.
- **Falle:** Du erwartest, dass ein JK-Flip-Flop bei $11$ einen definierten festen Wert annimmt. Es invertiert den aktuellen Zustand.

## Selbsttest

> [!question]- Warum speichert eine rückgekoppelte NAND-Kippstufe ein Bit?
> Weil sie zwei stabile Zustände hat, in denen sich die Ausgänge gegenseitig bestätigen. Bei Halteeingang bleibt der erreichte Zustand erhalten, bis ein Setz- oder Rücksetzsignal ihn ändert.

> [!question]- Was ist der Unterschied zwischen Latch und Flip-Flop?
> Ein Latch ist pegelgesteuert und während des aktiven Pegels durchlässig. Ein Flip-Flop übernimmt den Wert nur zu einer Taktflanke und ist dazwischen gesperrt.

> [!question]- Warum invertiert das JK-Flip-Flop bei $J = K = 1$?
> Weil diese Eingabe bewusst als Toggle definiert ist: Statt des beim RS-Flip-Flop verbotenen Zustands wird der gespeicherte Wert umgeschaltet. Das T-Flip-Flop nutzt genau dieses Verhalten.

## Verknüpfungen

- Braucht: [[Gatter]], [[Schaltnetz]]
- Führt zu: [[Schaltwerk]], [[Zustandsautomat]]
- In Sisyphus: `ws26/RS/Vorlesungen/VL07.pdf`

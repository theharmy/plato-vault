---
title: "Addierer"
aliases: ["adder", "Halbaddierer", "Volladdierer", "half adder", "full adder"]
tags: [rs]
status: draft
source: "RS, VL04 (WS26/27)"
sisyphus: "ws26/RS/Vorlesungen/VL04.pdf"
requires: ["[[Schaltnetz]]", "[[Gatter]]"]
leads_to: ["[[Schaltwerk]]", "[[Programmierbare Bausteine]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RS, VL04 (WS26/27)

# Addierer

**In einem Satz.** Ein Addierer ist ein Schaltnetz, das zwei Binärzahlen bitweise addiert und den Übertrag weiterreicht.

## Lesen & Schreiben

- Liest man: „Halbaddierer“, „Volladdierer“, „Ripple-Carry“, „Carry Look-Ahead“
- Symbole: Summenbit $s_i$, Übertrag $c_i$ (engl. carry), Generate $g_i$, Propagate $p_i$
- Englisch: adder · half adder · full adder · carry
- Nicht verwechseln mit: [[Schaltwerk]] — der reine Addierer ist zustandslos; ein Serienaddierer speichert den Übertrag

## Definition

> [!abstract] Addierer — Kap. 5
> **Halbaddierer (HA).** Addiert zwei Bits $x,y$ ohne eingehenden Übertrag:
> $$
> s = x \oplus y, \qquad c = x \land y.
> $$
> Das Summenbit $s$ ist die Antivalenz, der Übertrag $c$ die Konjunktion.
>
> **Volladdierer (VA).** Addiert zwei Bits und den eingehenden Übertrag $c_{\mathrm{in}}$:
> $$
> s = x \oplus y \oplus c_{\mathrm{in}}, \qquad
> c_{\mathrm{out}} = (x \land y) \lor (x \land c_{\mathrm{in}}) \lor (y \land c_{\mathrm{in}}).
> $$
> Gleichwertig ist $c_{\mathrm{out}} = (x \land y) \lor ((x \oplus y) \land c_{\mathrm{in}})$.
>
> **Ripple-Carry-Addierer.** $n$ Volladdierer werden verkettet; der Übertrag $c_i$ geht in die nächste Stelle. Das ist klein, aber der Übertrag muss die ganze Kette durchlaufen, deshalb wächst die Tiefe linear mit $n$.
>
> **Carry-Look-Ahead (CLA).** Mit
> $$
> g_i = x_i \land y_i, \qquad p_i = x_i \oplus y_i, \qquad c_{i+1} = g_i \lor (p_i \land c_i)
> $$
> werden die Überträge parallel vorausberechnet. Der CLA ist flacher, aber deutlich größer.

> [!info] Varianten
> Die Addition im Zweierkomplement benutzt denselben Addierer; das Ergebnis ist bei ignoriertem Überlauf korrekt. Details stehen unter `Zahlensysteme/zweierkomplementdarstellung.md`. Die Addition von Gleitkommazahlen ist ein eigener Algorithmus mit Ausrichten, Addieren und Normalisieren; siehe `Zahlensysteme/gleitkommadarstellung.md`.

## Bild

Der Addierer ist der elementare Rechenbaustein: Aus zwei Bitfolgen wird stellenweise addiert, und ein einzelnes Übertragsbit wandert nach links. Beim Ripple-Carry ist dieser Weg die Engstelle — wie eine Welle, die von der niederwertigsten zur höchstwertigen Stelle läuft. Der CLA bezahlt die geringere Tiefe mit vielen zusätzlichen Gattern.

## Beispiele

> [!example] Halbaddierer: $1 + 1$
> Mit $x = 1$, $y = 1$ gilt $s = 1 \oplus 1 = 0$ und $c = 1 \land 1 = 1$. Das Ergebnis ist binär $10$, also die Dezimalzahl 2. Der Übertrag ist genau dann 1, wenn beide Summanden 1 sind.

> [!example] Ripple-Carry: $0110 + 0011$
> Stelle 0: $0+1 = 1$, Übertrag 0. Stelle 1: $1+1 = 0$, Übertrag 1. Stelle 2: $1+0+1 = 0$, Übertrag 1. Stelle 3: $0+0+1 = 1$, Übertrag 0. Ergebnis: $1001$, also $6 + 3 = 9$. Der Übertrag läuft von rechts nach links durch die Kette.

> [!example] CLA-Überträge
> Für dieselbe Addition gilt $g_0 = 0$, $p_0 = 1$; $g_1 = 1$, $p_1 = 0$; $g_2 = 0$, $p_2 = 1$; $g_3 = 0$, $p_3 = 0$. Mit $c_0 = 0$ folgt $c_1 = 0$, $c_2 = 1$, $c_3 = 1$, $c_4 = 0$. Die Überträge stehen früher fest, weil sie nicht nacheinander durch die Kette laufen müssen.

> [!failure] Halbaddierer in der Kette
> Wer jede Stelle mit einem Halbaddierer rechnet, ignoriert den eingehenden Übertrag. Bei $11 + 01$ liefert die niedrigste Stelle $0$ mit Übertrag 1; die nächste Stelle rechnet $1+0 = 1$ und verwirft den Übertrag. Das Ergebnis $10$ ist falsch, richtig wäre $100$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Wahrheitstafel eines HA oder VA aufstellen und daraus die DNF für $s$ und $c_{\mathrm{out}}$ ableiten.
- **Aufgabentyp:** Größe und Tiefe eines Ripple-Carry-Addierers für $n$ Bits bestimmen.
- **Aufgabentyp:** Generate und Propagate berechnen und daraus die Überträge eines CLA herleiten.
- **Falle:** Du setzt für die niedrigste Stelle einen Volladdierer mit $c_{\mathrm{in}} = 1$. Der eingehende Übertrag ist dort 0, sofern nichts anderes vorgegeben ist.
- **Falle:** Du verwechselst Summenbit und Übertrag. $s$ ist die Parität der Einsen, $c_{\mathrm{out}}$ die Mehrheit.
- **Falle:** Du hältst den CLA für kostenlos. Er spart Tiefe, kostet aber wesentlich mehr Gatter; bei kleiner Bitbreite kann der Ripple-Carry günstiger sein.
- **Falle:** Du addierst vorzeichenbehaftete Zahlen mit eigenem Vorzeichenbit. Im Zweierkomplement wird ohne Sonderbehandlung addiert; nur der Überlauf muss geprüft werden.

## Selbsttest

> [!question]- Warum braucht ein Volladdierer drei Eingänge?
> Weil neben den beiden Summandenbits der Übertrag aus der vorherigen Stelle hinzukommt. Der Halbaddierer kennt diesen Übertrag nicht.

> [!question]- Wie viele Volladdierer hat ein 8-Bit-Ripple-Carry-Addierer?
> Acht, einen pro Bitstelle. Der Übertrag der Stelle $i$ ist Eingang der Stelle $i+1$.

> [!question]- Was bedeutet $g_i = 1$ beim CLA?
> Dass Stelle $i$ unabhängig vom eingehenden Übertrag einen Übertrag erzeugt, weil beide Summandenbits 1 sind. $p_i = 1$ heißt dagegen: Ein eingehender Übertrag wird weitergereicht.

## Verknüpfungen

- Braucht: [[Schaltnetz]], [[Gatter]]
- Führt zu: [[Schaltwerk]], [[Programmierbare Bausteine]]
- In Sisyphus: `ws26/RS/Vorlesungen/VL04.pdf`

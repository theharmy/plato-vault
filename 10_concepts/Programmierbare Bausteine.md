---
title: "Programmierbare Bausteine"
aliases: ["programmable logic device", "PLD", "PLA", "PAL", "FPGA"]
tags: [rs]
status: draft
source: "RS, VL06 (WS26/27)"
sisyphus: "ws26/RS/Vorlesungen/VL06.pdf"
requires: ["[[Schaltnetz]]", "[[Quine-McCluskey]]"]
leads_to: ["[[Schaltwerk]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RS, VL06 (WS26/27)

# Programmierbare Bausteine

**In einem Satz.** Programmierbare Bausteine sind Chips, deren interne AND-/OR-Verknüpfungen nachträglich festgelegt werden können.

## Lesen & Schreiben

- Liest man: „PLA“, „PAL“, „GAL“, „CPLD“, „FPGA“, „programmierbares logisches Feld“
- Symbole: $n$ Eingänge, $m$ Ausgänge, $k$ Spalten; Grundbaustein vom Typ $t \in \{0,1,2,3\}$
- Englisch: programmable logic array (PLA) · programmable array logic (PAL) · field programmable gate array (FPGA)
- Nicht verwechseln mit: [[Schaltnetz]] — der Baustein ist die universelle Hardware, das Schaltnetz die darin realisierte Funktion

## Definition

> [!abstract] Programmierbare Bausteine — Kap. 7
> Ein **PLA** ist ein rechteckiges Feld aus Grundbausteinen mit zwei Eingängen $x,y$ und zwei Ausgängen $f_1,f_2$. Jeder Baustein hat einen von vier Typen:
>
> | Typ | Name | $f_1(x,y)$ | $f_2(x,y)$ |
> |---|---|---|---|
> | 0 | Identer | $y$ | $x$ |
> | 1 | Addierer | $x \lor y$ | $x$ |
> | 2 | Multiplizierer | $y$ | $x \land y$ |
> | 3 | Negat-Multiplizierer | $y$ | $x \land \neg y$ |
>
> Die Typen sind funktional vollständig: Typ 2 liefert die Konjunktion, Typ 1 die Disjunktion, Typ 3 die Negation bei konstantem $x = 1$.
>
> Ein PLA für $f \colon B^n \to B^m$ hat $n+m$ Zeilen und $k$ Spalten. In den oberen $n$ Zeilen liegen die Eingabevariablen, in den unteren $m$ Zeilen die Konstante 0. Oben in den Spalten liegt die Konstante 1. Der obere Teil bildet mit den Typen 0, 2 und 3 Monome; der untere Teil disjungiert sie mit den Typen 0 und 1. Jede Spalte realisiert ein Monom, jede untere Zeile eine Ausgabe.
>
> **Varianten.** PAL: nur das UND-Array ist programmierbar, das ODER-Array ist fest, meist einmal programmierbar. GAL: wie PAL, aber elektrisch löschbar. CPLD: programmierbare UND-/ODER-Matrix mit Rückkopplung und Ein-/Ausgaberegistern. FPGA: wie CPLD, aber der Grundbaustein kann beliebige Funktionen realisieren.

> [!info] Varianten
> Ein PLA mit $n+m$ Zeilen und $2^n$ Spalten kann als ROM für $2^n$ Wörter der Länge $m$ dienen. Die Adressvariablen wählen genau eine Spalte aus; in den unteren Zeilen stehen die gespeicherten Bits.

## Bild

Ein PLA ist eine programmierbare Wahrheitstabelle in Hardware: Die obere Ebene bildet aus den Eingaben Produktterme, die untere Ebene summiert ausgewählte Terme auf. Programmieren heißt, an den Kreuzungspunkten Verbindungen zu setzen oder zu trennen. Deshalb motiviert ein kleines Minimalpolynom ein kleines PLA — wenige Monome bedeuten wenige Spalten.

## Beispiele

> [!example] Zwei Funktionen in einem PLA
> Für
> $$
> f_1 = x_1x_2 \lor \neg x_1x_3, \qquad
> f_2 = x_1x_2 \lor x_2x_3
> $$
> werden die Monome $x_1x_2$, $\neg x_1x_3$ und $x_2x_3$ benötigt. Das sind drei Spalten; mit $n = 3$ Eingängen und $m = 2$ Ausgängen braucht das PLA $3+2 = 5$ Zeilen. Das Monom $x_1x_2$ wird in einer Spalte gebildet und von beiden Ausgabezeilen genutzt. Diese Mehrfachnutzung ist der Grund, warum ein PLA nicht einfach zwei getrennte Minimalpolynome realisieren muss.

> [!example] PLA als ROM
> Acht Wörter der Länge 4 lassen sich in einem PLA mit $3+4 = 7$ Zeilen und $2^3 = 8$ Spalten speichern. Die drei Adressbits wählen eine der acht Spalten aus; die vier unteren Zeilen geben die vier Bits des Wortes aus. Bei Adresse $101$ wird die Spalte mit der Nummer 5 gelesen. Der Speicher ist fest, die Adressierung ist ein Schaltnetz.

> [!failure] PAL mit voll programmierbarem ODER-Teil
> Bei einem PAL ist nur das UND-Array programmierbar; das ODER-Array ist fest verdrahtet. Wer ein PAL wie ein PLA behandelt und beliebige ODER-Verknüpfungen annimmt, beschreibt eine andere Hardware. Die Einschränkung ist der Preis für einfachere, günstigere Chips.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Eine Funktion als Polynom in ein PLA eintragen und die PLA-Größe $(\text{Zeilen}) \times (\text{Spalten})$ angeben.
- **Aufgabentyp:** Prüfen, ob mehrere Ausgabefunktionen gemeinsame Monome nutzen können, um Spalten zu sparen.
- **Falle:** Du zählst nur die Eingänge als Zeilen. Ein PLA für $n$ Eingänge und $m$ Ausgänge hat $n+m$ Zeilen.
- **Falle:** Du setzt die Zahl der Minterme mit der Zahl der Spalten gleich. Entscheidend ist die Zahl der Monome im gewählten Polynom, nicht die Zahl der Einsen.
- **Falle:** Du verwechselst PAL und PLA. Beim PAL ist der ODER-Teil fest; beim PLA sind beide Ebenen programmierbar.
- **Falle:** Du hältst ein FPGA für einen fest verdrahteten ASIC. Der Grundbaustein ist konfigurierbar und kann beliebige Funktionen übernehmen.
- **Falle:** Du vergisst die Konstanten 0 und 1 an den Rändern des PLA. Sie sind Teil der Definition und ermöglichen die Negation.

## Selbsttest

> [!question]- Warum sind die vier PLA-Grundbausteine funktional vollständig?
> Weil sie AND, OR und NOT realisieren: Typ 2 die Konjunktion, Typ 1 die Disjunktion, Typ 3 die Negation bei $x = 1$. Damit lässt sich jede boolesche Funktion aufbauen.

> [!question]- Wie groß ist ein PLA für $n = 4$ Eingänge, $m = 3$ Ausgänge und $k = 5$ Monome?
> Es hat $4+3 = 7$ Zeilen und 5 Spalten, also $7 \times 5$. Die Zahl der Spalten entspricht den Monomen, nicht den Mintermen.

> [!question]- Was ist der Unterschied zwischen PAL und FPGA?
> Ein PAL hat eine programmierbare UND-Ebene und eine feste ODER-Ebene. Ein FPGA besteht aus konfigurierbaren Grundbausteinen, die beliebige Funktionen realisieren können, und ist typischerweise mehrfach programmierbar.

## Verknüpfungen

- Braucht: [[Schaltnetz]], [[Quine-McCluskey]]
- Führt zu: [[Schaltwerk]]
- In Sisyphus: `ws26/RS/Vorlesungen/VL06.pdf`

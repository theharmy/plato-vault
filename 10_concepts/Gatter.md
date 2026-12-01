---
title: "Gatter"
aliases: ["logic gate", "Logikgatter", "Gatter"]
tags: [rs]
status: draft
source: "RS, VL03 (WS26/27)"
sisyphus: "ws26/RS/Vorlesungen/VL03.pdf"
requires: ["[[Wahrheitstabelle]]", "[[Aussage]]"]
leads_to: ["[[Schaltnetz]]", "[[Addierer]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RS, VL03 (WS26/27)

# Gatter

**In einem Satz.** Ein Gatter ist ein Bauelement, das eine boolesche Grundfunktion wie AND, OR oder NOT realisiert.

## Lesen & Schreiben

- Liest man: „UND-Gatter“, „NAND-Gatter mit Fan-In 3“, „das Gatter schaltet nach der Laufzeit“
- Symbole: $y = x_1 \land x_2$, $y = x_1 \lor x_2$, $y = \neg x$, $y = \neg(x_1 \land x_2)$
- Schaltzeichen: DIN 40700 (alt), DIN EN 60617 (bevorzugt), IEEE (englischsprachige Literatur)
- Englisch: logic gate · AND, OR, NOT, NAND, NOR, XOR
- Nicht verwechseln mit: [[Schaltnetz]] — das Gatter ist der Baustein, das Netz die Verschaltung

## Definition

> [!abstract] Gatter — Kap. 4
> Ein Gatter ist ein Bauelement mit $k$ Eingängen und einem Ausgang, das eine boolesche Funktion
> $$
> g \colon B^k \to B, \qquad B = \{0,1\},
> $$
> berechnet. Nach einer kurzen Schaltzeit liegt am Ausgang der Wert $g(x_1,\dots,x_k)$ an.
>
> Gebräuchliche Grundfunktionen:
>
> | Gatter | Funktion | Ausgang ist 1, wenn … |
> |---|---|---|
> | NOT | $\neg x$ | $x = 0$ |
> | AND | $x \land y$ | beide Eingänge 1 sind |
> | OR | $x \lor y$ | mindestens ein Eingang 1 ist |
> | NAND | $\neg(x \land y)$ | nicht beide Eingänge 1 sind |
> | NOR | $\neg(x \lor y)$ | beide Eingänge 0 sind |
> | XOR | $x \oplus y$ | genau ein Eingang 1 ist |
>
> Die Anzahl der Eingänge heißt **Fan-In**; **Fan-Out** ist die Anzahl der Eingänge, die ein Gatterausgang treibt. Ein Gatter hat keinen inneren Zustand: Sein Ausgang folgt den Eingängen, nur zeitlich verzögert.

> [!info] Varianten
> NAND und NOR sind jeweils für sich funktional vollständig. Mit NAND allein lassen sich NOT, AND und OR nachbauen; dasselbe gilt für NOR. Die Vorlesung nutzt diese Tatsache, um die technische Realisierung auf einen Gattertyp zu reduzieren.

## Bild

Das Gatter ist das Atom der digitalen Schaltung: eine feste boolesche Funktion mit einer endlichen Laufzeit. Die Schaltzeichen unterscheiden sich zwischen den Normen, die Funktion nicht. Wer ein Schaltbild liest, sollte zuerst das Symbol erkennen und erst danach die Verschaltung verfolgen.

## Beispiele

> [!example] NOT aus NAND
> Wird derselbe Eingang auf beide Eingänge eines NAND-Gatters gelegt, gilt
> $$
> x \operatorname{NAND} x = \neg(x \land x) = \neg x.
> $$
> Damit ist die Negation mit einem einzigen Gattertyp realisiert. Ebenso ergibt $(x \operatorname{NAND} y) \operatorname{NAND} (x \operatorname{NAND} y)$ die Konjunktion $x \land y$.

> [!example] XOR aus AND, OR, NOT
> Die Wahrheitstafel von XOR hat bei $(0,1)$ und $(1,0)$ eine Eins. Die DNF lautet
> $$
> x \oplus y = (\neg x \land y) \lor (x \land \neg y).
> $$
> Mit zwei Negationen, zwei UND-Gattern und einem ODER-Gatter ist das XOR aufgebaut. Die Tiefe beträgt 3, wenn die Negationen in einer Ebene liegen.

> [!example] Drei Eingänge
> Ein 3-Eingangs-UND-Gatter berechnet $x_1 \land x_2 \land x_3$ in einer Ebene, wenn sein Fan-In 3 beträgt. Mit Fan-In 2 braucht dieselbe Funktion zwei Gatter und damit Tiefe 2. Fan-In ist also keine reine Bequemlichkeit, sondern geht direkt in die Tiefe ein.

> [!failure] Kein Gatter mit Gedächtnis
> Ein rückgekoppeltes NAND-Paar, das seinen Wert hält, ist kein einzelnes Gatter, sondern eine bistabile Kippstufe. Ein Gatter darf nicht als Bauteil mit Speicherverhalten modelliert werden; sein Ausgang ist allein durch die aktuellen Eingänge und die Laufzeit bestimmt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Wahrheitstafel eines Gatters aufstellen oder aus einer Tafel das passende Gatter benennen.
- **Aufgabentyp:** Eine Funktion nur mit NAND oder nur mit NOR realisieren; dazu zuerst NOT, dann AND und OR ersetzen.
- **Falle:** Du verwechselst NAND mit AND und negierst nur den Ausgang gedanklich „manchmal“. Die Negation gehört fest zur Funktion.
- **Falle:** Du zählst Fan-In und Fan-Out zusammen. Fan-In sind die Eingänge eines Gatters, Fan-Out die von einem Ausgang getriebenen Eingänge anderer Gatter.
- **Falle:** Du hältst XOR für funktional vollständig. XOR allein kann keine Konstante 1 und damit auch keine Negation erzeugen.
- **Falle:** Du interpretierst die Laufzeit als Zustand. Die Verzögerung ist zeitlich, aber kein gespeicherter Wert.

## Selbsttest

> [!question]- Warum ist NAND funktional vollständig?
> Weil sich NOT als $x \operatorname{NAND} x$ und AND als Negation von NAND darstellen lassen. Mit NOT und AND folgt OR über De Morgan, also jede boolesche Funktion.

> [!question]- Was bedeuten Fan-In 4 und Fan-Out 2 bei einem Gatter?
> Das Gatter hat vier Eingänge; sein Ausgang treibt zwei Eingänge anderer Gatter. Beide Angaben beschreiben dasselbe Gatter, nicht das gesamte Netz.

> [!question]- Ändert sich die Funktion eines Gatters, wenn es schneller schaltet?
> Nein. Die Funktion bleibt dieselbe; nur die Verzögerung wird kleiner. Die Schaltzeit beeinflusst, wann der korrekte Wert anliegt, nicht welcher Wert berechnet wird.

## Verknüpfungen

- Braucht: [[Wahrheitstabelle]], [[Aussage]]
- Führt zu: [[Schaltnetz]], [[Addierer]]
- In Sisyphus: `ws26/RS/Vorlesungen/VL03.pdf`

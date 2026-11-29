---
title: "Aussage"
aliases: ["proposition"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.1"
sisyphus: "ws26/Logik/Vorlesungen/A.1. Syntax & Semantik.md"
requires: []
leads_to: ["[[Junktor]]", "[[Wahrheitstabelle]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.1

# Aussage

**In einem Satz.** Eine Aussage ist ein Satz, der entweder wahr oder falsch ist.

## Lesen & Schreiben

- Liest man: „die Aussage $A$“, „$A$ gilt“, „$A$ ist wahr“
- Symbole: $A$, $B$, $P$, $Q$ — meist Großbuchstaben; Wahrheitswerte $w$/$f$ oder $1$/$0$
- Eine Aussage ohne innere Struktur heißt **Elementaraussage** oder **Atom**
- Englisch: proposition, statement

## Definition

> [!abstract] Aussage
> Eine Aussage ist ein Satz, dem genau einer der beiden Wahrheitswerte **wahr** oder **falsch** zukommt.
>
> In der formalen Logik wird der Inhalt durch eine Variable ersetzt. Ob „Es regnet“ wahr ist, hängt von der Situation ab; dass es **einen** Wahrheitswert hat, hängt nicht davon ab.

## Bild

Eine Aussage ist ein Schalter mit genau zwei Stellungen. Die Aussagenlogik interessiert sich nicht dafür, *warum* der Schalter so steht — nur dafür, wie Schalter miteinander verschaltet sind. Deshalb darf man den Inhalt durch $A$ ersetzen, ohne etwas zu verlieren.

## Beispiele

> [!example] Eindeutig wahr
> „7 ist eine Primzahl.“ — wahr, unabhängig von Zeit und Person.

> [!example] Eindeutig falsch
> „$2 + 2 = 5$.“ — falsch, und zwar nicht „falsch für manche“.

> [!example] Wahrheitswert situationsabhängig
> „Es regnet.“ — als Aussage zulässig. Der Wahrheitswert hängt von der **Belegung** ab, nicht von der Zulässigkeit.

> [!example] Zusammengesetzt
> „Es regnet und ich habe keinen Schirm“ ist keine Elementaraussage, sondern aus zwei Atomen mit $\land$ gebaut. Die Zerlegung in Atome ist der erste Schritt jeder Formalisierung.

> [!failure] Keine Aussage
> „Wie spät ist es?“ und „Öffne das Fenster.“ haben keinen Wahrheitswert. „$x > 3$“ auch nicht — das ist ein **Prädikat**, das erst durch Einsetzen von $x$ zur Aussage wird.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Formalisiere den Text“ — zuerst Elementaraussagen festlegen, dann verknüpfen. Der Inhalt der Variablen wird unabhängig von der Verknüpfung gewählt.
- **Falle:** „wahr“ mit „beweisbar“ verwechseln. Wahrheit ist eine Eigenschaft der Belegung, Beweisbarkeit eine des Kalküls.
- **Falle:** Der Satz „Dieser Satz ist falsch.“ ist keine Aussage im Sinne der Aussagenlogik — er hat keinen stabilen Wahrheitswert.
- **Falle:** Umgangssprache ist mehrdeutig. „oder“ heißt umgangssprachlich oft exklusiv, in der Logik immer inklusiv.

## Selbsttest

> [!question]- Ist „$x > 3$“ eine Aussage?
> Nein, ein Prädikat. Erst mit einer Belegung für $x$, etwa $x = 5$, entsteht eine Aussage mit Wahrheitswert.

> [!question]- Ist „Der Mond ist aus Käse“ eine Aussage?
> Ja, und zwar eine falsche. Aussage zu sein verlangt einen Wahrheitswert, nicht den Wert „wahr“.

> [!question]- Warum ist eine Frage keine Aussage?
> Weil ihr kein Wahrheitswert zukommt. „Wie spät ist es?“ ist weder wahr noch falsch.

## Verknüpfungen

- Braucht: —
- Führt zu: [[Junktor]], [[Wahrheitstabelle]], [[Tautologie]]
- In Sisyphus: `ws26/Logik/Vorlesungen/A.1. Syntax & Semantik.md`

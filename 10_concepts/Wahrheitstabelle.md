---
title: "Wahrheitstabelle"
aliases: ["truth table"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.1"
sisyphus: "ws26/Logik/Vorlesungen/A.1. Syntax & Semantik.md"
requires: ["[[Junktor]]"]
leads_to: ["[[Tautologie]]", "[[Äquivalenz von Formeln]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.1

# Wahrheitstabelle

**In einem Satz.** Eine Wahrheitstabelle listet für jede Belegung der Variablen den Wahrheitswert auf.

## Lesen & Schreiben

- Liest man: „Wahrheitstabelle von $\varphi$“, „die Tabelle hat vier Zeilen“
- Konvention: $w$/$f$ oder $1$/$0$; Spalten für Variablen, dann Zwischenformeln, dann die Gesamtformel
- Englisch: truth table

## Definition

> [!abstract] Wahrheitstabelle
> Sei $\varphi$ eine Formel mit Variablen $A_1,\dots,A_n$. Die Wahrheitstabelle von $\varphi$ hat $2^n$ Zeilen, eine pro Belegung $(A_1,\dots,A_n) \in \{w,f\}^n$, und gibt in der letzten Spalte den Wahrheitswert von $\varphi$ unter dieser Belegung an.

## Bild

Die Wahrheitstabelle ist das **vollständige Verhalten** einer Formel. Mehr gibt es nicht: zwei Formeln mit derselben Tabelle sind logisch nicht unterscheidbar. Deshalb ist sie gleichzeitig Beweismittel und Definition.

## Beispiele

> [!example] Die vier Grundjunktoren
> | $A$ | $B$ | $A \land B$ | $A \lor B$ | $A \to B$ | $A \leftrightarrow B$ |
> |---|---|---|---|---|---|
> | w | w | w | w | w | w |
> | w | f | f | w | f | f |
> | f | w | f | w | w | f |
> | f | f | f | f | w | w |

> [!example] Drei Variablen
> $\varphi = (A \lor B) \land \neg C$ braucht $2^3 = 8$ Zeilen. Erst $A \lor B$ ausrechnen, dann $\neg C$, dann verknüpfen — eine Spalte pro Zwischenschritt.

> [!failure] Keine Wahrheitstabelle
> Eine Tabelle mit nur drei Zeilen für zwei Variablen ist keine Wahrheitstabelle, sondern eine Auswahl. Genau die fehlende Zeile entscheidet oft über [[Tautologie]] oder [[Erfüllbarkeit]].

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige, dass $\varphi \equiv \psi$“ — beide Spalten ausrechnen und vergleichen. Das ist ein vollständiger Beweis, kein Plausibilitätscheck.
- **Falle:** Zeilen vergessen. Bei $n$ Variablen sind es $2^n$: 1 Variable → 2, 2 → 4, 3 → 8, 4 → 16.
- **Falle:** Nur eine Zeile prüfen. Eine Übereinstimmung in einer Zeile beweist keine Äquivalenz.
- **Falle:** Vorrangregeln ignorieren. $\neg A \land B$ ist $(\neg A) \land B$, nicht $\neg(A \land B)$.

## Selbsttest

> [!question]- Wie viele Zeilen hat die Wahrheitstabelle von $A \land B \land C \land D$?
> $2^4 = 16$. Die Anzahl hängt nur von der Zahl der Variablen ab, nicht von der Formel.

> [!question]- Reicht eine Zeile, um $\varphi \equiv \psi$ zu widerlegen?
> Ja. Eine einzige Belegung mit unterschiedlichem Wahrheitswert genügt. Für die positive Aussage braucht man alle Zeilen.

> [!question]- Warum ist die Tabelle ein vollständiger Beweis?
> Weil der Wahrheitswert einer Formel per Definition nur von der Belegung abhängt. Sind alle Belegungen geprüft, ist nichts offen.

## Verknüpfungen

- Braucht: [[Junktor]]
- Führt zu: [[Tautologie]], [[Äquivalenz von Formeln]], [[Erfüllbarkeit]]
- In Sisyphus: `ws26/Logik/Vorlesungen/A.1. Syntax & Semantik.md`

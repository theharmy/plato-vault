---
title: "Junktor"
aliases: ["connective", "Verknüpfung", "logischer Operator"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.1"
sisyphus: "ws26/Logik/Vorlesungen/A.1. Syntax & Semantik.md"
requires: ["[[Aussage]]"]
leads_to: ["[[Wahrheitstabelle]]", "[[Implikation]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.1

# Junktor

**In einem Satz.** Ein Junktor verknüpft Aussagen zu einer neuen Aussage.

## Lesen & Schreiben

| Junktor | Symbol | Liest man | Stellig |
|---|---|---|---|
| Negation | $\neg A$ | „nicht A“ | 1 |
| Konjunktion | $A \land B$ | „A und B“ | 2 |
| Disjunktion | $A \lor B$ | „A oder B“ (inklusiv) | 2 |
| Implikation | $A \to B$ | „wenn A, dann B“ | 2 |
| Äquivalenz | $A \leftrightarrow B$ | „A genau dann, wenn B“ | 2 |

- Englisch: connective, logical operator
- Nicht verwechseln mit: [[Implikation]] (ein Junktor) und [[Äquivalenz von Formeln]] (eine Aussage **über** Formeln)

## Definition

> [!abstract] Junktor
> Ein $k$-stelliger Junktor ist eine Verknüpfung, die aus $k$ Aussagen eine neue Aussage macht, deren Wahrheitswert **allein** durch die Wahrheitswerte der $k$ Teile bestimmt ist.
>
> Diese Eigenschaft heißt **Wahrheitsfunktionalität**. Sie ist der Grund, warum man Junktoren vollständig durch [[Wahrheitstabelle]]n beschreiben kann.

## Bild

Ein Junktor ist eine Maschine mit $k$ Eingängen und einem Ausgang, die nur $0$ und $1$ sieht. Was in den Eingängen *bedeutet*, ist für die Maschine unsichtbar. Genau deshalb funktioniert Aussagenlogik unabhängig vom Thema.

## Beispiele

> [!example] Zwei Junktoren
> „Es regnet **und** die Sonne scheint“ ist $A \land B$ mit $A$: „Es regnet“, $B$: „Die Sonne scheint“.

> [!example] Geschachtelt
> „Es regnet, **aber** ich gehe raus“ ist $A \land B$. „Aber“ ist wahrheitsfunktional dasselbe wie „und“; der Kontrast ist Rhetorik, keine Logik.

> [!example] Negation
> „Es ist nicht der Fall, dass der Zug pünktlich ist“ ist $\neg A$ mit $A$: „Der Zug ist pünktlich“.

> [!failure] Kein Junktor
> „**weil**“ ist kein Junktor: „A, weil B“ hat nicht allein aufgrund der Wahrheitswerte von $A$ und $B$ einen Wahrheitswert. Ebenso „ich glaube, dass $A$“ — der Wahrheitswert hängt vom Sprecher ab, nicht nur von $A$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Welche Junktoren kommen vor?“ — erst Junktoren markieren, dann Klammern setzen. Vorrang: $\neg$ bindet am stärksten, dann $\land$, dann $\lor$, dann $\to$, dann $\leftrightarrow$.
- **Falle:** „oder“ ist in der Logik **inklusiv**. „Anna oder Jan gehen zur Party“ schließt nicht aus, dass beide gehen.
- **Falle:** „wenn … dann …“ ist nicht dasselbe wie „nur wenn … dann …“. Siehe [[Implikation]].
- **Falle:** „aber“, „jedoch“, „trotzdem“ sind wahrheitsfunktional $\land$. Der Unterschied ist Bedeutung, nicht Wahrheitswert.

## Selbsttest

> [!question]- Wie viele zweistellige Junktoren gibt es?
> $2^{2^2} = 16$: vier Eingabekombinationen, jede mit einem von zwei Ausgängen. Die üblichen fünf sind eine Auswahl.

> [!question]- Ist „A, weil B“ wahrheitsfunktional?
> Nein. Der Wahrheitswert hängt von der behaupteten Kausalbeziehung ab, nicht nur von den Wahrheitswerten von $A$ und $B$.

> [!question]- Warum darf man den Inhalt einer Aussage durch $A$ ersetzen?
> Weil Junktoren nur die Wahrheitswerte sehen. Der Inhalt beeinflusst das Ergebnis nicht — das ist die Definition von Wahrheitsfunktionalität.

## Verknüpfungen

- Braucht: [[Aussage]]
- Führt zu: [[Wahrheitstabelle]], [[Implikation]], [[Äquivalenz von Formeln]]
- In Sisyphus: `ws26/Logik/Vorlesungen/A.1. Syntax & Semantik.md`

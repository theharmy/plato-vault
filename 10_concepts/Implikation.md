---
title: "Implikation"
aliases: ["implication", "Folgerung", "wenn-dann"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.2"
sisyphus: "ws26/Logik/Vorlesungen/A.2. Modellierung, Äquivalenzen und Normalformen.md"
requires: ["[[Junktor]]"]
leads_to: ["[[Kontraposition]]", "[[Beweis]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.2

# Implikation

**In einem Satz.** Die Implikation $A \Rightarrow B$ ist nur falsch, wenn $A$ wahr und $B$ falsch ist.

## Lesen & Schreiben

- Liest man: „wenn $A$, dann $B$“, „$A$ impliziert $B$“, „aus $A$ folgt $B$“
- Symbole: $A \to B$ · $A \Rightarrow B$ · $A \implies B$ — in der Vorlesung $A \to B$
- $A$ heißt **Voraussetzung** oder Prämisse, $B$ **Behauptung** oder Konklusion
- Englisch: implication, conditional
- Nicht verwechseln mit: [[Kontraposition]] (äquivalent) und Umkehrung $B \to A$ (nicht äquivalent)

## Definition

> [!abstract] Implikation
> $$
> \begin{array}{c|c|c}
> A & B & A \to B \\ \hline
> w & w & w \\
> w & f & f \\
> f & w & w \\
> f & f & w
> \end{array}
> $$
> Die Implikation ist also **nur** im Fall „$A$ wahr, $B$ falsch“ falsch. Äquivalent: $A \to B \equiv \neg A \lor B$.

## Bild

Die Implikation ist ein Versprechen: „Wenn du die Prüfung bestehst, bekommst du den Schein.“ Das Versprechen ist nur gebrochen, wenn du bestehst und **keinen** Schein bekommst. Bestehst du nicht, ist über das Versprechen nichts gesagt — es bleibt eingehalten.

Das ist die **leere Wahrheit**: Aus falscher Voraussetzung folgt alles, und die Implikation ist wahr. Kein Fehler, sondern die einzige Festlegung, die mit „wenn“ konsistent ist.

## Beispiele

> [!example] Alltag
> „Wenn es regnet, ist die Straße nass.“ Regnet es nicht, ist die Aussage nicht widerlegt — sie ist wahr, unabhängig davon, ob die Straße nass ist.

> [!example] Mathematik
> „Wenn $n$ durch 4 teilbar ist, dann ist $n$ gerade.“ Für $n = 3$ ist die Voraussetzung falsch, die Implikation also wahr — obwohl $n$ ungerade ist.

> [!failure] Keine Implikation
> „$A$, **weil** $B$“ ist keine Implikation. Die Umkehrung $B \to A$ ist ebenfalls keine: Aus „Straße nass“ folgt nicht „es regnet“ (es könnte jemand gesprengt haben).

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Text in Formeln übersetzen. Drei Formen unterscheiden:
  - „**wenn** $A$, dann $B$“ → $A \to B$
  - „$A$ **nur wenn** $B$“ → $A \to B$
  - „$A$ **genau dann, wenn** $B$“ → $A \leftrightarrow B$
- **Falle:** „nur wenn“ wird oft wie „wenn“ gelesen. „$A$ nur wenn $B$“ heißt: $A$ kann nur eintreten, falls $B$ — also $A \to B$, nicht $B \to A$.
- **Falle:** Die Umkehrung ist nicht äquivalent. Aus $A \to B$ folgt nicht $B \to A$.
- **Falle:** Implikation ist nicht Kausalität. $A \to B$ sagt nichts darüber, ob $A$ $B$ *verursacht*.
- **Falle:** In Programmiersprachen ist `if A then B` eine Anweisung, keine Aussage. Nicht verwechseln.

## Selbsttest

> [!question]- Ist $A \to B$ wahr, wenn $A$ falsch ist?
> Ja, immer — unabhängig von $B$. Das ist die leere Wahrheit.

> [!question]- Wie übersetzt man „Ich gehe nur ins Kino, wenn Anna mitkommt“?
> $K \to A$: Kino impliziert Anna. Es heißt nicht, dass Anna immer ins Kino geht.

> [!question]- Warum ist $A \to B \equiv \neg A \lor B$?
> Beide sind nur dann falsch, wenn $A$ wahr und $B$ falsch ist. Prüfe es mit der Wahrheitstabelle.

## Verknüpfungen

- Braucht: [[Junktor]]
- Führt zu: [[Kontraposition]], [[Beweis]], [[Normalform]]
- In Sisyphus: `ws26/Logik/Vorlesungen/A.2. Modellierung, Äquivalenzen und Normalformen.md`

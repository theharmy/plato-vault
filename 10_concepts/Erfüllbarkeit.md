---
title: "Erfüllbarkeit"
aliases: ["satisfiability", "SAT", "erfüllbar"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.2"
sisyphus: "ws26/Logik/Vorlesungen/A.2. Modellierung, Äquivalenzen und Normalformen.md"
requires: ["[[Wahrheitstabelle]]", "[[Tautologie]]"]
leads_to: ["[[Resolution]]", "[[Normalform]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.2

# Erfüllbarkeit

**In einem Satz.** Eine Formel ist erfüllbar, wenn es mindestens eine Belegung gibt, unter der sie wahr ist.

## Lesen & Schreiben

- Liest man: „$\varphi$ ist erfüllbar“, „$\varphi$ hat eine erfüllende Belegung“, „$\varphi$ ist satisfiable“
- Die Belegung selbst heißt **Modell** von $\varphi$
- Gegenteil: **unerfüllbar** oder **Kontradiktion**
- Englisch: satisfiability, SAT

## Definition

> [!abstract] Erfüllbarkeit
> Eine Formel $\varphi$ heißt **erfüllbar**, wenn es eine Belegung ihrer Variablen gibt, unter der $\varphi$ wahr ist. Eine solche Belegung heißt **erfüllende Belegung** oder **Modell**.
>
> $\varphi$ ist genau dann eine [[Tautologie]], wenn $\neg\varphi$ unerfüllbar ist.

## Bild

Erfüllbarkeit fragt: **Gibt es mindestens einen Schlüssel, der passt?** Allgemeingültigkeit fragt: **Passen alle Schlüssel?** Die erste Frage ist viel schwächer — und trotzdem schwer, weil es $2^n$ Schlüssel geben kann. Eine einzige erfüllende Belegung genügt als Beweis; für Unerfüllbarkeit muss man alle ausschließen.

## Beispiele

> [!example] Erfüllbar, aber nicht allgemeingültig
> $\varphi = A \land \neg B$ ist erfüllbar: Belegung $A = w$, $B = f$. Aber nicht allgemeingültig: $A = f$ macht sie falsch.

> [!example] Unerfüllbar
> $A \land \neg A$ hat keine erfüllende Belegung — eine Kontradiktion.

> [!example] Modellieren
> Die 3-Färbung einer Landkarte wird als Formel gebaut, sodass „$\varphi$ ist erfüllbar“ genau „die Karte ist 3-färbbar“ bedeutet. Erfüllbarkeit ist damit eine Kodierung von Problemen, nicht nur ein Logikspiel.

> [!example] Viele Modelle
> $A \lor B$ hat drei Modelle — alle Belegungen außer $(f,f)$. Die Anzahl der Modelle ist oft die eigentlich interessante Größe, nicht nur ihre Existenz.

> [!failure] Kein Schluss
> Aus „$\varphi$ ist erfüllbar“ folgt **nicht** „$\varphi$ gilt“. $A \land B$ ist erfüllbar, aber für $A = f$ falsch. Erfüllbarkeit ist keine Allgemeingültigkeit.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Ist $\varphi$ erfüllbar?“ — eine Belegung angeben (Beweis) oder alle $2^n$ Zeilen prüfen (Widerlegung).
- **Falle:** Erfüllbar und allgemeingültig verwechseln. Merksatz: allgemeingültig ist der Extremfall von erfüllbar, in dem **alle** Belegungen passen.
- **Falle:** $2^n$ wächst schnell. Bei 20 Variablen sind es über eine Million Zeilen — deshalb gibt es SAT-Solver, und deshalb ist SAT NP-vollständig.
- **Falle:** Die leere Klausel $\square$ ist unerfüllbar; die leere Formel (keine Klauseln) ist erfüllbar. Zwei Randfälle, die in der [[Resolution]] gebraucht werden.

## Selbsttest

> [!question]- Ist $A \lor \neg A$ erfüllbar?
> Ja, und sogar allgemeingültig — jede Belegung erfüllt sie.

> [!question]- Wie zeigt man Unerfüllbarkeit mit einer Wahrheitstabelle?
> Alle $2^n$ Zeilen ausrechnen und feststellen, dass in der letzten Spalte nur $f$ steht. Ein einziger $w$-Eintrag würde genügen, um erfüllbar zu zeigen.

> [!question]- Warum ist „$\varphi$ unerfüllbar“ äquivalent zu „$\neg\varphi$ ist Tautologie“?
> $\varphi$ ist unter keiner Belegung wahr $\iff$ $\neg\varphi$ ist unter jeder Belegung wahr.

## Verknüpfungen

- Braucht: [[Wahrheitstabelle]], [[Tautologie]]
- Führt zu: [[Resolution]], [[Normalform]]
- In Sisyphus: `ws26/Logik/Vorlesungen/A.2. Modellierung, Äquivalenzen und Normalformen.md`

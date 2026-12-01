---
title: "Wahrscheinlichkeitsraum"
aliases: ["probability space", "Wahrscheinlichkeitsraum (Ω, F, P)"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 5.1–5.2 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Ereignis]]", "[[Wahrscheinlichkeitsmaß]]"]
leads_to: ["[[Laplace-Experiment]]", "[[Zufallsvariable]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 5.1–5.2 (WS26/27)

# Wahrscheinlichkeitsraum

**In einem Satz.** Ein Wahrscheinlichkeitsraum ist ein Tripel $(\Omega, \mathcal{F}, P)$ aus Ergebnismenge, Ereignisalgebra und Wahrscheinlichkeitsmaß.

## Lesen & Schreiben

- Liest man: „Omega, Ereignisalgebra, P“ — das Tripel wird von links nach rechts gelesen: erst der Raum, dann die Ereignisse, dann das Maß.
- Symbole: $\Omega$ (Grundraum), $\omega$ (einzelnes Ergebnis), $\mathcal{F}$ (Menge der Ereignisse), $P$ (Wahrscheinlichkeitsmaß), $(\Omega, \mathcal{F}, P)$
- Synonyme: Grundraum für $\Omega$ · englisch: probability space
- Nicht verwechseln mit: [[Wahrscheinlichkeitsmaß]] — das ist nur die dritte Komponente des Tripels, nicht der ganze Raum

## Definition

> [!abstract] Wahrscheinlichkeitsraum — Skript 5.2
> Sei $\Omega$ ein Grundraum und $\mathcal{F}$ die Menge aller Ereignisse über $\Omega$ (die Potenzmenge von $\Omega$). Ist $P \colon \mathcal{F} \to [0,1]$ ein Wahrscheinlichkeitsmaß, so heißt das Tripel
> $$(\Omega, \mathcal{F}, P)$$
> Wahrscheinlichkeitsraum.
>
> Bestandteile:
> - $\Omega$: Menge aller möglichen Ergebnisse des Zufallsexperiments
> - $\mathcal{F}$: Menge der Ereignisse, über die Wahrscheinlichkeiten ausgesagt werden
> - $P$: Abbildung von $\mathcal{F}$ nach $[0,1]$, die jedem Ereignis seine Wahrscheinlichkeit zuordnet
> - diskret, falls $\Omega$ endlich oder abzählbar unendlich ist

> [!info] Varianten
> Das Skript schreibt für das Mengensystem $\mathcal{A}$ statt $\mathcal{F}$ und setzt es als Potenzmenge. In einem Einschub nennt es die schwächere Forderung, dass $\mathcal{A}$ nur eine σ-Algebra sein muss: $\Omega \in \mathcal{A}$, aus $A \in \mathcal{A}$ folgt $A^c \in \mathcal{A}$, und $\mathcal{A}$ ist unter abzählbaren Vereinigungen abgeschlossen. Für die Vorlesung bleibt es bei der Potenzmenge.

## Bild

Ein Wahrscheinlichkeitsraum beantwortet drei Fragen in fester Reihenfolge. Erstens: Welche Ergebnisse sind überhaupt möglich? Das ist $\Omega$. Zweitens: Über welche Teilmengen davon darf geredet werden? Das ist $\mathcal{F}$. Drittens: Wie wahrscheinlich ist jede dieser Teilmengen? Das ist $P$. Die Reihenfolge ist keine Formalie: Ohne $\Omega$ gibt es keine Teilmengen, ohne $\mathcal{F}$ keine Argumente für $P$, und ohne $P$ bleibt der Raum ein bloßes Mengensystem.

## Beispiele

> [!example] Einfacher Würfelwurf
> $$\Omega = \{1,2,3,4,5,6\}, \quad \mathcal{F} = \mathcal{P}(\Omega), \quad P(\{\omega\}) = \tfrac{1}{6}.$$
> Die Potenzmenge hat $2^6 = 64$ Elemente, also gibt es 64 Ereignisse. Das Tripel $(\Omega,\mathcal{F},P)$ ist ein diskreter Wahrscheinlichkeitsraum; $P(\{2,4,6\}) = \tfrac{3}{6} = \tfrac12$.

> [!example] Zwölf Bearbeitungen einer Softwareaufgabe
> Zufällige Auswahl einer Bearbeitung liefert $\Omega = \{e_1,\dots,e_{12}\}$, also $|\Omega| = 12$, mit $P(\{e_i\}) = \tfrac{1}{12}$. Die Ereignisse „Bearbeiter männlich“ und „Version 2.0“ sind Teilmengen von $\Omega$ und damit Elemente von $\mathcal{F}$. Auch hier ist der Raum diskret.

> [!example] Wartezeit bis zum nächsten Kunden
> $$\Omega = [0,\infty), \qquad \omega = \text{Zeit zwischen zwei Anfragen}.$$
> $\Omega$ ist überabzählbar, der Raum also nicht diskret. Die Potenzmenge ist als Ereignissystem unhandlich; hier zeigt sich, wozu die σ-Algebra aus dem Einschub dient.

> [!failure] Kein Wahrscheinlichkeitsraum
> „Der Wahrscheinlichkeitsraum ist $\{1,\dots,6\}$“ beschreibt nur $\Omega$. Ohne Ereignissystem und ohne Maß ist das Tripel unvollständig — es fehlt die Angabe, welche Wahrscheinlichkeit ein Ergebnis hat.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Zu einem Experiment $\Omega$, $\mathcal{F}$ und $P$ angeben und dann Wahrscheinlichkeiten einzelner Ereignisse berechnen.
- **Aufgabentyp:** Entscheiden, ob ein gegebener Raum diskret ist — Kriterium ist die Mächtigkeit von $\Omega$, nicht die der Ereignisse.
- **Falle:** $\Omega$ und $\mathcal{F}$ vertauschen. $\Omega$ enthält Ergebnisse, $\mathcal{F}$ enthält Teilmengen von $\Omega$.
- **Falle:** Für überabzählbares $\Omega$ stillschweigend die Potenzmenge und Abzählsummen benutzen; die Formel $P(A) = \sum_{\omega \in A} P(\{\omega\})$ gilt nur im diskreten Fall.
- **Falle:** Die drei Komponenten als austauschbar behandeln. Zwei Räume mit gleichem $\Omega$, aber verschiedenem $P$ sind verschiedene Wahrscheinlichkeitsräume.

## Selbsttest

> [!question]- Warum reicht $\Omega$ allein nicht aus?
> Weil ohne $P$ keine Wahrscheinlichkeit festgelegt ist. $(\Omega,\mathcal{F})$ ist nur der messbare Rahmen; erst $P$ macht daraus einen Wahrscheinlichkeitsraum.

> [!question]- Was bedeutet „diskret“ hier genau?
> $\Omega$ ist endlich oder abzählbar unendlich. Dann lässt sich $P(A)$ als Summe über die Elementarwahrscheinlichkeiten schreiben.

> [!question]- Wo steht in der Definition, dass $P(A) \le 1$ gilt?
> Nicht als eigenes Axiom, sondern es folgt: $P$ bildet nach $[0,1]$ ab, und die Normiertheit $P(\Omega)=1$ zusammen mit der Monotonie liefert $P(A) \le 1$.

## Verknüpfungen

- Braucht: [[Ereignis]], [[Wahrscheinlichkeitsmaß]]
- Führt zu: [[Laplace-Experiment]], [[Zufallsvariable]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

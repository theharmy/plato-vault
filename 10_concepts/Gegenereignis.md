---
title: "Gegenereignis"
aliases: ["complement event", "Komplementärereignis", "Gegenereignis (Stochastik)"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 5.1–5.2 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Ereignis]]", "[[Wahrscheinlichkeitsmaß]]"]
leads_to: ["[[Unabhängigkeit]]", "[[Bedingte Wahrscheinlichkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 5.1–5.2 (WS26/27)

# Gegenereignis

**In einem Satz.** Das Gegenereignis $\bar{A}$ tritt genau dann ein, wenn $A$ nicht eintritt, und es gilt $P(\bar{A}) = 1 - P(A)$.

## Lesen & Schreiben

- Liest man: „$A$ Komplement“ oder „nicht $A$“; das Skript schreibt $A^c$, das Glossar $\bar{A}$ — gemeint ist dieselbe Menge.
- Symbole: $A^c = \Omega \setminus A = \{\omega \in \Omega \mid \omega \notin A\}$, $P(A^c)$
- Synonyme: Komplementärereignis, komplementäres Ereignis · englisch: complement event
- Nicht verwechseln mit: dem Differenzereignis $B \setminus A$ — das ist nur dann ein Gegenereignis, wenn $B = \Omega$

## Definition

> [!abstract] Gegenereignis — Skript 5.1
> Sei $A \subseteq \Omega$ ein Ereignis. Dann heißt
> $$A^c = \Omega \setminus A = \{\omega \in \Omega \mid \omega \notin A\}$$
> das Gegenereignis (Komplementärereignis) von $A$. Es gilt $A \cap A^c = \emptyset$ und $A \cup A^c = \Omega$.
>
> Bestandteile:
> - $A^c$ enthält genau die Ergebnisse, die nicht in $A$ liegen
> - $(A^c)^c = A$
> - de Morgan: $(A \cap B)^c = A^c \cup B^c$ und $(A \cup B)^c = A^c \cap B^c$

> [!info] Wahrscheinlichkeit
> Aus $A \subseteq \Omega$ und der Eigenschaft $P(B \setminus A) = P(B) - P(A)$ folgt mit $B = \Omega$:
> $$P(A^c) = P(\Omega \setminus A) = P(\Omega) - P(A) = 1 - P(A).$$

## Bild

Das Gegenereignis ist der Rest des Grundraums. Wer „mindestens eine Sechs“ ausrechnen will, zählt sonst viele Fälle; das Gegenereignis „keine Sechs“ ist ein einziger, leicht zu zählender Fall. Deshalb ist $P(A^c) = 1 - P(A)$ kein Rechenschritt unter vielen, sondern die Standardabkürzung für „mindestens ein“ und „nicht alle“.

## Beispiele

> [!example] Würfelwurf
> Mit $A = \{2,4,6\}$ (gerade Augenzahl) ist $A^c = \{1,3,5\}$ (ungerade), also
> $$P(A^c) = 1 - \tfrac12 = \tfrac12.$$
> Probe: $|A^c| = 3$, $P(A^c) = \tfrac{3}{6} = \tfrac12$.

> [!example] Mindestens eine Sechs in $n$ Würfen
> Sei $A$ = „mindestens eine Sechs“. Dann ist $A^c$ = „keine Sechs“, und jeder Wurf liefert mit Wahrscheinlichkeit $\tfrac56$ keine Sechs:
> $$P(A) = 1 - P(A^c) = 1 - \left(\tfrac56\right)^n.$$
> Für $n = 4$ ergibt das $1 - \tfrac{625}{1296} \approx 0{,}518$.

> [!example] Komplement einer Vereinigung
> Im Softwarebeispiel mit $P(A_1) = \tfrac12$, $P(A_2) = \tfrac12$, $P(A_1 \cap A_2) = \tfrac{2}{12}$ gilt $P(A_1 \cup A_2) = \tfrac56$, also
> $$P\big((A_1 \cup A_2)^c\big) = 1 - \tfrac56 = \tfrac16.$$
> Nach de Morgan ist das $P(A_1^c \cap A_2^c)$, also „weder männlich noch Export“.

> [!failure] Kein Gegenereignis
> Auf dem Würfel sei $A = \{1,2\}$ und $B = \{3,4\}$. Dann ist $P(A) = \tfrac13$, aber $1 - P(B) = \tfrac23 \neq \tfrac13$. $B$ ist nicht $A^c$; die Formel $P(A) = 1 - P(B)$ gilt nur, wenn $B$ tatsächlich das Komplement von $A$ ist.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Mindestens ein“, „kein“, „nicht alle“ — zum Gegenereignis übergehen und $1 - P(A)$ rechnen.
- **Aufgabentyp:** Gegenereignis mehrerer Bedingungen über de Morgan umformen, etwa $(A \cup B)^c = A^c \cap B^c$.
- **Falle:** Gegenereignis und Differenz verwechseln: $B \setminus A = B \cap A^c$, das ist im Allgemeinen nicht $A^c$.
- **Falle:** $P(A^c) = 1 - P(A)$ mit Unabhängigkeit begründen. Die Formel braucht keine Unabhängigkeit, nur die Normiertheit.
- **Falle:** Bei „mindestens zwei“ das Gegenereignis falsch bilden: Es ist „höchstens eins“, nicht „keins“.

## Selbsttest

> [!question]- Warum gilt $P(A^c) = 1 - P(A)$ ohne Zusatzannahme?
> Weil $A$ und $A^c$ disjunkt sind und sich zu $\Omega$ ergänzen: $1 = P(\Omega) = P(A) + P(A^c)$.

> [!question]- Ist $\bar{A}$ dasselbe wie $\Omega \setminus A$?
> Ja. Beide Schreibweisen bezeichnen die Menge der Ergebnisse, die nicht in $A$ liegen.

> [!question]- Wie lautet das Gegenereignis von „höchstens zwei Sechsen“?
> „Mindestens drei Sechsen“. „Höchstens zwei“ und „mindestens drei“ schließen sich aus und decken zusammen alle Fälle ab.

## Verknüpfungen

- Braucht: [[Ereignis]], [[Wahrscheinlichkeitsmaß]]
- Führt zu: [[Unabhängigkeit]], [[Bedingte Wahrscheinlichkeit]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

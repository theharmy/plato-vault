---
title: "Ereignis"
aliases: ["event", "Ereignis (Stochastik)", "Elementarereignis"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 5.1–5.2 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Menge]]", "[[Mengenoperation]]"]
leads_to: ["[[Kolmogorov-Axiome]]", "[[Gegenereignis]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 5.1–5.2 (WS26/27)

# Ereignis

**In einem Satz.** Ein Ereignis ist eine Teilmenge der Ergebnismenge.

## Lesen & Schreiben

- Liest man: „A ist ein Ereignis“ als „$A \subseteq \Omega$“, und „$\omega \in A$“ als „das Ergebnis $\omega$ tritt ein und liegt in $A$“.
- Symbole: $\Omega$ (Grundraum), $\omega$ (Ergebnis), $A, B \subseteq \Omega$ (Ereignisse), $\emptyset$ (unmögliches Ereignis), $\Omega$ (sicheres Ereignis)
- Synonyme: Zufallsereignis · englisch: event; einelementige Ereignisse heißen Elementarereignisse
- Nicht verwechseln mit: einem **Ergebnis** $\omega$ — das ist ein Element, kein Ereignis

## Definition

> [!abstract] Ereignis — Skript 5.1
> Sei $\Omega$ der Grundraum eines Zufallsexperiments. Ein Ereignis $A$ ist eine Menge von Ergebnissen, also eine Teilmenge $A \subseteq \Omega$. Ein Ereignis heißt Elementarereignis, wenn es genau ein Ergebnis enthält, also $A = \{\omega\}$.
>
> Bestandteile:
> - $A \subseteq \Omega$: jedes Element von $A$ ist ein mögliches Ergebnis
> - $A = \emptyset$: unmögliches Ereignis
> - $A = \Omega$: sicheres Ereignis
> - $A \cap B = \emptyset$: $A$ und $B$ heißen disjunkt

Die Mengenoperationen werden zu Ereignisverknüpfungen:

| Schreibweise | Bedeutung |
|---|---|
| $A \cap B$ | Schnittereignis: $A$ und $B$ treten beide ein |
| $A \cup B$ | Vereinigungsereignis: $A$ oder $B$ oder beide |
| $A \subseteq B$ | Teilereignis: aus $A$ folgt $B$ |
| $B \setminus A$ | Differenzereignis: $B$, aber nicht $A$ |
| $A^c = \Omega \setminus A$ | Komplementärereignis |

## Bild

Ein Ereignis ist ein Ausschnitt aus dem Grundraum, keine Aussage über einen einzelnen Versuch. „Augenzahl gerade“ ist der Ausschnitt $\{2,4,6\}$; ob der nächste Wurf hineinfällt, entscheidet das Ergebnis. Deshalb sind Ereignisse Mengen und werden mit Schnitt, Vereinigung und Komplement kombiniert — genau wie aussagenlogische Verknüpfungen. De Morgan überträgt sich wörtlich:
$$(A \cap B)^c = A^c \cup B^c, \qquad (A \cup B)^c = A^c \cap B^c.$$

## Beispiele

> [!example] Würfelwurf
> $$\Omega = \{1,\dots,6\}, \quad A = \{2,4,6\}, \quad B = \{4,5,6\}.$$
> Dann ist $A \cap B = \{4,6\}$ (gerade und mindestens vier), $A \cup B = \{2,4,5,6\}$ und $B \setminus A = \{5\}$. Das Ereignis $\{2\}$ ist ein Elementarereignis.

> [!example] Teilereignis prüfen
> Mit $B = \{4,5,6\}$ und $C = \{1,2,3,4,5\}$ gilt $B \nsubseteq C$, denn $6 \in B$, aber $6 \notin C$. Dagegen ist $\{5,6\} \subseteq B$ und $\{4,5\} \subseteq B \cap C$. Enthaltensein wird elementweise geprüft, nicht über die Anzahl der Elemente.

> [!example] Disjunkte Ereignisse
> $A = \{2,4,6\}$ und $C = \{1,3,5\}$ erfüllen $A \cap C = \emptyset$: gerade und ungerade Augenzahl schließen sich aus. Ihre Vereinigung ist $\Omega$, sie sind also komplementär.

> [!failure] Kein Ereignis
> „Das Ereignis ist die 6“ ist unsauber: $6$ ist ein Ergebnis, $\{6\}$ ist das zugehörige Elementarereignis. Die Schreibweise $6 \subseteq \Omega$ ist falsch, richtig ist $\{6\} \subseteq \Omega$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Ereignisse aus einer Beschreibung als Teilmengen hinschreiben und dann schneiden, vereinigen oder ergänzen.
- **Aufgabentyp:** „Mindestens eins“, „höchstens“, „genau eins“ in Mengenoperationen übersetzen.
- **Falle:** $\{\omega\}$ und $\omega$ verwechseln — betrifft Wahrscheinlichkeiten $P(\{6\})$ und Mengenoperationen gleichermaßen.
- **Falle:** „und“ mit Vereinigung übersetzen. „$A$ und $B$“ ist $A \cap B$; $A \cup B$ ist das umgangssprachliche „oder“.
- **Falle:** $A \setminus B$ mit $B \setminus A$ vertauschen. Die Reihenfolge ist nicht symmetrisch.

## Selbsttest

> [!question]- Warum ist $\Omega$ selbst ein Ereignis?
> Weil $\Omega \subseteq \Omega$ gilt. Es tritt bei jedem Versuch ein und heißt deshalb sicheres Ereignis.

> [!question]- Was bedeutet $A \cap B = \emptyset$ anschaulich?
> Kein Ergebnis liegt in beiden Ereignissen; $A$ und $B$ können nicht gleichzeitig eintreten.

> [!question]- Wie übersetzt du „nicht $A$ und nicht $B$“?
> Als $A^c \cap B^c$, nach de Morgan gleich $(A \cup B)^c$.

## Verknüpfungen

- Braucht: [[Menge]], [[Mengenoperation]]
- Führt zu: [[Kolmogorov-Axiome]], [[Gegenereignis]], [[Wahrscheinlichkeitsraum]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

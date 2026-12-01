---
title: "Freie und gebundene Variablen"
aliases: ["free and bound variables", "freie Variablen", "gebundene Variablen", "geschlossene Formel"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. C.1 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_C1_Grundlagen-der-Praedikatenlogik.pdf"
requires: ["[[Prädikatenlogische Formel]]", "[[Term]]"]
leads_to: ["[[Substitution]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. C.1 (WS26/27)

# Freie und gebundene Variablen

**In einem Satz.** Eine Variable ist gebunden, wenn sie in einem Quantor steht, sonst frei.

## Lesen & Schreiben

- Liest man: „$x$ ist in $\varphi$ frei“, „$x$ kommt in $\varphi$ gebunden vor“, „$\varphi$ ist geschlossen“.
- Symbole: $FV(\varphi)$ für die Menge der freien Variablen; $\varphi(x_1,\dots,x_k)$ heißt, dass höchstens $x_1,\dots,x_k$ frei vorkommen.
- „Vorkommen“ ist die kleinste Einheit: Dieselbe Variable kann an einer Stelle frei und an einer anderen gebunden sein.
- Synonyme: offene Formel (mit freien Variablen) · englisch: free variable, bound variable, closed formula
- Nicht verwechseln mit: [[Substitution]] — dort werden genau die freien Vorkommen ersetzt.

## Definition

> [!abstract] Gebundene und freie Variablen
> Ein Vorkommen einer Variablen $x$ in einer Formel ist **gebunden**, wenn es im Wirkungsbereich eines Quantors $\exists x$ oder $\forall x$ liegt. Jedes andere Vorkommen von $x$ ist **frei**.
>
> - Die **freien Variablen** einer Formel sind alle Variablen, die mindestens einmal frei vorkommen.
> - Eine Formel heißt **geschlossen**, wenn sie kein freies Vorkommen einer Variablen enthält.
> - Die Schreibweise $\varphi(x_1,\dots,x_k)$ bedeutet, dass $\varphi$ keine anderen freien Variablen als die genannten hat — möglicherweise aber weniger.
>
> Bestandteile:
> - **Wirkungsbereich**: die unmittelbar auf den Quantor folgende Teilformel, nicht die ganze Restzeile.
> - **Vorkommen**: eine Position im Syntaxbaum, nicht der Variablenname als solcher.
> - **Quantor**: bindet nur Vorkommen derselben Variablen in seinem Bereich.

## Bild

Variablen sind Namensschilder, und ein Quantor ist ein Raum, in dem ein Schild für alle Personen im Raum gilt. Dasselbe Schild kann außerhalb des Raums noch einmal auftauchen und meint dann eine andere, freie Person. Deshalb zählt nicht der Name, sondern der Ort: „gebunden“ ist eine Eigenschaft des Vorkommens, nicht der Variable.

## Beispiele

> [!example] Nur freie Variablen
> Sei $\varphi_1 = \forall z\, P(x,g(z)) \vee R(x) \vee \forall y\, P(f(x),y)$. Alle Vorkommen von $x$ stehen außerhalb der Quantorenbereiche und sind frei; die Vorkommen von $z$ und $y$ sind durch $\forall z$ beziehungsweise $\forall y$ gebunden. Also ist $FV(\varphi_1) = \{x\}$.

> [!example] Derselbe Name frei und gebunden
> In $\varphi_2 = P(x) \vee \exists x\, R(x,y)$ ist das erste $x$ frei, das $x$ in $R(x,y)$ gebunden. Die Menge der freien Variablen ist $\{x,y\}$; die Formel ist offen, obwohl $x$ auch gebunden vorkommt.

> [!example] Reichweite beachten
> In $\varphi_3 = \forall x\, (P(x) \wedge Q(x)) \vee R(x,y)$ bindet $\forall x$ nur die Klammer. Das $x$ in $R(x,y)$ ist frei, ebenso $y$; es gilt $FV(\varphi_3) = \{x,y\}$. Wer die Klammer übersieht, hält $\varphi_3$ für geschlossen.

> [!failure] Kein Beispiel für gebunden
> In $\forall x\, P(x)$ ist das $x$ im Quantor selbst kein gebundenes Vorkommen im Sinne der Definition, sondern der Quantor. Gebunden sind die Vorkommen in $P(x)$. „$x$ steht im Quantor“ beschreibt die Schreibweise, nicht die Bindung.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** $FV(\varphi)$ bestimmen — Syntaxbaum von außen nach innen durchgehen und bei jedem Quantor die gebundene Variable aus der freien Menge entfernen.
- **Falle:** Quantorenreichweite bis zum Formelende lesen. Ein Quantor bindet nur seine unmittelbar folgende Teilformel; Klammern entscheiden.
- **Falle:** Von „$x$ kommt gebunden vor“ auf „$x$ ist nicht frei“ schließen. Beide Vorkommensarten können denselben Namen tragen.
- **Falle:** „geschlossen“ mit „quantorenfrei“ gleichsetzen. Geschlossen heißt ohne freie Variablen; Quantoren sind erlaubt.
- **Falle:** $\varphi(x,y)$ als „$x$ und $y$ kommen frei vor“ lesen. Die Schreibweise sagt nur, dass keine anderen Variablen frei sind.

## Selbsttest

> [!question]- Ist $\exists x\, R(x,y) \wedge \forall y\, S(y)$ geschlossen?
> Nein. Das $y$ in $R(x,y)$ liegt außerhalb des Bereichs von $\forall y$ und ist frei. $FV = \{y\}$; das $x$ ist gebunden.

> [!question]- Wie viele freie Vorkommen hat $x$ in $\forall x\, P(x) \vee Q(x)$?
> Eins. Das $x$ in $P(x)$ ist gebunden, das $x$ in $Q(x)$ frei — vorausgesetzt, die Formel ist als $(\forall x\, P(x)) \vee Q(x)$ geklammert.

> [!question]- Warum ist $\forall x\, \exists y\, E(x,y)$ geschlossen, obwohl zwei Variablen vorkommen?
> Beide Vorkommen liegen im Bereich ihres Quantors. Geschlossenheit verlangt nicht, dass keine Variablen auftreten, sondern dass keine frei bleiben.

## Verknüpfungen

- Braucht: [[Prädikatenlogische Formel]], [[Term]]
- Führt zu: [[Substitution]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_C1_Grundlagen-der-Praedikatenlogik.pdf`

---
title: "Prädikatenlogische Formel"
aliases: ["first-order formula", "PL-Formel", "S-Formel", "prädikatenlogische Formel"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. C.1 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_C1_Grundlagen-der-Praedikatenlogik.pdf"
requires: ["[[Term]]", "[[Prädikat]]"]
leads_to: ["[[Freie und gebundene Variablen]]", "[[Substitution]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. C.1 (WS26/27)

# Prädikatenlogische Formel

**In einem Satz.** Eine prädikatenlogische Formel ist aus Termen, Prädikaten, Junktoren und Quantoren aufgebaut.

## Lesen & Schreiben

- Liest man: „$\forall x\, \varphi$“ als „für alle $x$ gilt $\varphi$“, „$\exists x\, \varphi$“ als „es gibt ein $x$ mit $\varphi$“.
- Symbole: $\neg, \wedge, \vee$ aus der Aussagenlogik; $\forall$ Allquantor, $\exists$ Existenzquantor; Klammern legen den Aufbau fest.
- $\mathrm{PL}(S)$ bezeichnet die Menge der prädikatenlogischen $S$-Formeln zu einer Signatur $S$.
- Synonyme: Formel, $S$-Formel · englisch: first-order formula
- Nicht verwechseln mit: [[Term]] — Formeln haben Wahrheitswerte, Terme bezeichnen Objekte.

## Definition

> [!abstract] Syntax der Prädikatenlogik
> Sei $S$ eine Signatur. Die Menge $\mathrm{PL}(S)$ ist induktiv definiert:
>
> 1. Ist $R$ ein $k$-stelliges Relationssymbol aus $S$ und sind $t_1,\dots,t_k$ $S$-Terme, so ist $R(t_1,\dots,t_k)$ in $\mathrm{PL}(S)$.
> 2. Sind $\varphi, \varphi_1, \varphi_2$ in $\mathrm{PL}(S)$, so auch $\neg\varphi$, $(\varphi_1 \wedge \varphi_2)$ und $(\varphi_1 \vee \varphi_2)$.
> 3. Ist $x$ eine Variable und $\varphi$ in $\mathrm{PL}(S)$, so sind auch $\exists x\, \varphi$ und $\forall x\, \varphi$ in $\mathrm{PL}(S)$.
>
> Bestandteile:
> - **Atom** $R(t_1,\dots,t_k)$: die einzige Grundform; sie enthält keine Junktoren und keine Quantoren.
> - **Junktor**: verknüpft Formeln zu einer neuen Formel.
> - **Quantor**: bindet eine Variable innerhalb seiner Reichweite; die Reichweite ist die unmittelbar folgende Teilformel.

> [!info] Varianten
> Formeln, die nur mit (1) und (2) gebildet werden, heißen **quantorenfrei**; Atome und negierte Atome heißen **Literale**. Eine Formel ohne freie Variablen heißt **geschlossen**. Klammern werden eingespart, wo die Lesart eindeutig bleibt — die Vorlesung klammert etwa das äußere Klammerpaar nicht.

## Bild

Eine Formel ist ein Bauplan, dessen Blätter Atome sind und dessen innere Knoten Junktoren oder Quantoren. Der Bauplan entscheidet über die Bedeutung: $\forall z\, P(x,g(z)) \vee \forall y\, P(f(z),y)$ ist zuerst eine Disjunktion, erst darunter stehen die Quantoren. Deshalb reicht der Quantor nur so weit, wie sein Teilbaum reicht — nicht bis zum Zeilenende.

## Beispiele

> [!example] Atom und Literal
> Sei $S = \{R,f,c\}$ mit 1-stelligem $R$ und 2-stelligem $f$. Dann ist $R(f(x,c))$ eine atomare Formel und damit ein Literal. $\neg R(f(c,y))$ ist ebenfalls ein Literal, aber nicht atomar, weil die Negation davorsteht.

> [!example] Quantorenfrei
> $R(f(x,c)) \wedge \neg R(f(c,y))$ entsteht aus zwei Literalen mit Regel 2 und enthält keinen Quantor. Die Formel ist quantorenfrei, aber nicht atomar und nicht geschlossen: $x$ und $y$ kommen frei vor.

> [!example] Reichweite eines Quantors
> In $\forall z\, P(x,g(z)) \vee \forall y\, P(f(z),y)$ bindet $\forall z$ nur $P(x,g(z))$ und $\forall y$ nur $P(f(z),y)$. Das $z$ in $f(z)$ innerhalb des zweiten Teils ist frei; das äußere $\vee$ ist die letzte Operation.

> [!failure] Keine Formel
> „$\forall x$“ allein ist keine Formel, weil nach Regel 3 eine Formel folgen muss. $R(x) \wedge$ ist ebenfalls keine Formel: Der Junktor braucht zwei Formeln. $f(x)$ ist ein Term und wird erst durch ein Prädikat zur Formel.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Formel in Prosa übersetzen oder umgekehrt — zuerst die äußerste Operation bestimmen, dann von außen nach innen weitergehen.
- **Falle:** Quantorenreichweite zu groß annehmen. $\forall x\, P(x) \vee Q(x)$ bindet nur $P(x)$; das zweite $x$ ist frei. Wer bis zum Ende liest, übersieht das.
- **Falle:** Klammern als Dekoration behandeln. $(\varphi_1 \wedge \varphi_2) \vee \varphi_3$ und $\varphi_1 \wedge (\varphi_2 \vee \varphi_3)$ sind verschiedene Formeln.
- **Falle:** Term und Formel vertauschen. $R(c)$ ist eine Formel, $c$ ein Term; „$R$“ ohne Argumente ist keins von beiden.
- **Falle:** „geschlossen“ mit „quantorenfrei“ verwechseln. Eine geschlossene Formel darf Quantoren enthalten, solange keine Variable frei bleibt.

## Selbsttest

> [!question]- Ist $\neg R(x) \vee \forall y\, S(y)$ quantorenfrei?
> Nein. Der zweite Teil enthält den Allquantor; quantorenfrei sind nur Formeln, die ausschließlich mit Atomen, Negation, $\wedge$ und $\vee$ gebildet werden.

> [!question]- Welche Operation ist in $\forall x\, (P(x) \wedge \exists y\, R(x,y))$ die äußerste?
> Der Allquantor $\forall x$. Er bindet die gesamte Klammer; innerhalb steht eine Konjunktion, deren zweiter Teil wiederum ein Existenzquantor ist.

> [!question]- Warum ist $R(f(x), c)$ atomar, obwohl darin ein Funktionssymbol vorkommt?
> „Atomar“ bezieht sich auf den obersten Junktor. $R$ ist ein Prädikat, $f(x)$ und $c$ sind Terme; es gibt keine Negation, keinen Junktor und keinen Quantor darüber.

## Verknüpfungen

- Braucht: [[Term]], [[Prädikat]]
- Führt zu: [[Freie und gebundene Variablen]], [[Substitution]]
- Ausgewertet in: [[Struktur]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_C1_Grundlagen-der-Praedikatenlogik.pdf`

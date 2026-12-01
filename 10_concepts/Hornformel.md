---
title: "Hornformel"
aliases: ["Horn formula", "Horn-Formel", "Hornklausel", "Horn clause"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.3 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_A3_Erfuellbarkeit-aussagenlogischer-Formeln.pdf"
requires: ["[[Normalform]]", "[[Implikation]]"]
leads_to: ["[[Markierungsalgorithmus]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.3 (WS26/27)

# Hornformel

**In einem Satz.** Eine Hornformel ist eine KNF, in der jede Klausel höchstens ein positives Literal enthält.

## Lesen & Schreiben

- Liest man: „$\varphi$ ist eine Horn-Formel“, „$K$ ist eine Horn-Klausel“
- Symbole: Klausel $K = \neg X_1 \lor \dots \lor \neg X_k \lor X_{k+1} \lor \dots \lor X_m$ mit Variablen $X_i$
- Englisch: Horn formula, Horn clause; benannt nach Alfred Horn (1918–2001)
- Nicht verwechseln mit: [[Normalform]] — Horn ist eine zusätzliche Einschränkung an eine KNF, keine eigene Normalform

## Definition

> [!abstract] Horn-Klausel und Horn-Formel
> Eine Klausel $(L_1 \lor \dots \lor L_k)$ heißt **Horn-Klausel**, falls sie höchstens ein positives Literal $L_i$ hat. Eine Formel in KNF heißt **Horn-Formel**, falls alle ihre Klauseln Horn-Klauseln sind.
>
> Jede Horn-Klausel lässt sich in **Implikationsform** schreiben:
> $$(\neg X_1 \lor \dots \lor \neg X_k \lor X) \;\equiv\; (X_1 \land \dots \land X_k) \Rightarrow X,$$
> bei leerer Konsequenz entsprechend $(X_1 \land \dots \land X_k) \Rightarrow \bot$.

> [!info] Sonderfälle
> - Ein einzelnes positives Literal $X$ ist die Klausel $(\top \Rightarrow X)$ und heißt **Faktum**.
> - Eine Klausel ohne positives Literal ist $(X_1 \land \dots \land X_k) \Rightarrow \bot$.
> - Die leere Klausel $\square$ ist $(\top \Rightarrow \bot)$.
> - Die leere Konjunktion von Klauseln ist ebenfalls eine Horn-Formel (Ergänzung).

## Bild

Eine Horn-Klausel ist eine Regel mit vielen möglichen Voraussetzungen und höchstens einer Folgerung: „Wenn $X_1$ und … und $X_k$ gelten, dann $X$.“ Sie kann viele Bedingungen verlangen, aber nie zwei verschiedene Ergebnisse gleichzeitig behaupten. Genau diese Einseitigkeit macht Horn-Formeln algorithmisch leicht.

## Beispiele

> [!example] Horn-Formel
> $$(A_1 \lor \neg A_2 \lor \neg A_3) \land A_2 \land (\neg A_1 \lor \neg A_3 \lor \neg A_4)$$
> ist eine Horn-Formel. In Implikationsform:
> $$((A_2 \land A_3) \Rightarrow A_1) \land (\top \Rightarrow A_2) \land ((A_1 \land A_3 \land A_4) \Rightarrow \bot).$$
> Die erste Klausel hat genau ein positives Literal, die zweite ist ein Faktum, die dritte hat keines.

> [!example] Keine Horn-Formel
> $$(A_1 \lor \neg A_2 \lor \neg A_3) \land (\neg A_1 \lor A_3 \lor A_4)$$
> ist keine Horn-Formel: Die zweite Klausel enthält mit $A_3$ und $A_4$ zwei positive Literale.

> [!example] Erfüllbarkeitserhaltend umformen
> Die KNF $(\neg A \lor B) \land (B \lor C) \land (\neg B \lor \neg C)$ ist keine Horn-Formel, weil $(B \lor C)$ zwei positive Literale hat. Durch Ersetzen von $C$ durch $\neg C$ entsteht eine erfüllbarkeitsäquivalente Horn-Formel; siehe [[Erfüllbarkeitsäquivalente Umformung]].

> [!failure] Zwei positive Literale
> $(A \lor B)$ ist keine Horn-Klausel. Sie behauptet „$A$ oder $B$“ und lässt sich nicht als Regel mit einer einzigen Konsequenz schreiben. Wer sie dennoch in die Implikationsform $(\top \Rightarrow A \lor B)$ presst, verlässt die Klasse der Horn-Formeln.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Ist $\varphi$ eine Horn-Formel?“ — erst KNF herstellen, dann jede Klausel auf höchstens ein positives Literal prüfen.
- **Aufgabentyp:** „Bringe $\varphi$ in Implikationsform.“ — negative Literale in die Prämisse, das positive Literal in die Konsequenz.
- **Falle:** „höchstens ein positives Literal“ heißt nicht „genau ein“. Klauseln mit null positiven Literalen sind Horn-Klauseln und erlauben $\bot$ als Konsequenz.
- **Falle:** Die Eigenschaft wird an der KNF geprüft. Eine Formel mit $\leftrightarrow$ oder $\Rightarrow$ ist erst nach der Umformung beurteilbar.
- **Falle:** Horn-Formeln sind nicht dasselbe wie Formeln in Implikationsform; die Implikationsform ist nur eine andere Schreibweise für Klauseln.

## Selbsttest

> [!question]- Ist $(A \lor B \lor \neg C)$ eine Horn-Klausel?
> Nein. Sie hat mit $A$ und $B$ zwei positive Literale. Erlaubt wäre höchstens eines, etwa in $(A \lor \neg B \lor \neg C)$.

> [!question]- Wie lautet die Implikationsform von $(\neg A \lor \neg B \lor C)$?
> $(A \land B) \Rightarrow C$. Die negativen Literale werden zu Prämissen, das positive zur Konsequenz.

> [!question]- Warum sind Horn-Formeln interessant?
> Für sie entscheidet der [[Markierungsalgorithmus]] die Erfüllbarkeit in linearer Zeit, während das allgemeine SAT-Problem keinen bekannten polynomiellen Algorithmus hat.

## Verknüpfungen

- Braucht: [[Normalform]], [[Implikation]]
- Führt zu: [[Markierungsalgorithmus]], [[Erfüllbarkeitsäquivalente Umformung]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_A3_Erfuellbarkeit-aussagenlogischer-Formeln.pdf`

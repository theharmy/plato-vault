---
title: "Modallogische Normalform"
aliases: ["modal normal form", "Negationsnormalform", "NNF"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. B.1 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_B1_Grundlagen-der-Modallogik.pdf"
requires: ["[[Modallogische Äquivalenz]]", "[[Modaloperator]]"]
leads_to: ["[[Modallogisches Tableau]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. B.1 (WS26/27)

# Modallogische Normalform

**In einem Satz.** Eine modallogische Normalform bringt eine Formel in eine standardisierte Gestalt aus Literalen sowie Box- und Diamond-Ausdrücken.

## Lesen & Schreiben

- Liest man: „$\varphi$ ist in Negationsnormalform“, „$\varphi$ ist in NNF“
- Symbole: $\neg$ nur vor Variablen; $\Box$, $\Diamond$ dürfen beliebig geschachtelt bleiben
- Synonyme: Negationsnormalform, NNF · englisch: negation normal form
- Nicht verwechseln mit: [[Normalform]] der Aussagenlogik — KNF und DNF werden in der Modallogik in dieser Vorlesung nicht eingeführt.

## Definition

> [!abstract] Modallogische Normalform — Negationsnormalform
> Eine modallogische Formel ist in **Negationsnormalform** (NNF), wenn jedes Vorkommen von $\neg$ unmittelbar vor einer Aussagenvariablen steht. Sie ist also aus Literalen — Variablen $X$ oder negierten Variablen $\neg X$ — sowie aus $\land$, $\lor$, $\Box$ und $\Diamond$ aufgebaut.
>
> Zu jeder modallogischen Formel $\varphi$ gibt es eine äquivalente Formel $\varphi'$ in NNF. Die Umformung benutzt:
> $$\neg\Box\psi\equiv\Diamond\neg\psi,\qquad \neg\Diamond\psi\equiv\Box\neg\psi,$$
> außerdem die De-Morgan-Gesetze und die Elimination von $\to$ und $\leftrightarrow$. Die Negation wird dabei schrittweise nach innen geschoben.

> [!info] Einordnung
> Die Vorlesung zeigt die Existenz der NNF als Folgerung B.1.3. Eine **eindeutige** Normalform ist damit nicht behauptet: Mehrere NNF-Formeln können zueinander äquivalent sein. Ein modallogisches Analogon zu KNF oder DNF wird in B.1 nicht definiert.

## Bild

Die Negation ist ein Vorzeichen, das man nach innen trägt, bis es nur noch an den Blättern des Formelbaums steht. Auf dem Weg nach innen wechselt es bei jedem Modaloperator die Seite: Aus $\neg\Box$ wird $\Diamond\neg$, aus $\neg\Diamond$ wird $\Box\neg$. Am Ende steht eine Formel, in der jede Negation genau eine Variable trifft.

## Beispiele

> [!example] Negation vor einer Box
> $\neg\Box(A\lor\neg B)$ wird zu $\Diamond\neg(A\lor\neg B)$, dann mit De Morgan zu $\Diamond(\neg A\land B)$. Die Negation steht jetzt nur noch vor $A$; $B$ bleibt positiv.

> [!example] Negation vor einer Konjunktion
> $\neg(\Diamond A\land\Box B)$ wird mit De Morgan zu $\neg\Diamond A\lor\neg\Box B$ und mit Dualität zu $\Box\neg A\lor\Diamond\neg B$. Beide Disjunkte sind in NNF.

> [!example] Implikation beseitigen
> $\Box(A\to B)$ wird zu $\Box(\neg A\lor B)$. Die Implikation verschwindet, die Negation steht vor $A$, und $\Box$ bleibt als äußerer Operator stehen.

> [!failure] NNF heißt nicht negationsfrei
> $\Box\neg A$ ist in NNF, obwohl ein $\neg$ vorkommt. Verlangt ist nur, dass die Negation unmittelbar vor einer Variablen steht. Eine Formel wie $\neg\Box A$ ist dagegen **nicht** in NNF, weil die Negation vor einem Modaloperator steht.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Formel in NNF bringen — Implikationen und Äquivalenzen eliminieren, dann Negationen mit Dualität und De Morgan nach innen ziehen.
- **Falle:** Bei $\neg\Box\psi$ muss die Negation auch den Operator wechseln: $\Diamond\neg\psi$, nicht $\Diamond\psi$.
- **Falle:** Die Reihenfolge der Umformungen ist nicht eindeutig. Prüfe am Ende, dass jede Negation wirklich nur vor einer Variablen steht.
- **Falle:** NNF ist keine kanonische Form. Zwei äquivalente Formeln können verschiedene NNF haben; für den Tableaukalkül genügt irgendeine NNF.

## Selbsttest

> [!question]- Ist $\neg(A\land\Box B)$ in NNF?
> Nein. Die Negation steht vor der gesamten Konjunktion. Eine NNF ist $\neg A\lor\neg\Box B$ und weiter $\neg A\lor\Diamond\neg B$.

> [!question]- Wie lautet die NNF von $\neg\Diamond\neg A$?
> Zuerst Dualität: $\Box\neg\neg A$. Dann doppelte Negation: $\Box A$. Das ist in NNF.

> [!question]- Warum genügt für den Tableaukalkül eine NNF?
> Weil die Tableauregeln für $\land$, $\lor$ und Literale formuliert sind und $\Box$, $\Diamond$ getrennt behandelt werden. In NNF gibt es keine negierten Modaloperatoren mehr, die zusätzliche Regeln bräuchten.

## Verknüpfungen

- Braucht: [[Modallogische Äquivalenz]], [[Modaloperator]]
- Führt zu: [[Modallogisches Tableau]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_B1_Grundlagen-der-Modallogik.pdf`

---
title: "Modallogik"
aliases: ["modal logic", "Modale Logik"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. B.1 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_B1_Grundlagen-der-Modallogik.pdf"
requires: ["[[Aussage]]", "[[Junktor]]"]
leads_to: ["[[Kripkestruktur]]", "[[Modaloperator]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. B.1 (WS26/27)

# Modallogik

**In einem Satz.** Die Modallogik erweitert die Aussagenlogik um Operatoren für Notwendigkeit und Möglichkeit.

## Lesen & Schreiben

- Liest man: „$\Box\varphi$ gilt in $w$“, „$\Diamond\varphi$ gilt in $w$“
- Symbole: $\Box$ (Box, Notwendigkeit), $\Diamond$ (Diamond, Möglichkeit), $\models$
- Synonyme: modale Logik · englisch: modal logic
- Nicht verwechseln mit: [[Prädikatenlogische Formel]] — Modaloperatoren quantifizieren über erreichbare Welten, nicht über alle Objekte.

## Definition

> [!abstract] Modallogik — Syntax und Semantik
> Die Menge $ML$ der modallogischen Formeln ist induktiv definiert:
> 1. $\top$, $\bot$ und jede Aussagenvariable $X\in AV$ sind in $ML$.
> 2. Sind $\varphi,\psi\in ML$, so auch $\neg\varphi$, $(\varphi\land\psi)$ und $(\varphi\lor\psi)$.
> 3. Ist $\varphi\in ML$, so auch $\Box\varphi$ und $\Diamond\varphi$.
>
> Eine Kripkestruktur $\mathcal{K}=(W,R,v)$ bewertet jede Welt $w\in W$ durch die Menge $v(w)\subseteq AV$ der dort wahren Variablen. Die Semantik ist induktiv; für die Modaloperatoren gilt:
> $$(\mathcal{K},w)\models\Box\varphi \iff \text{für alle } w' \text{ mit } (w,w')\in R \text{ gilt } (\mathcal{K},w')\models\varphi,$$
> $$(\mathcal{K},w)\models\Diamond\varphi \iff \text{es gibt } w' \text{ mit } (w,w')\in R \text{ und } (\mathcal{K},w')\models\varphi.$$
>
> Die übrigen Junktoren werden wie in der Aussagenlogik ausgewertet.

> [!info] Varianten
> Die Vorlesung schreibt $\mathcal{K}=(V,E,P)$ statt $(W,R,v)$; $E$ ist die Übergangsrelation, $P(s)$ die Menge der in $s$ wahren Variablen. Die Schreibweise ändert nur die Namen.

## Bild

Eine Kripkestruktur ist ein gerichteter Graph möglicher Welten; jede Welt trägt eine Wahrheitsbelegung. Eine Formel wird in einer Welt ausgewertet, und $\Box$ bzw. $\Diamond$ schauen entlang der ausgehenden Kanten. $\Box$ ist der Allquantor über die Nachfolger, $\Diamond$ der Existenzquantor. Die Modalität beschreibt also nicht die Welt selbst, sondern das, was von ihr aus erreichbar ist.

## Beispiele

> [!example] Wissen als Notwendigkeit
> Im Muddy-Children-Modell $K_1$ gilt in Welt 1: $(K_1,1)\models\Diamond_A\neg A$. Alfred hält eine Welt für möglich, in der er selbst kein schmutziges Gesicht hat. Zugleich gilt $(K_1,1)\models\Box_A B$: In allen Welten, die Alfred für möglich hält, hat Beate ein schmutziges Gesicht. Die Indizes $A,B$ markieren hier die Kanten der einzelnen Kinder; die Vorlesung geht später zu unbeschrifteten Kanten über.

> [!example] Zwei Schritte im Murmelspiel
> Im Murmelspiel $K_M$ gilt $(K_M,1)\models\Diamond\Diamond\Box D$: Von der Grundstellung aus kann das System zwei Züge machen und erreicht dann einen Zustand, in dem die dritte Murmel sicher in $D$ landet. Die Formel ist also eine Aussage über erreichbare Zustände, nicht über den aktuellen Zustand allein.

> [!failure] Kein Wahrheitsbegriff ohne Welt
> $\Box A$ ist keine Aussage, die „an sich“ wahr oder falsch ist. Erst mit einer Kripkestruktur und einer Welt $w$ hat $(\mathcal{K},w)\models\Box A$ einen Wahrheitswert. Wer $\Box A$ wie eine aussagenlogische Variable behandelt, übersieht die relationale Semantik.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Formel in einer gegebenen Kripkestruktur auswerten — bottom-up, Welt für Welt, wie in der Wahrheitstabelle für die Aussagenlogik.
- **Falle:** $\Box\varphi$ ist in einer Welt ohne Nachfolger leer wahr. $\Diamond\varphi$ ist dort falsch. Das ist kein Sonderfall, sondern die Semantik.
- **Falle:** $\Box\varphi$ bedeutet nicht „$\varphi$ gilt jetzt“. Ohne Reflexivität folgt aus $\Box\varphi$ nicht $\varphi$.
- **Falle:** Die Modaloperatoren binden stärker als $\land,\lor$; $\Box A\land B$ liest du als $(\Box A)\land B$.

## Selbsttest

> [!question]- Warum ist $\Box A$ in einer Welt ohne ausgehende Kante wahr?
> Weil die Bedingung „für alle Nachfolger $w'$ gilt …“ über eine leere Menge läuft. Es gibt keinen Nachfolger, der sie verletzt.

> [!question]- Wie ist $\Diamond\varphi$ definiert, ohne $\Box$ zu benutzen?
> $(\mathcal{K},w)\models\Diamond\varphi$ genau dann, wenn ein $w'$ mit $(w,w')\in R$ und $(\mathcal{K},w')\models\varphi$ existiert.

> [!question]- Ist $\Box(A\lor B)$ dasselbe wie $\Box A\lor\Box B$?
> Nein. $\Box(A\lor B)$ gilt, wenn in jedem Nachfolger mindestens $A$ oder $B$ gilt; die beiden Nachfolger dürfen sich unterscheiden. $\Box A\lor\Box B$ verlangt, dass in allen Nachfolgern dasselbe gilt. Allgemein gilt nur $\Box A\lor\Box B\models\Box(A\lor B)$.

## Verknüpfungen

- Braucht: [[Aussage]], [[Junktor]]
- Führt zu: [[Kripkestruktur]], [[Modaloperator]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_B1_Grundlagen-der-Modallogik.pdf`

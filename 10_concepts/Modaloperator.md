---
title: "Modaloperator"
aliases: ["modal operator", "Box", "Diamond", "Notwendigkeit", "Möglichkeit"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. B.1 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_B1_Grundlagen-der-Modallogik.pdf"
requires: ["[[Modallogik]]", "[[Kripkestruktur]]"]
leads_to: ["[[Modallogische Äquivalenz]]", "[[Modallogische Normalform]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. B.1 (WS26/27)

# Modaloperator

**In einem Satz.** Ein Modaloperator drückt aus, ob eine Aussage in allen oder in mindestens einem erreichbaren Zustand gilt.

## Lesen & Schreiben

- Liest man: „Box $\varphi$“, „Diamond $\varphi$“, „notwendig $\varphi$“, „möglich $\varphi$“
- Symbole: $\Box\varphi$ (in allen Nachfolgern), $\Diamond\varphi$ (in mindestens einem Nachfolger)
- Synonyme: Notwendigkeitsoperator, Möglichkeitsoperator · englisch: box, diamond, necessity, possibility
- Nicht verwechseln mit: $\forall$ und $\exists$ — die Modaloperatoren quantifizieren nur über $R$-Nachfolger, nicht über alle Welten.

## Definition

> [!abstract] Modaloperator — Semantik
> Sei $\mathcal{K}=(W,R,v)$ eine Kripkestruktur und $w\in W$. Dann gilt:
> $$(\mathcal{K},w)\models\Box\varphi \iff \text{für alle } w'\in W \text{ mit } (w,w')\in R \text{ gilt } (\mathcal{K},w')\models\varphi,$$
> $$(\mathcal{K},w)\models\Diamond\varphi \iff \text{es gibt } w'\in W \text{ mit } (w,w')\in R \text{ und } (\mathcal{K},w')\models\varphi.$$
>
> $\Box$ heißt **Notwendigkeitsoperator** oder **Box**, $\Diamond$ heißt **Möglichkeitsoperator** oder **Diamond**. Die beiden Operatoren sind dual:
> $$\neg\Box\varphi\equiv\Diamond\neg\varphi,\qquad \neg\Diamond\varphi\equiv\Box\neg\varphi.$$

> [!info] Varianten
> In der Vorlesung tragen die Kanten zunächst Beschriftungen für Akteure, und man schreibt $\Box_A$ bzw. $\Diamond_A$. Später werden nur unbeschriftete Kanten betrachtet; dann bleiben $\Box$ und $\Diamond$. Die Semantik ist in beiden Fällen dieselbe, nur die Relation ist feiner oder gröber.

## Bild

$\Box$ und $\Diamond$ sind gerichtete Quantoren. $\Box\varphi$ sagt: Egal welchen ausgehenden Pfeil man nimmt, am Ende gilt $\varphi$. $\Diamond\varphi$ sagt: Es gibt mindestens einen ausgehenden Pfeil, an dessen Ende $\varphi$ gilt. Der Unterschied ist derselbe wie zwischen „alle Türen führen in einen Raum mit $\varphi$“ und „mindestens eine Tür führt in einen Raum mit $\varphi$“. Über die aktuelle Welt sagt $\Box\varphi$ zunächst nichts.

## Beispiele

> [!example] Box in einem Muddy-Children-Modell
> In Welt 1 des Modells $K_1$ gilt $(K_1,1)\models\Box_A B$: Alle Welten, die Alfred von Welt 1 aus für möglich hält, sind Welten, in denen Beate ein schmutziges Gesicht hat. Dagegen gilt $(K_1,1)\models\Diamond_A\neg A$: Alfred hält mindestens eine Welt für möglich, in der er selbst sauber ist.

> [!example] Diamond im Murmelspiel
> In der Grundstellung des Murmelspiels gilt $(K_M,1)\models\Diamond\Box D$: Es gibt einen Einwurf, nach dem die nächste Murmel sicher in $D$ landet. $\Diamond$ beschreibt hier die Existenz eines möglichen Übergangs, $\Box$ die Allheit über die danach erreichbaren Zustände.

> [!failure] Box ist kein Allquantor über alle Welten
> $\Box A$ gilt nicht schon dann, wenn $A$ in jeder Welt der Kripkestruktur wahr ist. Entscheidend sind nur die Nachfolger der aktuellen Welt. Eine Welt mit $A$ in allen Welten, aber ohne Nachfolger, erfüllt $\Box A$ ohnehin; eine Welt mit einem einzigen Nachfolger ohne $A$ erfüllt es nicht, auch wenn $A$ anderswo gilt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** $\Box$ und $\Diamond$ entlang der Kanten auswerten — erst die Teilformel in allen Nachfolgern prüfen, dann die Modalität.
- **Falle:** $\Box\varphi$ ist bei leerer Nachfolgermenge wahr, $\Diamond\varphi$ falsch. Diese beiden Fälle werden oft verwechselt.
- **Falle:** $\Box\varphi$ impliziert $\varphi$ nicht. Das gilt nur, wenn $R$ reflexiv ist; die reine Modallogik setzt das nicht voraus.
- **Falle:** $\Box$ distribuiert über $\land$, $\Diamond$ über $\lor$. Für $\lor$ bzw. $\land$ gelten nur einseitige Folgerungen, keine Äquivalenzen.

## Selbsttest

> [!question]- Warum sind $\Box$ und $\Diamond$ dual?
> Weil $\neg\Box\varphi$ genau dann gilt, wenn nicht alle Nachfolger $\varphi$ erfüllen, also wenn ein Nachfolger $\neg\varphi$ erfüllt. Das ist $\Diamond\neg\varphi$. Die andere Richtung folgt analog.

> [!question]- Gilt $\Box(A\land B)\equiv\Box A\land\Box B$?
> Ja. „In allen Nachfolgern gilt $A$ und $B$“ ist gleichbedeutend damit, dass in allen Nachfolgern $A$ und in allen Nachfolgern $B$ gilt.

> [!question]- Gilt $\Diamond(A\land B)\equiv\Diamond A\land\Diamond B$?
> Nein. Die rechte Seite kann von zwei verschiedenen Nachfolgern zeugen, von denen einer nur $A$ und der andere nur $B$ erfüllt. Für die linke Seite muss ein einziger Nachfolger beide erfüllen. Allgemein gilt nur $\Diamond(A\land B)\models\Diamond A\land\Diamond B$.

## Verknüpfungen

- Braucht: [[Modallogik]], [[Kripkestruktur]]
- Führt zu: [[Modallogische Äquivalenz]], [[Modallogische Normalform]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_B1_Grundlagen-der-Modallogik.pdf`

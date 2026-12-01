---
title: "Modallogische Äquivalenz"
aliases: ["modal equivalence", "modallogische Folgerung", "modal consequence"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. B.1 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_B1_Grundlagen-der-Modallogik.pdf"
requires: ["[[Modaloperator]]", "[[Kripkestruktur]]"]
leads_to: ["[[Modallogische Normalform]]", "[[Bisimulation]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. B.1 (WS26/27)

# Modallogische Äquivalenz

**In einem Satz.** Zwei modallogische Formeln sind äquivalent, wenn sie in jeder Kripkestruktur an jedem Knoten denselben Wahrheitswert haben.

## Lesen & Schreiben

- Liest man: „$\varphi$ und $\psi$ sind äquivalent“, „$\psi$ folgt aus $\varphi$“
- Symbole: $\varphi\equiv\psi$ (Äquivalenz), $\varphi\models\psi$ (Folgerung)
- Synonyme: Gleichwertigkeit, logische Äquivalenz · englisch: modal equivalence, modal consequence
- Nicht verwechseln mit: $\leftrightarrow$ — das ist ein Junktor **innerhalb** einer Formel; $\equiv$ ist eine Aussage **über** zwei Formeln.

## Definition

> [!abstract] Modallogische Äquivalenz und Folgerung
> Seien $\varphi,\psi$ modallogische Formeln.
> - $\varphi$ und $\psi$ heißen **äquivalent**, geschrieben $\varphi\equiv\psi$, wenn für jede Kripkestruktur $\mathcal{K}$ und jede Welt $w$ gilt:
>   $$(\mathcal{K},w)\models\varphi \iff (\mathcal{K},w)\models\psi.$$
> - $\psi$ **folgt aus** $\varphi$, geschrieben $\varphi\models\psi$, wenn für jede Kripkestruktur $\mathcal{K}$ und jede Welt $w$ mit $(\mathcal{K},w)\models\varphi$ auch $(\mathcal{K},w)\models\psi$ gilt.
>
> $\varphi$ heißt **allgemeingültig**, wenn $\varphi\equiv\top$.

> [!info] Varianten
> Die Vorlesung definiert die Begriffe für $ML$-Formeln und notiert dieselben Symbole wie in der Aussagenlogik. Die Definition quantifiziert über **alle** Kripkestrukturen und **alle** Welten; ein einzelnes Modell genügt nicht.

## Bild

Äquivalenz ist Gleichheit der Wahrheitsmenge über dem gesamten Universum aller Kripkestrukturen. Zwei Formeln können in einem konkreten Modell zufällig denselben Wert haben und trotzdem nicht äquivalent sein. Die Folgerung ist die gerichtete Version: Jede Welt, die $\varphi$ erfüllt, erfüllt auch $\psi$; die Umkehrung muss nicht gelten.

## Beispiele

> [!example] Dualität
> Für jede Formel $\varphi$ gilt $\neg\Box\varphi\equiv\Diamond\neg\varphi$. In Worten: „Nicht in allen Nachfolgern gilt $\varphi$“ ist gleichbedeutend mit „In mindestens einem Nachfolger gilt $\neg\varphi$“. Das ist die semantische Fassung der Dualität der Modaloperatoren.

> [!example] Distributivität über Konjunktion
> $\Box(\varphi\land\psi)\equiv\Box\varphi\land\Box\psi$. Beide Seiten verlangen, dass in jedem Nachfolger sowohl $\varphi$ als auch $\psi$ gilt. Analog gilt $\Diamond(\varphi\lor\psi)\equiv\Diamond\varphi\lor\Diamond\psi$.

> [!example] Distribution der Implikation
> $\Box(\varphi\to\psi)\models\Box\varphi\to\Box\psi$. Gilt in allen Nachfolgern $\varphi\to\psi$ und in allen Nachfolgern $\varphi$, so gilt in allen Nachfolgern $\psi$. Die Umkehrung ist keine Äquivalenz.

> [!failure] Ein Modell ist kein Beweis
> Dass $\varphi$ und $\psi$ in einem einzigen ausgezeichneten Modell an einer Welt denselben Wert haben, zeigt keine Äquivalenz. Für $\varphi\equiv\psi$ müssen alle Kripkestrukturen und alle Welten übereinstimmen. Ein Gegenmodell genügt, um die Äquivalenz zu widerlegen.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Äquivalenz oder Folgerung nachweisen — semantisch über beliebige Strukturen argumentieren oder ein Gegenmodell konstruieren.
- **Falle:** $\equiv$ und $\leftrightarrow$ werden vertauscht. $\varphi\leftrightarrow\psi$ ist eine Formel, die selbst in Modellen ausgewertet wird; $\varphi\equiv\psi$ ist eine meta-sprachliche Aussage.
- **Falle:** $\Box$ distribuiert über $\land$, aber nicht über $\lor$. Bei $\lor$ gilt nur $\Box\varphi\lor\Box\psi\models\Box(\varphi\lor\psi)$.
- **Falle:** Aus $\varphi\models\psi$ folgt nicht $\psi\models\varphi$. Die Folgerung hat eine Richtung; die Äquivalenz hat beide.

## Selbsttest

> [!question]- Was ist der Unterschied zwischen $\varphi\equiv\psi$ und $\varphi\models\psi$?
> $\varphi\equiv\psi$ verlangt Übereinstimmung in beiden Richtungen an jeder Welt jeder Struktur. $\varphi\models\psi$ verlangt nur: Überall, wo $\varphi$ gilt, gilt auch $\psi$.

> [!question]- Gilt $\Box\varphi\models\varphi$?
> Nicht allgemein. Nur wenn die Übergangsrelation reflexiv ist, ist jeder Nachfolger auch die Welt selbst. Ohne diese Voraussetzung kann $\Box\varphi$ in einer Welt ohne Nachfolger wahr sein, während $\varphi$ dort falsch ist.

> [!question]- Warum ist $\Diamond(\varphi\land\psi)\models\Diamond\varphi\land\Diamond\psi$ gültig, aber nicht umgekehrt?
> Aus einem Nachfolger mit $\varphi\land\psi$ folgen beide Existenzaussagen. Umgekehrt können zwei verschiedene Nachfolger die beiden Konjunkte getrennt erfüllen; dann gibt es keinen gemeinsamen Zeugen.

## Verknüpfungen

- Braucht: [[Modaloperator]], [[Kripkestruktur]]
- Führt zu: [[Modallogische Normalform]], [[Bisimulation]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_B1_Grundlagen-der-Modallogik.pdf`

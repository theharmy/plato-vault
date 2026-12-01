---
title: "Einfaches Modell"
aliases: ["simple model", "Endliches-Modell-Eigenschaft", "Baummodelleigenschaft", "finite model property"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. B.3 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_B3_ML-Properties.pdf"
requires: ["[[Kripkestruktur]]", "[[Bisimulation]]", "[[Modallogisches Tableau]]"]
leads_to: ["[[Bisimulationsspiel]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. B.3 (WS26/27)

# Einfaches Modell

**In einem Satz.** Ein einfaches Modell ist ein endliches Baummodell; jede erfüllbare modallogische Formel besitzt eines.

## Lesen & Schreiben

- Liest man: „Modallogik hat die Endliches-Modell-Eigenschaft“, „Baummodelleigenschaft“, „Abwicklung von $\mathcal{K}$ in $s$“
- Symbole: $\mathcal{K} = (V,E,P)$ · Abwicklung $T_{\mathcal{K},s}$ · Bisimilarität $\sim$
- Englisch: finite model property, tree model property, unfolding
- Nicht verwechseln mit: [[Bisimulation]] — die Abwicklung ist ein Spezialfall, kein neuer Begriff

## Definition

> [!abstract] Einfache Modelle — B.3.3
> Ein **einfaches Modell** einer modallogischen Formel $\varphi$ ist ein endliches Baummodell von $\varphi$.
>
> Die Modallogik hat die **Endliches-Modell-Eigenschaft**: Ist $\varphi$ erfüllbar, so gibt es eine endliche Kripkestruktur $\mathcal{K}$ und eine Welt $w$ mit $(\mathcal{K},w) \models \varphi$.
>
> Sie hat die **Baummodelleigenschaft**: Jede Kripkestruktur ist zu ihrer Abwicklung bisimilar. Für jeden Knoten $s$ gilt also
> $$
> (\mathcal{K},s) \models \varphi \iff (T_{\mathcal{K},s},(s)) \models \varphi.
> $$
>
> Die **Abwicklung** $T_{\mathcal{K},s} = (V',E',P')$ hat als Welten alle endlichen Wege von $\mathcal{K}$, die in $s$ beginnen; $E'$ verlängert einen Weg um einen Knoten, und $P'$ bewertet einen Weg mit der Bewertung seines letzten Knotens.

## Bild

Zwei Vereinfachungen hintereinander:

1. **Endlich:** Der Tableaukalkül liefert zu jeder erfüllbaren Formel nicht nur „ja“, sondern ein endliches Modell — die Zweige des offenen Tableaus sind die Welten.
2. **Baum:** Ein Modell mit Zyklen lässt sich „ausrollen“. Aus dem Kreis $1 \to 2 \to 1$ wird ein unendlicher Baum $1, 1\!-\!2, 1\!-\!2\!-\!1, \dots$; die Formel merkt keinen Unterschied, weil sie nur endlich weit in die Zukunft schaut.

Beides zusammen: Jede erfüllbare Formel hat ein endliches Baummodell.

## Beispiele

> [!example] Zyklus ausrollen
> $\mathcal{K}$ habe die Welten $1,2$ mit $1 \to 2 \to 1$ und $P(1) = \{A\}$, $P(2) = \{B\}$. Die Abwicklung von $1$ aus ist der unendliche Baum der Wege $1, 1\!-\!2, 1\!-\!2\!-\!1, \dots$ mit denselben Bewertungen. Nach Lemma B.3.6 gilt $(1,1) \in \sim$, also erfüllen beide dieselben Formeln.

> [!example] Endliches Modell aus dem Tableau
> Für $\Diamond A \land \Box B$ liefert ein offenes Tableau zwei Welten: die Wurzel $s_1$ mit $B$ und einen Nachfolger $s_2$ mit $A$. Dieses Modell hat zwei Knoten und keinen Zyklus — es ist bereits einfach.

> [!example] Endlichkeit ist nicht Automatismus
> Eine Formel kann unendliche Modelle haben und trotzdem ein endliches. Die Eigenschaft sagt „es gibt eines“, nicht „alle sind endlich“.

> [!failure] Kein einfaches Modell
> Ein unendliches Modell ist kein einfaches Modell, auch wenn es die Formel erfüllt. Die Endliches-Modell-Eigenschaft behauptet nur die **Existenz** eines endlichen Modells, nicht die Endlichkeit jedes Modells.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige, dass $\varphi$ ein endliches Modell hat“ — Tableau bauen, offenen Zweig auslesen. „Zeige, dass $\mathcal{K}$ zu einem Baum bisimilar ist“ — Abwicklung angeben und Bisimulation nachrechnen.
- **Falle:** Endliches-Modell-Eigenschaft mit Endlichkeit aller Modelle verwechseln. Ein unendliches Modell widerlegt nichts.
- **Falle:** Die Abwicklung eines **endlichen** Modells ist endlich, die eines unendlichen nicht. Für die Baummodelleigenschaft sind unendliche Bäume ausdrücklich erlaubt.
- **Falle:** Abwicklung mit dem Original verwechseln. Die Abwicklung ist bisimilar, nicht isomorph; Knoten sind Wege, nicht Welten.
- **Falle:** Aus der Baummodelleigenschaft auf Entscheidbarkeit schließen. Sie liefert Struktur, nicht automatisch ein Verfahren.

## Selbsttest

> [!question]- Warum ist die Abwicklung eines endlichen Modells wieder endlich?
> Ein endliches Modell hat nur endlich viele Wege jeder Länge, und ein Weg ohne Wiederholung ist höchstens so lang wie die Knotenzahl. Mit Wiederholungen entstehen unendlich viele Wege — deshalb ist die Abwicklung im Allgemeinen unendlich.

> [!question]- Was besagt Lemma B.3.6?
> Dass $\mathcal{K}$ und seine Abwicklung $T_{\mathcal{K},s}$ an der Wurzel bisimilar sind. Daraus folgt, dass sie dieselben modallogischen Formeln erfüllen.

> [!question]- Folgt aus der Endliches-Modell-Eigenschaft, dass Modallogik entscheidbar ist?
> Nicht allein daraus. Sie ist ein Baustein: Zusammen mit einem Verfahren, das endliche Modelle aufzählt oder das Tableau terminiert, ergibt sich Entscheidbarkeit.

## Verknüpfungen

- Braucht: [[Kripkestruktur]], [[Bisimulation]], [[Modallogisches Tableau]]
- Führt zu: [[Bisimulationsspiel]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_B3_ML-Properties.pdf`

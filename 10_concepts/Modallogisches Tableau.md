---
title: "Modallogisches Tableau"
aliases: ["modal tableau", "modallogischer Tableaukalkül", "ML-Tableau"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. B.2 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_B2_Erfuellbarkeit-modallogischer-Formeln.pdf"
requires: ["[[Tableaukalkül]]", "[[Kripkestruktur]]"]
leads_to: ["[[Korrektheit des Tableaukalküls]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. B.2 (WS26/27)

# Modallogisches Tableau

**In einem Satz.** Das modallogische Tableau erweitert den Tableaukalkül um Regeln für Box und Diamond und arbeitet über erreichbare Knoten.

## Lesen & Schreiben

- Liest man: „Knoten $s_i,\psi$“, „Kante $(s_i,s_j)\in R$“, „$\Box$-Regel“, „$\Diamond$-Regel“
- Symbole: Paare $(s_i,\psi)$, Kanteneinträge $(s_i,s_j)\in R$, frische Welt $s_j$
- Synonyme: modallogischer Tableaukalkül, ML-Tableau · englisch: modal tableau
- Nicht verwechseln mit: [[Tableaukalkül]] — die aussagenlogische Version kennt keine Welten und keine Erreichbarkeitskanten.

## Definition

> [!abstract] Modallogisches Tableau
> Knoten werden mit Paaren $s_i,\psi$ beschriftet; zusätzlich können Kanten $(s_i,s_j)\in R$ als Einträge vorkommen. Die Wurzel ist $s_1,\varphi$.
>
> - **Junktoren und Literale:** Knoten $s_i,X$, $s_i,\neg X$, $s_i,\psi_1\lor\psi_2$ und $s_i,\psi_1\land\psi_2$ werden wie im aussagenlogischen Tableau behandelt; neue Knoten tragen dieselbe Welt $s_i$.
> - **$\Box$-Regel:** Ein Knoten $s_i,\Box\psi$ wird markiert. Für jede Welt $s_j$, für die $(s_i,s_j)\in R$ auf dem Pfad vorkommt, wird an jedes Blatt unterhalb ein Knoten $s_j,\psi$ angehängt.
> - **$\Diamond$-Regel:** Ein Knoten $s_i,\Diamond\psi$ wird markiert. Wähle eine Welt $s_j$, die noch nicht im Tableau vorkommt. Für jedes Blatt unterhalb wird eine Kante $(s_i,s_j)\in R$ und darunter ein Knoten $s_j,\psi$ angehängt. Für jede bereits markierte Formel $s_i,\Box\psi'$ auf dem Pfad wird außerdem $s_j,\psi'$ angehängt.
>
> Ein Blatt ist **geschlossen**, wenn auf dem Pfad zur Wurzel zwei Knoten $s_i,X$ und $s_i,\neg X$ mit **derselben** Welt vorkommen. Ein offenes Blatt liefert eine Kripkestruktur: Welten und Kanten sind die Einträge des Pfades, und $v(s_i)$ enthält genau die Variablen $X$, für die $s_i,X$ auf dem Pfad steht.

> [!info] Varianten
> Die Vorlesung notiert die Übergangsrelation als $E$ und die Bewertung als $P$. Hier steht $R$ für die Relation und $v$ für die Bewertung. Die Regelformen sind dieselben.

## Bild

Das Tableau baut zwei Dinge gleichzeitig: den Formelbaum und eine Kripkestruktur. Die Junktoren zerlegen die Formel an einer festen Welt; $\Diamond$ erzeugt eine neue Welt, weil die Formel nur behauptet, dass **irgendein** Nachfolger existiert. $\Box$ verteilt die Behauptung auf alle Nachfolger, die bereits bekannt sind. Ein geschlossener Pfad ist ein Widerspruch an einer Welt, kein Widerspruch zwischen verschiedenen Welten.

## Beispiele

> [!example] Eine Kette aus Diamonds
> Für $\varphi=B\land\Diamond\Diamond A$ liefert die $\land$-Regel zuerst $s_1,B$ und $s_1,\Diamond\Diamond A$. Die erste $\Diamond$-Regel erzeugt $s_2,\Diamond A$ mit Kante $(s_1,s_2)\in R$, die zweite erzeugt $s_3,A$ mit $(s_2,s_3)\in R$. Das Blatt ist offen; das Modell ist die Kette $s_1\to s_2\to s_3$ mit $B$ in $s_1$ und $A$ in $s_3$.

> [!example] Box trifft Diamond
> Für $\Diamond A\land\Box\neg B\land\Diamond(B\lor\neg A)$ erzeugt die erste $\Diamond$-Regel $s_2,A$. Die $\Box$-Regel verlangt $s_2,\neg B$. Die zweite $\Diamond$-Regel erzeugt eine frische Welt $s_3$ mit $s_3,B\lor\neg A$; die $\lor$-Regel verzweigt in $s_3,B$ und $s_3,\neg A$. Beide Zweige bleiben offen, also ist die Formel erfüllbar.

> [!failure] Ein Tableau ist noch kein Modell
> Die Knoten $s_i,\psi$ sind Formeln mit Weltnamen, keine Welten mit Bewertung. Erst ein offener Pfad induziert eine Kripkestruktur, indem man die Kanteneinträge und die Literale des Pfades ausliest. Ein geschlossenes Tableau liefert dagegen gar kein Modell.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Erfüllbarkeit einer ML-Formel testen — NNF bilden, Tableau mit Weltnamen aufbauen, offene und geschlossene Blätter unterscheiden.
- **Falle:** Die $\Diamond$-Regel muss eine **frische** Welt wählen. Eine bereits vorhandene Welt wiederzuverwenden würde eine Kante behaupten, die die Formel nicht verlangt.
- **Falle:** Die $\Box$-Regel muss auf **alle** Nachfolger auf dem Pfad angewandt werden, nicht nur auf den zuletzt erzeugten.
- **Falle:** Wenn die $\Diamond$-Regel eine neue Welt erzeugt, müssen alle schon markierten $\Box$-Formeln der alten Welt auf die neue Welt übertragen werden. Sonst geht Wissen verloren.

## Selbsttest

> [!question]- Warum erzeugt $\Diamond$ eine neue Welt, $\Box$ aber nicht?
> $\Diamond\psi$ behauptet nur die Existenz eines Nachfolgers mit $\psi$; eine neue Welt ist der Zeuge. $\Box\psi$ behauptet etwas über alle bereits bekannten Nachfolger und fügt deshalb nur Formeln an vorhandenen Welten hinzu.

> [!question]- Wann ist ein modallogisches Blatt geschlossen?
> Wenn auf dem Pfad zur Wurzel $s_i,X$ und $s_i,\neg X$ für dieselbe Welt $s_i$ vorkommen. Ein Widerspruch zwischen $s_i,X$ und $s_j,\neg X$ mit $i\neq j$ schließt nichts.

> [!question]- Wie gewinnt man aus einem offenen Blatt ein Modell?
> Man nimmt die Weltnamen und Kanteneinträge des Pfades als Kripkestruktur und setzt $v(s_i)$ auf die Variablen $X$, für die $s_i,X$ auf dem Pfad vorkommt. Alle übrigen Variablen sind falsch.

## Verknüpfungen

- Braucht: [[Tableaukalkül]], [[Kripkestruktur]]
- Führt zu: [[Korrektheit des Tableaukalküls]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_B2_Erfuellbarkeit-modallogischer-Formeln.pdf`

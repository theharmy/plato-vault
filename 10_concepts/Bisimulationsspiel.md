---
title: "Bisimulationsspiel"
aliases: ["bisimulation game", "Bisimulations-Spiel", "Ehrenfeucht-Fraïssé-Spiel"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. B.3 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_B3_ML-Properties.pdf"
requires: ["[[Bisimulation]]", "[[Kripkestruktur]]"]
leads_to: ["[[Einfaches Modell]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. B.3 (WS26/27)

# Bisimulationsspiel

**In einem Satz.** Das Bisimulationsspiel ist ein Spiel, in dem ein Spieler Knoten angleicht und der andere einen Unterschied nachweist.

## Lesen & Schreiben

- Liest man: „Anton gewinnt von $(s_1,s_2)$ aus“, „Vera hat eine Gewinnstrategie“, „$(s_1,s_2)\in S_\sim$“
- Symbole: Position $(s_1,s_2)$, Gewinnmenge $S_\sim(\mathcal{K}_1,\mathcal{K}_2)$, Bisimilarität $\sim$
- Synonyme: Bisimulations-Spiel, Äquivalenzspiel · englisch: bisimulation game
- Nicht verwechseln mit: [[Bisimulation]] — das Spiel ist die operationelle Sicht auf dieselbe Relation; $S_\sim$ ist die Menge der Gewinnpositionen für Vera.

## Definition

> [!abstract] Bisimulationsspiel
> Seien $\mathcal{K}_1=(W_1,R_1,v_1)$ und $\mathcal{K}_2=(W_2,R_2,v_2)$ Kripkestrukturen. Eine Position ist ein Paar $(s_1,s_2)$ mit $s_1\in W_1$, $s_2\in W_2$. Eine Runde verläuft so:
> 1. **Spieler 1 (Anton)** wählt einen der beiden Spielsteine und verschiebt ihn entlang einer Kante seiner Struktur.
> 2. **Spieler 2 (Vera)** verschiebt danach den anderen Stein entlang einer Kante der anderen Struktur.
> 3. Die neuen Welten $t_1,t_2$ bilden die neue Position $(t_1,t_2)$.
>
> **Anton gewinnt**, wenn in der aktuellen Position $v_1(t_1)\neq v_2(t_2)$ gilt. **Vera gewinnt**, wenn Anton nicht mehr ziehen kann oder Anton unendlich lange nicht gewinnt. Die Menge der Positionen, von denen Vera eine Gewinnstrategie hat, ist $S_\sim(\mathcal{K}_1,\mathcal{K}_2)$; sie ist die maximale Bisimulation.

> [!info] Varianten
> In der Vorlesung treten die Spieler als Anton und Vera auf; in der Literatur heißen sie oft Spoiler und Duplicator. Die Rollen sind dieselben: Anton sucht einen Unterschied, Vera versucht, ihn durch ein passendes Gegenstück zu verdecken. Die Konvention „unendliches Spiel geht an Vera“ setzt voraus, dass aus jeder Welt mindestens eine Kante führt; für Strukturen mit Sackgassen wird die Regel entsprechend angepasst.

## Bild

Das Spiel ist ein Wechselspiel über zwei Strukturen. Anton zeigt auf einen Unterschied in den Übergängen, Vera muss ihn mit einem passenden Übergang der anderen Seite beantworten. Solange Vera antworten kann und die Etiketten übereinstimmen, bleibt die Position für sie gewonnen. Das Spiel macht die Hin- und Her-Bedingung der Bisimulation zu einer Strategie.

## Beispiele

> [!example] Anton gewinnt in drei Runden
> Im Beispiel aus B.3 startet das Spiel in $(1,4)$. Anton zieht von 4 nach 5, Vera von 1 nach 2; Position $(2,5)$. Anton zieht von 2 nach 3, Vera von 5 nach 7; Position $(3,7)$. Anton zieht von 3 nach 3, Vera von 7 nach 10; Position $(3,10)$. Dort ist $v_1(3)=\{A\}\neq\{B\}=v_2(10)$, also gewinnt Anton.

> [!example] Vera gewinnt durch Halten
> Die Position $(3,8)$ liegt in $S_\sim$. Gleichgültig, welchen Stein Anton verschiebt, Vera findet einen Nachfolger mit demselben Etikett, und die neue Position liegt wieder in $S_\sim$. Anton erreicht nie einen Etikettenunterschied; Vera gewinnt.

> [!failure] Gleiche Startetiketten entscheiden das Spiel nicht
> Wenn $v_1(s_1)=v_2(s_2)$ gilt, ist das nur die Ausgangsbedingung. Anton kann in der nächsten Runde einen Nachfolger wählen, für den die andere Seite kein passendes Gegenstück hat. Vera gewinnt erst, wenn sie das Spiel über alle Runden halten kann, nicht schon nach dem ersten Vergleich.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Gewinnpositionen bestimmen — entweder eine Gewinnstrategie für Vera angeben oder einen Zug für Anton nennen, der jede Antwort widerlegt.
- **Falle:** Anton darf in jeder Runde den Spielstein wechseln. Er ist nicht an eine der beiden Strukturen gebunden.
- **Falle:** Vera muss den **anderen** Stein ziehen, nicht denselben. Wer beide Steine auf einmal verschiebt, spielt ein anderes Spiel.
- **Falle:** Ein unendliches Spiel gewinnt Vera. Ein endliches Spiel, in dem Anton keinen Etikettenunterschied erreicht, aber auch nicht mehr ziehen kann, gewinnt ebenfalls Vera unter der Serialitätskonvention.

## Selbsttest

> [!question]- Warum ist $S_\sim$ die maximale Bisimulation?
> Jede Position in $S_\sim$ erlaubt Vera eine Gewinnstrategie; diese Strategie liefert genau die Atom-, Hin- und Her-Bedingung. Umgekehrt erfüllt jede Bisimulation diese Bedingungen und ist damit eine Menge von Gewinnpositionen für Vera. Also ist $S_\sim$ die größte solche Relation.

> [!question]- Was passiert, wenn Anton in einer Position keinen Zug machen kann?
> Dann kann er nicht mehr ziehen und verliert nach der Spielregel; Vera gewinnt. In der Bisimulationsdefinition entspricht das einer Struktur ohne Nachfolger, für die die Hin-Bedingung leer erfüllt ist.

> [!question]- Kann Anton gewinnen, obwohl die Startetiketten gleich sind?
> Ja. Die Etiketten können sich erst nach einem oder mehreren Zügen unterscheiden. Anton gewinnt, sobald die aktuelle Position verschiedene Etiketten hat, auch wenn der Start übereingestimmt hat.

## Verknüpfungen

- Braucht: [[Bisimulation]], [[Kripkestruktur]]
- Führt zu: [[Einfaches Modell]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_B3_ML-Properties.pdf`

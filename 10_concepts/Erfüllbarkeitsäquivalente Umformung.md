---
title: "Erfüllbarkeitsäquivalente Umformung"
aliases: ["equisatisfiable transformation", "Erfüllbarkeitsäquivalenz", "equisatisfiability"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.3 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_A3_Erfuellbarkeit-aussagenlogischer-Formeln.pdf"
requires: ["[[Erfüllbarkeit]]", "[[Normalform]]"]
leads_to: ["[[Hornformel]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.3 (WS26/27)

# Erfüllbarkeitsäquivalente Umformung

**In einem Satz.** Zwei Formeln sind erfüllbarkeitsäquivalent, wenn sie unter denselben Belegungen erfüllbar sind.

## Lesen & Schreiben

- Liest man: „$\varphi$ und $\psi$ sind erfüllbarkeitsäquivalent“, „$\psi$ ist eine erfüllbarkeitsäquivalente Umformung von $\varphi$“
- Symbole: keine eigene Notation in der Vorlesung; gelegentlich $\varphi \equiv_{\mathrm{sat}} \psi$ (Ergänzung)
- Englisch: equisatisfiable, equisatisfiability
- Nicht verwechseln mit: [[Äquivalenz von Formeln]] — dort haben beide Formeln unter jeder Belegung denselben Wahrheitswert, hier wird nur der Erfüllbarkeitsstatus verglichen

## Definition

> [!abstract] Erfüllbarkeitsäquivalenz
> Zwei Formeln $\varphi$ und $\psi$ heißen **erfüllbarkeitsäquivalent**, wenn gilt:
> - $\varphi$ und $\psi$ sind beide erfüllbar, oder
> - $\varphi$ und $\psi$ sind beide unerfüllbar.
>
> Verglichen wird also nur die Existenz eines Modells, nicht die Menge der Modelle.

> [!info] Varianten
> Jede Äquivalenz ist eine Erfüllbarkeitsäquivalenz: gleicher Wahrheitswert unter jeder Belegung impliziert gleichen Erfüllbarkeitsstatus. Die Umkehrung gilt nicht.

## Bild

Erfüllbarkeit ist eine Ja/Nein-Frage, keine Frage nach dem genauen Schlüssel. Zwei Schlösser sind in diesem Sinn gleich, wenn beide irgendeinen passenden Schlüssel haben — auch dann, wenn die Schlüssel verschieden sind. Deshalb darf eine erfüllbarkeitsäquivalente Umformung die Formel stark verändern, solange sie nur „erfüllbar“ gegen „erfüllbar“ und „unerfüllbar“ gegen „unerfüllbar“ tauscht.

## Beispiele

> [!example] Zwei erfüllbare Formeln
> $A$ und $B$ sind erfüllbarkeitsäquivalent, denn beide sind erfüllbar. Sie sind aber nicht äquivalent: Für $A = 1$, $B = 0$ ist $A$ wahr und $B$ falsch. Erfüllbarkeitsäquivalenz ist also eine sehr grobe Relation.

> [!example] Horn-Form durch Umdrehen eines Literals
> Die KNF $\varphi = (\neg A \lor B) \land (B \lor C) \land (\neg B \lor \neg C)$ ist keine [[Hornformel]]. Ersetzt man $C$ durch $\neg C$ und $\neg C$ durch $C$, entsteht
> $$\varphi' = (\neg A \lor B) \land (B \lor \neg C) \land (\neg B \lor C),$$
> eine Horn-Formel. $\varphi$ und $\varphi'$ sind erfüllbarkeitsäquivalent, aber nicht äquivalent: Die Ersetzung ändert den Wahrheitswert unter Belegungen, die $C$ festlegen.

> [!example] Kurze KNF mit Hilfsvariablen
> Zu $\varphi = A_1 \lor (\neg A_2 \land (\neg A_3 \lor A_4))$ führt Satz A.3.4 eine Hilfsvariable pro Teilformel ein: $B_1$ für $(\neg A_3 \lor A_4)$, $B_2$ für $(\neg A_2 \land B_1)$, $B_3$ für $(A_1 \lor B_2)$. Die Formel
> $$(B_1 \leftrightarrow (\neg A_3 \lor A_4)) \land (B_2 \leftrightarrow (\neg A_2 \land B_1)) \land (B_3 \leftrightarrow (A_1 \lor B_2)) \land B_3$$
> ist erfüllbarkeitsäquivalent zu $\varphi$ und nur linear größer; die Äquivalenzen lassen sich in KNF auflösen.

> [!failure] Keine Äquivalenz
> Erfüllbarkeitsäquivalenz ist keine Äquivalenz. Im zweiten Beispiel unterscheiden sich $\varphi$ und $\varphi'$ unter manchen Belegungen, obwohl beide erfüllbar sind. Wer aus der Erfüllbarkeitsäquivalenz auf gleiche Modelle schließt, macht einen Fehler.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Wandle $\varphi$ in eine erfüllbarkeitsäquivalente Horn-Formel um“ oder „konstruiere eine kurze erfüllbarkeitsäquivalente KNF“.
- **Falle:** Ein Modell von $\varphi'$ ist im Allgemeinen kein Modell von $\varphi$. Die Umformung erhält die Erfüllbarkeit, nicht die erfüllenden Belegungen.
- **Falle:** „erfüllbarkeitsäquivalent“ und „äquivalent“ werden vertauscht. Nur die zweite Relation erlaubt es, Formeln überall zu ersetzen.
- **Falle:** Bei der Umformung mit Hilfsvariablen müssen die Äquivalenzen $B_i \leftrightarrow \psi_i$ **und** die Behauptung $B_3$ mitgeschrieben werden. Fehlt $B_3$, ist die Erfüllbarkeit nicht mehr erhalten.
- **Falle:** Die Substitution eines Literals durch sein Negat ist nur bei ausgewählten Formeln erfüllbarkeitserhaltend; sie ist kein allgemeines Verfahren.

## Selbsttest

> [!question]- Sind zwei unerfüllbare Formeln immer erfüllbarkeitsäquivalent?
> Ja. Beide haben kein Modell, also ist die Bedingung der Definition erfüllt — unabhängig von ihrer Gestalt.

> [!question]- Warum ist jede äquivalente Umformung auch erfüllbarkeitsäquivalent, aber nicht umgekehrt?
> Äquivalenz legt den Wahrheitswert unter jeder Belegung fest und damit auch die Existenz eines Modells. Die Umkehrung scheitert, weil zwei erfüllbare Formeln verschiedene Modelle haben dürfen.

> [!question]- Was gewinnt man aus einer erfüllbarkeitsäquivalenten Umformung?
> Einen Test für $\varphi$ über eine Formel $\varphi'$, die leichter zu prüfen ist — etwa eine Horn-Formel für den [[Markierungsalgorithmus]] oder eine kurze KNF für die [[Resolution]].

## Verknüpfungen

- Braucht: [[Erfüllbarkeit]], [[Normalform]]
- Führt zu: [[Hornformel]], [[Markierungsalgorithmus]], [[Resolution]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_A3_Erfuellbarkeit-aussagenlogischer-Formeln.pdf`

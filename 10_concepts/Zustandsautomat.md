---
title: "Zustandsautomat"
aliases: ["finite state machine", "endlicher Automat", "Mealy-Automat", "Moore-Automat", "FSM"]
tags: [rs]
status: draft
source: "RS, VL07 (WS26/27)"
sisyphus: "ws26/RS/Vorlesungen/VL07.pdf"
requires: ["[[Schaltwerk]]", "[[Bistabile Kippstufe]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: RS, VL07 (WS26/27)

# Zustandsautomat

**In einem Satz.** Ein Zustandsautomat beschreibt ein Schaltwerk durch Zustände, Eingaben, Ausgaben und Übergänge.

## Lesen & Schreiben

- Liest man: „Mealy-Automat“, „Moore-Automat“, „Zustandsdiagramm“, „Übergangsfunktion“
- Symbole: $Q$ Zustände, $q_0$ Startzustand, $\Sigma$ Eingabealphabet, $\Delta$ Ausgabealphabet, $\delta$ Übergang, $\lambda$ Ausgabe
- Englisch: finite state machine (FSM) · Mealy machine · Moore machine · state diagram
- Nicht verwechseln mit: [[Schaltwerk]] — der Automat ist das Modell, das Schaltwerk die Realisierung

## Definition

> [!abstract] Zustandsautomat — Kap. 8
> Ein **Mealy-Automat** ist ein Tupel
> $$
> M = (Q, q_0, \Sigma, \Delta, \delta, \lambda)
> $$
> mit endlicher Zustandsmenge $Q$, Startzustand $q_0 \in Q$, endlichem Eingabealphabet $\Sigma$, endlichem Ausgabealphabet $\Delta$, Übergangsfunktion $\delta \colon Q \times \Sigma \to Q$ und Ausgabefunktion $\lambda \colon Q \times \Sigma \to \Delta \cup \{\varepsilon\}$. Im Takt mit Zustand $q$ und Eingabe $w$ wechselt der Automat nach $\delta(q,w)$ und gibt $\lambda(q,w)$ aus. Das leere Symbol $\varepsilon$ bedeutet: keine Ausgabe.
>
> Ein **Moore-Automat** hat dieselben Bestandteile, aber die Ausgabefunktion
> $$
> \lambda \colon Q \to \Delta \cup \{\varepsilon\}
> $$
> hängt nur vom Zustand ab. Im Takt mit Zustand $q$ und Eingabe $w$ wechselt er nach $\delta(q,w)$ und gibt $\lambda(\delta(q,w))$ aus.
>
> Im **Zustandsdiagramm** ist jeder Zustand ein Kreis, der Startzustand doppelt umkreist. Bei Mealy steht an jeder Kante „Eingabe/Ausgabe“, bei Moore nur die Eingabe; die Ausgabe steht am Zustand.
>
> Zu jedem Moore-Automaten gibt es einen äquivalenten Mealy-Automaten und umgekehrt. Äquivalent heißt: Für jede Eingabe entsteht dieselbe Ausgabe.

> [!info] Varianten
> Die Vorlesung führt beide Modelle getrennt ein. Für die Realisierung ist der Unterschied gering: Beide werden zu einem Schaltwerk aus Zustandsregister und kombinatorischer Logik für $\delta$ und $\lambda$. Die Wahl hängt davon ab, ob die Ausgabe am Übergang oder am Zustand hängen soll.

## Bild

Der Automat ist ein endlicher Graph mit Gedächtnis: Die Knoten sind die möglichen Zustände, die Kanten die Reaktion auf ein Eingabesymbol. Eine Eingabe führt immer genau eine Kante weiter, denn der Automat ist deterministisch. Die Ausgabe ist entweder an die Kante geklebt (Mealy) oder am Knoten befestigt (Moore).

## Beispiele

> [!example] Paritätsprüfer als Moore-Automat
> Gesucht ist ein Automat, der anzeigt, ob die bisher gelesene Anzahl von Einsen gerade ist. Zustände: $q_0$ = gerade, $q_1$ = ungerade. Bei Eingabe 0 bleibt der Zustand, bei Eingabe 1 wechselt er. Ausgabe: 0 in $q_0$, 1 in $q_1$. Für die Eingabe $1011$ lautet die Zustandsfolge $q_0, q_1, q_1, q_0, q_1$; die Ausgabe am Ende ist 1, weil drei Einsen gelesen wurden.

> [!example] Detektor für „01“ als Mealy-Automat
> Zustand $q_0$: noch keine 0 offen; $q_1$: die letzte gelesene Stelle war 0. Übergänge:
>
> | Zustand | Eingabe 0 | Eingabe 1 |
> |---|---|---|
> | $q_0$ | $q_1 / 0$ | $q_0 / 0$ |
> | $q_1$ | $q_1 / 0$ | $q_0 / 1$ |
>
> Bei Eingabe $001$ entsteht die Ausgabe $0,0,1$: Erst die zweite 0 führt nach $q_1$, die folgende 1 erkennt das Muster und wechselt zurück nach $q_0$.

> [!example] Moore zu Mealy
> Ein Moore-Automat mit Ausgabe $\lambda(q)$ wird zum äquivalenten Mealy-Automaten, indem jede Kante $q \xrightarrow{w} q'$ die Ausgabe $\lambda(q')$ erhält. Die Zustandsmenge bleibt gleich. Umgekehrt kann ein Mealy-Automat mehr Zustände brauchen, weil die Ausgabe vom Eingang abhängt und im Zielzustand nachgebildet werden muss.

> [!failure] Unendlicher Zähler
> Ein Automat, der beliebig weit bis zur nächsten Ausgabe zählt, hat unendlich viele Zustände und ist kein endlicher Zustandsautomat. Für ein Schaltwerk muss die Zustandsmenge endlich sein, weil der Zustand in einer festen Anzahl von Bits gespeichert wird.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Aus einer verbalen Aufgabe Zustände, Alphabete und Übergänge bestimmen und das Zustandsdiagramm zeichnen.
- **Aufgabentyp:** Mealy- und Moore-Automaten ineinander umformen und die Äquivalenz begründen.
- **Falle:** Du verwechselst die Ausgabe bei Mealy und Moore. Bei Mealy hängt sie zusätzlich von der aktuellen Eingabe ab, bei Moore nicht.
- **Falle:** Du lässt den Startzustand weg. Ohne $q_0$ ist nicht festgelegt, welcher Zustand vor der ersten Eingabe gilt.
- **Falle:** Du zeichnest für ein Eingabesymbol mehrere Kanten aus demselben Zustand. Ein deterministischer Automat hat pro Zustand und Symbol genau einen Nachfolger.
- **Falle:** Du behandelst $\varepsilon$ als echtes Ausgabesymbol. Es bedeutet, dass in diesem Takt nichts ausgegeben wird.
- **Falle:** Du verwechselst Zustand und Ausgabe. Zwei Zustände dürfen dieselbe Ausgabe haben; sie unterscheiden sich durch ihr zukünftiges Verhalten.

## Selbsttest

> [!question]- Was unterscheidet Mealy- und Moore-Automaten?
> Bei Mealy ist die Ausgabe $\lambda(q,w)$ eine Funktion von Zustand und Eingabe; bei Moore ist sie $\lambda(q)$ nur eine Funktion des Zustands. Im Diagramm steht sie deshalb an der Kante beziehungsweise am Knoten.

> [!question]- Warum muss die Zustandsmenge endlich sein?
> Weil der Zustand in einem Schaltwerk mit endlich vielen Flip-Flops gespeichert wird. Unendlich viele Zustände würden unendlich viel Speicher verlangen.

> [!question]- Wie viele Übergänge hat ein deterministischer Automat mit $|Q|$ Zuständen und $|\Sigma|$ Eingabesymbolen?
> Genau $|Q| \cdot |\Sigma|$. Für jedes Paar aus Zustand und Symbol ist der Nachfolger eindeutig festgelegt.

## Verknüpfungen

- Braucht: [[Schaltwerk]], [[Bistabile Kippstufe]]
- Führt zu: —
- In Sisyphus: `ws26/RS/Vorlesungen/VL07.pdf`

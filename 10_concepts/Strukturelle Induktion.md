---
title: "Strukturelle Induktion"
aliases: ["structural induction"]
tags: [math/discrete]
status: draft
source: "DAP1 / MafI1 VL03b"
sisyphus: ""
requires: ["[[Starke Induktion]]"]
leads_to: ["[[Baum]]", "[[Rekurrenz]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: DAP1 / MafI1 VL03b

# Strukturelle Induktion

**In einem Satz.** Strukturelle Induktion beweist Aussagen über rekursiv aufgebaute Objekte entlang ihres Aufbaus.

## Lesen & Schreiben

- Muster: „**Induktion über den Aufbau von $T$.**“ Dann ein Fall pro Konstruktor.
- Für Bäume: „Fall 1: $T$ ist ein Blatt. Fall 2: $T$ hat Wurzel $w$ mit Teilbäumen $T_1, T_2$.“
- Englisch: structural induction
- Nicht verwechseln mit: [[Starke Induktion]] — dort läuft die Induktion über Zahlen, hier über die Struktur

## Definition

> [!abstract] Strukturelle Induktion
> Ist eine Menge $S$ rekursiv definiert — jedes Element entsteht durch endlich viele Konstruktoren aus Grundelementen —, so beweist man eine Aussage über alle Elemente von $S$, indem man sie für jedes Grundelement zeigt und für jeden Konstruktor: gilt sie für die Bausteine, so gilt sie für das Ergebnis.

## Bild

Man zerlegt das Objekt in seine Bausteine und nimmt an, dass die Behauptung für die Bausteine schon gilt. Der Unterschied zur Zahleninduktion: Es gibt keinen „Vorgänger $n-1$“, sondern **Teilobjekte** — bei einem Baum zwei, bei einer Formel beliebig viele.

## Beispiele

> [!example] Voller Binärbaum
> Ein **voller Binärbaum** ist entweder ein Blatt oder ein innerer Knoten mit zwei vollen Binärbäumen als Kindern.
>
> **Behauptung.** In jedem vollen Binärbaum gilt: Anzahl der Blätter $=$ Anzahl der inneren Knoten $+ 1$.
>
> **Beweis.** Induktion über den Aufbau.
> - **Blatt:** $L = 1$, $I = 0$, also $L = I + 1$. ✓
> - **Innerer Knoten** mit Teilbäumen $T_1, T_2$: Nach IV gilt $L_1 = I_1 + 1$ und $L_2 = I_2 + 1$. Dann
>   $$
>   L = L_1 + L_2 = I_1 + I_2 + 2 = (I_1 + I_2 + 1) + 1 = I + 1. \;\square
>   $$

> [!example] Formeln
> „Jede aussagenlogische Formel hat gleich viele öffnende und schließende Klammern“ — Induktion über den Aufbau: Atom, dann $\neg A$, dann $A \circ B$.

> [!failure] Keine strukturelle Induktion
> Über die Anzahl der Knoten induzieren, obwohl die Rekursion über Teilbäume läuft. Das kann funktionieren, ist aber ein anderer Beweis — und oft der falsche.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Bäume, Listen, Terme, Formeln, Grammatiken, rekursiv definierte Datentypen.
- **Falle:** Einen Konstruktor vergessen. Jede Rekursionsregel braucht einen Fall.
- **Falle:** Die IV auf das falsche Objekt anwenden. Sie gilt für die **Teilobjekte**, nicht für das Ganze.
- **Falle:** Strukturelle Induktion mit starker Induktion verwechseln. Bei Bäumen gibt es keine natürliche „Größe“, entlang derer man $n-1$ bildet — es gibt Teilbäume.
- **Falle:** Die Wohlfundiertheit unterschlagen. Strukturelle Induktion funktioniert nur, weil jedes Objekt nach endlich vielen Schritten aus Grundelementen entsteht.

## Selbsttest

> [!question]- Warum ist strukturelle Induktion für Bäume natürlicher als Zahleninduktion?
> Weil die rekursive Definition über Teilbäume läuft. Die Induktion folgt derselben Struktur — kein Umweg über eine Größe.

> [!question]- Wie viele Fälle hat eine induktive Definition mit zwei Grundelementen und drei Konstruktoren?
> Fünf: zwei für die Grundelemente, drei für die Konstruktoren.

> [!question]- Was ist die Induktionsvoraussetzung bei einem Knoten mit zwei Kindern?
> Die Behauptung gilt für den linken **und** den rechten Teilbaum.

## Verknüpfungen

- Braucht: [[Starke Induktion]]
- Führt zu: [[Baum]], [[Rekurrenz]]
- In Sisyphus: —

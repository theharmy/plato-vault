---
title: "Kolmogorov-Axiome"
aliases: ["Kolmogorov axioms", "Axiome von Kolmogorow", "Wahrscheinlichkeitsaxiome"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 5.1–5.2 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Ereignis]]"]
leads_to: ["[[Wahrscheinlichkeitsmaß]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 5.1–5.2 (WS26/27)

# Kolmogorov-Axiome

**In einem Satz.** Die Kolmogorov-Axiome fordern Nichtnegativität, Normiertheit und Additivität für disjunkte Ereignisse.

## Lesen & Schreiben

- Liest man: „$P$ ist ein Wahrscheinlichkeitsmaß, wenn $P(A) \ge 0$, $P(\Omega)=1$ und $P$ additiv auf disjunkten Ereignissen ist.“
- Symbole: $P$ (Abbildung), $A, B \in \mathcal{F}$ (Ereignisse), $\emptyset$ (leeres Ereignis), $\Omega$ (sicheres Ereignis)
- Synonyme: Axiome von Kolmogorow · englisch: Kolmogorov axioms
- Nicht verwechseln mit: den **Eigenschaften**, die aus den Axiomen folgen — die Axiome werden gefordert, alles andere wird bewiesen

## Definition

> [!abstract] Kolmogorov-Axiome — Skript 5.2
> Seien $\Omega$ ein Grundraum und $\mathcal{F}$ die Menge aller Ereignisse über $\Omega$. Eine Abbildung $P \colon \mathcal{F} \to [0,1]$ heißt Wahrscheinlichkeitsmaß, falls sie die folgenden drei Eigenschaften besitzt:
>
> 1. **Nichtnegativität:** $0 \le P(A)$ für jedes Ereignis $A \in \mathcal{F}$.
> 2. **Normiertheit:** $P(\Omega) = 1$.
> 3. **Additivität:** $P(A \cup B) = P(A) + P(B)$ für alle $A, B \in \mathcal{F}$ mit $A \cap B = \emptyset$.
>
> Der Wert $P(A)$ heißt Wahrscheinlichkeit von $A$.

> [!info] Varianten
> Das Skript formuliert Axiom 3 zunächst für zwei disjunkte Ereignisse und leitet daraus per Induktion die abzählbare Version $P\big(\bigcup_{i=1}^{\infty} A_i\big) = \sum_{i=1}^{\infty} P(A_i)$ für paarweise disjunkte $A_i$ her. Später steht diese abzählbare Fassung selbst als Axiom 3. Beide Fassungen sind für endliche Grundräume gleichwertig.

## Bild

Die drei Axiome legen fest, was ein Wahrscheinlichkeitsmaß mindestens können muss: keine negativen Werte, Gesamtmasse eins, und Masse addiert sich bei disjunkten Stücken. Das ist dieselbe Idee wie bei einem Flächeninhalt: Flächen sind nicht negativ, die Gesamtfläche ist normiert, und zwei getrennte Stücke haben die Summe ihrer Flächen. Alles Weitere — Komplement, Monotonie, Siebformel — ist Folgerung, keine zusätzliche Forderung.

## Beispiele

> [!example] Würfelwurf: alle drei Axiome prüfen
> Mit $\Omega = \{1,\dots,6\}$ und $P(\{\omega\}) = \tfrac16$ gilt $P(A) \ge 0$ für alle $A$, und $P(\Omega) = 6 \cdot \tfrac16 = 1$. Für $A = \{1\}$ und $B = \{2\}$ ist $A \cap B = \emptyset$ und
> $$P(\{1,2\}) = \tfrac{2}{6} = \tfrac16 + \tfrac16 = P(\{1\}) + P(\{2\}).$$

> [!example] Eine zulässige Setzung prüfen
> Auf $\Omega = \{1,\dots,6\}$ sei $P(\{i\}) = \tfrac{i}{21}$. Dann ist $P(\Omega) = \tfrac{1+2+\dots+6}{21} = \tfrac{21}{21} = 1$, alle Einzelwerte sind positiv, und für disjunkte $A, B$ addieren sich die Summen. Die drei Axiome sind erfüllt, obwohl die Ergebnisse nicht gleich wahrscheinlich sind.

> [!example] Axiom 3 in Aktion
> Für $A = \{2,4,6\}$ und $B = \{1,3,5\}$ ist $A \cap B = \emptyset$, also
> $$P(A \cup B) = P(\Omega) = 1 = \tfrac12 + \tfrac12 = P(A) + P(B).$$

> [!failure] Axiom 3 falsch angewandt
> Für $A = \{2,4,6\}$ und $B = \{4,5,6\}$ ist $A \cap B = \{4,6\} \neq \emptyset$. Wer trotzdem $P(A \cup B) = P(A) + P(B) = 1$ setzt, erhält $1$ statt $\tfrac23$ — die Additivität gilt nur für disjunkte Ereignisse.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Prüfen, ob eine gegebene Abbildung ein Wahrscheinlichkeitsmaß ist — Axiome einzeln durchgehen, oft scheitert es an der Normiertheit.
- **Aufgabentyp:** Aus den Axiomen $P(\emptyset)=0$ oder $P(A^c)=1-P(A)$ herleiten.
- **Falle:** Axiom 3 ohne die Voraussetzung $A \cap B = \emptyset$ benutzen; dann wird doppelt gezählt.
- **Falle:** Axiom 1 mit „$P(A) \le 1$“ verwechseln. Die obere Schranke ist Folgerung, nicht Forderung.
- **Falle:** Normiertheit auf ein Teilereignis statt auf $\Omega$ beziehen: Aus $P(A)=1$ folgt nicht $A=\Omega$; $A$ kann Ergebnisse auslassen, die zusammen Wahrscheinlichkeit 0 haben.

## Selbsttest

> [!question]- Warum steht in Axiom 3 die Bedingung $A \cap B = \emptyset$?
> Weil sonst der Schnitt zweimal gezählt würde. Für überlappende Ereignisse gilt die Siebformel $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.

> [!question]- Folgt $P(A) \le 1$ aus den Axiomen?
> Ja. Wegen $A \subseteq \Omega$ und der Monotonie ist $P(A) \le P(\Omega) = 1$; die Monotonie wird aus den Axiomen bewiesen.

> [!question]- Sind die Axiome eine Aussage über die Wirklichkeit?
> Nein. Sie legen fest, welche Abbildungen als Wahrscheinlichkeitsmaß zugelassen sind; ob ein Modell die Wirklichkeit trifft, ist eine separate Frage.

## Verknüpfungen

- Braucht: [[Ereignis]]
- Führt zu: [[Wahrscheinlichkeitsmaß]], [[Wahrscheinlichkeitsraum]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

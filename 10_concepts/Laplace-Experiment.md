---
title: "Laplace-Experiment"
aliases: ["Laplace experiment", "Laplace-Raum", "Laplace-Wahrscheinlichkeit"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 5.1–5.2 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Wahrscheinlichkeitsraum]]", "[[Mächtigkeit]]", "[[Kombination]]"]
leads_to: ["[[Binomialverteilung]]", "[[Zufallsvariable]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 5.1–5.2 (WS26/27)

# Laplace-Experiment

**In einem Satz.** Ein Laplace-Experiment hat endlich viele gleich wahrscheinliche Ergebnisse; dann ist $P(A) = |A|/|\Omega|$.

## Lesen & Schreiben

- Liest man: „$P$ von $A$ gleich Anzahl günstiger durch Anzahl möglicher Ergebnisse“.
- Symbole: $\Omega$ (endlicher Grundraum), $|A|$ (Anzahl der Ergebnisse in $A$), $|\Omega|$ (Gesamtzahl), $P(A) = \tfrac{|A|}{|\Omega|}$
- Synonyme: Laplace-Raum, Laplace-Wahrscheinlichkeit · englisch: Laplace experiment
- Nicht verwechseln mit: einem beliebigen diskreten Wahrscheinlichkeitsraum — dort sind die Elementarwahrscheinlichkeiten nicht zwingend gleich

## Definition

> [!abstract] Laplace-Experiment — Skript 5.2
> Sei $(\Omega, \mathcal{F}, P)$ ein diskreter Wahrscheinlichkeitsraum mit endlichem $\Omega = \{\omega_1,\dots,\omega_{|\Omega|}\}$. Treten alle Elemente mit derselben Wahrscheinlichkeit auf, gilt also
> $$P(\{\omega_i\}) = \frac{1}{|\Omega|} \quad \text{für } i = 1,\dots,|\Omega|,$$
> so heißt $(\Omega,\mathcal{F},P)$ Laplace-Raum. Für jedes Ereignis $A \in \mathcal{F}$ ist dann
> $$P(A) = \frac{|A|}{|\Omega|}.$$
>
> Bestandteile:
> - $\Omega$ ist endlich; die Formel braucht eine endliche Anzahl
> - alle Elementarereignisse haben dieselbe Wahrscheinlichkeit
> - $|A|$ zählt Ergebnisse, nicht Wahrscheinlichkeiten

## Bild

Der Laplace-Fall ersetzt Wahrscheinlichkeiten durch Zählen. Der Grundraum wird in gleich große Portionen geteilt, und $P(A)$ ist der Anteil der Portionen in $A$. Damit verschiebt sich die Arbeit vollständig auf die Kombinatorik: Gesucht sind $|\Omega|$ und $|A|$, etwa über [[Binomialkoeffizient]] oder das [[Zählprinzip]]. Die Gleichverteilung ist eine Modellannahme — man setzt sie, man beweist sie nicht aus dem Experiment.

## Beispiele

> [!example] Einfacher Würfelwurf
> $\Omega = \{1,\dots,6\}$, also $|\Omega| = 6$. Für $A = \{2,4,6\}$ ist $|A| = 3$ und
> $$P(A) = \tfrac{3}{6} = \tfrac12.$$
> Das ist die Rechnung, die das Skript beim Würfel durchführt: $P(\{i\}) = \tfrac16$ für alle $i$.

> [!example] Sechs aus 49
> Ein Tipp ist eine sechselementige Teilmenge von 49 Zahlen, also $|\Omega| = \binom{49}{6} = 13\,983\,816$. Für „sechs Richtige“ ist $|A| = 1$:
> $$P(A) = \frac{1}{\binom{49}{6}} = \frac{1}{13\,983\,816}.$$
> Die Gleichverteilung ist hier Modellannahme: jede Ziehung gilt als gleich wahrscheinlich.

> [!example] Zwölf Bearbeitungen
> Mit $\Omega = \{e_1,\dots,e_{12}\}$ und $P(\{e_i\}) = \tfrac{1}{12}$ ist $|\Omega| = 12$. Für $A_1$ (Bearbeiter männlich) mit $|A_1| = 6$ folgt $P(A_1) = \tfrac{6}{12} = \tfrac12$, für $A_3$ mit $|A_3| = 3$ folgt $P(A_3) = \tfrac{3}{12} = \tfrac14$.

> [!failure] Kein Laplace-Experiment
> Bei zwei Würfeln ist die Augensumme in $\{2,\dots,12\}$, aber die elf Werte sind nicht gleich wahrscheinlich. Wer $|\Omega| = 11$ setzt, erhält $P(\text{Summe } 7) = \tfrac{1}{11}$; richtig ist $\tfrac{6}{36} = \tfrac16$, gezählt über die 36 geordneten Paare. Der Grundraum muss die gleich wahrscheinlichen Ergebnisse enthalten, nicht die interessanten Werte.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** $|\Omega|$ und $|A|$ getrennt bestimmen, dann quotieren; oft mit [[Kombination]], [[Permutation]] oder dem [[Zählprinzip]].
- **Aufgabentyp:** Entscheiden, ob ein Experiment Laplace ist — dafür die Elementarwahrscheinlichkeiten begründen, nicht nur „endlich viele Ergebnisse“ feststellen.
- **Falle:** Für abhängige Ziehungen ohne Zurücklegen trotzdem mit $49^6$ statt $\binom{49}{6}$ rechnen.
- **Falle:** Den Grundraum zu grob wählen, sodass die Ergebnisse nicht mehr gleich wahrscheinlich sind (Augensumme zweier Würfel).
- **Falle:** Gezinkte Würfel oder unterschiedliche Losanteile als Laplace behandeln; die Gleichverteilung ist dann verletzt.
- **Falle:** $|A|/|\Omega|$ bei unendlichem $\Omega$ verwenden — die Formel setzt Endlichkeit voraus.

## Selbsttest

> [!question]- Warum ist „endlich viele Ergebnisse“ allein nicht genug?
> Weil die Formel zusätzlich verlangt, dass jedes Ergebnis dieselbe Wahrscheinlichkeit $\tfrac{1}{|\Omega|}$ hat. Sonst ist $P(A)$ nicht der Anteil der Ergebnisse.

> [!question]- Wie bestimmst du $|\Omega|$ bei „6 aus 49“?
> Als Anzahl der sechselementigen Teilmengen, also $\binom{49}{6}$; die Reihenfolge der Ziehung zählt nicht.

> [!question]- Ist die Gleichverteilung eine Eigenschaft des Experiments?
> Nein, eine Modellannahme. Ob sie zutrifft, entscheidet die Begründung des Modells oder ein Test an Daten.

## Verknüpfungen

- Braucht: [[Wahrscheinlichkeitsraum]], [[Mächtigkeit]], [[Kombination]]
- Führt zu: [[Binomialverteilung]], [[Zufallsvariable]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

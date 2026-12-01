---
title: "Wahrscheinlichkeitsmaß"
aliases: ["probability measure", "Wahrscheinlichkeitsverteilung (Maß)", "P"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 5.1–5.2 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Kolmogorov-Axiome]]", "[[Ereignis]]"]
leads_to: ["[[Wahrscheinlichkeitsraum]]", "[[Gegenereignis]]", "[[Laplace-Experiment]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 5.1–5.2 (WS26/27)

# Wahrscheinlichkeitsmaß

**In einem Satz.** Ein Wahrscheinlichkeitsmaß ordnet Ereignissen Zahlen zwischen 0 und 1 zu, additiv für disjunkte Ereignisse.

## Lesen & Schreiben

- Liest man: „$P$ von $A$“ als $P(A)$, die Wahrscheinlichkeit des Ereignisses $A$.
- Symbole: $P \colon \mathcal{F} \to [0,1]$, $A \mapsto P(A)$, $\mathcal{F}$ (Ereignissystem), $\Omega$ (Grundraum)
- Synonyme: Wahrscheinlichkeitsverteilung (auf dem Ereignisraum) · englisch: probability measure
- Nicht verwechseln mit: [[Verteilungsfunktion]] — die gehört zu einer Zufallsvariablen, nicht zum Ereignisraum

## Definition

> [!abstract] Wahrscheinlichkeitsmaß — Skript 5.2
> Seien $\Omega$ ein Grundraum und $\mathcal{F}$ die Menge aller Ereignisse. Eine Abbildung
> $$P \colon \mathcal{F} \to [0,1], \qquad A \mapsto P(A),$$
> heißt Wahrscheinlichkeitsmaß, wenn sie die [[Kolmogorov-Axiome]] erfüllt: $0 \le P(A)$, $P(\Omega) = 1$ und $P(A \cup B) = P(A) + P(B)$ für disjunkte $A, B$.
>
> Bestandteile:
> - Definitionsbereich: alle Ereignisse, nicht die Ergebnisse
> - Wertebereich: $[0,1]$
> - Additivität nur für disjunkte Argumente

Im **diskreten** Fall, also bei endlichem oder abzählbar unendlichem $\Omega$, ist $P$ durch die Elementarwahrscheinlichkeiten festgelegt:
$$P(A) = P\Big(\bigcup_{i:\,\omega_i \in A} \{\omega_i\}\Big) = \sum_{i:\,\omega_i \in A} P(\{\omega_i\}).$$

Aus den Axiomen folgt für alle $A, B \in \mathcal{F}$:

| Nr. | Aussage |
|---|---|
| (i) | $P\big(\bigcup_{i=1}^{\infty} A_i\big) = \sum_{i=1}^{\infty} P(A_i)$ für paarweise disjunkte $A_i$ |
| (ii) | $A \subseteq B \Rightarrow P(B \setminus A) = P(B) - P(A)$ |
| (iii) | $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ |
| (iv) | Poincaré-Sylvester-Formel für $\bigcup_{n=1}^{N} A_n$ |
| (v) | $P(A^c) = 1 - P(A)$ |
| (vi) | $P(\emptyset) = 0$ |
| (vii) | $A \subseteq B \Rightarrow P(A) \le P(B)$ |

(iii) heißt auch Siebformel: Die Summe $P(A)+P(B)$ zählt den Schnitt doppelt, deshalb wird er einmal abgezogen. (iv) verallgemeinert das auf $N$ Ereignisse mit wechselnden Vorzeichen.

## Bild

Ein Wahrscheinlichkeitsmaß verteilt eine Gesamtmasse von $1$ auf die Ergebnisse. Die Elementarwahrscheinlichkeiten sind die Portionen; $P(A)$ ist die Summe der Portionen, die auf $A$ entfallen. Im diskreten Fall genügt es deshalb, die Portionen $P(\{\omega_i\})$ zu kennen — jede andere Wahrscheinlichkeit ist eine Summe daraus. Bei überabzählbarem $\Omega$ tritt an die Stelle der Summe ein Integral, und nicht jede Teilmenge ist messbar.

## Beispiele

> [!example] Würfel: Maß aus Elementarwahrscheinlichkeiten
> $P(\{i\}) = \tfrac16$ für $i = 1,\dots,6$. Dann ist
> $$P(\{2,4,6\}) = \tfrac16 + \tfrac16 + \tfrac16 = \tfrac12.$$
> Die Additivität wird beim Aufteilen in Elementarereignisse benutzt, die paarweise disjunkt sind.

> [!example] Ungleiche Portionen
> Auf $\Omega = \{1,\dots,6\}$ sei $P(\{i\}) = \tfrac{i}{21}$. Die Summe ist $\tfrac{21}{21} = 1$, also ein zulässiges Maß. Für $A = \{2,4,6\}$ folgt
> $$P(A) = \tfrac{2+4+6}{21} = \tfrac{12}{21} = \tfrac47.$$
> Das Maß ist kein Laplace-Maß, die Rechnung funktioniert trotzdem.

> [!example] Siebformel im Softwarebeispiel
> Mit $P(A_1) = \tfrac12$, $P(A_2) = \tfrac12$ und $P(A_1 \cap A_2) = P(\{e_1,e_5\}) = \tfrac{2}{12}$ gilt
> $$P(A_1 \cup A_2) = \tfrac12 + \tfrac12 - \tfrac{2}{12} = \tfrac{10}{12} = \tfrac56.$$
> Ohne den Abzug käme $1$ heraus statt $\tfrac56$.

> [!failure] Kein Wahrscheinlichkeitsmaß
> Wer $P(\{i\}) = \tfrac{1}{6} + \tfrac{1}{60}$ für $i=1,\dots,6$ setzt, erhält $P(\Omega) = 6 \cdot \tfrac{11}{60} = \tfrac{11}{10} > 1$. Die Normiertheit ist verletzt, also ist $P$ kein Wahrscheinlichkeitsmaß — unabhängig davon, dass alle Einzelwerte in $[0,1]$ liegen.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Aus vorgegebenen Elementarwahrscheinlichkeiten $P(A)$ für beliebige $A$ berechnen — erst prüfen, ob die Summe über $\Omega$ eins ergibt.
- **Aufgabentyp:** Vereinigung zweier Ereignisse mit der Siebformel berechnen; bei drei Ereignissen die Poincaré-Sylvester-Formel verwenden.
- **Falle:** $P(A \cup B) = P(A) + P(B)$ ohne Disjunktheit rechnen — der häufigste Fehler.
- **Falle:** $P(B \setminus A) = P(B) - P(A)$ ohne $A \subseteq B$ benutzen; sonst ist das Ergebnis falsch oder negativ.
- **Falle:** Die Summenformel $P(A) = \sum_{\omega \in A} P(\{\omega\})$ auf überabzählbares $\Omega$ anwenden.
- **Falle:** $P(A)=0$ mit „$A$ unmöglich“ gleichsetzen. Aus $P(A)=0$ folgt nicht $A=\emptyset$.

## Selbsttest

> [!question]- Warum ist $P$ auf Ereignissen und nicht auf Ergebnissen definiert?
> Weil die Axiome über Mengen von Ergebnissen sprechen. Im diskreten Fall reichen die Elementarwahrscheinlichkeiten, um $P$ auf allen Ereignissen festzulegen.

> [!question]- Was zählt die Siebformel korrigierend?
> Den Schnitt $A \cap B$. Er liegt in beiden Ereignissen und wird in $P(A)+P(B)$ doppelt gezählt, also einmal abgezogen.

> [!question]- Gilt $P(A \setminus B) = P(A) - P(B)$ immer?
> Nein, nur wenn $B \subseteq A$. Allgemein ist $P(A \setminus B) = P(A) - P(A \cap B)$.

## Verknüpfungen

- Braucht: [[Kolmogorov-Axiome]], [[Ereignis]]
- Führt zu: [[Wahrscheinlichkeitsraum]], [[Gegenereignis]], [[Laplace-Experiment]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

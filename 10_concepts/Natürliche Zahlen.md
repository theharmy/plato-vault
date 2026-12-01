---
title: "Natürliche Zahlen"
aliases: ["natural numbers", "natürliche Zahl", "ℕ"]
tags: [math/discrete]
status: draft
source: "Schulstoff / MafI1 VL07"
sisyphus: "ws26/MafI1/Vorlesungen/VL07_koerper.pdf"
requires: ["[[Menge]]", "[[Vollständige Induktion]]"]
leads_to: ["[[Teilbarkeit]]", "[[Primzahl]]", "[[Gruppe]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Schulstoff / MafI1 VL07 · Axiome (K1)–(K9) aus VL07

# Natürliche Zahlen

**In einem Satz.** Die natürlichen Zahlen sind $0, 1, 2, \dots$ mit Addition und Multiplikation.

## Lesen & Schreiben

- Liest man: „$n$ ist natürlich“, „$\mathbb{N}$ mit Null“, „$\mathbb{N}$ ohne Null“
- Symbole: $\mathbb{N} = \{0,1,2,\dots\}$, $\mathbb{N}^{*} = \{1,2,3,\dots\}$, $n \in \mathbb{N}$
- Schreibweise: $n+1$ heißt **Nachfolger** von $n$
- Englisch: natural numbers
- Nicht verwechseln mit: [[Mächtigkeit]] — $\mathbb{N}$ ist abzählbar unendlich, aber „unendlich“ ist kein Element von $\mathbb{N}$

## Definition

> [!abstract] Natürliche Zahlen — Definition
> $\mathbb{N}$ ist die kleinste Menge mit
> - $0 \in \mathbb{N}$,
> - $n \in \mathbb{N} \Rightarrow n+1 \in \mathbb{N}$.
>
> Addition und Multiplikation werden rekursiv erklärt:
> $$ n+0 := n, \qquad n+(m+1) := (n+m)+1, $$
> $$ n \cdot 0 := 0, \qquad n \cdot (m+1) := n\cdot m + n. $$
>
> Bestandteile:
> - Der Nachfolger $n \mapsto n+1$ ist die einzige Grundoperation; alles andere wird daraus gebaut
> - „Kleinste Menge“ meint: Der Durchschnitt aller Mengen mit diesen zwei Eigenschaften ist wieder eine solche Menge
> - $\mathbb{N}$ ist unter $+$ und $\cdot$ abgeschlossen, aber nicht unter $-$ und nicht unter Division

> [!info] Varianten
> Ob $0$ dazugehört, ist Konvention. Das Glossar und die Vorlesung zählen $0$ mit; manche Bücher beginnen bei $1$. In Induktionsbeweisen entscheidet das, wo der Induktionsanfang liegt.

## Bild

Man stelle sich eine Zählleiste vor, auf der man nur einen Schritt nach rechts gehen kann. Addition ist wiederholtes Weitergehen, Multiplikation ist wiederholtes Addieren derselben Strecke. Alles, was sich so erreichen lässt, ist natürlich. Rückwärts gehen ist nicht vorgesehen — genau dort endet $\mathbb{N}$ und beginnt die Zahlbereichserweiterung über $\mathbb{Z}$ und $\mathbb{Q}$ bis zu dem Körper, den VL07 mit (K1)–(K9) beschreibt.

## Beispiele

> [!example] Addition als Nachfolgerkette
> $2+3$ heißt: von $2$ aus dreimal den Nachfolger nehmen.
> $$ 2+3 = 2+(2+1) = (2+2)+1 = 4+1 = 5. $$
> Jeder Schritt ist die zweite Rekursionsgleichung; die Klammerung ist Teil der Definition, nicht Ergebnis einer Rechnung.

> [!example] Multiplikation als wiederholte Addition
> $$ 3 \cdot 4 = 3\cdot 3 + 3 = (3\cdot 2 + 3) + 3 = 9+3 = 12. $$
> Der Faktor $4$ zählt, wie oft $3$ addiert wird. Das neutrale Element ist $1$, denn $n \cdot 1 = n\cdot 0 + n = n$.

> [!example] Induktion als Beweisprinzip
> Zu zeigen: $\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$ für alle $n \in \mathbb{N}$.
> Für $n = 0$ steht links die leere Summe $0$, rechts $0$. Gilt die Formel für $n$, so folgt
> $$ \sum_{i=1}^{n+1} i = \frac{n(n+1)}{2} + (n+1) = \frac{(n+1)(n+2)}{2}. $$
> Das ist die Behauptung für $n+1$; mehr verlangt [[Vollständige Induktion]] nicht.

> [!failure] $\mathbb{N}$ ist kein Körper
> $2-5$ und $\tfrac{1}{2}$ liegen nicht in $\mathbb{N}$. Damit fehlen additives Inverses (K4) und multiplikatives Inverses (K8); die Axiome (K1)–(K9) aus VL07 sind auf $\mathbb{N}$ nicht erfüllbar.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Induktionsbeweis über $n \in \mathbb{N}$ — Anfang bei $0$ oder $1$ je nach Definition, Schritt von $n$ auf $n+1$.
- **Aufgabentyp:** Rekursive Definition nachrechnen, etwa $n!$ oder die Summenformel; jeder Schritt zitiert genau eine Rekursionsgleichung.
- **Falle:** $0 \in \mathbb{N}$ oder nicht — prüfe die Konvention der Aufgabe, bevor du den Induktionsanfang setzt.
- **Falle:** „Unendlich“ als natürliche Zahl behandeln. $\mathbb{N}$ ist unendlich, aber jedes Element ist endlich.
- **Falle:** In $\mathbb{N}$ ist $a+b = a+c$ kürzbar, $a\cdot b = a\cdot c$ nur für $a \neq 0$. Die Null frisst Produkte.

## Selbsttest

> [!question]- Warum ist $\mathbb{N}$ unter Addition abgeschlossen, unter Subtraktion nicht?
> Die Addition entsteht durch wiederholtes Nehmen des Nachfolgers und verlässt $\mathbb{N}$ nie. Subtraktion ist die Umkehrung und verlangt ein additives Inverses, das in $\mathbb{N}$ nur für $0$ existiert.

> [!question]- Ist $0$ eine natürliche Zahl?
> Nach der Konvention des Glossars ja. Wichtig ist nicht die Antwort, sondern dass sie festgelegt wird, weil Induktionsanfang und Rechenregeln davon abhängen.

> [!question]- Warum braucht man für die Körperaxiome größere Zahlbereiche?
> Weil Division und Subtraktion in $\mathbb{N}$ nicht immer möglich sind. $\mathbb{Z}$ repariert die Subtraktion, $\mathbb{Q}$ die Division; erst dort gelten (K1)–(K9).

## Verknüpfungen

- Braucht: [[Menge]], [[Vollständige Induktion]]
- Führt zu: [[Teilbarkeit]], [[Primzahl]], [[Gruppe]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/VL07_koerper.pdf`

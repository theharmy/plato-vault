---
title: "Größter gemeinsamer Teiler"
aliases: ["greatest common divisor", "ggT", "gcd", "GCD"]
tags: [math/discrete]
status: draft
source: "Schulstoff (nicht in MafI1 VL01–07)"
sisyphus: ""
requires: ["[[Teilbarkeit]]"]
leads_to: ["[[Modulare Arithmetik]]", "[[Primzahl]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Schulstoff (nicht in MafI1 VL01–07)

# Größter gemeinsamer Teiler

**In einem Satz.** Der GGT zweier Zahlen ist der größte gemeinsame Teiler.

## Lesen & Schreiben

- Liest man: „der größte gemeinsame Teiler von $a$ und $b$“, „$a$ und $b$ sind teilerfremd“
- Symbole: $\gcd(a,b)$ · $\operatorname{ggT}(a,b)$ · teilerfremd: $\gcd(a,b) = 1$
- Englisch: greatest common divisor (gcd)
- Nicht verwechseln mit: [[Primzahl]] — teilerfremd heißt nicht prim; $4$ und $9$ sind teilerfremd, aber keine Primzahlen

## Definition

> [!abstract] Größter gemeinsamer Teiler — Definition
> Seien $a, b \in \mathbb{Z}$, nicht beide $0$. Der **größte gemeinsame Teiler** $d = \gcd(a,b)$ ist die eindeutig bestimmte Zahl $d \in \mathbb{N}$ mit
> - $d \mid a$ und $d \mid b$,
> - für jeden gemeinsamen Teiler $t$ von $a$ und $b$ gilt $t \mid d$.
>
> Bestandteile:
> - Die zweite Bedingung ist stärker als „$d$ ist maximal bezüglich $\le$“: Jeder gemeinsame Teiler teilt $d$ selbst
> - Für $a,b \neq 0$ ist $\gcd(a,b)$ die größte Zahl in der Menge der gemeinsamen Teiler
> - Das Vorzeichen wird ignoriert: $\gcd(a,b) = \gcd(|a|,|b|)$

> [!info] Varianten
> Manche Definitionen lassen $\gcd(0,0) = 0$ zu. Sinnvoll ist das nur als Konvention, denn jede Zahl teilt $0$; ein größter gemeinsamer Teiler existiert dort nicht.

## Bild

Der GGT ist die größte gemeinsame Mascheinheit zweier Strecken: $12$ und $18$ lassen sich beide in Stücke der Länge $6$ zerlegen, in größere gemeinsame Stücke nicht. Der euklidische Algorithmus findet diese Einheit durch fortgesetztes Teilen mit Rest — er ist die praktische Form desselben Gedankens, den die [[Modulare Arithmetik]] später als Rechnen mit Resten wieder aufnimmt.

## Beispiele

> [!example] Über die Teilerlisten
> Teiler von $12$: $1,2,3,4,6,12$. Teiler von $18$: $1,2,3,6,9,18$. Gemeinsam sind $1,2,3,6$, also $\gcd(12,18) = 6$. Die Probe: $6 \mid 12$, $6 \mid 18$, und jeder gemeinsame Teiler wie $3$ teilt $6$.

> [!example] Euklidischer Algorithmus
> $$ 18 = 1\cdot 12 + 6, \qquad 12 = 2\cdot 6 + 0. $$
> Der letzte von $0$ verschiedene Rest ist der GGT: $\gcd(18,12) = 6$. Das Verfahren endet, weil die Reste streng kleiner werden und $\mathbb{N}$ wohlgeordnet ist.

> [!example] Teilerfremd und Bézout
> $\gcd(35,64) = 1$: $64 = 1\cdot 35 + 29$, $35 = 1\cdot 29 + 6$, $29 = 4\cdot 6 + 5$, $6 = 1\cdot 5 + 1$, $5 = 5\cdot 1 + 0$. Rückwärts eingesetzt ergibt sich
> $$ 1 = 6 - 5 = 5\cdot 6 - 29 = 5\cdot 35 - 6\cdot 29 = 11\cdot 35 - 6\cdot 64. $$
> Probe: $11\cdot 35 - 6\cdot 64 = 385 - 384 = 1$. Der GGT ist also eine ganzzahlige Linearkombination von $35$ und $64$ — das ist der Inhalt des Satzes von Bézout.

> [!failure] $\gcd(0,0)$ existiert nicht
> Jede natürliche Zahl teilt $0$, also gibt es keinen größten gemeinsamen Teiler. Die Definition verlangt deshalb „nicht beide $0$“; wer sie ohne diese Bedingung anwendet, erhält kein wohldefiniertes Ergebnis.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** GGT berechnen — euklidischer Algorithmus, bei kleinen Zahlen auch über die Teilerlisten oder die Primfaktorzerlegung.
- **Aufgabentyp:** Bézout-Koeffizienten $x,y$ mit $ax+by = \gcd(a,b)$ bestimmen; dazu den Algorithmus rückwärts laufen lassen.
- **Falle:** $\gcd(a,b) \cdot \operatorname{lcm}(a,b) = |ab|$ gilt nur für positive $a,b$; mit Vorzeichen oder Null stimmt die Formel nicht.
- **Falle:** $\gcd(0,a) = |a|$ für $a \neq 0$. Die Null ist kein Sonderfall des Algorithmus, sondern sein Endpunkt.
- **Falle:** „teilerfremd“ mit „prim“ verwechseln. Teilerfremdheit ist eine Aussage über ein Paar, Primeigenschaft über eine einzelne Zahl.
- **Falle:** Der GGT zweier Polynome oder Matrizen ist ein anderer Begriff. Die Formel $ax+by = d$ gilt im Ring der ganzen Zahlen, nicht in jedem Ring.

## Selbsttest

> [!question]- Warum ist der GGT über „jeder gemeinsame Teiler teilt $d$“ definiert und nicht nur als größtes Element?
> Weil diese Fassung auch für $a = b = 0$ und für allgemeinere Ringe sinnvoll bleibt und weil sie die Bézout-Eigenschaft direkt vorbereitet. Für ganze Zahlen sind beide Fassungen äquivalent.

> [!question]- Was ist $\gcd(0,7)$?
> $7$. Jede Zahl teilt $0$, gemeinsame Teiler von $0$ und $7$ sind also genau die Teiler von $7$, und der größte davon ist $7$.

> [!question]- Warum endet der euklidische Algorithmus?
> Die Reste bilden eine streng fallende Folge natürlicher Zahlen. Eine solche Folge kann nicht unendlich lang sein, weil $\mathbb{N}$ wohlgeordnet ist.

## Verknüpfungen

- Braucht: [[Teilbarkeit]]
- Führt zu: [[Modulare Arithmetik]], [[Primzahl]]
- In Sisyphus: — (nicht in VL01–07)

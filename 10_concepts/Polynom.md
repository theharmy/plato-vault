---
title: "Polynom"
aliases: ["polynomial", "Polynome", "Polynomring", "R[x]"]
tags: [math/linalg]
status: draft
source: "UE08 A1 / Standard-LA (in VL nicht explizit definiert)"
sisyphus: "ws26/MafI1/Uebungen/UE08.pdf"
requires: ["[[Vektorraum]]", "[[Körper]]"]
leads_to: ["[[Basis]]", "[[Polynomdivision]]", "[[LP-IND-01]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: UE08 A1 / Standard-LA. Die Definition ist Standard; in der Vorlesung wird $\mathbb{R}[x]$ verwendet, aber nicht eigens definiert.

# Polynom

**In einem Satz.** Ein Polynom ist eine endliche Summe $a_0+a_1x+\dots+a_nx^n$ mit Koeffizienten aus einem Körper.

## Lesen & Schreiben

- Liest man: „Polynom vom Grad $n$“, „Nullpolynom“, „$p(x)$“, „$\mathbb{R}[x]$“
- Symbole: $a_i$ Koeffizienten, $n$ Grad, $x$ Unbestimmte
- Englisch: polynomial; polynomial ring
- Nicht verwechseln mit: [[Polynomdivision]] (Verfahren), Potenzreihe (unendlich)

## Definition

> [!abstract] Polynom — Standarddefinition
> Sei $\mathbb{K}$ ein Körper. Ein Polynom über $\mathbb{K}$ ist ein Ausdruck
> $$p(x)=a_0+a_1x+\dots+a_nx^n$$
> mit $n\in\mathbb{N}$ und $a_0,\dots,a_n\in\mathbb{K}$. Die $a_i$ heißen **Koeffizienten**, $x$ heißt **Unbestimmte**.
>
> - **Grad:** größter Index $i$ mit $a_i\neq0$; Schreibweise $\deg p$.
> - **Nullpolynom:** alle $a_i=0$; der Grad ist nicht definiert (oft $-\infty$).
> - **Gleichheit:** $p=q$ genau dann, wenn alle Koeffizienten übereinstimmen.
>
> Die Menge aller Polynome über $\mathbb{K}$ heißt $\mathbb{K}[x]$.

> [!info] Ergänzung
> Die Vorlesung verwendet $\mathbb{R}[x]$ in UE08 A1, definiert den Polynombegriff dort aber nicht ausführlich. Diese Notiz ergänzt die Standarddefinition.

## Bild

Ein Polynom ist ein **endlicher Bauplan** aus Monomen $1,x,x^2,\dots$: endlich viele Bausteine, jeder mit einem Koeffizienten gewichtet. $x$ ist kein Wert, sondern ein Platzhalter; erst durch Einsetzen eines $x$ wird daraus eine Zahl. Deshalb sind „Polynom“ und „Polynomfunktion“ über unendlichen Körpern zwar eng verwandt, aber nicht dasselbe Objekt.

## Beispiele

> [!example] Grad und Koeffizienten
> $p(x)=3x^2-2x+5$ hat $a_0=5$, $a_1=-2$, $a_2=3$ und $\deg p=2$.

> [!example] Nullpolynom
> $p(x)=0$ hat alle Koeffizienten $0$. Es ist das neutrale Element der Addition in $\mathbb{K}[x]$.

> [!example] $\mathbb{R}[x]$ als Vektorraum
> Addition und Skalarmultiplikation sind koeffizientenweise; das Nullpolynom ist neutral. Die Monome $1,x,x^2,\dots$ erzeugen $\mathbb{R}[x]$, sind aber unendlich viele — eine Basis ist deshalb unendlich.

> [!failure] Kein Polynom
> $1+x+x^2+\dots$ ist **kein** Polynom, sondern eine Potenzreihe: unendlich viele Summanden. Ein Polynom hat immer endlich viele.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Grad, Koeffizienten, Nullpolynom bestimmen.
- **Aufgabentyp:** „Gilt $p(x)=0$ für alle $x$?“ — über $\mathbb{R}$ folgt daraus, dass alle Koeffizienten null sind; das ist der Kern von UE08 A1.
- **Falle:** „Polynom“ und „Polynomfunktion“ gleichsetzen. Über endlichen Körpern können verschiedene Polynome dieselbe Funktion beschreiben.
- **Falle:** Grad des Nullpolynoms als $0$ angeben. Es hat keinen Grad (oder $-\infty$).
- **Falle:** unendliche Summen zulassen. $\mathbb{K}[x]$ besteht aus endlichen Linearkombinationen der Monome.

## Selbsttest

> [!question]- Was ist der Grad des Nullpolynoms?
> Nicht definiert (oft $-\infty$). Es gibt keinen größten Index mit $a_i\neq0$.

> [!question]- Warum ist $1+x+x^2+\dots$ kein Polynom?
> Weil unendlich viele Summanden vorkommen. Ein Polynom ist eine **endliche** Summe.

> [!question]- Folgt aus $p(x)=0$ für alle $x\in\mathbb{R}$, dass alle Koeffizienten null sind?
> Ja. Ein Polynom vom Grad $n$ hat höchstens $n$ Nullstellen; hat es unendlich viele, ist es das Nullpolynom. UE08 A1 beweist diese Aussage elementar per Induktion.

## Verknüpfungen

- Braucht: [[Vektorraum]], [[Körper]]
- Führt zu: [[Basis]], [[Lineare Unabhängigkeit]], [[Polynomdivision]]
- Pfade: [[LP-IND-01]] · [[LP-LA-01]]

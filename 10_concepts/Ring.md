---
title: "Ring"
aliases: ["ring", "Ringe", "kommutativer Ring", "Ring mit Eins"]
tags: [math/discrete]
status: draft
source: "Schulstoff — in VL07 nicht definiert"
sisyphus: ""
requires: ["[[Gruppe]]"]
leads_to: ["[[Körper]]", "[[Vektorraum]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Schulstoff — in VL07 nicht definiert

# Ring

**In einem Satz.** Ein Ring ist eine Menge mit Addition und Multiplikation, in der die Addition eine Gruppe bildet und die Distributivgesetze gelten.

## Lesen & Schreiben

- Liest man: „$R$ ist ein Ring“, „der Ring der ganzen Zahlen“, „Einheit“ für ein invertierbares Element
- Symbole: $(R,+,\cdot)$ · Nullelement $0$ · Einselement $1$ · Einheitengruppe $R^{\times}$
- Englisch: ring; commutative ring; ring with unity
- Nicht verwechseln mit: [[Körper]] — dort ist zusätzlich jedes Element außer $0$ multiplikativ invertierbar

## Definition

> [!abstract] Ring — Definition
> Sei $R$ eine nichtleere Menge mit zwei Verknüpfungen $+$ und $\cdot$. Das Tripel $(R,+,\cdot)$ heißt **Ring**, wenn gilt:
> - $(R,+)$ ist eine abelsche Gruppe mit neutralem Element $0$ und Inversem $-a$ — also (K1)–(K4),
> - die Multiplikation ist assoziativ: $(a\cdot b)\cdot c = a\cdot(b\cdot c)$ — also (K5),
> - es gelten die Distributivgesetze: $a\cdot(b+c) = a\cdot b + a\cdot c$ und $(a+b)\cdot c = a\cdot c + b\cdot c$ — also (K9).
>
> Bestandteile:
> - Die Addition liefert das subtractive Rechnen; die Multiplikation muss keine Gruppe sein
> - Ein **kommutativer Ring** erfüllt zusätzlich (K6): $a\cdot b = b\cdot a$
> - Ein **Ring mit Eins** erfüllt zusätzlich (K7): $a\cdot 1 = a$ für ein ausgezeichnetes $1$

> [!info] Varianten
> Die Konventionen unterscheiden sich: Manche Autoren verlangen (K7) per Definition, andere nicht. In VL07 tragen alle betrachteten Beispiele eine Eins, und der Körperbegriff (Def 2.23) fordert (K1)–(K9) einschließlich (K6) und (K7). Wer „Ring“ sagt, muss die Konvention der Vorlesung mitdenken.

## Bild

Ein Ring ist ein Rechenbereich mit zwei Etagen: Unten läuft die Addition wie in einer abelschen Gruppe — man kann also unbeschränkt subtrahieren. Oben läuft die Multiplikation, aber ohne Garantie auf Teilbarkeit. Die Distributivgesetze sind der Aufzug zwischen den Etagen: Sie erlauben Ausmultiplizieren und Ausklammern. Genau dort, wo der Aufzug in beide Richtungen funktioniert, entsteht ein Körper.

## Beispiele

> [!example] $(\mathbb{Z},+,\cdot)$
> Die ganzen Zahlen mit der üblichen Addition und Multiplikation: $(K1)$–$(K5)$ und $(K9)$ gelten, ebenso $(K6)$ und $(K7)$. Der Ring ist kommutativ mit Eins, aber kein Körper, weil $2$ kein multiplikatives Inverses in $\mathbb{Z}$ hat.

> [!example] $\mathbb{Z}/m\mathbb{Z}$
> Die Restklassen modulo $m$ mit vertreterunabhängiger Addition und Multiplikation bilden einen kommutativen Ring mit Eins $[1]$. Für $m = 6$ ist $[2]\cdot[3] = [0]$, obwohl beide Faktoren von $[0]$ verschieden sind — ein Ring darf **Nullteiler** haben.

> [!example] $\mathbb{R}[x]$
> Die Polynome in einer Variablen mit Koeffizienten aus $\mathbb{R}$, addiert und multipliziert wie gewohnt, bilden einen kommutativen Ring mit Eins. Das Polynom $x$ hat kein multiplikatives Inverses, also ist auch dieser Ring kein Körper.

> [!failure] $(\mathbb{N},+,\cdot)$ ist kein Ring
> Die Addition besitzt in $\mathbb{N}$ keine Inversen: Zu $2$ fehlt ein $n$ mit $2+n = 0$. Damit ist $(K4)$ verletzt, und $\mathbb{N}$ ist nicht einmal eine additive Gruppe.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Ist $R$ ein Ring?“ — $(R,+)$ als abelsche Gruppe nachweisen, dann Assoziativität und Distributivität der Multiplikation; Abgeschlossenheit nicht vergessen.
- **Aufgabentyp:** Nullteiler und Einheiten in $\mathbb{Z}/m\mathbb{Z}$ bestimmen — $[a]$ ist genau dann Einheit, wenn $\gcd(a,m) = 1$; die übrigen Klassen sind Null oder Nullteiler.
- **Falle:** Aus $a\cdot b = 0$ auf $a = 0$ oder $b = 0$ schließen. Das ist die Nullteilerfreiheit eines Integritätsrings und in $\mathbb{Z}/6\mathbb{Z}$ falsch.
- **Falle:** Kürzen. Aus $ac = bc$ mit $c \neq 0$ folgt in einem Ring ohne Nullteiler $a = b$, sonst nicht.
- **Falle:** „Ring“ und „Körper“ vertauschen. $\mathbb{Z}$ ist ein Ring, aber kein Körper; der Unterschied ist genau (K8).
- **Falle:** Das Einselement mit dem Nullelement verwechseln, wenn $R = \{0\}$ ist. Dort gilt $0 = 1$, und die Definition eines Körpers schließt diesen Fall aus.

## Selbsttest

> [!question]- Welche Axiome fehlen $\mathbb{Z}$ zum Körper?
> Nur (K8): Für $a \neq 0$ gibt es kein $a^{-1}$ in $\mathbb{Z}$, außer für $a = \pm 1$. Alle anderen Axiome (K1)–(K7) und (K9) gelten.

> [!question]- Warum ist $\mathbb{Z}/6\mathbb{Z}$ kein Körper, obwohl es ein Ring mit Eins ist?
> Weil $[2]$ und $[3]$ von Null verschieden sind, ihr Produkt aber $[0]$ ist. Ein Körper darf keine Nullteiler haben; äquivalent hat $[2]$ kein Inverses modulo $6$.

> [!question]- Ist jeder Ring mit Eins kommutativ?
> Nein. Die $n \times n$-Matrizen über $\mathbb{R}$ mit Addition und Matrizenmultiplikation bilden einen Ring mit Eins $I_n$, und für $n \ge 2$ ist $AB \neq BA$ im Allgemeinen.

## Verknüpfungen

- Braucht: [[Gruppe]]
- Führt zu: [[Körper]], [[Vektorraum]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/07_koerper.pdf`

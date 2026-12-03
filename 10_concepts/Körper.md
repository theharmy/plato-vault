---
title: "Körper"
aliases: ["field", "Körperaxiome", "kommutativer Schiefkörper"]
tags: [math/discrete]
status: draft
source: "MafI1 VL07"
sisyphus: "ws26/MafI1/Vorlesungen/VL07_koerper.pdf"
requires: ["[[Ring]]"]
leads_to: ["[[Vektorraum]]", "[[Komplexe Zahlen]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL07, Def 2.23 · Axiome (K1)–(K9)

# Körper

**In einem Satz.** Ein Körper ist eine Menge mit zwei Verknüpfungen, in der man addieren, subtrahieren, multiplizieren und — außer durch 0 — dividieren kann.

## Lesen & Schreiben

- Liest man: „$\mathbb{K}$ ist ein Körper“, „der Körper der reellen Zahlen“, „in jedem Körper gilt …“
- Symbole: $(\mathbb{K},+,\cdot)$ · $0$ neutral bezüglich $+$ · $1$ neutral bezüglich $\cdot$ · $a^{-1}$ Inverses
- Englisch: field
- Nicht verwechseln mit: [[Ring]] — ein Ring erlaubt Division nicht für jedes Element ungleich $0$

## Definition

> [!abstract] Körper — Def 2.23, Axiome (K1)–(K9)
> Sei $\mathbb{K}$ eine Menge mit zwei Verknüpfungen $+ \colon \mathbb{K}\times\mathbb{K} \to \mathbb{K}$ und $\cdot \colon \mathbb{K}\times\mathbb{K} \to \mathbb{K}$. Das Tripel $(\mathbb{K},+,\cdot)$ heißt **Körper**, wenn für alle $a,b,c \in \mathbb{K}$ gilt:
>
> - **(K1)** $(a+b)+c = a+(b+c)$
> - **(K2)** $a+b = b+a$
> - **(K3)** $a+0 = a$
> - **(K4)** $a+(-a) = 0$
> - **(K5)** $(a\cdot b)\cdot c = a\cdot(b\cdot c)$
> - **(K6)** $a\cdot b = b\cdot a$
> - **(K7)** $a\cdot 1 = a$
> - **(K8)** für $a \neq 0$: $a\cdot a^{-1} = 1$
> - **(K9)** $a\cdot(b+c) = a\cdot b + a\cdot c$
>
> Struktur: Satz 2.32 (zwei abelsche Gruppen + Distributivität).

> [!info] Varianten
> $0 = 1$ lässt nur $\mathbb{K} = \{0\}$ zu; die Definition schließt das aus. (K6) trennt Schiefkörper von Körper; in VL07 steckt es schon in Def 2.23.

## Sätze

> [!abstract] Satz 2.32 — was ein Körper ist (VL07, Folie 26)
> $(\mathbb{K},+,\cdot)$ ist genau dann ein Körper, wenn:
> 1. $(\mathbb{K},+)$ eine abelsche Gruppe mit neutralem Element $0$ ist,
> 2. $(\mathbb{K}\setminus\{0\},\cdot)$ eine abelsche Gruppe ist,
> 3. das Distributivgesetz gilt: $a(b+c)=ab+ac$ für alle $a,b,c$.
>
> Darin: neutral $0$ und $1$; invers $-a$ und $a^{-1}$ (für $a\neq0$); beide Verknüpfungen assoziativ und kommutativ; $0\neq1$.

> [!abstract] Satz 2.24 — Rechenregeln (VL07, Folie 10)
> 1. $0$ ist eindeutig.
> 2. $1$ ist eindeutig.
> 3. Für alle $\lambda\in\mathbb{K}$ ist $-\lambda$ eindeutig.
> 4. Für alle $\lambda\in\mathbb{K}\setminus\{0\}$ ist $\lambda^{-1}$ eindeutig.
> 5. Für alle $\lambda\in\mathbb{K}$ gilt $(-1)\lambda=-\lambda$.
> 6. $(-1)(-1)=1$.
> 7. Für alle $\lambda,\mu\in\mathbb{K}$ gilt $\lambda\mu=0\iff\lambda=0\lor\mu=0$.

## Bild

Ein Körper ist der kleinste Rechenbereich, in dem die vier Grundrechenarten unbeschränkt funktionieren — mit der einzigen Ausnahme der Division durch $0$. Die Axiome sind keine Sammlung von Merkposten, sondern eine Arbeitsteilung: (K1)–(K4) erlauben das Verschieben von Summanden, (K5)–(K8) das Kürzen von Faktoren, (K9) das Auflösen von Klammern.

## Beispiele

> [!example] $\mathbb{Q}$ und $\mathbb{R}$
> Die rationalen und die reellen Zahlen mit der üblichen Addition und Multiplikation erfüllen (K1)–(K9). In beiden ist $0$ das neutrale Element der Addition und $1$ das der Multiplikation; zu $a \neq 0$ ist $a^{-1} = 1/a$.

> [!example] $\mathbb{Z}/5\mathbb{Z}$
> Die Restklassen modulo $5$ bilden einen Körper mit fünf Elementen. Die Inverse sind $[1]^{-1} = [1]$, $[2]^{-1} = [3]$, $[4]^{-1} = [4]$, denn $2\cdot 3 = 6 \equiv 1$ und $4\cdot 4 = 16 \equiv 1$. Division durch $[0]$ ist ausgeschlossen.

> [!example] Rechnen mit den Axiomen
> In jedem Körper gilt $a\cdot 0 = 0$: Aus $0+0 = 0$ folgt $a\cdot 0 = a\cdot(0+0) = a\cdot 0 + a\cdot 0$ nach (K9). Subtrahiert man $a\cdot 0$ auf beiden Seiten, bleibt $0 = a\cdot 0$. Die Rechnung benutzt nur (K3), (K9) und (K4) — kein Wissen über konkrete Zahlen.

> [!failure] $\mathbb{Z}$ ist kein Körper
> In $\mathbb{Z}$ hat $2$ kein multiplikatives Inverses: Es gibt keine ganze Zahl $x$ mit $2x = 1$. Damit ist (K8) verletzt, obwohl $\mathbb{Z}$ ein kommutativer Ring mit Eins ist.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Ist $\mathbb{K}$ ein Körper?“ — (K1)–(K9) prüfen; meist scheitert (K8) an einem Element ohne Inverses oder (K9) an einer Verknüpfung.
- **Aufgabentyp:** $\mathbb{Z}/p\mathbb{Z}$ für primes $p$ als Körper nachweisen — Inverse über den erweiterten euklidischen Algorithmus oder über $a^{p-1} \equiv 1$.
- **Falle:** Durch $0$ teilen. $a/0$ ist in keinem Körper definiert, auch nicht „unendlich“.
- **Falle:** Aus $ab = 0$ ohne Nullteilerfreiheit auf $a = 0$ oder $b = 0$ schließen. Im Körper gilt es (Satz 2.24(7)), weil $a \neq 0$ ein Inverses hat; die Begründung muss diesen Schritt nennen.
- **Falle:** $\mathbb{Z}/m\mathbb{Z}$ für jedes $m$ als Körper behandeln. Nur primes $m$ liefert einen Körper.
- **Falle:** Die Axiome (K1)–(K4) für die Addition und (K5)–(K8) für die Multiplikation vermischen. Das Nullelement hat kein multiplikatives Inverses — (K8) nimmt $a \neq 0$ ausdrücklich aus.

## Selbsttest

> [!question]- Warum ist $(\mathbb{K}\setminus\{0\},\cdot)$ eine Gruppe, $(\mathbb{K},\cdot)$ aber nicht?
> Die Null hat kein multiplikatives Inverses, also ist $(\mathbb{K},\cdot)$ nicht einmal eine Gruppe. Nach (K8) ist jedes $a \neq 0$ invertierbar, und (K5)–(K7) liefern Assoziativität, Neutrales und Kommutativität auf $\mathbb{K}\setminus\{0\}$.

> [!question]- Wo benutzt man (K6) beim Lösen einer Gleichung?
> Beim Vertauschen von Faktoren, etwa um $ax = b$ als $xa = b$ zu lesen. In einem Schiefkörper ohne (K6) wäre dieser Schritt nicht erlaubt.

> [!question]- Warum folgt aus $a \neq 0$ und $ab = 0$ schon $b = 0$?
> Multipliziere $ab = 0$ mit $a^{-1}$: $b = a^{-1}(ab) = a^{-1}\cdot 0 = 0$. Der letzte Schritt nutzt $a\cdot 0 = 0$, der erste (K5) und (K8).

## Verknüpfungen

- Braucht: [[Ring]]
- Führt zu: [[Vektorraum]], [[Komplexe Zahlen]]
- Brücke: [[Körper zu Vektorraum]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/VL07_koerper.pdf`

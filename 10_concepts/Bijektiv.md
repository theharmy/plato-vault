---
title: "Bijektiv"
aliases: ["bijective", "Bijektion", "umkehrbar eindeutig"]
tags: [math/discrete]
status: draft
source: "MafI1 VL02"
sisyphus: "ws26/MafI1/Vorlesungen/02_Abbildungen.md"
requires: ["[[Injektiv]]", "[[Surjektiv]]"]
leads_to: ["[[Umkehrabbildung]]", "[[Mächtigkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL02

# Bijektiv

**In einem Satz.** Bijektiv heißt injektiv und surjektiv, also umkehrbar.

## Lesen & Schreiben

- Liest man: „$f$ ist bijektiv“, „$f$ ist eine Bijektion“, „$f$ vermittelt eine Eins-zu-eins-Zuordnung“
- Symbole: $f \colon X \to Y$ bijektiv, oft $X \cong Y$; jedes $y$ hat genau ein Urbild
- Englisch: bijective, one-to-one correspondence
- Nicht verwechseln mit: [[Umkehrabbildung]] — Bijektivität ist die Voraussetzung, die Umkehrung das daraus gebaute Objekt

## Definition

> [!abstract] Bijektiv — Def 1.23
> Eine Abbildung $f \colon X \to Y$ heißt **bijektiv**, wenn sie injektiv **und** surjektiv ist.
>
> Bestandteile:
> - injektiv: verschiedene $x$ haben verschiedene Werte, kein $y$ wird doppelt getroffen.
> - surjektiv: jedes $y \in Y$ wird getroffen, kein Fach bleibt leer.
> - Zusammen: jedes $y \in Y$ hat **genau ein** Urbild $x \in X$.
>
> Äquivalent: es gibt eine Abbildung $f^{-1} \colon Y \to X$ mit $f^{-1} \circ f = Id_X$ und $f \circ f^{-1} = Id_Y$.

## Bild

Bijektiv ist die perfekte Paarung: links und rechts gleich viele Objekte, jedes genau einmal verbunden. Man darf die Pfeile alle umdrehen und erhält wieder eine Abbildung. Bei endlichen Mengen ist das eine reine Zählaussage; bei unendlichen Mengen ist es der Einstieg in [[Mächtigkeit]].

| Abbildung | injektiv | surjektiv | bijektiv |
|---|---|---|---|
| $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto 2x+1$ | ja | ja | ja |
| $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^2$ | nein | nein | nein |
| $f \colon \mathbb{R} \to [0,\infty)$, $x \mapsto x^2$ | nein | ja | nein |
| $f \colon \mathbb{N} \to \mathbb{N}$, $n \mapsto n+1$ | ja | nein | nein |
| $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^3$ | ja | ja | ja |

## Beispiele

> [!example] Affine Funktion
> $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto 2x+1$. Injektiv: $2a+1 = 2a'+1 \Rightarrow a = a'$. Surjektiv: zu $y$ wählt man $x = (y-1)/2$. Also bijektiv, mit $f^{-1}(y) = (y-1)/2$.

> [!example] Endliche Mengen
> $f \colon \{1,2,3\} \to \{a,b,c\}$ mit $1 \mapsto b$, $2 \mapsto c$, $3 \mapsto a$ ist bijektiv: drei verschiedene Bilder für drei Ziele. Es gibt $3! = 6$ solche Bijektionen.

> [!example] Intervall
> $f \colon (0,1) \to (0,2)$, $x \mapsto 2x$, ist bijektiv. Injektiv und surjektiv lassen sich direkt nachrechnen; die Umkehrung ist $y \mapsto y/2$.

> [!failure] Kein Beispiel
> $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^2$ ist weder injektiv noch surjektiv, also nicht bijektiv. $f \colon \mathbb{N} \to \mathbb{N}$, $n \mapsto n+1$ ist injektiv, aber nicht surjektiv — „fast bijektiv“ genügt nicht, eine einzige Lücke zerstört die Umkehrbarkeit.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Bijektivität zeigen — Injektivität und Surjektivität getrennt nachweisen oder direkt eine Umkehrung konstruieren und beide Gleichungen $f^{-1} \circ f = Id_X$, $f \circ f^{-1} = Id_Y$ prüfen.
- **Aufgabentyp:** Bijektivität widerlegen — eine der beiden Eigenschaften mit einem Gegenbeispiel kippen. Das ist meist kürzer als beide zu prüfen.
- **Falle:** Beide Eigenschaften müssen für dasselbe Paar $(X,Y)$ gelten. $e^x \colon \mathbb{R} \to \mathbb{R}$ ist injektiv, aber nicht surjektiv; $e^x \colon \mathbb{R} \to (0,\infty)$ ist bijektiv.
- **Falle:** Bei endlichen Mengen gleicher Mächtigkeit folgt aus injektiv schon surjektiv und umgekehrt. Bei unendlichen Mengen gilt das nicht: $n \mapsto n+1$ ist injektiv auf $\mathbb{N}$, aber nicht surjektiv.
- **Falle:** Bijektivität ist keine Eigenschaft der Vorschrift allein. Definitions- und Zielmenge gehören zur Abbildung.
- **Falle:** „umkehrbar“ heißt nicht „$\frac{1}{f}$“. Die Umkehrung ist eine Abbildung $Y \to X$, kein Kehrwert von Funktionswerten.

## Selbsttest

> [!question]- Ist $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^3-x$ bijektiv?
> Nein. Surjektiv ist $f$ als stetiges Polynom ungeraden Grades, aber nicht injektiv: $f(-1) = 0 = f(1)$ und $f(0) = 0$. Drei Argumente teilen sich den Wert $0$.

> [!question]- Warum folgt bei endlichen Mengen gleicher Mächtigkeit aus injektiv schon bijektiv?
> Eine Injektion belegt $\lvert A \rvert$ paarweise verschiedene Werte in $B$. Da $\lvert B \rvert = \lvert A \rvert$ ist, sind damit alle Elemente von $B$ belegt; also ist $f$ auch surjektiv.

> [!question]- Gib eine Bijektion zwischen $\mathbb{N}$ und $\mathbb{N}_{>0}$ an.
> $f \colon \mathbb{N} \to \mathbb{N}_{>0}$, $n \mapsto n+1$. Sie ist injektiv und surjektiv, die Umkehrung ist $m \mapsto m-1$. Beide Mengen sind also gleichmächtig, obwohl eine echt in der anderen liegt.

## Verknüpfungen

- Braucht: [[Injektiv]], [[Surjektiv]]
- Führt zu: [[Umkehrabbildung]], [[Mächtigkeit]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/02_Abbildungen.md`

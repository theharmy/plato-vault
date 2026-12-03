---
title: "Notation lesen — ganz von vorne"
aliases: ["Notation lesen", "Ganz von vorne", "Lambda lesen"]
tags: [meta, notation]
status: draft
source: "eigene Erklärung, aus UE05 A3 entwickelt"
requires: ["[[MafI1 UE05]]", "[[Aufgaben-Decoder]]", "[[Gruppe]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Vorstufe zu [[Aufgaben-Decoder]]. Kein neuer Stoff — nur wie man die Zeichen liest.

# Notation lesen — ganz von vorne

**Wofür.** Wenn eine Zeile unverständlich wirkt, liegt es fast nie an der Mathematik, sondern an der **Schreibweise**. Diese Seite zerlegt eine echte Zeile aus [[MafI1 UE05]] A3 in ihre Bestandteile.

## Die Zeile in Zeitlupe

> **Injektiv.** Seien $x,y\in M$ mit $\lambda_a(x)=\lambda_a(y)$, also $x\circ a=y\circ a$.

Drei Teilaussagen, drei Aufgaben:

1. **„Seien $x,y\in M$“** — Nimm zwei beliebige Elemente aus $M$. Welche, ist egal; sie stehen für „irgendwelche zwei“.
2. **„mit $\lambda_a(x)=\lambda_a(y)$“** — *Angenommen*, diese beiden ergeben dasselbe Ergebnis, wenn man sie in die Abbildung steckt.
3. **„also $x\circ a=y\circ a$“** — Keine neue Information: dieselbe Aussage, nur mit der Definition ausgeschrieben.

Der Schritt ist also: **vorher** redet man über $\lambda_a$, **nachher** über $\circ$. Dazwischen passiert nur Einsetzen.

## Abbildung = Maschine

Eine Abbildung $f\colon M\to M$ ist eine **Maschine**: Du steckst ein Element aus $M$ hinein, es kommt ein Element aus $M$ heraus.

- $f$ = der Name der Maschine.
- $f(x)$ = „stecke $x$ in $f$“ — die Klammer heißt **angewendet auf**, nicht „mal“.
- $M\to M$ = links steht, woher die Eingabe kommt; rechts, wohin die Ausgabe geht.

## $\lambda_a$ ist ein Name, kein Produkt

$\lambda_a$ ist eine Abbildung. Lies: „lambda-a“. Das $a$ ist ein **Etikett**, kein Faktor — es sagt nur, *welche* Verschiebung gemeint ist.

- $\lambda_3$ = Verschiebung um 3.
- $\lambda_a$ = Verschiebung um $a$.

Und $\lambda_a(x)$ heißt: **stecke $x$ in $\lambda_a$**.

> [!warning] Kein $a(y)$
> In der Zeile steht $\lambda_a(y)$ — das zerfällt als $(\lambda_a)(y)$: erst der Name der Abbildung, dann das Argument. Das $a$ gehört zu $\lambda$, nicht zu $y$. Es gibt hier keine Funktion $a$.

## $\circ$ ist eine Zwei-Eingänge-Maschine

$\circ$ ist die **Verknüpfung** der Gruppe: zwei Eingänge, ein Ausgang, und das Ergebnis bleibt in $M$.

$$x\circ a \;=\; \text{„stecke } x \text{ links und } a \text{ rechts hinein“}$$

| Menge | Verknüpfung | $x\circ a$ |
|---|---|---|
| $\mathbb{Z}$ | Addition | $x+a$ |
| $\mathbb{Q}\setminus\{0\}$ | Multiplikation | $x\cdot a$ |
| Uhr $\mathbb{Z}/12$ | Addition modulo 12 | $x+a \bmod 12$ |
| Permutationen | Hintereinanderausführung | erst $x$, dann $a$ |

In der Aufgabe ist $\circ$ **abstrakt**: Du kennst nur die Axiome G1–G4, nicht die konkrete Rechnung. Deshalb schreibt man $\circ$ und nicht $+$ oder $\cdot$.

## Woher $x\circ a$ kommt

Die Aufgabe **definiert**:

$$\lambda_a(x):=x\circ a.$$

Das $:=$ heißt „ist definiert als“. Wörtlich: *Nimm das Argument und verknüpfe es von rechts mit $a$.*

Bild dazu: Nimm die Zwei-Eingänge-Maschine $\circ$, **klebe den rechten Eingang auf $a$ fest** und lass nur den linken Eingang übrig. Was übrig bleibt, ist eine Ein-Eingänge-Maschine — und die heißt $\lambda_a$.

Deshalb gilt für **jede** Eingabe:

$$\lambda_a(\text{irgendwas}) = \text{irgendwas}\circ a.$$

Mit $x$: $\lambda_a(x)=x\circ a$. Mit $y$: $\lambda_a(y)=y\circ a$. **Das ist der ganze „also“-Schritt.**

## Warum der Beweis so anfängt

Weil „injektiv“ genau das verlangt (VL02, Def. 1.21):

> $f$ ist injektiv, wenn für **alle** $x,y$ gilt: $f(x)=f(y)\Rightarrow x=y$.

Also macht man genau das:

1. Nimm zwei beliebige $x,y$.
2. Nimm an, ihre Bilder sind gleich: $\lambda_a(x)=\lambda_a(y)$.
3. Schreibe die Bilder aus: $x\circ a=y\circ a$.
4. Zeige $x=y$ (hier: rechts mit $a^{-1}$ kürzen).

Schritt 2 ist keine Behauptung, die man beweisen muss — das ist die **Voraussetzung** der Implikation.

## Lesetraining

| Ausdruck | Sprich | Bedeutung |
|---|---|---|
| $\lambda_a(x)$ | „lambda-a von x“ | $x$ wird gesteckt → $x\circ a$ |
| $\lambda_a(y)$ | „lambda-a von y“ | $y$ wird gesteckt → $y\circ a$ |
| $\lambda_a(y\circ a^{-1})$ | „lambda-a von (y∘a⁻¹)“ | das ganze $y\circ a^{-1}$ wird gesteckt → $(y\circ a^{-1})\circ a$ |

Die dritte Zeile ist der Surjektivitäts-Schritt. Wer die lesen kann, hat die Notation geknackt: **Die Klammer nach $\lambda_a$ ist das, was hineingeht — egal wie kompliziert es aussieht.**

## Konkretes Bild: Uhr

Nimm $M=\mathbb{Z}/12$ und $x\circ a=(x+a)\bmod 12$. Dann ist $\lambda_3$: „drehe um 3 weiter“.

- $\lambda_3(5)=8$.
- $\lambda_3(9)=0$.
- **Injektiv:** $\lambda_3(x)=\lambda_3(y)$ ⇒ $x+3\equiv y+3$ ⇒ $x=y$. Zwei verschiedene Startzeiten können nicht dieselbe Zielzeit haben.
- **Surjektiv:** Um bei 8 zu landen, starte bei 5 — also $8\circ 3^{-1}=8-3=5$.

In der Aufgabe ist $M$ abstrakt, aber die Geschichte ist dieselbe.

## Merksätze

- Klammer nach einem Abbildungsnamen = „angewendet auf“, **nicht** „mal“.
- Der Index gehört zum Namen: $\lambda_a$ ist eine Maschine; $a(y)$ gibt es hier nicht.
- „also“ heißt in Beweisen meist: **Definition einsetzen**.
- $\circ$ ist die Verknüpfung der Gruppe; konkret wird sie erst durch das Beispiel.
- Wenn eine Zeile unklar ist: **benenne Maschine, Eingabe und Definition** — dann fällt der Rest auseinander.

## Verknüpfungen

- Methode: [[Aufgaben-Decoder]] · [[Beweisformen]]
- Struktur: [[Gruppe]]
- Anwendung: [[MafI1 UE05]] A3 · [[Bijektiv]]

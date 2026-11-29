---
title: "Bild und Urbild"
aliases: ["image and preimage", "Bildmenge", "Urbildmenge"]
tags: [math/discrete]
status: draft
source: "MafI1 VL02"
sisyphus: "ws26/MafI1/Vorlesungen/02_Abbildungen.md"
requires: ["[[Abbildung]]", "[[Menge]]"]
leads_to: ["[[Injektiv]]", "[[Surjektiv]]", "[[Mächtigkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL02

# Bild und Urbild

**In einem Satz.** Das Bild einer Menge ist die Menge der Funktionswerte, das Urbild die Menge der Argumente, die in sie abbilden.

## Lesen & Schreiben

- Liest man: „das Bild von $A$ unter $f$“, „das Urbild von $B$ unter $f$“
- Symbole: $f(A) = \{f(x) \mid x \in A\}$ und $f^{-1}(B) = \{x \mid f(x) \in B\}$
- Typen: $f(A) \subseteq Y$ und $f^{-1}(B) \subseteq X$
- Englisch: image, preimage · Nicht verwechseln mit: [[Bild]] einer linearen Abbildung (Spezialfall für $A = X$)

## Definition

> [!abstract] Bildmenge und Urbildmenge — Def 1.20
> Sei $f \colon X \to Y$ eine Abbildung und seien $A \subseteq X$, $B \subseteq Y$.
>
> Das **Bild** von $A$ unter $f$ ist
> $$ f(A) := \{f(x) \mid x \in A\}. $$
>
> Das **Urbild** von $B$ unter $f$ ist
> $$ f^{-1}(B) := \{x \in X \mid f(x) \in B\}. $$
>
> Bestandteile:
> - $f(A)$ sammelt alle Werte, die auf Argumenten aus $A$ entstehen.
> - $f^{-1}(B)$ sammelt alle Argumente, deren Wert in $B$ liegt.
> - Das Urbild ist für jede Abbildung definiert, auch ohne Bijektivität oder Umkehrabbildung.

## Bild

Bild und Urbild laufen in entgegengesetzte Richtungen. Das Bild geht mit dem Pfeil: nimm die Elemente von $A$, wirf sie durch $f$, sammle die Ergebnisse. Das Urbild geht gegen den Pfeil: nimm $B$, suche alle $x$, die nach $B$ treffen — und wenn keiner trifft, ist das Urbild leer, nicht undefiniert.

| Ausdruck | Ergebnis für $f(x) = x^2$ | Rolle |
|---|---|---|
| $f(\{-1,0,2\})$ | $\{0,1,4\}$ | Bild einer Menge |
| $f^{-1}(\{4\})$ | $\{-2,2\}$ | Urbild einer Menge |
| $f^{-1}(\{-1\})$ | $\emptyset$ | kein Treffer |
| $f(\mathbb{R})$ | $[0,\infty)$ | Bild der ganzen Abbildung |

## Beispiele

> [!example] Quadratfunktion
> Für $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^2$, gilt $f(\{-1,0,2\}) = \{0,1,4\}$. Weiter ist $f^{-1}(\{4\}) = \{-2,2\}$ und $f^{-1}(\{0\}) = \{0\}$; das Urbild von $\{-1\}$ ist leer, weil kein Quadrat negativ ist.

> [!example] Affine Funktion
> Für $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto 2x+1$, ist $f([0,1]) = [1,3]$. Umgekehrt ist $f^{-1}([1,3]) = [0,1]$, denn $1 \le 2x+1 \le 3$ ist äquivalent zu $0 \le x \le 1$.

> [!example] Endliche Mengen
> $f \colon \{1,2,3\} \to \{a,b\}$ mit $1 \mapsto a$, $2 \mapsto b$, $3 \mapsto b$. Dann ist $f(\{1,3\}) = \{a,b\}$ und $f^{-1}(\{b\}) = \{2,3\}$. Das Urbild hat zwei Elemente, obwohl $f$ nicht injektiv ist.

> [!failure] Kein Beispiel
> „$f^{-1}(\{4\}) = 2$“ ist falsch: Das Urbild einer Menge ist eine Menge, also $\{-2,2\}$. Die Schreibweise $f^{-1}(4) = 2$ setzt eine Umkehrabbildung voraus, die es für $x \mapsto x^2$ auf $\mathbb{R}$ nicht gibt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Bild und Urbild endlicher Mengen elementweise ausrechnen — jedes Element einsetzen beziehungsweise jedes $y \in B$ rückwärts prüfen.
- **Aufgabentyp:** Bei Intervallen Monotonie ausnutzen; bei $x \mapsto x^2$ das Urbild eines Intervalls in negative und positive Lösungen zerlegen.
- **Aufgabentyp:** Surjektivität als $f(X) = Y$ nachweisen, Injektivität als $\lvert f(A) \rvert = \lvert A \rvert$ für alle $A \subseteq X$.
- **Falle:** $f^{-1}(f(A)) \supseteq A$, Gleichheit nur bei Injektivität. Für $f(x) = x^2$ und $A = \{1\}$ ist $f^{-1}(f(A)) = \{-1,1\}$.
- **Falle:** $f(f^{-1}(B)) \subseteq B$, Gleichheit nur bei Surjektivität. Für $f(x) = x^2$ und $B = \{-1,1\}$ ist $f(f^{-1}(B)) = \{1\}$.
- **Falle:** Das Bild verträgt sich mit Vereinigung, bei Schnittmengen gilt nur $f(A \cap A') \subseteq f(A) \cap f(A')$. Das Urbild ist für Vereinigung, Schnitt und Komplement exakt.
- **Falle:** $f(\emptyset) = \emptyset$ und $f^{-1}(\emptyset) = \emptyset$. Ein leeres Urbild bedeutet „kein Treffer“, nicht „nicht definiert“.
- **Falle:** „Bild der Abbildung“ meint $f(X)$, „Bild einer Menge“ meint $f(A)$ für ein $A \subseteq X$. Beides wird oft als $f(A)$ geschrieben; der Kontext entscheidet.

## Selbsttest

> [!question]- Bestimme $f^{-1}([1,4])$ für $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^2$.
> Gesucht sind alle $x$ mit $1 \le x^2 \le 4$. Das ergibt $x \in [-2,-1] \cup [1,2]$. Das Urbild eines Intervalls kann also aus zwei Stücken bestehen.

> [!question]- Warum ist $f^{-1}(\{2\})$ für $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x+1$, gleich $\{1\}$ und nicht $1$?
> Das Urbild einer Menge ist per Definition eine Menge. Es enthält alle Argumente, die nach $\{2\}$ abbilden, und das ist nur $x = 1$. Die Zahl $1$ ist ein Element, $\{1\}$ die Menge.

> [!question]- Gilt immer $f(f^{-1}(B)) = B$?
> Nein, nur bei Surjektivität. Für die konstante Abbildung $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto 0$, und $B = \{0,1\}$ ist $f^{-1}(B) = \mathbb{R}$ und $f(f^{-1}(B)) = \{0\} \neq B$.

## Verknüpfungen

- Braucht: [[Abbildung]], [[Menge]]
- Führt zu: [[Injektiv]], [[Surjektiv]], [[Mächtigkeit]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/02_Abbildungen.md`

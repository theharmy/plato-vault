---
title: "Rekurrenz"
aliases: ["recurrence", "Rekursionsgleichung", "Rekurrenzgleichung"]
tags: [math/discrete]
status: draft
source: "DAP1"
sisyphus: ""
requires: ["[[Vollständige Induktion]]", "[[O-Notation]]"]
leads_to: ["[[Master-Theorem]]", "[[Strukturelle Induktion]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: DAP1

# Rekurrenz

**In einem Satz.** Eine Rekurrenz definiert eine Folge durch frühere Glieder.

## Lesen & Schreiben

- Form: $T(n) = a \cdot T(f(n)) + g(n)$ mit $f(n) < n$, plus **Basisfall**
- Lösen heißt: eine geschlossene Form oder eine $\Theta$-Klasse angeben
- Englisch: recurrence, recurrence relation

## Definition

> [!abstract] Rekurrenz
> Eine Rekurrenz ist eine Gleichung, die das $n$-te Glied einer Folge durch frühere Glieder ausdrückt, zusammen mit Anfangsbedingungen. Beispiel:
> $$
> T(1) = 1, \qquad T(n) = T(n-1) + n \quad (n \ge 2).
> $$

## Bild

Eine Rekurrenz ist eine Vorschrift, die sich selbst aufruft — wie ein Algorithmus, der ein kleineres Problem löst und die Teile zusammensetzt. Die Rekurrenz beschreibt die **Kosten**; die Lösung ist die geschlossene Form. Dazwischen liegen drei Werkzeuge: Entfalten (unrolling), Raten und Induktion, Master-Theorem.

## Beispiele

> [!example] Entfalten
> $T(n) = T(n-1) + n$ mit $T(1) = 1$:
> $$
> T(n) = n + (n-1) + \dots + 1 = \frac{n(n+1)}{2} = \Theta(n^2).
> $$

> [!example] Halbieren
> $T(n) = 2T(n/2) + n$ mit $T(1) = 1$ ist die Rekurrenz von Merge Sort:
> $$
> T(n) = \Theta(n \log n).
> $$
> Der Rekursionsbaum hat $\log n$ Ebenen, jede kostet $n$.

> [!example] Raten und beweisen
> Vermutung $T(n) = 2n - 1$ für $T(n) = 2T(n/2) + 1$ mit $T(1)=1$. Induktionsschritt:
> $$
> T(n) = 2(2 \cdot n/2 - 1) + 1 = 2n - 1. \;\square
> $$

> [!failure] Keine Rekurrenz
> $T(n) = T(n-1) + T(n-2)$ ohne Anfangsbedingungen definiert keine Folge. Erst $T(0)$ und $T(1)$ legen die Fibonacci-Folge fest. Ohne Basisfall ist die Rekurrenz nur eine Schablone.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Rekurrenz aus einem Algorithmus aufstellen, dann lösen (Entfalten, Raten + Induktion, Master-Theorem).
- **Falle:** Basisfall vergessen. Für die $\Theta$-Klasse reicht oft $T(1) = \Theta(1)$, aber er muss existieren.
- **Falle:** Gaußklammern ignorieren. $T(\lfloor n/2 \rfloor)$ statt $T(n/2)$ ändert die $\Theta$-Klasse nicht, aber die Indizes im Beweis.
- **Falle:** Rekurrenz und geschlossene Form verwechseln. $T(n) = 2T(n/2) + n$ ist die Rekurrenz, $\Theta(n \log n)$ die Lösung.
- **Falle:** Bei mehreren Rekursionen den Rekursionsbaum falsch zählen. Die Anzahl der Teilprobleme pro Ebene wächst mit $a^k$, nicht mit $k$.

## Selbsttest

> [!question]- Was ist die Lösung von $T(n) = T(n-1) + 1$ mit $T(0) = 0$?
> $T(n) = n$: Jeder Schritt addiert 1, beginnend bei 0.

> [!question]- Warum braucht eine Rekurrenz einen Basisfall?
> Ohne ihn lässt sich die Rekurrenz nicht auswerten. Sie definiert dann keine konkrete Folge, sondern nur eine Beziehung zwischen Gliedern.

> [!question]- Welche Rolle spielt die Induktion beim Lösen?
> Sie macht aus einer Vermutung einen Beweis. Entfalten oder Raten liefert die Form; die Induktion zeigt, dass sie für alle $n$ gilt.

## Verknüpfungen

- Braucht: [[Vollständige Induktion]], [[O-Notation]]
- Führt zu: [[Master-Theorem]], [[Strukturelle Induktion]]
- In Sisyphus: —

---
title: "Master-Theorem"
aliases: ["master theorem", "Mastermethode"]
tags: [math/discrete]
status: draft
source: "DAP1"
sisyphus: ""
requires: ["[[Rekurrenz]]", "[[Landau-Familien]]"]
leads_to: ["[[Rekurrenz]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: DAP1

# Master-Theorem

**In einem Satz.** Das Master-Theorem löst Rekurrenzen der Form $T(n) = aT(n/b) + f(n)$ in drei Fällen.

## Lesen & Schreiben

- Voraussetzungen: $a \ge 1$, $b > 1$, $f(n) > 0$ für große $n$
- Schlüsselgröße: $k := \log_b a$ — die Ordnung des Rekursionsbaums ohne $f$
- Englisch: master theorem

## Definition

> [!abstract] Master-Theorem
> Sei $T(n) = aT(n/b) + f(n)$ mit $a \ge 1$, $b > 1$, und $k = \log_b a$. Dann:
>
> 1. Ist $f(n) = O(n^{k-\varepsilon})$ für ein $\varepsilon > 0$, so $T(n) = \Theta(n^k)$.
> 2. Ist $f(n) = \Theta(n^k \log^p n)$ für ein $p \ge 0$, so $T(n) = \Theta(n^k \log^{p+1} n)$.
> 3. Ist $f(n) = \Omega(n^{k+\varepsilon})$ für ein $\varepsilon > 0$ und gilt die Regularität $a f(n/b) \le c f(n)$ für ein $c < 1$, so $T(n) = \Theta(f(n))$.

## Bild

Der Rekursionsbaum hat drei Kostenquellen: die Blätter (Fall 1), alle Ebenen gleich (Fall 2), die Wurzel (Fall 3). $k = \log_b a$ ist die Ordnung, die die Blätter allein erzeugen würden. Vergleiche $f(n)$ mit $n^k$: Ist $f$ deutlich kleiner, dominieren die Blätter; ist $f$ gleich groß, zählt jede Ebene; ist $f$ deutlich größer, dominiert die Wurzel.

## Beispiele

> [!example] Merge Sort
> $T(n) = 2T(n/2) + n$: $k = \log_2 2 = 1$, $f(n) = \Theta(n^1)$ → Fall 2 mit $p = 0$, also
> $$
> T(n) = \Theta(n \log n).
> $$

> [!example] Binäre Suche
> $T(n) = T(n/2) + 1$: $k = \log_2 1 = 0$, $f(n) = \Theta(n^0)$ → Fall 2, also
> $$
> T(n) = \Theta(\log n).
> $$

> [!example] Wurzel dominiert
> $T(n) = 2T(n/2) + n^2$: $k = 1$, $f(n) = \Omega(n^{1+1})$. Regularität: $2(n/2)^2 = n^2/2 \le \frac12 n^2$ → Fall 3, also
> $$
> T(n) = \Theta(n^2).
> $$

> [!failure] Master-Theorem greift nicht
> $T(n) = 2T(n/2) + \frac{n}{\log n}$: $k = 1$, und $\frac{n}{\log n} = o(n)$, aber **nicht** $O(n^{1-\varepsilon})$ für irgendein $\varepsilon > 0$. Die Funktion liegt in der Lücke zwischen Fall 1 und Fall 2 — das Theorem sagt hier nichts.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** $a$, $b$, $f$ ablesen, $k = \log_b a$ berechnen, $f$ mit $n^k$ vergleichen, Fall wählen.
- **Falle:** Die Lücke ignorieren. $n/\log n$ und $n \log n$ sind keine $n^{k\pm\varepsilon}$; dann braucht man Rekursionsbaum oder Raten.
- **Falle:** Regularität in Fall 3 vergessen. Ohne $c < 1$ ist die Aussage nicht anwendbar.
- **Falle:** $a$ und $b$ verwechseln. $k = \log_b a$, nicht $\log_a b$.
- **Falle:** Basisfälle und Gaußklammern. Sie ändern die $\Theta$-Klasse nicht, müssen aber die Voraussetzungen erfüllen.
- **Falle:** Fall 2 mit $p > 0$ übersehen. $f(n) = n \log n$ bei $k = 1$ ergibt $\Theta(n \log^2 n)$, nicht $\Theta(n \log n)$.

## Selbsttest

> [!question]- Was ist $k$ für $T(n) = 9T(n/3) + n$?
> $k = \log_3 9 = 2$. Wegen $f(n) = n = O(n^{2-1})$ greift Fall 1: $T(n) = \Theta(n^2)$.

> [!question]- Warum ergibt $f(n) = n \log n$ bei $k=1$ ein extra $\log$?
> Weil die Kosten auf jeder der $\log n$ Ebenen gleich groß sind. Bei $f(n) = n$ kostet jede Ebene $n$; bei $n \log n$ wächst die Kosten pro Ebene, und die Summe ergibt $\Theta(n \log^2 n)$.

> [!question]- Gilt das Master-Theorem für $T(n) = T(n-1) + n$?
> Nein. Es verlangt Teilprobleme der Form $n/b$ mit festem $b > 1$. Hier ist $b = 1$, also nicht anwendbar — Entfalten liefert $\Theta(n^2)$.

## Verknüpfungen

- Braucht: [[Rekurrenz]], [[Landau-Familien]]
- Führt zu: [[Rekurrenz]], [[O-Notation]]
- In Sisyphus: —

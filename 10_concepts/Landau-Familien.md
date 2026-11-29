---
title: "Landau-Familien"
aliases: ["Landau symbols", "Big-Omega", "Big-Theta", "little-o"]
tags: [math/discrete]
status: draft
source: "DAP1"
sisyphus: ""
requires: ["[[O-Notation]]"]
leads_to: ["[[Rekurrenz]]", "[[Master-Theorem]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: DAP1

# Landau-Familien

**In einem Satz.** $\Omega$, $\Theta$ und $o$ beschreiben untere Schranken, exaktes Wachstum und echtes Kleinersein.

## Lesen & Schreiben

| Symbol | Liest man | Bedeutung |
|---|---|---|
| $O(g)$ | „groß-O“ | $f \le c g$ ab $n_0$ (obere Schranke) |
| $\Omega(g)$ | „groß-Omega“ | $f \ge c g$ ab $n_0$ (untere Schranke) |
| $\Theta(g)$ | „groß-Theta“ | $c_1 g \le f \le c_2 g$ (exakte Ordnung) |
| $o(g)$ | „klein-o“ | $f/g \to 0$ (echt langsamer) |
| $\omega(g)$ | „klein-omega“ | $f/g \to \infty$ (echt schneller) |

- Englisch: Landau symbols, asymptotic notation
- Nicht verwechseln mit: [[O-Notation]] — das ist nur die obere Schranke

## Definition

> [!abstract] Die fünf Familien
> Für $f, g \colon \mathbb{N} \to \mathbb{R}_{>0}$:
> $$
> f = \Omega(g) :\iff g = O(f), \qquad f = \Theta(g) :\iff f = O(g) \land f = \Omega(g),
> $$
> $$
> f = o(g) :\iff \lim_{n \to \infty} \frac{f(n)}{g(n)} = 0, \qquad f = \omega(g) :\iff g = o(f).
> $$

## Bild

Die Familien sind ein Koordinatensystem für Wachstum: $O$ ist die Decke, $\Omega$ der Boden, $\Theta$ der Raum dazwischen. $o$ und $\omega$ sind die strikten Versionen — dort passt nicht einmal eine Konstante als Puffer. Wer $O$ und $\Theta$ verwechselt, behauptet aus einer oberen Schranke eine exakte Ordnung.

## Beispiele

> [!example] Exakte Ordnung
> $2n^2 + 3n = \Theta(n^2)$: oben durch $5n^2$, unten durch $2n^2$.

> [!example] Echt langsamer
> $n = o(n^2)$ und $\log n = o(n)$. Der Quotient geht gegen 0.

> [!example] Nur obere Schranke
> $n = O(n^2)$, aber $n \neq \Theta(n^2)$: Es gibt keine untere Schranke $c n^2 \le n$ für große $n$.

> [!failure] Keine exakte Ordnung
> „$n^2 = O(n^2 + n)$ und $n^2 = \Omega(n)$“ ist beides wahr, aber $\Theta(n)$ wäre falsch. $\Theta$ verlangt **dieselbe** Ordnung, nicht irgendeine Schranke dazwischen.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Ordnung bestimmen — größten Term isolieren, dann $\Theta$ angeben; Schranken mit $c$ und $n_0$ belegen.
- **Falle:** $O$ und $\Theta$ vertauschen. In der Algorithmenanalyse ist meist $\Theta$ gemeint, geschrieben wird oft $O$.
- **Falle:** $o$ und $O$ verwechseln. $n = O(n)$ ist wahr, $n = o(n)$ nicht.
- **Falle:** $\Omega$ mit „best case“ verwechseln. $\Omega$ ist eine Schranke für die Funktion, nicht für einen Lauf.
- **Falle:** Summen von Ordnungen. $O(n) + O(n^2) = O(n^2)$; die kleinere Ordnung verschwindet.
- **Falle:** $\Theta$ bei Funktionen, die oszillieren. Ohne saubere Schranken ist $\Theta$ nicht definiert.

## Selbsttest

> [!question]- Gilt $3n = \Theta(n)$?
> Ja: $3n \le 3n$ und $3n \ge 3n$. Jede Konstante ist ihre eigene $\Theta$-Klasse.

> [!question]- Ist $n \log n = O(n^2)$ und $= \Omega(n)$?
> Ja, beides. Damit ist $n \log n$ zwischen $n$ und $n^2$ — aber nicht $\Theta$ von beiden.

> [!question]- Warum folgt aus $f = o(g)$ auch $f = O(g)$?
> Weil Konvergenz gegen 0 insbesondere Beschränktheit bedeutet: Ab einem $n_0$ ist $f/g \le 1$, also $f \le g$. Die Umkehrung gilt nicht.

## Verknüpfungen

- Braucht: [[O-Notation]]
- Führt zu: [[Rekurrenz]], [[Master-Theorem]]
- In Sisyphus: —

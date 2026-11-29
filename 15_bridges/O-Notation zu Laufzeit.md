---
title: O-Notation zu Laufzeit
aliases: ["big-O to runtime", "asymptotic runtime"]
tags: [fundament]
status: draft
source: "DAP1"
sisyphus: ""
requires: ["[[O-Notation]]", "[[Landau-Familien]]"]
leads_to: ["[[Rekurrenz]]", "[[Master-Theorem]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: DAP1

# O-Notation → Laufzeit

**In einem Satz.** Die O-Notation macht Laufzeiten unabhängig von Hardware und Implementierung vergleichbar.

## Was du schon kennst

[[O-Notation]]: $f(n) = O(g(n))$ genau dann, wenn es $c>0$ und $n_0$ gibt mit $f(n) \le c\,g(n)$ für alle $n \ge n_0$. Das $=$ ist Konvention, keine Gleichheit; $O$ liefert nur eine obere Schranke. Der konstante Faktor $c$ ist beliebig, die Ordnung von $g$ ist die Aussage.

## Was daraus wird

Die Laufzeit eines Algorithmus wird als Funktion $T(n)$ der Eingabegröße $n$ gemessen: Anzahl der Elementarschritte im schlimmsten Fall. $T$ hängt von Maschine, Sprache und Implementierung ab, seine $\Theta$-Klasse nicht. Deshalb vergleicht man Algorithmen über ihre Wachstumsordnung:

- Selectionsort: $T(n) = \Theta(n^2)$,
- Mergesort: $T(n) = \Theta(n \log n)$.

Für große $n$ gewinnt Mergesort; für kleine $n$ kann die Reihenfolge kippen. O beantwortet „wie wächst es“, nicht „wie lange“.

## Was genau übernommen wird

| O-Notation | Laufzeit | Was es bedeutet |
|---|---|---|
| Funktion $f(n)$ | Schrittzahl $T(n)$ | Anzahl der Operationen |
| Vergleichsfunktion $g(n)$ | $n$, $n\log n$, $n^2$, $2^n$ | typische Wachstumsklassen |
| Konstante $c$ | Maschinen- und Implementierungsfaktor | darf beliebig groß sein |
| Schwelle $n_0$ | kleine Eingaben | werden ignoriert |
| $f = O(g)$ | $T$ wächst höchstens wie $g$ | obere Schranke |
| $f = \Theta(g)$ | $T$ wächst genau wie $g$ | exakte Ordnung |
| konstante Faktoren egal | Faktor 2, Compiler, CPU | nicht Teil der Aussage |
| nur obere Schranke | „nicht schneller als“ | keine Prognose in Sekunden |

## Wo es ohne die Voraussetzung schiefgeht

Die Konstanten sind nicht verschwunden, nur versteckt. Vergleiche

$$
A(n) = 1000n, \qquad B(n) = \frac{n^2}{1000}.
$$

Es gilt $A(n) = O(n)$ und $B(n) = O(n^2)$, trotzdem ist $B$ für alle $n < 10^6$ schneller. Wer aus $O(n^2)$ auf „langsamer“ schließt, hat $c$ und $n_0$ ignoriert.

$O$ sagt außerdem nichts über den Speicherbedarf und nichts über den durchschnittlichen Fall. $2n$ und $n$ sind in $O$ ununterscheidbar; die Aussage „doppelt so schnell“ ist mit $O$ nicht formulierbar. Wer exakte Ordnung braucht, nimmt $\Theta$, wer eine untere Schranke braucht, $\Omega$.

## Vorkommen

- **DAP1:** Sortieren und Suchen; Laufzeitvergleich über Wachstumsordnungen.
- **DAP1, Rekurrenz:** $T(n) = 2T(n/2)+n$ führt auf $\Theta(n\log n)$.
- **DAP1, Master-Theorem:** liefert die $\Theta$-Klasse rekursiver Verfahren.
- **Übungen:** „Ist $n^2 = O(n)$?“ — nein, für jedes $c$ gilt $n^2 > cn$ ab $n > c$.

## Selbsttest

> [!question]- Warum ist $1000n^2 = O(n^2)$, aber $n^2 \neq O(n)$?
> Für die erste Aussage genügt $c = 1000$ und $n_0 = 1$: $1000n^2 \le 1000n^2$. Für die zweite müsste $n^2 \le cn$ für alle großen $n$ gelten, also $n \le c$ — unmöglich, weil $c$ fest ist.

> [!question]- Kann ein $O(n^2)$-Algorithmus schneller sein als ein $O(n\log n)$-Algorithmus?
> Ja, für konkrete $n$ unterhalb der Schwelle und bei günstiger Konstante. Die O-Aussage vergleicht Wachstum für $n \to \infty$, nicht Laufzeiten auf einer Maschine.

> [!question]- Was sagt $T(n) = O(n^2)$ nicht?
> Nichts über den konkreten Faktor, nichts über kleine $n$, nichts über den Speicher und nichts über den besten oder durchschnittlichen Fall. Es ist eine obere Schranke, keine Messung.

## Verknüpfungen

- Braucht: [[O-Notation]], [[Landau-Familien]]
- Führt zu: [[Rekurrenz]], [[Master-Theorem]]
- In Sisyphus: —

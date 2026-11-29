---
title: "O-Notation"
aliases: ["big-O notation", "Landau-Notation", "asymptotische Schranke"]
tags: [math/discrete]
status: draft
source: "DAP1"
sisyphus: ""
requires: ["[[Betrag]]"]
leads_to: ["[[Landau-Familien]]", "[[Rekurrenz]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: DAP1

# O-Notation

**In einem Satz.** Die O-Notation beschreibt eine obere Schranke für das Wachstum einer Funktion bis auf konstante Faktoren.

## Lesen & Schreiben

- $f(n) = O(g(n))$ liest man: „$f$ ist groß-O von $g$“
- Formal: $f \in O(g)$ — das Gleichheitszeichen ist eine Konvention, keine Gleichheit
- Englisch: big-O notation, asymptotic upper bound

## Definition

> [!abstract] O-Notation
> Seien $f, g \colon \mathbb{N} \to \mathbb{R}_{\ge 0}$. Dann gilt
> $$
> f(n) = O(g(n)) :\iff \exists c > 0\ \exists n_0 \in \mathbb{N}\ \forall n \ge n_0 : f(n) \le c \cdot g(n).
> $$
> Man sagt: $f$ wächst höchstens so schnell wie $g$, bis auf einen konstanten Faktor.

## Bild

$O$ ist ein Sicherheitsnetz nach oben: Ab irgendeiner Größe bleibt $f$ unter einem festen Vielfachen von $g$. Die Konstante darf beliebig groß sein, sie muss nur **existieren**. Deshalb ist $1000n^2$ immer noch $O(n^2)$ — und $n^2$ ist **nicht** $O(n)$, egal wie klein die Konstante ist.

## Beispiele

> [!example] Polynom
> $3n^2 + 5n + 2 = O(n^2)$. Für $n \ge 1$ gilt $3n^2 + 5n + 2 \le 10n^2$; also $c = 10$, $n_0 = 1$.

> [!example] Logarithmus
> $\log n = O(n)$ und $n = O(n \log n)$. Jede langsamere Wachstumsordnung ist in jeder schnelleren enthalten.

> [!example] Konstante
> $42 = O(1)$. Eine konstante Laufzeit ist unabhängig von $n$.

> [!failure] Keine obere Schranke
> $n^2 = O(n)$ ist falsch: Für jedes $c$ gilt $n^2 > c n$ für $n > c$. Die Konstante hilft nicht, weil der Abstand der Ordnungen wächst.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Schranke zeigen — $c$ und $n_0$ explizit angeben oder auf bekannte Ordnungen zurückführen (Summe → größter Term).
- **Falle:** $O$ als exakte Ordnung lesen. $n = O(n^2)$ ist wahr; $O$ sagt nur „höchstens“.
- **Falle:** „$=$“ wörtlich nehmen. Aus $f = O(g)$ und $h = O(g)$ folgt nicht $f = h$.
- **Falle:** Konstanten und kleine $n$ diskutieren. $O$ sagt nichts über $n < n_0$ und nichts über den konkreten Faktor.
- **Falle:** Bei Summen den größten Term nicht isolieren. $n^3 + n^2 \log n = O(n^3)$; der Rest verschwindet asymptotisch.
- **Falle:** Logarithmusbasis. $\log_2 n$ und $\ln n$ unterscheiden sich nur um eine Konstante, also derselbe $O$-Ausdruck.

## Selbsttest

> [!question]- Ist $5n^3 + 100n = O(n^3)$?
> Ja. Für $n \ge 1$ ist $5n^3 + 100n \le 105n^3$, also $c = 105$.

> [!question]- Gilt $2^{n+1} = O(2^n)$?
> Ja: $2^{n+1} = 2 \cdot 2^n$, also $c = 2$. Die Verdopplung ist ein konstanter Faktor.

> [!question]- Warum ist $n \log n$ nicht $O(n)$?
> Für jedes $c$ übersteigt $\log n$ irgendwann $c$. Der Faktor wächst unbeschränkt, nicht nur um eine Konstante.

## Verknüpfungen

- Braucht: [[Betrag]]
- Führt zu: [[Landau-Familien]], [[Rekurrenz]], [[Master-Theorem]]
- In Sisyphus: —

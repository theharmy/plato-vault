---
title: "MafI1 UE02"
aliases: ["Übungsblatt 02", "MafI1 UE02", "Blatt 2"]
tags: [math/linalg, uebung]
status: draft
source: "MafI1 Übungsblatt 02 (WS26/27)"
sisyphus: "ws26/MafI1/Uebungen/UE02.pdf"
requires: ["[[Abbildung]]", "[[Injektiv]]", "[[Surjektiv]]", "[[Bijektiv]]", "[[Bild und Urbild]]", "[[Wahrheitstabelle]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 Übungsblatt 02 (WS26/27). Lösungen sind eigene Rechnungen, keine offizielle Musterlösung.

# Übungsblatt 02 — Abbildungen

**Worum es geht.** Graphen von Abbildungen zeichnen, injektiv/surjektiv/bijektiv auseinanderhalten, eine Äquivalenz über Bild und Urbild beweisen und Wahrheitstafeln mit drei Variablen sauber aufschreiben.

## Aufgabe 1 — Graphen mit vorgegebenen Eigenschaften

> [!question] Aufgabe 1
> Zeichne Graphen von Abbildungen $f \colon X \to Y$ mit: (i) $f$ konstant, (ii) surjektiv, aber nicht injektiv, (iii) bijektiv, (iv) weder surjektiv noch injektiv, (v) $X = Y$ und $f = \operatorname{Id}_X$.

> [!example]- Lösung
> | Fall | $X$ | $Y$ | Zuordnung |
> |---|---|---|---|
> | (i) konstant | $\{1,2,3\}$ | $\{a,b\}$ | $1,2,3 \mapsto a$ |
> | (ii) surjektiv, nicht injektiv | $\{1,2\}$ | $\{a\}$ | $1,2 \mapsto a$ |
> | (iii) bijektiv | $\{1,2\}$ | $\{a,b\}$ | $1 \mapsto a$, $2 \mapsto b$ |
> | (iv) weder noch | $\{1,2\}$ | $\{a,b\}$ | $1,2 \mapsto a$ |
> | (v) Identität | $\{1,2\}$ | $\{1,2\}$ | $1 \mapsto 1$, $2 \mapsto 2$ |
>
> Im Bild: (i) waagerechte Linie, (ii) zwei Punkte auf derselben Höhe, (iii) zwei Punkte auf verschiedenen Höhen, (iv) zwei Punkte auf derselben Höhe mit leerer Zeile daneben, (v) Diagonale.

**Konzepte:** [[Abbildung]], [[Injektiv]], [[Surjektiv]], [[Bijektiv]]

## Aufgabe 2 — Injektivität über Bilder

> [!question] Aufgabe 2
> Beweise: $f \colon X \to Y$ ist genau dann injektiv, wenn für alle $A,B \subseteq X$ gilt
> $$f(A) \cap f(B) = f(A \cap B).$$

> [!example]- Lösung
> **$\Rightarrow$:** Sei $f$ injektiv. Die Inklusion $f(A \cap B) \subseteq f(A) \cap f(B)$ gilt immer. Für die andere sei $y \in f(A) \cap f(B)$. Dann gibt es $a \in A$ und $b \in B$ mit $f(a) = y = f(b)$. Aus der Injektivität folgt $a = b$, also $a \in A \cap B$ und damit $y \in f(A \cap B)$.
>
> **$\Leftarrow$:** Gelte die Gleichung für alle $A,B$. Seien $a \neq b$ mit $f(a) = f(b)$. Setze $A = \{a\}$ und $B = \{b\}$. Dann ist
> $$f(A) \cap f(B) = \{f(a)\} \neq \varnothing,$$
> aber $f(A \cap B) = f(\varnothing) = \varnothing$. Widerspruch. Also ist $f$ injektiv. $\square$

**Konzepte:** [[Injektiv]], [[Bild und Urbild]], [[Beweis]]

## Aufgabe 3 — $g(p,q) = p/q$

> [!question] Aufgabe 3
> Sei $g \colon \mathbb{N} \times (\mathbb{N} \setminus \{0\}) \to \mathbb{Q}$, $g(p,q) = p/q$. Ist $g$ injektiv? Surjektiv? Begründe.

> [!example]- Lösung
> **Nicht injektiv:** $g(1,2) = 1/2 = g(2,4)$, aber $(1,2) \neq (2,4)$.
>
> **Nicht surjektiv:** Negative rationale Zahlen werden nicht getroffen, denn $p \in \mathbb{N}$ und $q > 0$ liefern $p/q \ge 0$. Zum Beispiel hat $-1/2$ kein Urbild.
>
> $g$ ist also weder injektiv noch surjektiv.

**Konzepte:** [[Injektiv]], [[Surjektiv]], [[Abbildung]]

## Aufgabe 4 — Bijektion zwischen $\mathbb{Z}$ und $\mathbb{N} \setminus \{0\}$

> [!question] Aufgabe 4
> Zeige, dass $f \colon \mathbb{Z} \to \mathbb{N} \setminus \{0\}$ mit
> $$f(n) = \begin{cases} 2n+1, & n \ge 0,\\ -2n, & n < 0 \end{cases}$$
> bijektiv ist.

> [!example]- Lösung
> **Injektiv.** Seien $n, m \in \mathbb{Z}$ mit $f(n) = f(m)$.
> - $n,m \ge 0$: $2n+1 = 2m+1 \Rightarrow n = m$.
> - $n,m < 0$: $-2n = -2m \Rightarrow n = m$.
> - Gemischt, etwa $n \ge 0 > m$: $f(n)$ ist ungerade, $f(m)$ gerade — kein Treffer.
>
> **Surjektiv.** Sei $k \in \mathbb{N} \setminus \{0\}$.
> - $k$ ungerade: $k = 2n+1$ mit $n = (k-1)/2 \ge 0$, also $f(n) = k$.
> - $k$ gerade: $k = -2n$ mit $n = -k/2 < 0$, also $f(n) = k$.
>
> Damit ist $f$ bijektiv. $\square$

**Konzepte:** [[Bijektiv]], [[Fallunterscheidung]], [[Beweis]]

## Aufgabe 5 — Wahrheitstafeln

> [!question] Aufgabe 5
> Beweise mit Wahrheitstafeln:
> (a) $\neg(A \lor B \lor C) \equiv (\neg A \land \neg B \land \neg C)$
> (b) $(A \Rightarrow (B \Rightarrow C)) \equiv ((A \land B) \Rightarrow C)$

> [!example]- Lösung (a)
> | $A$ | $B$ | $C$ | $A \lor B \lor C$ | $\neg(A \lor B \lor C)$ | $\neg A \land \neg B \land \neg C$ |
> |---|---|---|---|---|---|
> | w | w | w | w | f | f |
> | w | w | f | w | f | f |
> | w | f | w | w | f | f |
> | w | f | f | w | f | f |
> | f | w | w | w | f | f |
> | f | w | f | w | f | f |
> | f | f | w | w | f | f |
> | f | f | f | f | w | w |
>
> Die letzten beiden Spalten stimmen in allen acht Zeilen überein.

> [!example]- Lösung (b)
> | $A$ | $B$ | $C$ | $B \Rightarrow C$ | $A \Rightarrow (B \Rightarrow C)$ | $A \land B$ | $(A \land B) \Rightarrow C$ |
> |---|---|---|---|---|---|---|
> | w | w | w | w | w | w | w |
> | w | w | f | f | f | w | f |
> | w | f | w | w | w | f | w |
> | w | f | f | w | w | f | w |
> | f | w | w | w | w | f | w |
> | f | w | f | f | w | f | w |
> | f | f | w | w | w | f | w |
> | f | f | f | w | w | f | w |
>
> Die Spalten 5 und 7 sind identisch. $\square$

**Konzepte:** [[Wahrheitstabelle]], [[Implikation]], [[Äquivalenz von Formeln]]

## Was man aus dem Blatt mitnimmt

- „Injektiv“ ist eine Aussage über **Argumente**, „surjektiv“ eine über **Ziele**; die Skizzen machen den Unterschied sichtbar.
- $f(A) \cap f(B) \neq f(A \cap B)$ ist genau der Schaden, den fehlende Injektivität anrichtet.
- Eine Bijektion $\mathbb{Z} \to \mathbb{N}$ ist eine Fallunterscheidung, keine Formel — und das ist völlig normal.
- Bei drei Variablen hat die Wahrheitstafel acht Zeilen; wer Spalten für Teilausdrücke anlegt, macht keine Vorzeichenfehler.

## Verknüpfungen

- Braucht: [[Abbildung]], [[Injektiv]], [[Surjektiv]], [[Bijektiv]], [[Bild und Urbild]], [[Wahrheitstabelle]]
- Vorher: [[MafI1 UE01]] · Nächstes: UE03 (folgt)
- In Sisyphus: `ws26/MafI1/Uebungen/UE02.pdf`

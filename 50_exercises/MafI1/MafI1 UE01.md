---
title: "MafI1 UE01"
aliases: ["Übungsblatt 01", "MafI1 UE01", "Blatt 1"]
tags: [math/linalg, uebung]
status: draft
source: "MafI1 Übungsblatt 01 (WS26/27)"
sisyphus: "ws26/MafI1/Uebungen/UE01.pdf"
requires: ["[[Menge]]", "[[Mengenoperation]]", "[[Potenzmenge]]", "[[Kartesisches Produkt]]", "[[Mächtigkeit]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 Übungsblatt 01 (WS26/27). Lösungen sind eigene Rechnungen, keine offizielle Musterlösung.

# Übungsblatt 01 — Mengen

**Worum es geht.** Mengenschreibweise lesen und selbst schreiben, Mengenoperationen, zwei Inklusionen als Beweismuster, Potenzmenge und Mächtigkeit. Das Blatt ist die Vorlage für fast jeden späteren Beweis über Mengen.

## Aufgabe 1 — Kompakte Notation und explizite Elemente

> [!question] Aufgabe 1
> **(a)** Gib möglichst kompakte Mengennotationen an für: (i) die geraden natürlichen Zahlen, (ii) die rationalen Zahlen zwischen 0 und 1 (ausschließlich), (iii) die ganzen Zahlen kleiner als $-7$, (iv) die positiven reellen Zahlen $\le \pi$.
>
> **(b)** Vereinfache und gib die Elemente explizit an:
> (i) $\{x \in \mathbb{Q} \mid -3 \le x < 10\} \cap \{x \in \mathbb{Z} \mid x < 9\}$,
> (ii) $\{x \in \mathbb{Z} \mid -2 < x \le \pi\} \setminus \{x \in \mathbb{N} \mid x \le 2\}$.

> [!example]- Lösung (a)
> (i) $\{2k \mid k \in \mathbb{N}\}$
> (ii) $\{p/q \mid p,q \in \mathbb{N},\ 0 < p < q\}$ — $q \neq 0$ ist durch $p<q$ und $p>0$ erzwungen
> (iii) $\{x \in \mathbb{Z} \mid x < -7\}$
> (iv) $\{x \in \mathbb{R} \mid 0 < x \le \pi\}$

> [!example]- Lösung (b)
> (i) Die erste Menge enthält alle rationalen Zahlen von $-3$ bis knapp unter $10$, die zweite alle ganzen Zahlen unter $9$. Der Schnitt ist
> $$\{-3,-2,-1,0,1,\dots,8\}.$$
> (ii) $\{x \in \mathbb{Z} \mid -2 < x \le \pi\} = \{-1,0,1,2,3\}$, und $\{x \in \mathbb{N} \mid x \le 2\} = \{0,1,2\}$. Also
> $$\{-1,0,1,2,3\} \setminus \{0,1,2\} = \{-1,3\}.$$

**Konzepte:** [[Menge]], [[Mengenoperation]]

## Aufgabe 2 — Venn-Diagramme

> [!question] Aufgabe 2
> Zeichne Venn-Diagramme für $M \cap N \cap O$, $M \cap (M \cup N)$, $M \setminus (N \cap O)$, $(M \setminus N) \cup (N \setminus M)$ und $((M \cap N) \setminus O) \cup ((N \cap O) \setminus M)$.

> [!example]- Lösung
> - $M \cap N \cap O$: der Bereich, in dem alle drei Kreise überlappen.
> - $M \cap (M \cup N) = M$: erst alles in $M$ oder $N$, dann mit $M$ schneiden — es bleibt $M$.
> - $M \setminus (N \cap O)$: ganz $M$ außer dem Teil, der gleichzeitig in $N$ und $O$ liegt.
> - $(M \setminus N) \cup (N \setminus M)$: die symmetrische Differenz — beide Kreise ohne die Mitte.
> - $((M \cap N) \setminus O) \cup ((N \cap O) \setminus M)$: der Teil von $M \cap N$ außerhalb von $O$, plus der Teil von $N \cap O$ außerhalb von $M$.
>
> Zeichnerisch: drei Kreise, jeder Ausdruck als schattierte Fläche. Die zweite Identität ist die einzige, die zu einer einzelnen Menge kollabiert.

**Konzepte:** [[Mengenoperation]], [[Mengengesetze]]

## Aufgabe 3 — Distributivgesetz beweisen

> [!question] Aufgabe 3
> Beweise für beliebige Mengen $A,B,C$:
> $$(A \cap B) \cup C = (A \cup C) \cap (B \cup C).$$
> Zeige beide Inklusionen, wie im Beweis von Satz 1.11.

> [!example]- Lösung
> **$\subset$:** Sei $x \in (A \cap B) \cup C$.
> - Fall 1: $x \in A \cap B$. Dann $x \in A$ und $x \in B$, also $x \in A \cup C$ und $x \in B \cup C$. Damit $x \in (A \cup C) \cap (B \cup C)$.
> - Fall 2: $x \in C$. Dann $x \in A \cup C$ und $x \in B \cup C$, also wieder im Schnitt.
>
> **$\supset$:** Sei $x \in (A \cup C) \cap (B \cup C)$.
> - Fall 1: $x \in C$. Dann $x \in (A \cap B) \cup C$.
> - Fall 2: $x \notin C$. Aus $x \in A \cup C$ folgt dann $x \in A$, aus $x \in B \cup C$ folgt $x \in B$. Also $x \in A \cap B$ und damit in der Vereinigung.
>
> Beide Inklusionen zusammen ergeben die Gleichheit. $\square$

**Konzepte:** [[Beweis]], [[Mengengesetze]], [[Fallunterscheidung]]

## Aufgabe 4 — Potenzmenge und kartesisches Produkt

> [!question] Aufgabe 4
> **(a)** Für $A = \{0,2\}$ und $B = \{1,b\}$ mit $b \neq 1$: schreibe $A \times B$ und $\mathcal{P}(A \times B)$ explizit auf.
> **(b)** Beweise $\mathcal{P}(C \cap D) = \mathcal{P}(C) \cap \mathcal{P}(D)$.

> [!example]- Lösung (a)
> $$A \times B = \{(0,1), (0,b), (2,1), (2,b)\}.$$
> Die Potenzmenge hat $2^4 = 16$ Elemente:
> $$
> \begin{aligned}
> &\varnothing,\\
> &\{(0,1)\}, \{(0,b)\}, \{(2,1)\}, \{(2,b)\},\\
> &\{(0,1),(0,b)\}, \{(0,1),(2,1)\}, \{(0,1),(2,b)\}, \{(0,b),(2,1)\}, \{(0,b),(2,b)\}, \{(2,1),(2,b)\},\\
> &\{(0,1),(0,b),(2,1)\}, \{(0,1),(0,b),(2,b)\}, \{(0,1),(2,1),(2,b)\}, \{(0,b),(2,1),(2,b)\},\\
> &A \times B.
> \end{aligned}
> $$

> [!example]- Lösung (b)
> **$\subset$:** Sei $X \in \mathcal{P}(C \cap D)$. Dann $X \subseteq C \cap D$, also $X \subseteq C$ und $X \subseteq D$. Damit $X \in \mathcal{P}(C)$ und $X \in \mathcal{P}(D)$, also $X \in \mathcal{P}(C) \cap \mathcal{P}(D)$.
>
> **$\supset$:** Sei $X \in \mathcal{P}(C) \cap \mathcal{P}(D)$. Dann $X \subseteq C$ und $X \subseteq D$, also $X \subseteq C \cap D$. Damit $X \in \mathcal{P}(C \cap D)$. $\square$

**Konzepte:** [[Potenzmenge]], [[Kartesisches Produkt]], [[Mengenoperation]]

## Aufgabe 5 — Mächtigkeit

> [!question] Aufgabe 5
> **(a)** Finde $A,B$ mit $|A \cap B| = 2$ und $|A \cup B| = 3$.
> **(b)** Finde $A,B$ mit $|A \cup B| = |B|$.
> **(c)** Beweise $|C \cap D| \le |C|$ für endliche Mengen und sage, wann Gleichheit gilt.

> [!example]- Lösung
> (a) $A = \{1,2,3\}$, $B = \{1,2\}$. Dann $A \cap B = \{1,2\}$ und $A \cup B = \{1,2,3\}$.
>
> (b) $A = \{1\}$, $B = \{1,2\}$. Allgemein gilt $|A \cup B| = |B|$ genau dann, wenn $A \subseteq B$.
>
> (c) Wegen $C \cap D \subseteq C$ ist jedes Element des Schnitts auch in $C$; eine Injektion $C \cap D \to C$ ist die Identität. Also $|C \cap D| \le |C|$. Gleichheit gilt genau dann, wenn $C \cap D = C$, also $C \subseteq D$: Ist $|C \cap D| = |C|$ und $C \cap D \subseteq C$ endlich, so muss $C \cap D = C$ sein.

**Konzepte:** [[Mächtigkeit]], [[Mengenoperation]]

## Was man aus dem Blatt mitnimmt

- Mengennotation ist eine Sprache: „alle $x$ aus $M$ mit Eigenschaft $P$“ — die Grundmenge gehört dazu.
- Gleichheit von Mengen beweist man **immer** über zwei Inklusionen; ein Beispiel oder Bild ist kein Beweis.
- Die Distributivgesetze für $\cap$ und $\cup$ sind dieselben wie für $\land$ und $\lor$.
- $\mathcal{P}(C \cap D) = \mathcal{P}(C) \cap \mathcal{P}(D)$ gilt, weil „Teilmenge von beiden“ dasselbe ist wie „Teilmenge des Schnitts“.

## Verknüpfungen

- Braucht: [[Menge]], [[Mengenoperation]], [[Potenzmenge]], [[Kartesisches Produkt]], [[Mächtigkeit]]
- Nächstes Blatt: [[MafI1 UE02]]
- In Sisyphus: `ws26/MafI1/Uebungen/UE01.pdf`

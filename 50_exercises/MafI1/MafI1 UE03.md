---
title: "MafI1 UE03"
aliases: ["Übungsblatt 03", "MafI1 UE03", "Blatt 3"]
tags: [math/linalg, uebung]
status: draft
source: "MafI1 Übungsblatt 03 (WS26/27)"
sisyphus: "ws26/MafI1/Uebungen/UE03.pdf"
requires: ["[[Äquivalenzrelation]]", "[[Ordnungsrelation]]", "[[Vollständige Induktion]]", "[[Kontraposition]]", "[[Ringschluss]]", "[[Widerspruchsbeweis]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 Übungsblatt 03 (WS26/27). Lösungen sind eigene Rechnungen, keine offizielle Musterlösung.

# Übungsblatt 03 — Relationen, Induktion, Beweistechniken

**Worum es geht.** Das dichteste Blatt der Grundlagenphase: zwei Äquivalenzrelationen, eine Ordnung auf Paaren, drei Induktionsbeweise und vier Beweistechniken. Wer dieses Blatt kann, kann den Beweisbaukasten.

## Aufgabe 1 — Zwei Äquivalenzrelationen

> [!question] Aufgabe 1
> **(a)** Auf Funktionen $f,g \colon X \to Y$ sei $f \simeq g :\iff \forall x \in X : f(x)=g(x)$. Zeige: $\simeq$ ist eine Äquivalenzrelation.
> **(b)** Auf Relationen $R,S \subseteq X \times Y$ sei $R \simeq_r S :\iff \forall x \in X : \{y \mid (x,y)\in R\} = \{y \mid (x,y)\in S\}$. Ist $\simeq_r$ eine Äquivalenzrelation?

> [!example]- Lösung (a)
> - **Reflexiv:** $f(x)=f(x)$ für alle $x$.
> - **Symmetrisch:** Aus $f(x)=g(x)$ folgt $g(x)=f(x)$.
> - **Transitiv:** Aus $f(x)=g(x)$ und $g(x)=h(x)$ folgt $f(x)=h(x)$.
>
> Alle drei Eigenschaften gelten punktweise, weil $=$ auf $Y$ eine Äquivalenzrelation ist.

> [!example]- Lösung (b)
> Ja. Für jedes $x$ ist $R_x := \{y \mid (x,y)\in R\}$ eine Teilmenge von $Y$, und $\simeq_r$ vergleicht diese Teilmengen mit $=$:
> $$R \simeq_r S \iff \forall x \in X : R_x = S_x.$$
> Damit gelten Reflexivität, Symmetrie und Transitivität punktweise wie in (a). Zwei verschiedene Relationen können also äquivalent sein, wenn sie sich nur in der „Beschriftung“ der Paare unterscheiden, nicht in den Zeilen.

**Konzepte:** [[Äquivalenzrelation]], [[Relation]], [[Abbildung]]

## Aufgabe 2 — Produktordnung und lexikographische Ordnung

> [!question] Aufgabe 2
> Sei $R$ eine totale Ordnung auf $A$. Definiere auf $A^2$:
> $$(a,b)E(a',b') :\iff aRa' \land bRb', \qquad (a,b)L(a',b') :\iff aRa' \land (\neg(a'Ra) \lor bRb').$$
> (a) Finde $A,R$ mit $L=E$. (b) Finde $A,R$ mit $L \neq E$. (c) Zeige: $E$ ist partielle Ordnung. (d) Zeige: $E$ ist nicht immer total. (e) Zeige: $L$ ist antisymmetrisch.

> [!example]- Lösung
> **(a)** $A = \{1\}$ mit der einzigen Ordnung. Dann gibt es nur die Paare $(1,1)$ und $(1,1)$; $E$ und $L$ sind beide wahr. (Allgemeiner: $L=E$, wenn $R$ auf $A$ die Gleichheit ist, also $|A|=1$.)
>
> **(b)** $A = \{0,1\}$ mit $0 \le 1$. Für $((0,1),(1,0))$ gilt $0 \le 1$, aber nicht $1 \le 0$. Damit ist $E$ falsch (wegen $1 \le 0$) und $L$ wahr (der erste Disjunkt $\neg(1\le 0)$ greift). Also $L \neq E$.
>
> **(c)** $E$ ist reflexiv ($aRa$, $bRb$), antisymmetrisch (aus $aRa'$ und $a'Ra$ folgt $a=a'$, ebenso für $b$) und transitiv (Verkettung der beiden Koordinaten).
>
> **(d)** $A=\{0,1\}$, $R$ die übliche Ordnung. Die Paare $(0,1)$ und $(1,0)$ sind unvergleichbar: $E$ gilt in keiner Richtung, weil $1 \le 0$ bzw. $0 \le 1$ scheitert.
>
> **(e)** Gelte $L((a,b),(a',b'))$ und $L((a',b'),(a,b))$. Aus den ersten Komponenten folgt $aRa'$ und $a'Ra$, mit Antisymmetrie $a=a'$. Dann ist $\neg(a'Ra)$ falsch, also muss $bRb'$ gelten; symmetrisch $b'Rb$, also $b=b'$. Damit sind die Paare gleich.

**Konzepte:** [[Ordnungsrelation]], [[Relation]], [[Fallunterscheidung]]

## Aufgabe 3 — Drei Induktionsbeweise

> [!question] Aufgabe 3
> (a) Für $n \ge 4$: $n! \ge 2^n$. (b) Ist $f \colon X \to X$ injektiv, so ist $f^k$ injektiv für alle $k \ge 1$. (c) $(A_1 \cap \dots \cap A_n) \cup C = (A_1 \cup C) \cap \dots \cap (A_n \cup C)$.

> [!example]- Lösung (a)
> **IA:** $n=4$: $24 \ge 16$. ✓
>
> **IS:** Gelte $n! \ge 2^n$ für ein $n \ge 4$. Dann
> $$(n+1)! = (n+1)\cdot n! \ge (n+1)\cdot 2^n \ge 2 \cdot 2^n = 2^{n+1},$$
> weil $n+1 \ge 2$. $\square$

> [!example]- Lösung (b)
> **IA:** $k=1$: $f^1 = f$ ist injektiv.
>
> **IS:** Sei $f^k$ injektiv. Dann ist $f^{k+1} = f^k \circ f$ die Verkettung zweier injektiver Abbildungen. Aus $f^{k+1}(x)=f^{k+1}(y)$ folgt $f^k(f(x))=f^k(f(y))$, mit der Injektivität von $f^k$ also $f(x)=f(y)$, mit der von $f$ also $x=y$. $\square$

> [!example]- Lösung (c)
> **IA:** $n=1$: beide Seiten sind $A_1 \cup C$.
>
> **IS:** Nach Induktionsvoraussetzung gilt für $n$ Mengen die Gleichung. Dann
> $$
> (A_1\cap\dots\cap A_n\cap A_{n+1})\cup C
> = \bigl((A_1\cap\dots\cap A_n)\cap A_{n+1}\bigr)\cup C
> = \bigl((A_1\cap\dots\cap A_n)\cup C\bigr)\cap (A_{n+1}\cup C),
> $$
> wobei im letzten Schritt das Distributivgesetz aus Blatt 1 benutzt wurde. Mit der IV ist das
> $$(A_1\cup C)\cap\dots\cap(A_n\cup C)\cap(A_{n+1}\cup C). \;\square$$

**Konzepte:** [[Vollständige Induktion]], [[Komposition]]

## Aufgabe 4 — Vier Beweistechniken

> [!question] Aufgabe 4
> (a) $A \cup B = A \cap B \Rightarrow A=B$ — per Kontraposition und Fallunterscheidung.
> (b) Äquivalent: (i) $f$ injektiv, (ii) $\forall A \subset X: f^{-1}(f(A)) \subset A$, (iii) $\forall x: f^{-1}(\{f(x)\})=\{x\}$ — per Ringschluss.
> (c) Es gibt keine injektive Abbildung $\{1,2,3\} \to \{1,2\}$ — per Widerspruch und Fallunterscheidung.

> [!example]- Lösung (a)
> **Kontraposition:** Zeige $A \neq B \Rightarrow A \cup B \neq A \cap B$.
>
> Sei $A \neq B$. Dann gibt es ein Element in der symmetrischen Differenz. **Fall 1:** Es gibt $x \in A \setminus B$. Dann ist $x \in A \cup B$, aber $x \notin A \cap B$. **Fall 2:** Es gibt $x \in B \setminus A$; dann ebenso. In beiden Fällen unterscheiden sich Vereinigung und Schnitt. $\square$

> [!example]- Lösung (b)
> **Ringschluss** (i) $\Rightarrow$ (ii) $\Rightarrow$ (iii) $\Rightarrow$ (i).
>
> **(i) $\Rightarrow$ (ii):** Sei $y \in f^{-1}(f(A))$. Dann $f(y) \in f(A)$, also $f(y)=f(a)$ für ein $a \in A$. Mit der Injektivität $y=a \in A$.
>
> **(ii) $\Rightarrow$ (iii):** $\{x\} \subset f^{-1}(\{f(x)\})$ gilt immer. Mit (ii) für $A=\{x\}$ folgt $f^{-1}(\{f(x)\}) \subset \{x\}$, zusammen also Gleichheit.
>
> **(iii) $\Rightarrow$ (i):** Sei $f(x)=f(y)$. Dann $y \in f^{-1}(\{f(x)\})=\{x\}$, also $y=x$. $\square$

> [!example]- Lösung (c)
> **Widerspruch.** Angenommen, $f \colon \{1,2,3\} \to \{1,2\}$ wäre injektiv.
>
> **Fall 1:** $f(1)=f(2)$. Dann ist $f$ nicht injektiv — Widerspruch.
> **Fall 2:** $f(1) \neq f(2)$. Weil die Zielmenge nur zwei Elemente hat, ist $\{f(1),f(2)\}=\{1,2\}$. Dann ist $f(3)$ gleich $f(1)$ oder $f(2)$ — wieder ein Widerspruch zur Injektivität.
>
> Also existiert keine solche injektive Abbildung. $\square$

**Konzepte:** [[Kontraposition]], [[Ringschluss]], [[Widerspruchsbeweis]], [[Injektiv]], [[Bild und Urbild]]

## Was man aus dem Blatt mitnimmt

- Äquivalenzrelationen sind oft „Gleichheit nach dem Vergessen von Details“: Funktionen nach ihrem Wert, Relationen nach ihren Zeilen.
- Die lexikographische Ordnung ist der Standardweg, eine totale Ordnung auf Paare zu heben; die Produktordnung ist es nicht.
- Induktion über Mengen braucht das Distributivgesetz als Schritt — der Baukasten ist modular.
- Kontraposition, Ringschluss und Widerspruch sind keine Synonyme: Jede Technik hat eine andere Beweisfigur.

## Verknüpfungen

- Braucht: [[Äquivalenzrelation]], [[Ordnungsrelation]], [[Vollständige Induktion]], [[Kontraposition]], [[Ringschluss]], [[Widerspruchsbeweis]]
- Vorher: [[MafI1 UE02]] · Nächstes: [[MafI1 UE04]]
- In Sisyphus: `ws26/MafI1/Uebungen/UE03.pdf`

---
title: "Äquivalenzklasse"
aliases: ["equivalence class", "Klasse", "Restklasse"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03a"
sisyphus: "ws26/MafI1/Vorlesungen/03a_Relationen.md"
requires: ["[[Äquivalenzrelation]]", "[[Menge]]"]
leads_to: ["[[Äquivalenzrelation zu Quotientenraum]]", "[[Modulare Arithmetik]]", "[[Mächtigkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03a

# Äquivalenzklasse

**In einem Satz.** Die Äquivalenzklasse von $a$ ist die Menge aller Elemente, die zu $a$ äquivalent sind.

## Lesen & Schreiben

- Liest man: „die Klasse von $a$“, geschrieben $[a]$ oder $a/{\sim}$
- Symbole: $[a] = \{x \in A \mid x \sim a\}$, Quotient $A/{\sim} = \{[a] \mid a \in A\}$
- Synonyme: Klasse, Restklasse (bei Kongruenz) · englisch: equivalence class
- Nicht verwechseln mit: [[Äquivalenzrelation]] — die Relation ist das Vergleichskriterium, die Klasse ein Element des Quotienten

## Definition

> [!abstract] Äquivalenzklasse
> Sei $\sim$ eine Äquivalenzrelation auf $A$ und $a \in A$. Dann heißt
> $$[a] := \{x \in A \mid x \sim a\}$$
> die **Äquivalenzklasse von $a$**. Jedes Element einer Klasse heißt **Repräsentant** der Klasse. Die Menge aller Klassen
> $$A/{\sim} := \{[a] \mid a \in A\}$$
> heißt **Quotient** von $A$ nach $\sim$.
>
> Bestandteile:
> - **Repräsentant:** $a$ vertritt die ganze Klasse; die Klasse selbst ist die Menge
> - **Partition:** die Klassen sind nichtleer, paarweise disjunkt und überdecken $A$
> - **Wohldefiniertheit:** eine Festlegung über einen Repräsentanten ist nur dann eine Definition auf $A/{\sim}$, wenn das Ergebnis nicht vom gewählten Repräsentanten abhängt

> [!info] Varianten
> Für Kongruenz modulo $m$ schreibt man $[a]_m$ oder $\bar a$ und nennt die Klassen Restklassen. Der Quotient heißt dann $\mathbb{Z}/m\mathbb{Z}$.

## Bild

Die Äquivalenzrelation sortiert Elemente in **Schachteln**: jedes Element liegt in genau einer, die Schachtel trägt das Etikett eines beliebigen Insassen. Der Repräsentant ist das Etikett, nicht der Inhalt — dieselbe Schachtel kann man mit $1$ oder mit $4$ beschriften, solange $1 \sim 4$. Der Quotient ist die Menge der Schachteln; man hat die Details innerhalb jeder Schachtel vergessen und nur noch die Sortierung behalten.

## Beispiele

> [!example] Restklassen modulo $3$
> Auf $\mathbb{Z}$ sei $a \sim b :\iff 3 \mid (a-b)$. Dann
> $$[0] = \{\dots,-6,-3,0,3,6,\dots\}, \quad [1] = \{\dots,-5,-2,1,4,7,\dots\}, \quad [2] = \{\dots,-4,-1,2,5,8,\dots\}.$$
> Wegen $7 - 1 = 6$ gilt $7 \sim 1$, also $[7] = [1]$. Der Quotient $\mathbb{Z}/{\sim}$ hat genau drei Elemente; ein Repräsentantensystem ist $\{0,1,2\}$.

> [!example] Brüche als Klassen von Paaren
> Auf $M = \{(p,q) \in \mathbb{Z}^2 \mid q \neq 0\}$ sei $(p,q) \sim (p',q') :\iff pq' = p'q$. Die Klasse von $(1,2)$ enthält $(2,4), (3,6), (-1,-2)$ — genau die Darstellungen von $\frac12$. Der Quotient ist $\mathbb{Q}$.

> [!example] Partition aus den Klassen
> Auf $A = \{1,2,3,4,5,6\}$ sei $a \sim b :\iff a \bmod 2 = b \bmod 2$. Dann ist
> $$A/{\sim} = \bigl\{\{1,3,5\},\{2,4,6\}\bigr\},$$
> also eine Partition aus zwei Klassen. $[1] = [3] = [5]$, und $[1] \cap [2] = \emptyset$.

> [!failure] Keine Klassen ohne Äquivalenzrelation
> Für $\le$ auf $\mathbb{Z}$ ist $\{x \mid x \le 2\}$ keine Äquivalenzklasse. Die Mengen $\{x \mid x \le a\}$ überlappen sich, statt zu partitionieren — ohne Symmetrie gibt es keine Schachteln.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Klassen explizit angeben und ihre Anzahl bestimmen, etwa $m$ Klassen bei Kongruenz modulo $m$.
- **Aufgabentyp:** Zeigen, dass $a \sim b \iff [a] = [b]$ gilt — beide Richtungen getrennt.
- **Aufgabentyp:** Eine Verknüpfung auf $A/{\sim}$ definieren und **Wohldefiniertheit** nachweisen: für $a \sim a'$ und $b \sim b'$ muss $[a \circ b] = [a' \circ b']$ gelten.
- **Falle:** Den Repräsentanten für die Klasse halten. $[a]$ ist eine Menge, $a$ ein Element darin; $[a] = [b]$ heißt nicht $a = b$.
- **Falle:** Wohldefiniertheit überspringen. „$f([a]) := a$“ ist keine Abbildung auf $\mathbb{Z}/3$, weil $[1] = [4]$, aber $1 \neq 4$. Bei Brüchen scheitert „$f(p/q) := p+q$“ an $\frac12$ und $\frac24$.
- **Falle:** Zwei Klassen mit nichtleerem Schnitt für möglich halten. Aus $x \in [a] \cap [b]$ folgt $x \sim a$ und $x \sim b$, mit Symmetrie und Transitivität also $[a] = [b]$.
- **Falle:** Die leere Menge als Klasse zulassen. Wegen der Reflexivität ist $a \in [a]$, also ist keine Klasse leer.

## Selbsttest

> [!question]- Warum sind zwei Äquivalenzklassen entweder gleich oder disjunkt?
> Angenommen $x \in [a] \cap [b]$. Dann gilt $x \sim a$ und $x \sim b$, also $a \sim x \sim b$ und damit $a \sim b$. Jedes $y \in [a]$ erfüllt $y \sim a \sim b$, also $y \in [b]$; symmetrisch folgt $[a] = [b]$.

> [!question]- Was heißt Wohldefiniertheit an einem konkreten Beispiel?
> Eine Rechnung $[a] + [b] := [a+b]$ muss für alle Repräsentanten dasselbe Ergebnis liefern. Bei Kongruenz modulo $m$ gilt: aus $a \equiv a'$ und $b \equiv b'$ folgt $a+b \equiv a'+b'$, also ist die Addition wohldefiniert.

> [!question]- Wie viele Klassen hat $\mathbb{Z}$ modulo $12$?
> Genau $12$, nämlich $[0],\dots,[11]$, weil der Rest beim Teilen durch $12$ in $\{0,\dots,11\}$ liegt und jede Klasse genau einen dieser Reste enthält.

## Verknüpfungen

- Braucht: [[Äquivalenzrelation]], [[Menge]]
- Führt zu: [[Äquivalenzrelation zu Quotientenraum]], [[Modulare Arithmetik]], [[Mächtigkeit]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03a_Relationen.md`

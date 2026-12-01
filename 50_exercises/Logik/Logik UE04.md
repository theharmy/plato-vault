---
title: "Logik UE04"
aliases: ["Übungsblatt 4 Logik", "Logik UE04", "Logik Blatt 4"]
tags: [math/discrete, uebung]
status: draft
source: "Logik Übungsblatt 4 (WS26/27)"
sisyphus: "ws26/Logik/Uebungen/UE04.pdf"
requires: ["[[Prädikatenlogische Formel]]", "[[Freie und gebundene Variablen]]", "[[Struktur]]", "[[Struktur]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik Übungsblatt 4 (WS26/27). Lösungen sind eigene Rechnungen, keine offizielle Musterlösung. Die grafischen Aufgaben 4.1 (Bisimulation) und 4.2 (Quiz) sind hier nicht abgedeckt.

# Logik Blatt 4 — Strukturen und Formeln

**Worum es geht.** Den Skopus von Quantoren lesen (welche Variable ist frei, welche gebunden?), eine Struktur aus einer Beschreibung bauen und eine Signatur sinnvoll erweitern.

## Aufgabe 4.3 — Freie und gebundene Variablen

> [!question] Aufgabe 4.3
> Signatur $\mathcal{S} = \{R,T,f,c\}$ mit $R$ dreistellig, $T$ einstellig, $f$ zweistellig, $c$ Konstante.
> $$\varphi_1 = \forall z\bigl(T(f(z,c)) \land \exists x \forall y\, R(x,y,z)\bigr) \land \exists x \exists z\, R(x,c,z),$$
> $$\varphi_2 = \exists x_1\bigl(T(x_1) \land \forall x_2 \exists x_3\, R(x_2,c,f(x_1,x_3))\bigr) \lor \forall x_2\, R(x_1,x_2,x_4).$$
> Bestimme jeweils $\operatorname{frei}(\varphi_i)$, $\operatorname{geb}(\varphi_i)$ und ob die Formel geschlossen ist.

> [!example]- Lösung
> | | $\operatorname{frei}(\varphi_i)$ | $\operatorname{geb}(\varphi_i)$ | geschlossen |
> |---|---|---|---|
> | $\varphi_1$ | $\varnothing$ | $\{x,y,z\}$ | ja |
> | $\varphi_2$ | $\{x_1,x_4\}$ | $\{x_1,x_2,x_3\}$ | nein |
>
> **Zu $\varphi_1$:** Der Skopus von $\forall z$ ist die **ganze** Klammer $T(f(z,c)) \land \exists x\forall y R(x,y,z)$; dort wird $z$ gebunden. Im zweiten Konjunkt binden $\exists x$ und $\exists z$ ihre Variablen. Also ist kein Vorkommen frei.
>
> **Zu $\varphi_2$:** Der Skopus von $\exists x_1$ endet am Ende des ersten Disjunkts. Im zweiten Disjunkt ist $x_1$ deshalb **frei** — dieselbe Variable, andere Vorkommen. $x_4$ kommt nur dort vor und ist frei. $x_2$ wird in beiden Disjunkten gebunden, $x_3$ im ersten. Eine Formel ist geschlossen, wenn **kein** Vorkommen frei ist; bei $\varphi_2$ ist $x_1$ im zweiten Disjunkt frei, also nicht geschlossen.

**Konzepte:** [[Freie und gebundene Variablen]], [[Prädikatenlogische Formel]]

## Aufgabe 4.4 (a) — Struktur der Übungsgruppenverteilung

> [!question] Aufgabe 4.4 (a)
> Grundmenge: Gruppen $g_1,g_2,g_3$, Tutorinnen Nina, Mirko, Studierende Felix, David, Julia. Relationen $U$ (Gruppen), $S$ (Studierende), $T$ (Tutor\*innen), $P$ (Präferenzen). $f$ ordnet jeder Gruppe ihren Tutor zu, $g$ jedem Studierenden seine Gruppe; außerhalb davon Identität.
> Gib die Struktur $\mathcal{A}$ an.

> [!example]- Lösung
> $$
> A = \{g_1,g_2,g_3,\text{Nina},\text{Mirko},\text{Felix},\text{David},\text{Julia}\}.
> $$
> $$
> U^{\mathcal{A}} = \{g_1,g_2,g_3\}, \qquad
> S^{\mathcal{A}} = \{\text{Felix},\text{David},\text{Julia}\}, \qquad
> T^{\mathcal{A}} = \{\text{Nina},\text{Mirko}\}.
> $$
> Präferenzen:
> $$
> P^{\mathcal{A}} = \{(\text{Felix},g_1),(\text{Felix},g_3),(\text{David},g_2),(\text{Julia},g_2),(\text{Julia},g_3)\}.
> $$
> Tutorenzuordnung:
> $$
> f^{\mathcal{A}}(g_1) = \text{Nina},\quad f^{\mathcal{A}}(g_3) = \text{Nina},\quad f^{\mathcal{A}}(g_2) = \text{Mirko},
> $$
> und $f^{\mathcal{A}}(a) = a$ für alle übrigen $a \in A$.
>
> Gruppenzuordnung:
> $$
> g^{\mathcal{A}}(\text{David}) = g_2,\quad g^{\mathcal{A}}(\text{Felix}) = g_3,\quad g^{\mathcal{A}}(\text{Julia}) = g_3,
> $$
> und $g^{\mathcal{A}}(a) = a$ für alle übrigen $a \in A$.
>
> **Wichtig:** $g_1,g_2,g_3$ sind **Elemente** der Grundmenge, nicht das Funktionssymbol $g$. Deshalb steht $g^{\mathcal{A}}(\text{Felix}) = g_3$, nicht $g(g_3)$.

**Konzepte:** [[Struktur]], [[Struktur]], [[Relation]]

## Aufgabe 4.4 (c) — Cliquen modellieren

> [!question] Aufgabe 4.4 (c)
> Wie kann die Signatur $\{U,S,T,P,f,g\}$ erweitert werden, damit Studierende Cliquen angeben können — andere Studierende, mit denen sie in dieselbe Gruppe wollen?

> [!example]- Lösung
> Eine binäre Relation $Q$ („möchte mit … zusammen“) auf der Grundmenge. Die Struktur wird um
> $$
> Q^{\mathcal{A}} \subseteq A \times A, \qquad
> Q^{\mathcal{A}} = \{(s,s') \mid s \text{ möchte mit } s' \text{ in eine Gruppe}\}
> $$
> erweitert. Sinnvolle Axiome:
> - $\forall x \forall y\,(Q(x,y) \to Q(y,x))$ — Symmetrie („zusammen“ ist keine Einbahnstraße),
> - $\forall x\, \neg Q(x,x)$ — niemand ist seine eigene Clique,
> - $\forall x \forall y\,(Q(x,y) \to (S(x) \land S(y)))$ — nur Studierende.
>
> Alternativ eine Funktion $h \colon S \to \mathcal{P}(S)$ (Clique als Menge). Eine Relation ist hier einfacher, weil die Prädikatenlogik keine Mengen über Studenten als Objekte braucht.

**Konzepte:** [[Struktur]], [[Relation]], [[Prädikatenlogische Formel]]

## Was man aus dem Blatt mitnimmt

- Skopus ist alles: Ohne Klammern entscheidet die Konvention, und eine Variable kann an einer Stelle frei und an einer anderen gebunden sein.
- „Geschlossen“ heißt **kein** freies Vorkommen — nicht „keine Variablen“.
- Eine Struktur ist eine Interpretation der Signatur: Grundmenge plus eine Menge pro Relationssymbol, eine Funktion pro Funktionssymbol, ein Element pro Konstante.
- Beim Erweitern einer Signatur zählt, was man ausdrücken will; die Axiome kommen danach.

## Verknüpfungen

- Braucht: [[Prädikatenlogische Formel]], [[Freie und gebundene Variablen]], [[Struktur]]
- Vorher: [[Logik UE03]] · LaTeX: [[LaTeX für Logik-Abgaben]]
- In Sisyphus: `ws26/Logik/Uebungen/UE04.pdf`

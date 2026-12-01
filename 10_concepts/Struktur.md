---
title: "Struktur"
aliases: ["structure", "Strukturen", "Grundmenge", "Universum"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. C.1 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_C1_Grundlagen-der-Praedikatenlogik.pdf"
requires: ["[[Relation]]", "[[Abbildung]]", "[[Kartesisches Produkt]]"]
leads_to: ["[[Prädikatenlogische Formel]]", "[[Term]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. C.1 (WS26/27)

# Struktur

**In einem Satz.** Eine Struktur legt fest, welche Objekte es gibt und wie Prädikate und Funktionen auf ihnen interpretiert werden.

## Lesen & Schreiben

- Liest man: „$\mathcal{A} = (U, R_1,\dots,R_k, f_1,\dots,f_m, c_1,\dots,c_p)$“ als „Universum $U$ mit diesen Relationen, Funktionen und Konstanten“.
- Symbole: $U$ oder $A$ für die Grundmenge; $R^{\mathcal{A}}$ für die konkrete Relation zum Symbol $R$; das Superskript wird meist weggelassen.
- Eine **Signatur** $S$ listet die Symbole mit ihrer Stelligkeit; $\mathcal{A}$ ist passend zu $S$, wenn $S \subseteq S(\mathcal{A})$.
- Synonyme: Universum (für $U$) · englisch: structure, universe
- Nicht verwechseln mit: [[Prädikatenlogische Formel]] — die Formel beschreibt, die Struktur ist das, worüber sie spricht.

## Definition

> [!abstract] Struktur
> Eine Struktur $\mathcal{A}$ besteht aus
>
> - einer nicht-leeren Grundmenge $U$,
> - Relationen $R_1,\dots,R_k$ über $U$,
> - Funktionen $f_1,\dots,f_m$ über $U$,
> - Konstanten $c_1,\dots,c_p$ aus $U$.
>
> Geschrieben wird $\mathcal{A} = (U, R_1,\dots,R_k, f_1,\dots,f_m, c_1,\dots,c_p)$. Betrachtet werden nur Strukturen mit nicht-leerer Grundmenge und endlich vielen Relationen und Funktionen; $k=0$, $m=0$ oder $p=0$ ist erlaubt.
>
> Bestandteile:
> - **Universum** $U$: die Objekte, über die quantifiziert wird.
> - **Relationen** $R_i \subseteq U^{n_i}$: die Bedeutung der Prädikatssymbole.
> - **Funktionen** $f_i \colon U^{n_i} \to U$: die Bedeutung der Funktionssymbole; Konstanten sind 0-stellige Funktionen.
> - **Signatur** $S(\mathcal{A})$: die Symbole dazu, jeweils mit Stelligkeit.

> [!info] Varianten
> Die Vorlesung schreibt die Struktur als Tupel. Gleichwertig ist die kompakte Form $\mathcal{A} = (U, I)$ mit einer Interpretationsfunktion $I$, die jedem Symbol seine konkrete Relation, Funktion oder Konstante zuordnet (Ergänzung).

> [!abstract] Auswertung in einer Struktur
> Eine Interpretation $I = (\mathcal{A}, \beta)$ besteht aus einer Struktur und einer partiellen Belegung $\beta \colon PV \rightharpoonup U$; passend für $\varphi$ ist sie, wenn $\mathcal{A}$ zur Signatur passt und $\beta$ auf allen freien Variablen von $\varphi$ definiert ist.
>
> - Termwerte: $\llbracket x \rrbracket_I = \beta(x)$, $\llbracket c \rrbracket_I = c^{\mathcal{A}}$, $\llbracket f(t_1,\dots,t_k) \rrbracket_I = f^{\mathcal{A}}(\llbracket t_1 \rrbracket_I,\dots,\llbracket t_k \rrbracket_I)$.
> - Erfüllung: $I \models R(t_1,\dots,t_k)$ genau dann, wenn $(\llbracket t_1 \rrbracket_I,\dots,\llbracket t_k \rrbracket_I) \in R^{\mathcal{A}}$; $\neg, \wedge, \vee$ wie in der Aussagenlogik.
> - Quantoren: $I \models \exists x\, \psi$ genau dann, wenn ein $a \in U$ mit $I[x/a] \models \psi$ existiert; $I \models \forall x\, \psi$ genau dann, wenn dies für alle $a \in U$ gilt.
>
> Für geschlossene $\varphi$ hängt der Wahrheitswert nicht von $\beta$ ab; man schreibt dann $\mathcal{A} \models \varphi$.

## Bild

Eine Struktur ist ein Spielbrett mit Figuren und Regeln: $U$ sagt, welche Positionen es gibt, die Relationen, welche Figuren zueinander in Beziehung stehen, die Funktionen, wohin eine Figur zieht. Die Formel ist die Frage an das Brett. Dasselbe Symbol $R$ bedeutet auf verschiedenen Brettern Verschiedenes — erst die Struktur gibt ihm Inhalt.

## Beispiele

> [!example] Schloss Dreadsbury
> $\mathcal{A} = (U, D, K, H, R, a, b, c)$ mit $U = \{\text{Agatha},\text{Ben},\text{Chris},\text{Diana}\}$, $a = \text{Agatha}$, $b = \text{Ben}$, $c = \text{Chris}$ und $D = \{\text{Agatha},\text{Ben},\text{Chris}\}$. Die Formel $\forall x \forall y\, (K(x,y) \Rightarrow H(x,y))$ gilt in $\mathcal{A}$, weil jedes Mordpaar auch in $H$ liegt.

> [!example] Gerichteter Graph
> $G = (V, E)$ mit $V = \{1,2,3,4\}$ und $E = \{(1,2),(1,3),(3,2),(2,4),(4,3)\}$ ist eine Struktur mit 2-stelliger Relation. $\forall x \exists y\, E(x,y)$ gilt: Jeder Knoten hat eine ausgehende Kante. $\forall x \forall y\, (E(x,y) \Leftrightarrow E(y,x))$ gilt nicht, weil $E$ nicht symmetrisch ist.

> [!example] Arithmetik
> $\mathcal{N} = (\mathbb{N}, <, +, \times, 0, 1)$ hat je zwei Relationen und Funktionen sowie zwei Konstanten. $\forall x \exists y \exists z\, (x < y \wedge z \times z = y)$ gilt: Zu jeder Zahl gibt es eine größere Quadratzahl.

> [!failure] Keine Struktur
> $(U, R)$ mit $U = \emptyset$ ist keine Struktur, weil die Grundmenge nicht leer sein darf. Ebenso scheitert $(U, R)$ mit 2-stelligem Symbol $R$, wenn $R$ als Menge von Tripeln interpretiert wird: Die Stelligkeit muss zur Signatur passen.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Formel in einer gegebenen Struktur auswerten — Variablen mit Elementen belegen und Quantoren von innen nach außen prüfen.
- **Falle:** Relation, Funktion und Konstante verwechseln. $E \subseteq U^2$ ist eine Relation, $+ \colon U^2 \to U$ eine Funktion, $0$ eine Konstante; jede Sorte hat ihre eigene Stelligkeit.
- **Falle:** Signatur und Struktur gleichsetzen. Die Signatur ist Syntax (Symbole mit Stelligkeit), die Struktur ist Semantik (konkrete Mengen und Abbildungen).
- **Falle:** Belegung für gebundene Variablen verlangen. $\beta$ muss nur auf den freien Variablen definiert sein; gebundene übernimmt der Quantor.
- **Falle:** Superskript vergessen. $R$ ist das Symbol der Signatur, $R^{\mathcal{A}}$ die konkrete Relation; beide tragen denselben Namen, aber nur die zweite hat Elemente.

## Selbsttest

> [!question]- Warum darf das Universum nicht leer sein?
> Sonst wäre $\forall x\, \varphi$ leer wahr und $\exists x\, \varphi$ leer falsch; die üblichen Äquivalenzen würden scheitern. Die Vorlesung schließt den Fall per Definition aus.

> [!question]- Hängt $\mathcal{A} \models \forall x \exists y\, E(x,y)$ von einer Belegung ab?
> Nein. Die Formel ist geschlossen; der Wahrheitswert wird allein durch $\mathcal{A}$ festgelegt.

> [!question]- Ist $(\mathbb{N}, +, 0)$ passend zur Signatur $\{+, 0, <\}$?
> Nein. Für „passend“ muss die Signatur in der Signatur der Struktur enthalten sein; $<$ fehlt. Zusätzliche Symbole in der Struktur sind dagegen unproblematisch.

## Verknüpfungen

- Braucht: [[Relation]], [[Abbildung]], [[Kartesisches Produkt]]
- Führt zu: [[Prädikatenlogische Formel]], [[Term]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_C1_Grundlagen-der-Praedikatenlogik.pdf`

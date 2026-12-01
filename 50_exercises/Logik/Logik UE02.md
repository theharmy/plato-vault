---
title: "Logik UE02"
aliases: ["Übungsblatt 2 Logik", "Logik UE02", "Logik Blatt 2"]
tags: [math/discrete, uebung]
status: draft
source: "Logik Übungsblatt 2 (WS26/27)"
sisyphus: "ws26/Logik/Uebungen/UE02.pdf"
requires: ["[[Resolution]]", "[[Erfüllbarkeit]]", "[[Tautologie]]", "[[Folgerung]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik Übungsblatt 2 (WS26/27). Lösungen sind eigene Rechnungen, keine offizielle Musterlösung.

# Logik Blatt 2 — Modellieren, Resolution, Modelle

**Worum es geht.** Eine Alltagssituation in Aussagenlogik übersetzen, mit Resolution eine Folgerung nachweisen, Formeln in die drei Erfüllbarkeitsklassen einsortieren und den Modellbegriff benutzen. Die Iltis-Aufgabe 2.1 ist ausgelassen.

## Aufgabe 2.2 — Der Router

> [!question] Aufgabe 2.2
> (1) Wenn die Kabel nicht richtig eingesteckt oder die Benutzerdaten nicht korrekt sind, kann die Internetverbindung nicht hergestellt werden.
> (2) Wenn die Verbindung nicht hergestellt werden kann, leuchtet die DSL-LED nicht oder der Router ist defekt.
> (3) Nur wenn die Benutzerdaten korrekt sind, ist der Router defekt.
> **(a)** Modelliere mit $B,D,I,K,L$ und erkläre die Variablen.
> **(b)** Zeige per Resolution: Aus den Zusammenhängen folgt „Benutzerdaten korrekt oder DSL-LED leuchtet nicht“.

> [!example]- Lösung (a)
> Bedeutung der Variablen:
> - $K$: „Die Kabel sind richtig eingesteckt.“
> - $B$: „Die Benutzerdaten sind korrekt eingegeben.“
> - $I$: „Die Internetverbindung kann hergestellt werden.“
> - $L$: „Die DSL-LED leuchtet.“
> - $D$: „Der Router ist defekt.“
>
> Formeln:
> $$
> \Phi_1 = (\neg K \lor \neg B) \to \neg I, \qquad
> \Phi_2 = \neg I \to (\neg L \lor D), \qquad
> \Phi_3 = D \to B.
> $$
> Die Gesamtsituation ist $\Phi = \Phi_1 \land \Phi_2 \land \Phi_3$.
>
> **Achtung bei (3):** „Nur wenn $B$, dann $D$“ heißt $D \to B$, nicht $B \to D$.

> [!example]- Lösung (b)
> Zu zeigen: $\Phi \models B \lor \neg L$. Widerlege $\Phi \land \neg(B \lor \neg L)$, also $\Phi \land \neg B \land L$.
>
> Klauseln:
> $$(K \lor \neg I),\quad (B \lor \neg I),\quad (I \lor \neg L \lor D),\quad (\neg D \lor B),\quad (\neg B),\quad (L).$$
>
> Resolution:
> 1. $(B \lor \neg I)$ und $(\neg B)$ $\rightsquigarrow$ $(\neg I)$
> 2. $(\neg I)$ und $(I \lor \neg L \lor D)$ $\rightsquigarrow$ $(\neg L \lor D)$
> 3. $(\neg L \lor D)$ und $(L)$ $\rightsquigarrow$ $(D)$
> 4. $(D)$ und $(\neg D \lor B)$ $\rightsquigarrow$ $(B)$
> 5. $(B)$ und $(\neg B)$ $\rightsquigarrow$ $\square$
>
> Die leere Klausel ist abgeleitet, also ist die Negation unerfüllbar und die Folgerung gilt. $\square$

**Konzepte:** [[Resolution]], [[Implikation]], [[Folgerung]]

## Aufgabe 2.3 — Drei Klassen und Modellbeziehung

> [!question] Aufgabe 2.3
> **(a)** Klassifiziere:
> (i) $\varphi_1 = (\neg A \to (B \land \neg B)) \land (\neg A \leftrightarrow B) \land (\neg A \land B)$,
> (ii) $\varphi_2 = (A \land (B \to C)) \to (A \leftrightarrow (\neg C \leftrightarrow B))$.
> **(b)** Für $\Phi = \{\varphi \leftrightarrow \chi,\ \chi \lor \psi\}$ zeige $\Phi \models \varphi \lor \psi$ über Modelle.

> [!example]- Lösung (a)(i)
> $\neg A \to (B \land \neg B) \equiv A \lor \bot \equiv A$. Der erste Konjunkt ist also $A$, der dritte enthält $\neg A$. Damit ist $\varphi_1$ **unerfüllbar**: $A$ und $\neg A$ zugleich.

> [!example]- Lösung (a)(ii)
> **Erfüllbar, aber nicht allgemeingültig.** Gegenbeispiel: $A = B = C = w$. Dann ist $B \to C$ wahr, also der Vordersatz wahr; aber $\neg C \leftrightarrow B$ ist $f \leftrightarrow w$, also falsch, und damit $A \leftrightarrow (\dots)$ falsch. Die Implikation wird falsch. Für $A = f$ ist die Implikation dagegen wahr — also nicht unerfüllbar.

> [!example]- Lösung (b)
> Sei $\alpha$ ein Modell von $\Phi$. Falls $\alpha(\psi)=w$, ist $\alpha(\varphi \lor \psi)=w$. Sonst ist $\alpha(\psi)=f$; aus $\chi \lor \psi$ folgt dann $\alpha(\chi)=w$. Aus $\varphi \leftrightarrow \chi$ folgt $\alpha(\varphi)=w$. Also ist $\alpha(\varphi \lor \psi)=w$ in jedem Fall. $\square$

**Konzepte:** [[Erfüllbarkeit]], [[Tautologie]], [[Folgerung]], [[Wahrheitstabelle]]

## Aufgabe 2.4 — Zwei Quizfragen

> [!question] Aufgabe 2.4
> (a) Eine Horn-Formel ohne positive Einheitsklausel ist erfüllbar.
> (b) Sind alle $\varphi \in \Phi$ erfüllbar, so ist auch $\Phi$ erfüllbar.

> [!example]- Lösung
> **(a) Wahr.** Setze alle Variablen auf $f$. Jede Klausel mit einem positiven Literal enthält dann ein negatives Literal, das wahr ist; Klauseln ohne positives Literal bestehen nur aus negativen Literalen und sind ebenfalls wahr.
>
> **(b) Falsch.** $\Phi = \{A, \neg A\}$. Beide Formeln sind einzeln erfüllbar, aber $\Phi$ hat kein Modell.

**Konzepte:** [[Hornformel]], [[Erfüllbarkeit]], [[Erfüllbarkeit]]

## Was man aus dem Blatt mitnimmt

- „Nur wenn“ ist die häufigste Übersetzungsfalle: „nur wenn $B$, dann $D$“ ist $D \to B$.
- Resolution beweist Folgerungen indirekt: Negation der Behauptung, KNF, leere Klausel.
- Die drei Klassen sind erschöpfend, aber nicht exklusiv: „erfüllbar“ umfasst auch die Tautologien.
- Erfüllbarkeit ist **nicht** additiv: einzeln erfüllbar heißt nicht gemeinsam erfüllbar.

## Verknüpfungen

- Braucht: [[Resolution]], [[Erfüllbarkeit]], [[Tautologie]], [[Folgerung]]
- Vorher: [[Logik UE01]]
- In Sisyphus: `ws26/Logik/Uebungen/UE02.pdf`

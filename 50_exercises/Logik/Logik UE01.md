---
title: "Logik UE01"
aliases: ["Übungsblatt 1 Logik", "Logik UE01", "Logik Blatt 1"]
tags: [math/discrete, uebung]
status: draft
source: "Logik Übungsblatt 1 (WS26/27)"
sisyphus: "ws26/Logik/Uebungen/UE01.pdf"
requires: ["[[Normalform]]", "[[Äquivalenz von Formeln]]", "[[Erfüllbarkeit]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik Übungsblatt 1 (WS26/27). Lösungen sind eigene Rechnungen, keine offizielle Musterlösung.

# Logik Blatt 1 — KNF und Sudoku

**Worum es geht.** Eine Formel regelweise in KNF bringen, eine Äquivalenz beweisen und ein echtes Problem (Sudoku) aussagenlogisch modellieren. Die Iltis-Aufgaben 1.1 und die LaTeX-Zusatzaufgabe sind hier ausgelassen.

## Aufgabe 1.2 — Äquivalenzen und Normalformen

> [!question] Aufgabe 1.2
> **(a)** $\varphi = \neg\bigl((A \to C) \to (\neg C \land (B \lor D))\bigr)$.
> (i) Forme schrittweise in KNF um, mit Regel zu jedem Schritt.
> (ii) Gilt $\varphi \equiv \top$ oder $\varphi \equiv \bot$?
> **(b)** Zeige
> $$(\varphi_1 \land \varphi_2) \to (\psi_1 \land \psi_2) \equiv \bigl(\varphi_1 \to (\varphi_2 \to \psi_1)\bigr) \land \bigl(\varphi_1 \to (\varphi_2 \to \psi_2)\bigr).$$

> [!example]- Lösung (a)(i)
> $$
> \begin{aligned}
> \varphi
> &= \neg\bigl((A \to C) \to (\neg C \land (B \lor D))\bigr)\\
> &\equiv \neg\bigl((\neg A \lor C) \to (\neg C \land (B \lor D))\bigr) && \text{Implikation auflösen}\\
> &\equiv \neg\bigl(\neg(\neg A \lor C) \lor (\neg C \land (B \lor D))\bigr) && \text{Implikation auflösen}\\
> &\equiv \neg\bigl((A \land \neg C) \lor (\neg C \land (B \lor D))\bigr) && \text{De Morgan}\\
> &\equiv \neg\bigl(\neg C \land (A \lor B \lor D)\bigr) && \text{Distributivität}\\
> &\equiv C \lor \neg(A \lor B \lor D) && \text{De Morgan}\\
> &\equiv C \lor (\neg A \land \neg B \land \neg D) && \text{De Morgan}\\
> &\equiv (C \lor \neg A) \land (C \lor \neg B) \land (C \lor \neg D) && \text{Distributivität}.
> \end{aligned}
> $$
> Das ist eine KNF: drei Klauseln, jede mit höchstens einem positiven Literal.

> [!example]- Lösung (a)(ii)
> Weder noch. **Erfüllbar:** $C = w$ macht alle drei Klauseln wahr. **Falsifizierbar:** $C = f$, $A = w$, $B = D = f$ macht $\neg A \land \neg B \land \neg D$ falsch und $C$ falsch.

> [!example]- Lösung (b)
> $$
> \begin{aligned}
> (\varphi_1 \land \varphi_2) \to (\psi_1 \land \psi_2)
> &\equiv \neg(\varphi_1 \land \varphi_2) \lor (\psi_1 \land \psi_2) && \text{Implikation}\\
> &\equiv \neg\varphi_1 \lor \neg\varphi_2 \lor (\psi_1 \land \psi_2) && \text{De Morgan}\\
> &\equiv (\neg\varphi_1 \lor \neg\varphi_2 \lor \psi_1) \land (\neg\varphi_1 \lor \neg\varphi_2 \lor \psi_2) && \text{Distributivität}\\
> &\equiv \bigl(\varphi_1 \to (\varphi_2 \to \psi_1)\bigr) \land \bigl(\varphi_1 \to (\varphi_2 \to \psi_2)\bigr) && \text{Implikation rückwärts}.
> \end{aligned}
> $$

**Konzepte:** [[Normalform]], [[Äquivalenz von Formeln]], [[Implikation]]

## Aufgabe 1.3 — Sudoku als Erfüllbarkeitsproblem

> [!question] Aufgabe 1.3
> Variablen $X_{z,s,w}$ für $z,s,w \in P=\{1,\dots,9\}$: „Feld $(z,s)$ hat Wert $w$“.
> Modelliere: (a) $\varphi_1$ jedes Feld mindestens ein Wert, $\varphi_2$–$\varphi_4$ jeder Wert höchstens einmal pro Zeile/Spalte/Block. (b) $\psi_{2,3}$ für die Vorgaben im Block $B_{2,3}$. (c) $\varphi_5$ für beliebige Vorgaben $V$. (d) Zusammenhang zwischen Modellen und Lösungen.

> [!example]- Lösung (a)
> Mit $P=\{1,\dots,9\}$ und $B_{i,j} = P_i \times P_j$:
> $$
> \varphi_1 = \bigwedge_{z,s \in P} \bigvee_{w \in P} X_{z,s,w},
> $$
> $$
> \varphi_2 = \bigwedge_{z,w \in P}\ \bigwedge_{\substack{s,s' \in P\\ s<s'}} \neg(X_{z,s,w} \land X_{z,s',w}),
> $$
> $$
> \varphi_3 = \bigwedge_{s,w \in P}\ \bigwedge_{\substack{z,z' \in P\\ z<z'}} \neg(X_{z,s,w} \land X_{z',s,w}),
> $$
> $$
> \varphi_4 = \bigwedge_{i,j \in \{1,2,3\}}\ \bigwedge_{w \in P}\ \bigwedge_{\substack{(z,s),(z',s') \in B_{i,j}\\ (z,s)<(z',s')}} \neg(X_{z,s,w} \land X_{z',s',w}).
> $$
> „Höchstens einmal“ wird als Verbot jedes Paars formuliert; „mindestens einmal“ als große Disjunktion.

> [!example]- Lösung (b)
> Für jede Vorgabe „Feld $(z,s)$ im Block $B_{2,3}$ enthält $w$“ setze das Literal $X_{z,s,w}$ als Konjunkt:
> $$
> \psi_{2,3} = \bigwedge_{(z,s,w) \in V_{2,3}} X_{z,s,w}.
> $$
> Beispiel: Steht in Feld $(4,9)$ die $7$, so ist $X_{4,9,7}$ ein Konjunkt. Die konkrete Liste hängt von den Vorgaben des abgebildeten Rätsels ab; das Muster ist entscheidend.

> [!example]- Lösung (c)
> $$
> \varphi_5 = \bigwedge_{(z,s,w) \in V} X_{z,s,w}.
> $$
> Jede Vorgabe ist eine Einheitsklausel. Zusammen mit $\varphi_1$–$\varphi_4$ erzwingt sie genau die Belegungen, die das Rätsel fortsetzen.

> [!example]- Lösung (d)
> Eine Belegung $\alpha$ erfüllt $\varphi = \varphi_1 \land \dots \land \varphi_5$ genau dann, wenn die Zuordnung „Feld $(z,s)$ bekommt den Wert $w$, für den $\alpha(X_{z,s,w})=1$“ ein vollständiges, regelkonformes Sudoku ist, das alle Vorgaben aus $V$ respektiert. $\varphi_1$ sichert die Vollständigkeit, $\varphi_2$–$\varphi_4$ die Sudoku-Regeln, $\varphi_5$ die Vorgaben. Die Lösung des Rätsels entspricht also eins zu eins einem Modell von $\varphi$.

**Konzepte:** [[Erfüllbarkeit]], [[Normalform]], [[Junktor]]

## Was man aus dem Blatt mitnimmt

- KNF-Umformung ist Handwerk: jede Zeile braucht eine Regel, sonst ist die Punktevergabe vorbei.
- „Weder $\top$ noch $\bot$“ zeigt man mit zwei Belegungen, nicht mit einer.
- Modellierung ist Übersetzungsarbeit: erst die Variablen bedeuten festlegen, dann „mindestens einmal“ ($\bigvee$) und „höchstens einmal“ ($\bigwedge \neg(\cdot\land\cdot)$) trennen.
- Sudoku ist das Musterbeispiel für NP-vollständige Erfüllbarkeit — die Formel ist polynomial groß, das Lösen nicht.

## Verknüpfungen

- Braucht: [[Normalform]], [[Äquivalenz von Formeln]], [[Erfüllbarkeit]]
- Nächstes: [[Logik UE02]]
- In Sisyphus: `ws26/Logik/Uebungen/UE01.pdf`

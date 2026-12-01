---
title: "Logik UE03"
aliases: ["Übungsblatt 3 Logik", "Logik UE03", "Logik Blatt 3"]
tags: [math/discrete, uebung]
status: draft
source: "Logik Übungsblatt 3 (WS26/27)"
sisyphus: "ws26/Logik/Uebungen/UE03.pdf"
requires: ["[[Tableaukalkül]]", "[[Modallogisches Tableau]]", "[[Kripkestruktur]]", "[[Erfüllbarkeit]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik Übungsblatt 3 (WS26/27). Lösungen sind eigene Rechnungen, keine offizielle Musterlösung. Tableaus sind hier als Textbaum notiert; in der Abgabe müssen sie gezeichnet werden.

# Logik Blatt 3 — Tableaukalkül

**Worum es geht.** Zwei Tableaus, eines aussagenlogisch, eines modallogisch. Die Punkte liegen nicht im Ergebnis, sondern im sauberen Verfahren: unmarkierte Knoten nah an der Wurzel, bei $\land$ links vor rechts, widersprüchliche Pfade sofort schließen.

## Aufgabe 3.3 (a) — Aussagenlogisches Tableau

> [!question] Aufgabe 3.3 (a)
> $$ \varphi = \Bigl((A \land B) \lor \bigl(((C \lor A) \lor ((B \lor A) \land \neg C)) \land \neg B\bigr)\Bigr) \land \neg A. $$
> Ist $\varphi$ erfüllbar? Erstelle ein saturiertes Tableau und lies gegebenenfalls ein Modell ab.

> [!example]- Lösung
> **Struktur der Formel.** Die Wurzel ist eine Konjunktion: $\varphi_1 = (A\land B) \lor (\dots)$ und $\neg A$.
>
> **Tableau (Textform).**
> ```
> φ
> ├─ (A∧B) ∨ ( ((C∨A) ∨ ((B∨A)∧¬C)) ∧ ¬B )
> │  ├─ A∧B
> │  │  ├─ A        ✗  (¬A auf dem Pfad)
> │  │  └─ B        ✗  (Pfad schon durch A geschlossen)
> │  └─ ((C∨A) ∨ ((B∨A)∧¬C)) ∧ ¬B
> │     ├─ ¬B
> │     ├─ (C∨A) ∨ ((B∨A)∧¬C)
> │     │  ├─ C∨A
> │     │  │  ├─ C   ○ offen
> │     │  │  └─ A   ✗
> │     │  └─ (B∨A)∧¬C
> │     │     ├─ ¬C
> │     │     ├─ B∨A
> │     │     │  ├─ B  ✗
> │     │     │  └─ A  ✗
> │     └─ ¬A
> ```
>
> **Ergebnis.** Genau ein offener Pfad: $\neg A, \neg B, C$. Also ist $\varphi$ **erfüllbar**, und ein Modell ist
> $$A = f,\quad B = f,\quad C = w.$$
> Probe: $(A\land B)=f$; $(C\lor A)=w$; damit ist die innere Disjunktion $w$, $\land\neg B$ bleibt $w$, und $\land\neg A$ bleibt $w$.

**Konzepte:** [[Tableaukalkül]], [[Erfüllbarkeit]], [[Normalform]]

## Aufgabe 3.3 (b) — Modallogisches Tableau

> [!question] Aufgabe 3.3 (b)
> $$ \psi = \bigl(\Diamond(A \land \neg C) \land (\Box C \lor \Box\neg A)\bigr) \lor \bigl(\Box(B \lor (\Box\neg A \land \Diamond\Box\neg C)) \land \Diamond\neg B\bigr). $$
> Ist $\psi$ erfüllbar? Erstelle ein saturiertes Tableau und lies gegebenenfalls ein Modell ab.

> [!example]- Lösung
> **Linker Disjunkt ist unerfüllbar.** $\Diamond(A\land\neg C)$ verlangt eine erreichbare Welt mit $A$ wahr und $C$ falsch. $\Box C$ verlangt $C$ wahr in **allen** erreichbaren Welten; $\Box\neg A$ verlangt $A$ falsch in allen. Beide kollidieren mit der $\Diamond$-Anforderung. Der linke Zweig schließt also.
>
> **Rechter Disjunkt ist erfüllbar.** Wähle eine Kette von Welten:
> $$ r \longrightarrow w_1 \longrightarrow w_2 \longrightarrow w_3. $$
> Belegung:
> - $B$ falsch in $w_1$ (für $\Diamond\neg B$ an $r$),
> - $A$ falsch in $w_2$ (für $\Box\neg A$ an $w_1$),
> - $C$ falsch in $w_3$ (für $\Box\neg C$ an $w_2$).
>
> Prüfen:
> - An $r$: $\Diamond\neg B$ gilt über $w_1$.
> - An $r$: $\Box(B \lor (\Box\neg A \land \Diamond\Box\neg C))$ gilt, weil die einzige erreichbare Welt $w_1$ ist und dort $B$ falsch, aber $\Box\neg A$ (alle Nachfolger $w_2$ haben $A=f$) und $\Diamond\Box\neg C$ (Nachfolger $w_2$ hat $\Box\neg C$ über $w_3$) gelten.
>
> Also ist $\psi$ **erfüllbar**. Das Tableau hat genau einen offenen Zweig; das Modell ist die Kette oben.

**Konzepte:** [[Modallogisches Tableau]], [[Kripkestruktur]], [[Modaloperator]], [[Erfüllbarkeit]]

## Was man aus dem Blatt mitnimmt

- Das Tableau ist ein **Beweis** der Erfüllbarkeit oder Unerfüllbarkeit — nicht eine Skizze. Jeder Schritt braucht die Regel und den Pfad.
- Ein offener Pfad ist ein Modell: Literale, die auf ihm stehen, legen die Belegung fest.
- Bei Modalität kommen Welten und Kanten dazu; die $\Box$-Regel gilt für **alle** bisher bekannten Nachfolger, die $\Diamond$-Regel erzeugt einen **neuen**.
- Zeichnen ist Pflicht: In der Abgabe zählt die Grafik, nicht der Text.

## Verknüpfungen

- Braucht: [[Tableaukalkül]], [[Modallogisches Tableau]], [[Kripkestruktur]], [[Erfüllbarkeit]]
- Vorher: [[Logik UE02]] · Nächstes: [[Logik UE04]]
- In Sisyphus: `ws26/Logik/Uebungen/UE03.pdf`

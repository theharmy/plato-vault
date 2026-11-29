---
title: "Starke Induktion"
aliases: ["strong induction", "vollständige Induktion mit starker Voraussetzung"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03b / DAP1"
sisyphus: "ws26/MafI1/Vorlesungen/03b_Beweise.md"
requires: ["[[Vollständige Induktion]]"]
leads_to: ["[[Strukturelle Induktion]]", "[[Rekurrenz]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03b / DAP1

# Starke Induktion

**In einem Satz.** Starke Induktion darf im Induktionsschritt alle kleineren Fälle verwenden, nicht nur den unmittelbaren Vorgänger.

## Lesen & Schreiben

- **IV:** $A(k)$ gilt für **alle** $k < n$
- **IS:** daraus $A(n)$ zeigen
- Englisch: strong induction, complete induction
- Nicht verwechseln mit: [[Vollständige Induktion]] — dort nur $A(n-1)$

## Definition

> [!abstract] Starke Induktion
> Sei $A(n)$ eine Aussage für $n \in \mathbb{N}$. Gilt $A(0)$ und gilt für jedes $n \ge 1$:
> $$
> \big(A(0) \land A(1) \land \dots \land A(n-1)\big) \Rightarrow A(n),
> $$
> so gilt $A(n)$ für alle $n \in \mathbb{N}$.

## Bild

Beim normalen Induktionsschritt steht man auf der Schulter des **einen** Vorgängers. Bei der starken Induktion steht man auf einem Stapel aller Vorgänger. Für Aussagen, die auf zwei frühere Fälle zurückgreifen — Fibonacci, Primfaktorzerlegung, Rekurrenzen — ist das der natürliche Weg.

## Beispiele

> [!example] Jede Zahl $\ge 2$ hat einen Primteiler
> **Behauptung.** Jedes $n \ge 2$ besitzt einen Primteiler.
>
> **Beweis.** Sei $n \ge 2$ und die Behauptung für alle $k$ mit $2 \le k < n$ wahr.
> - Ist $n$ prim, ist $n$ selbst ein Primteiler.
> - Sonst ist $n = ab$ mit $2 \le a, b < n$. Nach IV hat $a$ einen Primteiler $p$. Wegen $p \mid a \mid n$ ist $p$ auch Primteiler von $n$. $\square$

> [!example] Fibonacci
> Für $F_0 = 0$, $F_1 = 1$, $F_{n} = F_{n-1} + F_{n-2}$ braucht der Schritt zwei Vorgänger. Mit starker Induktion ist die IV „$F_k \le 2^k$ für alle $k < n$“ sofort einsetzbar.

> [!failure] Keine starke Induktion
> Eine Rekurrenz mit $n-2$ benutzen, aber nur $A(n-1)$ voraussetzen. Der Schritt ist dann nicht gedeckt — genau dafür gibt es die starke Form.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Primfaktorzerlegung, Rekurrenzen zweiter Ordnung, Graphenzerlegung, „jede Zahl lässt sich als Summe von … schreiben“.
- **Falle:** Die IV zu schwach formulieren. „$A(n-1)$ gilt“ reicht nicht, wenn der Beweis $A(n-2)$ braucht.
- **Falle:** Mehrere Anfänge vergessen. Reicht die Rekurrenz zwei Schritte zurück, braucht man $A(0)$ **und** $A(1)$.
- **Falle:** Glauben, starke Induktion sei stärker. Beide Formen sind äquivalent — starke Induktion ist nur bequemer.

## Selbsttest

> [!question]- Ist starke Induktion ein stärkeres Beweisprinzip?
> Nein, äquivalent zur normalen Induktion. Man kann jede starke Induktion in eine normale umschreiben, indem man die Aussage „$A(0) \land \dots \land A(n)$“ induziert.

> [!question]- Warum braucht der Primteiler-Beweis keinen expliziten Induktionsanfang?
> Für $n = 2$ ist $n$ prim, der erste Fall greift. Ein separater Anfang ist trotzdem sauberer — und bei anderen Aussagen nötig.

> [!question]- Wann ist starke Induktion die falsche Wahl?
> Wenn der Schritt nur den direkten Vorgänger braucht. Dann ist die stärkere Voraussetzung unnötige Komplexität.

## Verknüpfungen

- Braucht: [[Vollständige Induktion]]
- Führt zu: [[Strukturelle Induktion]], [[Rekurrenz]], [[Wohlordnung]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03b_Beweise.md`

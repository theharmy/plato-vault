---
title: "Normalform"
aliases: ["normal form", "KNF", "DNF", "konjunktive Normalform", "disjunktive Normalform"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.2 (Normalformen folgen)"
sisyphus: "ws26/Logik/Vorlesungen/A.2. Modellierung, Äquivalenzen und Normalformen.md"
requires: ["[[Äquivalenz von Formeln]]"]
leads_to: ["[[Erfüllbarkeit]]", "[[Resolution]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.2 — Normalformen sind in den Sisyphus-Notizen noch nicht erfasst

# Normalform

**In einem Satz.** Eine Normalform ist eine standardisierte Darstellung einer Formel als Konjunktion von Disjunktionen oder umgekehrt.

## Lesen & Schreiben

- **Literal:** Variable oder negierte Variable — $A$, $\neg A$
- **Klausel:** Disjunktion von Literalen — $A \lor \neg B \lor C$
- **KNF:** Konjunktion von Klauseln — $(A \lor B) \land (\neg A \lor C)$
- **DNF:** Disjunktion von Konjunktionen von Literalen — $(A \land B) \lor (\neg A \land C)$
- Englisch: CNF (conjunctive normal form), DNF (disjunctive normal form)

## Definition

> [!abstract] KNF und DNF
> Eine Formel ist in **konjunktiver Normalform (KNF)**, wenn sie eine Konjunktion von Klauseln ist. Sie ist in **disjunktiver Normalform (DNF)**, wenn sie eine Disjunktion von Termen ist, wobei jeder Term eine Konjunktion von Literalen ist.
>
> Jede Formel hat eine äquivalente KNF und eine äquivalente DNF.

## Bild

Zwei Arten, eine Wahrheitstabelle abzuschreiben:

- **DNF** zählt die Zeilen mit Wahrheitswert $w$ auf: „wahr, wenn diese Belegung **oder** jene Belegung vorliegt.“
- **KNF** zählt die Zeilen mit Wahrheitswert $f$ auf: „falsch nur, wenn diese Belegung **oder** jene vorliegt.“

Beide sind vollständig, beide können exponentiell groß werden. Die KNF ist die Form, mit der [[Resolution]] arbeitet.

## Beispiele

> [!example] Aus einer Formel
> $A \to B \equiv \neg A \lor B$ — das ist bereits eine KNF mit einer Klausel und eine DNF mit zwei Termen.

> [!example] Aus der Wahrheitstabelle
> Für $A \to B$ ist nur die Belegung $(A,B) = (w,f)$ falsch. Also ist
> $$
> \text{KNF: } (\neg A \lor B).
> $$
> Die DNF sammelt die drei wahren Zeilen:
> $$
> (A \land B) \lor (\neg A \land B) \lor (\neg A \land \neg B).
> $$

> [!failure] Keine Normalform
> $\neg(A \land B)$ ist weder KNF noch DNF: Die Negation steht vor einer Konjunktion, nicht vor einem Literal. Erst De Morgan macht daraus $\neg A \lor \neg B$ — eine KNF.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Bringe $\varphi$ in KNF.“ — Implikationen auflösen, Negationen nach innen (De Morgan), Distributivgesetz anwenden.
- **Falle:** „Normalform“ heißt nicht „vereinfacht“. Eine KNF kann deutlich größer sein als die Ausgangsformel.
- **Falle:** KNF und DNF sind nicht eindeutig. Dieselbe Formel hat viele äquivalente Normalformen.
- **Falle:** Distributivität wird leicht falsch angewandt: $A \lor (B \land C) \equiv (A \lor B) \land (A \lor C)$ — nicht umgekehrt.
- **Falle:** Bei $n$ Variablen kann die DNF bis zu $2^n$ Terme haben. Für Resolution ist das der Grund, warum man nicht blind expandiert.

## Selbsttest

> [!question]- Ist $(A \lor B) \land C$ in KNF?
> Ja. Zwei Klauseln: $(A \lor B)$ und $(C)$. Eine Klausel darf auch nur ein Literal enthalten.

> [!question]- Wie lautet die KNF von $A \leftrightarrow B$?
> $(A \lor \neg B) \land (\neg A \lor B)$ — „beide oder keiner“.

> [!question]- Warum ist die KNF für Resolution wichtig?
> Weil Resolution auf Klauseln operiert. Ohne KNF gibt es keine Klauseln, auf die man die Resolutionsregel anwenden könnte.

## Verknüpfungen

- Braucht: [[Äquivalenz von Formeln]]
- Führt zu: [[Erfüllbarkeit]], [[Resolution]]
- In Sisyphus: `ws26/Logik/Vorlesungen/A.2. Modellierung, Äquivalenzen und Normalformen.md`

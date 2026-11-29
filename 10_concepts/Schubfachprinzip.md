---
title: "Schubfachprinzip"
aliases: ["pigeonhole principle", "Taubenschlagprinzip", "Dirichlet-Prinzip"]
tags: [math/discrete]
status: draft
source: "DAP1 / Logik"
sisyphus: ""
requires: ["[[Abbildung]]", "[[Mächtigkeit]]"]
leads_to: ["[[Zählprinzip]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: DAP1 / Logik

# Schubfachprinzip

**In einem Satz.** Das Schubfachprinzip besagt, dass bei mehr Objekten als Fächern mindestens ein Fach zwei Objekte enthält.

## Lesen & Schreiben

- Liest man: „nach dem Schubfachprinzip gibt es zwei …“
- Formal: $f \colon A \to B$ mit $|A| > |B|$ ist nicht injektiv
- Verallgemeinert: $|A| > k|B|$ ⇒ ein Fach enthält mindestens $k+1$ Objekte
- Englisch: pigeonhole principle

## Definition

> [!abstract] Schubfachprinzip
> Seien $n+1$ Objekte auf $n$ Fächer verteilt. Dann enthält mindestens ein Fach mindestens zwei Objekte.
>
> Allgemein: Werden mehr als $k \cdot n$ Objekte auf $n$ Fächer verteilt, so enthält ein Fach mehr als $k$ Objekte.

## Bild

$n+1$ Tauben, $n$ Schläge. Irgendwo sitzen zwei zusammen. Der Beweis ist einzeilig — die Kunst ist, **Fächer und Objekte richtig zu wählen**. Das ist der ganze Aufgabentyp.

## Beispiele

> [!example] Geburtstage
> Unter 367 Personen haben mindestens zwei am selben Tag Geburtstag: 367 Objekte, 366 mögliche Tage (Schaltjahr).

> [!example] Punkte im Quadrat
> Fünf Punkte im Einheitsquadrat: Teile es in vier Viertelquadrate. Zwei Punkte liegen im selben Viertel, ihr Abstand ist höchstens $\frac{\sqrt{2}}{2}$ — die Diagonale eines Viertelquadrats.

> [!example] Teilbarkeit
> Unter $n+1$ Zahlen aus $\{1,\dots,2n\}$ gibt es zwei, von denen eine die andere teilt. Fächer: der ungerade Anteil jeder Zahl. Es gibt nur $n$ ungerade Anteile, also teilen sich zwei Zahlen denselben — eine ist ein Vielfaches der anderen.

> [!failure] Kein Schubfachprinzip
> „$n$ Objekte auf $n$ Fächer ⇒ zwei in einem Fach“ ist falsch: Man kann jedes Fach genau einmal belegen. Die strikte Ungleichung ist entscheidend.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige, dass es zwei … gibt“ — Fächer so wählen, dass die gewünschte Eigenschaft **innerhalb eines Fachs** erzwungen wird.
- **Falle:** Falsche Fächer. Die Wahl der Fächer ist der Beweis; es gibt keine allgemeine Regel dafür.
- **Falle:** Die Anzahl der Objekte falsch zählen. „Mehr als $n$“ heißt $n+1$, nicht $n$.
- **Falle:** Das Prinzip liefert **Existenz**, nicht Konstruktion. Es sagt nicht, welches Fach voll ist.
- **Falle:** Die verallgemeinerte Form vergessen. Oft braucht man „mindestens $k+1$ in einem Fach“, nicht nur „zwei“.

## Selbsttest

> [!question]- Warum folgt aus $n$ Objekten in $n$ Fächern nichts?
> Weil eine Bijektion möglich ist — jedes Fach genau ein Objekt. Erst $n+1$ erzwingt eine Kollision.

> [!question]- Wie viele Objekte braucht man für „mindestens 3 in einem von 4 Fächern“?
> $2 \cdot 4 + 1 = 9$. Mit 8 könnte man jedes Fach doppelt belegen.

> [!question]- Was ist bei „5 Punkte im Einheitsquadrat“ das Schubfach?
> Eines der vier Viertelquadrate. Die Objekte sind die Punkte, die Fächer die Quadranten.

## Verknüpfungen

- Braucht: [[Abbildung]], [[Mächtigkeit]]
- Führt zu: [[Zählprinzip]], [[Graph]]
- In Sisyphus: —

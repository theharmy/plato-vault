---
title: "Kontraposition"
aliases: ["contrapositive", "Kontrapositionsbeweis"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.2"
sisyphus: "ws26/Logik/Vorlesungen/A.2. Modellierung, Äquivalenzen und Normalformen.md"
requires: ["[[Implikation]]", "[[Äquivalenz von Formeln]]"]
leads_to: ["[[Widerspruchsbeweis]]", "[[Beweis]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.2

# Kontraposition

**In einem Satz.** Die Kontraposition von $A \Rightarrow B$ ist $\neg B \Rightarrow \neg A$ und ist dazu äquivalent.

## Lesen & Schreiben

- Liest man: „die Kontraposition von ‚wenn A, dann B‘“
- Formel: $A \to B \;\equiv\; \neg B \to \neg A$
- Englisch: contrapositive
- Nicht verwechseln mit: Umkehrung $B \to A$ und Inverse $\neg A \to \neg B$ — beide sind **nicht** äquivalent

## Definition

> [!abstract] Kontraposition
> Zu $A \to B$ heißt $\neg B \to \neg A$ die **Kontraposition**. Es gilt
> $$
> A \to B \;\equiv\; \neg B \to \neg A.
> $$
> Beweis: Beide Formeln sind nur dann falsch, wenn $A$ wahr und $B$ falsch ist.

## Bild

Vier verwandte Formeln, zwei davon äquivalent:

| Formel | Name | äquivalent zu $A \to B$? |
|---|---|---|
| $A \to B$ | Implikation | ja |
| $\neg B \to \neg A$ | **Kontraposition** | **ja** |
| $B \to A$ | Umkehrung (converse) | nein |
| $\neg A \to \neg B$ | Inverse | nein |

Wer die Kontraposition mit der Umkehrung verwechselt, beweist den falschen Satz. Das ist der häufigste Fehler in der gesamten Logik.

## Beispiele

> [!example] Teilbarkeit
> „Wenn $n^2$ gerade ist, dann ist $n$ gerade.“
>
> Kontraposition: „Wenn $n$ ungerade ist, dann ist $n^2$ ungerade.“
>
> Die zweite Aussage ist oft leichter direkt zu beweisen: $n = 2k+1$ einsetzen, $n^2 = 4k^2+4k+1$ ist ungerade.

> [!example] Alltag
> „Wenn das Licht brennt, ist jemand zu Hause.“
>
> Kontraposition: „Wenn niemand zu Hause ist, brennt das Licht nicht.“

> [!failure] Keine Kontraposition
> „Wenn niemand zu Hause ist, brennt das Licht nicht“ ist **nicht** die Umkehrung „Wenn jemand zu Hause ist, brennt das Licht“. Die Umkehrung ist nicht äquivalent und im Alltag oft falsch.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Beweis per Kontraposition — „Zeige $A \to B$“ wird zu „Zeige $\neg B \to \neg A$“. Besonders nützlich, wenn $\neg B$ eine griffige Form hat („$n$ ungerade“, „$x \neq 0$“).
- **Falle:** Kontraposition ($\neg B \to \neg A$) mit Inverse ($\neg A \to \neg B$) verwechseln. Nur die erste ist äquivalent.
- **Falle:** Kontraposition ist **kein** Widerspruchsbeweis. Bei der Kontraposition beweist man eine andere Implikation; beim Widerspruch nimmt man $A$ **und** $\neg B$ an und leitet einen Widerspruch ab. Verwandt, aber verschiedene Beweisformen.
- **Falle:** „Kontraposition“ ist kein Synonym für „Negation“. Die Negation von $A \to B$ ist $A \land \neg B$.

## Selbsttest

> [!question]- Ist $\neg A \to \neg B$ äquivalent zu $A \to B$?
> Nein. Gegenbeispiel: $A$ falsch, $B$ wahr. Dann ist $A \to B$ wahr, aber $\neg A \to \neg B$ falsch.

> [!question]- Wie lautet die Kontraposition von „Wenn $x > 0$, dann ist $x^2 > 0$“?
> „Wenn $x^2 \le 0$, dann ist $x \le 0$.“ Über $\mathbb{R}$ ist die Voraussetzung nie erfüllt — die Kontraposition ist wahr, weil $x^2 \ge 0$ immer gilt.

> [!question]- Warum ist die Kontraposition beweistechnisch nützlich?
> Weil $\neg B$ oft konkreter ist als $A$. Aus „$n$ ist ungerade“ lässt sich direkt rechnen, aus „$n^2$ ist gerade“ weniger.

## Verknüpfungen

- Braucht: [[Implikation]], [[Äquivalenz von Formeln]]
- Führt zu: [[Widerspruchsbeweis]], [[Beweis]]
- In Sisyphus: `ws26/Logik/Vorlesungen/A.2. Modellierung, Äquivalenzen und Normalformen.md`

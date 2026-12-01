---
title: "Erfüllbarkeit"
aliases: ["satisfiability", "SAT", "erfüllbar", "Modell"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.3 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_A3_Erfuellbarkeit-aussagenlogischer-Formeln.pdf"
requires: ["[[Wahrheitstabelle]]", "[[Tautologie]]"]
leads_to: ["[[Erfüllbarkeitsäquivalente Umformung]]", "[[Hornformel]]", "[[Markierungsalgorithmus]]", "[[Resolution]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.3 (WS26/27)

# Erfüllbarkeit

**In einem Satz.** Eine Formel ist erfüllbar, wenn es mindestens eine Belegung gibt, unter der sie wahr ist.

## Lesen & Schreiben

- Liest man: „$\varphi$ ist erfüllbar“, „$\varphi$ hat ein Modell“, „$\alpha$ erfüllt $\varphi$“
- Symbole: $\alpha \models \varphi$ („$\alpha$ ist Modell von $\varphi$“), $\alpha \models \Phi$ für eine Formelmenge
- Gegenteil: **unerfüllbar**; eine unerfüllbare Formel heißt auch **Kontradiktion**
- Das Entscheidungsproblem „Ist $\varphi$ erfüllbar?“ heißt **SAT**
- Englisch: satisfiability, SAT
- Nicht verwechseln mit: [[Tautologie]] — Allgemeingültigkeit verlangt **alle** Belegungen, Erfüllbarkeit nur eine

## Definition

> [!abstract] Modell, erfüllbar, allgemeingültig
> Eine Belegung $\alpha$ heißt **Modell** von $\varphi$, wenn $\alpha \models \varphi$ gilt.
> - $\varphi$ heißt **erfüllbar**, falls sie ein Modell hat, andernfalls **unerfüllbar**.
> - $\varphi$ heißt **allgemeingültig** (oder **Tautologie**), falls jede passende Belegung ein Modell von $\varphi$ ist.
> - Ist $\Phi$ eine Menge von Formeln, so heißt $\alpha$ **Modell von $\Phi$**, falls $\alpha$ Modell von allen $\varphi \in \Phi$ ist; Notation $\alpha \models \Phi$.
>
> Die Begriffe werden für Mengen von Formeln analog definiert.

> [!info] Drei disjunkte Klassen
> Jede Formel liegt in genau einer der drei Klassen: allgemeingültig; erfüllbar, aber nicht allgemeingültig; unerfüllbar. Erfüllbarkeit ist also nicht das Gegenteil von Allgemeingültigkeit — die allgemeingültigen Formeln sind ein Teil der erfüllbaren.

## Bild

Erfüllbarkeit fragt nach einem einzigen passenden Schlüssel, Allgemeingültigkeit nach allen. Die erste Frage ist schwächer, aber algorithmisch nicht leichter: Es kann $2^n$ Belegungen geben, und für Unerfüllbarkeit müssen alle ausgeschlossen werden. Ein einziges Modell ist ein vollständiger Beweis für Erfüllbarkeit; für Unerfüllbarkeit braucht man ein Argument über alle Belegungen.

## Beispiele

> [!example] Die drei Klassen
> $(A_1 \land \neg A_1)$ ist unerfüllbar, $(A_1 \lor \neg A_1)$ allgemeingültig, $A_1 \lor A_2$ erfüllbar, aber nicht allgemeingültig. Die Menge $\{(A_1 \lor \neg A_2), A_2, \neg A_1\}$ ist unerfüllbar.

> [!example] Zwei KNF-Formeln
> $\varphi_1 = (A \lor C) \land (B \lor D)$ ist erfüllbar, etwa mit $A = 1$, $B = 1$. $\varphi_2 = (A \land B \land C) \land (\neg B \lor D) \land (\neg B \lor \neg D)$ ist unerfüllbar: Die ersten Konjunkte erzwingen $B = 1$, die beiden letzten dann $D$ und $\neg D$ zugleich.

> [!example] Erfüllbarkeit als Modellierung
> Für einen Graphen $G$ lässt sich eine Formel $\varphi$ bauen, sodass $\varphi$ genau dann erfüllbar ist, wenn $G$ eine zulässige 3-Färbung hat. SAT ist damit eine Kodierung algorithmischer Probleme, nicht nur ein Logikspiel.

> [!failure] Kein Schluss auf Gültigkeit
> Aus „$\varphi$ ist erfüllbar“ folgt nicht „$\varphi$ gilt“. $A \land B$ ist erfüllbar, aber unter $A = 0$ falsch. Erfüllbarkeit ist keine Allgemeingültigkeit.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Ist $\varphi$ erfüllbar?“ — eine erfüllende Belegung angeben oder Unerfüllbarkeit nachweisen.
- **Wahrheitstabelle:** Für $n$ Variablen gibt es $2^n$ Zeilen. Eine $1$ in der Spalte von $\varphi$ beweist Erfüllbarkeit; Unerfüllbarkeit erfordert alle Zeilen.
- **DNF:** Erfüllbarkeit ist leicht zu prüfen — eine erfüllbare Konjunktion genügt. Die Umwandlung in DNF kann aber exponentiell wachsen (Parity-Funktion).
- **KNF:** Der Standardweg ist, $\varphi$ in eine äquivalente KNF umzuformen und dann zu testen. Für eingeschränkte Klassen geht es direkter: [[Hornformel]] mit [[Markierungsalgorithmus]], allgemein [[Resolution]].
- **Falle:** Erfüllbar und allgemeingültig verwechseln. Merksatz: allgemeingültig heißt, dass **jede** Belegung ein Modell ist.
- **Falle:** $2^n$ unterschätzen. Bei 20 Variablen sind es über eine Million Zeilen; deshalb ist SAT NP-vollständig.
- **Falle:** Die leere Klausel $\square$ ist unerfüllbar; die leere Klauselmenge ist erfüllbar. Zwei Randfälle, die in der [[Resolution]] gebraucht werden.
- **Falle:** Ein Modell von $\varphi$ ist nicht dasselbe wie ein Beweis, dass $\varphi$ allgemeingültig ist.

## Selbsttest

> [!question]- Ist $A \lor \neg A$ erfüllbar?
> Ja, und sogar allgemeingültig — jede Belegung erfüllt sie.

> [!question]- Wie zeigt man Unerfüllbarkeit mit einer Wahrheitstabelle?
> Alle $2^n$ Zeilen ausrechnen und feststellen, dass in der Spalte für $\varphi$ nur $0$ steht. Ein einziger $1$-Eintrag würde für Erfüllbarkeit genügen.

> [!question]- Warum ist „$\varphi$ unerfüllbar“ äquivalent zu „$\neg\varphi$ ist Tautologie“?
> $\varphi$ ist unter keiner Belegung wahr $\iff$ $\neg\varphi$ ist unter jeder Belegung wahr.

## Verknüpfungen

- Braucht: [[Wahrheitstabelle]], [[Tautologie]]
- Führt zu: [[Erfüllbarkeitsäquivalente Umformung]], [[Hornformel]], [[Markierungsalgorithmus]], [[Resolution]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_A3_Erfuellbarkeit-aussagenlogischer-Formeln.pdf`

---
title: "Mengengesetze"
aliases: ["set identities", "Mengenalgebra", "De Morgan für Mengen"]
tags: [math/discrete]
status: draft
source: "MafI1 VL01"
sisyphus: "ws26/MafI1/Vorlesungen/01_Mengen.md"
requires: ["[[Mengenoperation]]", "[[Junktor]]"]
leads_to: ["[[Mengenfamilie]]", "[[Beweis]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL01

# Mengengesetze

**In einem Satz.** De Morgan, Distributivität und Assoziativität gelten für Mengenoperationen wie für Junktoren.

## Lesen & Schreiben

- „$A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$“ liest man als Distributivgesetz: $\cap$ verteilt sich über $\cup$.
- Symbole: $\cap$, $\cup$, $\setminus$, $\mathsf{c}$ (Komplement bezüglich einer Grundmenge).
- Entsprechung: $\cap \leftrightarrow \land$, $\cup \leftrightarrow \lor$, Komplement $\leftrightarrow \neg$.
- Synonyme: Mengenalgebra, Rechenregeln für Mengen · englisch: set identities, laws of sets
- Nicht verwechseln mit: [[Äquivalenz von Formeln]] — dort gelten dieselben Muster für Aussagen, hier für Mengen.

## Definition

> [!abstract] Mengengesetze
> Für Mengen $A, B, C$ gelten:
>
> - **Kommutativ:** $A \cap B = B \cap A$, $A \cup B = B \cup A$
> - **Assoziativ:** $A \cap (B \cap C) = (A \cap B) \cap C$, ebenso für $\cup$
> - **Distributiv:** $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ und $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$
> - **Idempotenz:** $A \cap A = A$, $A \cup A = A$
> - **Absorption:** $A \cap (A \cup B) = A$, $A \cup (A \cap B) = A$
> - **De Morgan:** $A \setminus (B \cup C) = (A \setminus B) \cap (A \setminus C)$ und $A \setminus (B \cap C) = (A \setminus B) \cup (A \setminus C)$
>
> Bestandteile:
> - Jede Gleichung behauptet die Gleichheit zweier Mengen, ist also über zwei Inklusionen zu beweisen.
> - Die Regeln sind dieselben wie in der Aussagenlogik, weil die Elementbeziehung elementweise auf Junktoren zurückführt.

## Bild

Ein Element $x$ entscheidet jede Mengengleichung in einen logischen Ausdruck: „$x \in A \cap B$“ wird zu „$x \in A$ und $x \in B$“. Damit ist jede Mengenregel nur eine Junktorregel im Gewand — De Morgan für Mengen ist De Morgan für $\land$ und $\lor$, angewendet auf die Elementaussagen. Wer die Logik beherrscht, muss die Mengengesetze nicht neu lernen, nur übersetzen.

## Beispiele

> [!example] Distributivgesetz mit konkreten Mengen
> Mit $A = \{1,2,3\}$, $B = \{2,4\}$, $C = \{3,4\}$:
> $$A \cap (B \cup C) = \{1,2,3\} \cap \{2,3,4\} = \{2,3\},$$
> $$(A \cap B) \cup (A \cap C) = \{2\} \cup \{3\} = \{2,3\}.$$
> Beide Seiten stimmen überein, wie das Gesetz verlangt.

> [!example] De Morgan mit konkreten Mengen
> Mit $A = \{1,2,3,4,5\}$, $B = \{2,3\}$, $C = \{4\}$:
> $$A \setminus (B \cup C) = \{1,5\}, \qquad (A \setminus B) \cap (A \setminus C) = \{1,4,5\} \cap \{1,2,3,5\} = \{1,5\}.$$

> [!example] Beweisidee über zwei Inklusionen
> Für $A \cap (B \cup C) \subset (A \cap B) \cup (A \cap C)$: Sei $x$ links. Dann ist $x \in A$ und $x \in B \cup C$, also $x \in B$ oder $x \in C$. Im ersten Fall $x \in A \cap B$, im zweiten $x \in A \cap C$; beides liegt rechts. Die andere Inklusion läuft rückwärts mit denselben Definitionen.

> [!failure] Kein Beispiel
> $A \setminus (B \cup C) = (A \setminus B) \cup (A \setminus C)$ ist falsch. Mit $A = \{1,2,3\}$, $B = \{2\}$, $C = \{3\}$ steht links $\{1\}$, rechts $\{1,3\} \cup \{1,2\} = \{1,2,3\}$. De Morgan vertauscht beim Übergang zur Differenz die Operatoren.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Mengengleichung beweisen — zwei Inklusionen, je ein beliebiges Element; oder eine Seite mit Gesetzen in die andere umformen.
- **Falle:** Bei De Morgan $\cup$ und $\cap$ nicht vertauschen. Das ist die häufigste Fehlerquelle, weil die Differenz unauffällig bleibt.
- **Falle:** $\setminus$ für assoziativ halten. $A \setminus (B \setminus C)$ und $(A \setminus B) \setminus C$ sind im Allgemeinen verschieden.
- **Falle:** Für $\setminus$ kein Distributivgesetz derselben Form erwarten. $A \cup (B \setminus C)$ lässt sich nicht wie $A \cup (B \cap C)$ behandeln.
- **Falle:** Eine Gleichung mit einem Beispiel „beweisen“. Ein Beispiel prüft, ein Beweis zeigt die Inklusionen für beliebiges $x$.

## Selbsttest

> [!question]- Wie lautet De Morgan für $A \setminus (B \cap C)$?
> $A \setminus (B \cap C) = (A \setminus B) \cup (A \setminus C)$. Aus „nicht in $B$ und $C$“ wird „nicht in $B$ oder nicht in $C$“.

> [!question]- Warum darf man Mengengesetze wie Junktorregeln lesen?
> Weil $x \in A \cap B$ genau dann gilt, wenn $x \in A$ und $x \in B$; jede Operation entspricht einem Junktor, jede Gleichung einer Äquivalenz von Formeln.

> [!question]- Gilt $A \setminus (B \setminus C) = (A \setminus B) \setminus C$?
> Nein. Mit $A = \{1,2\}$, $B = \{2\}$, $C = \{2\}$ ist links $\{1,2\}$, rechts $\{1\}$. Die Differenz ist nicht assoziativ.

## Verknüpfungen

- Braucht: [[Mengenoperation]], [[Junktor]]
- Führt zu: [[Mengenfamilie]], [[Beweis]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/01_Mengen.md`

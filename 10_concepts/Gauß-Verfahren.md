---
title: "Gauß-Verfahren"
aliases: ["Gaussian elimination", "Gauß-Algorithmus", "Gauß"]
tags: [math/linalg]
status: draft
source: "MafI1 VL21 (WS25) / VL22 (WS25)"
sisyphus: "ws26/MafI1/Vorlesungen/WS25/VL21_Gauss-Algorithmus.pdf"
requires: ["[[Lineares Gleichungssystem]]", "[[Matrix]]"]
leads_to: ["[[Lösungsmenge]]", "[[Rang]]", "[[Homogenes System]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL21 (WS25) / VL22 (WS25) (in WS26 noch nicht gehalten)

# Gauß-Verfahren

**In einem Satz.** Das Gauß-Verfahren formt ein Gleichungssystem durch elementare Zeilenumformungen in Stufenform um, ohne die Lösungsmenge zu ändern.

## Lesen & Schreiben

- Liest man: „Gauß-Verfahren“, „Gaußscher Algorithmus“, „Vorwärtselimination“, „Rückwärtssubstitution“
- Symbole: $(A\mid\mathbf{b})$ · $R_i\leftrightarrow R_j$ · $R_i\leftarrow\lambda R_i$ · $R_i\leftarrow R_i+\lambda R_j$ · Pivot $a_{kk}$
- Englisch: Gaussian elimination · Synonyme: Gauß-Algorithmus, Elimination
- Nicht verwechseln mit: [[Basiswechsel]] — dort werden Basen gewechselt, hier Zeilen eines Gleichungssystems umgeformt

## Definition

> [!abstract] Gauß-Verfahren — Algorithmus 7.15 / 7.18
> **Elementare Zeilenumformungen** der erweiterten Matrix $(A\mid\mathbf{b})$ sind:
> 1. zwei Zeilen vertauschen,
> 2. eine Zeile mit $\lambda\neq0$ multiplizieren,
> 3. das $\lambda$-fache einer Zeile zu einer anderen Zeile addieren.
>
> Nach Satz 7.13 ändern sie die Lösungsmenge nicht: Jede Operation ist die Linksmultiplikation mit einer invertierbaren Matrix $P$, und $A\mathbf{x}=\mathbf{b}\iff PA\mathbf{x}=P\mathbf{b}$.
>
> **Algorithmus 7.15 (quadratisch, $A$ invertierbar):**
> 1. *Vorwärtselimination:* mit Zeilenumformungen eine obere Dreiecksmatrix erzeugen.
> 2. *Rückwärtssubstitution:* von unten nach oben $x_n,x_{n-1},\dots,x_1$ berechnen.
>
> **Algorithmus 7.18 (allgemein):** Vorwärtselimination, bei Bedarf Spaltenvertauschung, dann eine spezielle Lösung und eine Basis des Kerns bestimmen und die Lösungsmenge zusammensetzen.
>
> Bestandteile:
> - **Pivot:** das Element $a_{kk}$, durch das geteilt wird; es muss $\neq0$ sein, notfalls per Zeilentausch.
> - **Freie Variablen:** Spalten ohne Pivot.
> - **Rang:** Anzahl der Pivots.

> [!info] Spaltenvertauschungen
> Nach Satz 7.14 ändern elementare **Spalten**operationen die Lösung sehr wohl; eine Spaltenvertauschung vertauscht lediglich die Reihenfolge der Koordinaten der Lösung. Im allgemeinen Algorithmus 7.18 wird das durch eine passende Umbenennung der Variablen aufgefangen.

## Bild

Das Gauß-Verfahren räumt ein Gleichungssystem **von oben nach unten auf**. Jede Zeilenumformung ersetzt eine Gleichung durch eine gleichwertige; nichts geht verloren, nichts kommt hinzu. Am Ende steht eine Treppe: Jede Zeile legt eine neue Variable fest, freie Spalten bleiben übrig. Die Treppe macht sichtbar, wie viele Bedingungen wirklich unabhängig sind — der Rest war Redundanz.

## Beispiele

> [!example] Eindeutig lösbares $3\times3$-System
> $$
> \begin{aligned}
> x+y+z &= 6,\\
> 2x-y+z &= 3,\\
> x+2y-z &= 2.
> \end{aligned}
> $$
> In erweiterter Matrix und mit $R_2\leftarrow R_2-2R_1$, $R_3\leftarrow R_3-R_1$:
> $$
> \begin{pmatrix}1&1&1&6\\2&-1&1&3\\1&2&-1&2\end{pmatrix}
> \longrightarrow
> \begin{pmatrix}1&1&1&6\\0&-3&-1&-9\\0&1&-2&-4\end{pmatrix}.
> $$
> Nach $R_2\leftrightarrow R_3$ und $R_3\leftarrow R_3+3R_2$ folgt
> $$
> \begin{pmatrix}1&1&1&6\\0&1&-2&-4\\0&0&-7&-21\end{pmatrix}.
> $$
> Rückeinsetzen: $z=3$, $y=-4+2z=2$, $x=6-y-z=1$. Also $\operatorname{Lös}(A,\mathbf{b})=\{(1,2,3)\}$.

> [!example] Widerspruch in der letzten Zeile
> $$
> \begin{aligned}
> x+y+z &= 1,\\
> 2x+2y+2z &= 3.
> \end{aligned}
> $$
> Die Umformung $R_2\leftarrow R_2-2R_1$ liefert die Zeile $(0\ 0\ 0 \mid 1)$, also $0=1$. Damit ist $\operatorname{Lös}(A,\mathbf{b})=\emptyset$; die beiden Ebenen sind parallel und verschieden.

> [!failure] Spalten statt Zeilen umformen
> Wer Koeffizientenspalten addiert, löst ein anderes Gleichungssystem. Erlaubt sind nur Zeilenumformungen, weil diese dem Addieren ganzer Gleichungen entsprechen. Das Vertauschen von Spalten ist nur zusammen mit einer Umbenennung der Variablen zulässig.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** System lösen — auf Stufenform bringen, dann rückwärtssubstituieren; Probe in der Ausgangsgleichung.
- **Aufgabentyp:** Lösbarkeit entscheiden und den Rang ablesen, ohne das System vollständig zu lösen.
- **Aufgabentyp:** Lösung in Parameterform angeben; die freien Variablen werden zu Parametern.
- **Falle:** Ist der Pivot null, muss zuerst eine Zeile getauscht werden. Ohne Tausch entsteht keine Stufenform.
- **Falle:** Durch einen Term mit einem Parameter dividieren, ohne die Fälle zu unterscheiden. Für den einen Parameterwert ist der Term null, und das System verhält sich anders.
- **Falle:** Zeilenumformungen erhalten die Lösungsmenge, aber **nicht** die Determinante und **nicht** den Spaltenraum. Wer danach Determinanten abliest, muss die Operationen mitführen.
- **Falle:** „Rang = Anzahl der Nichtnullzeilen“ gilt erst in Stufenform, nicht in der Ausgangsmatrix.
- **Falle:** Spaltenvertauschungen ohne Umbenennung der Variablen. Dann stimmt die Lösung nicht mehr mit der ursprünglichen Reihenfolge überein.
- **Falle:** Vorzeichenfehler beim Subtrahieren ganzer Zeilen; die Rechnung wirkt korrekt, die Probe deckt es auf.

## Selbsttest

> [!question]- Warum ändern elementare Zeilenumformungen die Lösungsmenge nicht?
> Jede Operation ist die Linksmultiplikation mit einer invertierbaren Matrix $P$. Aus $A\mathbf{x}=\mathbf{b}$ folgt $PA\mathbf{x}=P\mathbf{b}$, und wegen der Invertierbarkeit auch die Umkehrung. Also haben beide Systeme dieselben Lösungen.

> [!question]- Woran erkennt man ein unlösbares System in Stufenform?
> An einer Zeile $(0\ \dots\ 0 \mid b)$ mit $b\neq0$. Sie behauptet $0=b$, und keine Wahl der Variablen kann das erfüllen.

> [!question]- Wie viele freie Variablen bleiben bei $n$ Unbekannten und Rang $r$?
> Genau $n-r$. Jede Pivotspalte gehört zu einer gebundenen Variablen, jede der übrigen $n-r$ Spalten zu einer freien Variablen.

## Verknüpfungen

- Braucht: [[Lineares Gleichungssystem]], [[Matrix]]
- Führt zu: [[Lösungsmenge]], [[Rang]], [[Homogenes System]]
- Karte: [[Lineare Algebra]]
- In Sisyphus: noch nichts

---
title: span
aliases: ["Spann", "Spanne", "lineare Hülle", "lineare Huelle", "linear span", "aufspannen", "<S>", "[S]"]
tags: [math/linalg, notation]
status: draft
source: "Bosch, Kap. 2 — in MafI1 noch nicht behandelt (nach VL06)"
sisyphus: "ws26/MafI1/Vorlesungen/06_Untervektorräume_Platzhalter.md"
requires: ["[[Spann]]", "[[Linearkombination]]"]
leads_to: ["[[Erzeugendensystem]]", "[[Basis]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Bosch, Kap. 2 — in MafI1 noch nicht behandelt (nach VL06)

# $\operatorname{span}(S)$

**In einem Satz.** Der Spann einer Menge $S$ ist die Menge aller endlichen Linearkombinationen von Vektoren aus $S$.

## Lesen & Schreiben

- Liest man: „der Spann von $S$“, „die lineare Hülle von $S$“, „der von $S$ aufgespannte Unterraum“
- Symbole: $\operatorname{span}(S)$ · $\langle S \rangle$ · $\operatorname{lin}(S)$ · $[S]$
- Mehrere Vektoren statt Menge: $\operatorname{span}(\mathbf{v}_1,\dots,\mathbf{v}_k) := \operatorname{span}(\{\mathbf{v}_1,\dots,\mathbf{v}_k\})$
- Englisch: span, linear span
- Nicht verwechseln mit: [[Basis]] — der Spann ist die ganze Menge, eine Basis ist ein *minimales* Erzeugendensystem

## Definition

> [!abstract] Spann
> Sei $V$ ein $\mathbb{K}$-Vektorraum und $S \subseteq V$. Dann ist
> $$
> \operatorname{span}(S) := \left\{ \sum_{i=1}^{k} \lambda_i \mathbf{s}_i \;\middle|\; k \in \mathbb{N}_0,\ \lambda_i \in \mathbb{K},\ \mathbf{s}_i \in S \right\}.
> $$
> Für $k = 0$ ist die leere Summe $\mathbf{0}$, also $\operatorname{span}(\varnothing) = \{\mathbf{0}\}$.
>
> $\operatorname{span}(S)$ ist der kleinste Untervektorraum von $V$, der $S$ enthält.

## Beispiele

> [!example] Gerade durch den Ursprung
> $\operatorname{span}\{(1,1)\} = \{\lambda(1,1) \mid \lambda \in \mathbb{R}\}$ — die Gerade $y = x$. Ein einziger Vektor spannt nie mehr als eine Gerade auf.

> [!example] Der ganze Raum
> $\operatorname{span}\{\mathbf{e}_1,\mathbf{e}_2,\mathbf{e}_3\} = \mathbb{R}^3$, denn jedes $(x,y,z)$ ist $x\mathbf{e}_1 + y\mathbf{e}_2 + z\mathbf{e}_3$.

> [!example] Der Nullraum
> $\operatorname{span}(\varnothing) = \{\mathbf{0}\}$ und $\operatorname{span}\{\mathbf{0}\} = \{\mathbf{0}\}$.

> [!failure] Kein Beispiel
> $\operatorname{span}\{(1,0),(2,0)\} = \mathbb{R}^2$ ist **falsch**. Beide Vektoren liegen auf der $x$-Achse, also jede Linearkombination auch. Ein zusätzlicher Vektor hilft nur, wenn er aus dem bereits Aufgespannten herauszeigt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige $U = \operatorname{span}(S)$“ — zwei Inklusionen, oder: $S \subseteq U$ und $U$ ist UVR, dann folgt $\operatorname{span}(S) \subseteq U$.
- **Falle:** $\operatorname{span}(S)$ ist immer ein Untervektorraum, auch wenn $S$ keiner ist. Umgekehrt ist nicht jede Teilmenge, die den Nullvektor enthält, ein Spann.
- **Falle:** Bei Matrizen gibt es zwei verschiedene Spanns — Spaltenraum und Zeilenraum. Gleicher Rang, verschiedene Räume.
- **Falle:** Der Spann hängt vom Körper ab. Über $\mathbb{Q}$ ist $\operatorname{span}\{1,\sqrt{2}\}$ zweidimensional, über $\mathbb{R}$ eindimensional.

## Selbsttest

> [!question]- Was ist $\operatorname{span}(\varnothing)$?
> $\{\mathbf{0}\}$ — die leere Summe ist der Nullvektor. Die leere Menge selbst ist kein Vektorraum.

> [!question]- Gilt $\operatorname{span}\{(1,0),(2,0)\} = \operatorname{span}\{(1,0)\}$?
> Ja. $(2,0) = 2(1,0)$ liegt schon im Spann von $(1,0)$, fügt also nichts hinzu.

> [!question]- Warum ist $\operatorname{span}(S)$ ein Untervektorraum, obwohl $S$ es nicht sein muss?
> $\mathbf{0}$ liegt drin (leere Summe), Summen zweier Linearkombinationen sind wieder Linearkombinationen, ebenso skalare Vielfache. Die Axiome (U1)–(U3) folgen direkt aus der Bauart.

## Verknüpfungen

- Braucht: [[Spann]], [[Linearkombination]]
- Führt zu: [[Erzeugendensystem]], [[Basis]], [[Lineare Unabhängigkeit]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/06_Untervektorräume_Platzhalter.md`

---
title: "Cantors Diagonalargument"
aliases: ["Cantor's diagonal argument", "Satz von Cantor", "Überabzählbarkeit"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03 / Logik"
sisyphus: "ws26/MafI1/Vorlesungen/03a_Relationen.md"
requires: ["[[Abzählbarkeit]]", "[[Potenzmenge]]", "[[Diagonalisierung]]"]
leads_to: ["[[Mächtigkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03 / Logik

# Cantors Diagonalargument

**In einem Satz.** Cantors Diagonalargument zeigt, dass die reellen Zahlen nicht abzählbar sind.

## Lesen & Schreiben

- Liest man: „Satz von Cantor“, „$\mathbb{R}$ ist überabzählbar“, „$|\mathcal{P}(M)| > |M|$“
- Englisch: Cantor's theorem, diagonal argument
- Nicht verwechseln mit: [[Diagonalisierung]] — das ist die Technik, dies der konkrete Satz

## Definition

> [!abstract] Satz von Cantor
> Für jede Menge $M$ gilt
> $$
> |M| < |\mathcal{P}(M)|.
> $$
> Insbesondere ist $\mathcal{P}(\mathbb{N})$ überabzählbar. Da $\mathbb{R}$ zu $\mathcal{P}(\mathbb{N})$ gleichmächtig ist, ist auch $\mathbb{R}$ überabzählbar.

## Bild

Man nimmt an, eine vollständige Liste aller Teilmengen zu haben. Dann baut man aus der Diagonale eine Teilmenge, die in jeder Zeile an genau der Stelle abweicht, an der sie stehen müsste. Diese Teilmenge kann in der Liste nicht vorkommen — also war sie nicht vollständig.

## Beispiele

> [!example] Beweis
> Angenommen, $f \colon M \to \mathcal{P}(M)$ wäre bijektiv. Definiere
> $$
> D := \{x \in M \mid x \notin f(x)\} \subseteq M.
> $$
> Wegen der Surjektivität gibt es $d \in M$ mit $f(d) = D$. Dann gilt
> $$
> d \in D \iff d \notin f(d) \iff d \notin D,
> $$
> ein Widerspruch. Also ist $f$ nicht surjektiv, und $|M| < |\mathcal{P}(M)|$. $\square$

> [!example] Endlicher Fall
> Für $|M| = n$ ist $|\mathcal{P}(M)| = 2^n > n$. Der Satz ist also auch endlich wahr — nur ist der Beweis dort weniger überraschend.

> [!example] Folgen statt Mengen
> $|\{0,1\}^{\mathbb{N}}| = |\mathcal{P}(\mathbb{N})|$: Jede Teilmenge entspricht ihrer Indikatorfolge. Damit ist die Menge der 0-1-Folgen überabzählbar.

> [!failure] Kein Beweis
> „$\mathbb{R}$ ist überabzählbar, weil zwischen zwei reellen Zahlen immer noch eine liegt.“ Dichtheit hat nichts mit Mächtigkeit zu tun — $\mathbb{Q}$ ist dicht und trotzdem abzählbar.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige, dass $S$ überabzählbar ist“ — eine Bijektion auf $\mathcal{P}(\mathbb{N})$ oder eine Injektion von $\{0,1\}^{\mathbb{N}}$ konstruieren, dann Cantor anwenden.
- **Falle:** $D$ ohne Bezug auf $f$ definieren. Die Diagonale ist immer relativ zu der Liste, die widerlegt werden soll.
- **Falle:** Nur Injektivität widerlegen. Der Widerspruch trifft die **Surjektivität** — und damit die behauptete Bijektion.
- **Falle:** Die Gleichmächtigkeit von $\mathbb{R}$ und $\mathcal{P}(\mathbb{N})$ unterschlagen. Sie folgt über Dualdarstellungen; die Mehrdeutigkeit bei abbrechenden Brüchen behebt man durch eine kanonische Wahl (keine $999\ldots$).
- **Falle:** Cantors Satz mit „es gibt keine größte Menge“ verwechseln — das ist eine Folgerung, nicht der Satz.

## Selbsttest

> [!question]- Ist $\mathcal{P}(\mathbb{N})$ abzählbar?
> Nein. Cantor: $|\mathbb{N}| < |\mathcal{P}(\mathbb{N})|$. Also überabzählbar.

> [!question]- Warum ist $D$ eine Teilmenge von $M$?
> Weil $D$ alle $x \in M$ sammelt, die eine bestimmte Eigenschaft haben. Damit ist $D \subseteq M$, also $D \in \mathcal{P}(M)$.

> [!question]- Wo genau entsteht der Widerspruch?
> Aus $f(d) = D$ folgt $d \in D \iff d \notin f(d) \iff d \notin D$. Eine Aussage, die zu ihrer eigenen Negation äquivalent ist, ist unmöglich.

## Verknüpfungen

- Braucht: [[Abzählbarkeit]], [[Potenzmenge]], [[Diagonalisierung]]
- Führt zu: [[Mächtigkeit]], [[Abzählbarkeit]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03a_Relationen.md`

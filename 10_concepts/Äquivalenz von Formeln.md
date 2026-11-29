---
title: "Äquivalenz von Formeln"
aliases: ["logical equivalence", "Formeläquivalenz"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.1"
sisyphus: "ws26/Logik/Vorlesungen/A.1. Syntax & Semantik.md"
requires: ["[[Wahrheitstabelle]]", "[[Tautologie]]"]
leads_to: ["[[Normalform]]", "[[Beweis]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.1

# Äquivalenz von Formeln

**In einem Satz.** Zwei Formeln sind äquivalent, wenn sie unter jeder Belegung denselben Wahrheitswert haben.

## Lesen & Schreiben

- Liest man: „$\varphi$ ist äquivalent zu $\psi$“, „$\varphi \equiv \psi$“
- Symbol: $\equiv$ (Metasprache) im Gegensatz zu $\leftrightarrow$ (Junktor in der Formel)
- Englisch: logical equivalence
- Nicht verwechseln mit: [[Junktor]] $\leftrightarrow$ — das ist ein Bauteil, $\equiv$ ist eine Aussage **über** zwei Formeln

## Definition

> [!abstract] Äquivalenz
> Zwei Formeln $\varphi$ und $\psi$ heißen **äquivalent**, geschrieben $\varphi \equiv \psi$, wenn für jede Belegung der gemeinsamen Variablen gilt:
> $$
> \varphi \text{ ist wahr} \iff \psi \text{ ist wahr}.
> $$
> Äquivalent dazu: $\varphi \leftrightarrow \psi$ ist eine [[Tautologie]].

## Bild

$\leftrightarrow$ ist ein Werkzeug **im** Satz, $\equiv$ ist ein Urteil **über** zwei Sätze. Wer „$\varphi \leftrightarrow \psi$“ schreibt, baut eine neue Formel. Wer „$\varphi \equiv \psi$“ schreibt, behauptet, dass zwei Formeln dasselbe leisten — und muss das begründen, meist mit einer [[Wahrheitstabelle]].

## Beispiele

> [!example] De Morgan
> $$
> \neg(A \land B) \equiv \neg A \lor \neg B
> $$
> Beide Seiten sind genau dann wahr, wenn mindestens eine der beiden Aussagen falsch ist.

> [!example] Implikation umschreiben
> $$
> A \to B \equiv \neg A \lor B
> $$
> Das ist die nützlichste Umformung der Aussagenlogik: Sie macht aus einer Implikation eine Disjunktion, mit der man leichter rechnen kann.

> [!example] Doppelte Negation
> $\neg\neg A \equiv A$.

> [!failure] Keine Äquivalenz
> $A \to B$ und $B \to A$ sind **nicht** äquivalent. Für $A = f$, $B = w$ ist die erste wahr und die zweite falsch. Das ist die Umkehrung, keine Kontraposition — siehe [[Kontraposition]].

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Vereinfache $\varphi$“ — erlaubt sind nur äquivalente Umformungen. Jede Zeile muss begründet werden (De Morgan, Distributivität, Implikationsauflösung).
- **Falle:** $\leftrightarrow$ und $\equiv$ austauschbar verwenden. In einer Formel ist $\leftrightarrow$ erlaubt, als Behauptung über Formeln nicht.
- **Falle:** Aus „$\varphi \equiv \psi$“ folgt nicht „$\varphi$ und $\psi$ sind wahr“. Beide können falsch sein.
- **Falle:** Ersetzung ist nur **in** Formeln erlaubt: Ist $\varphi \equiv \psi$, darf man $\varphi$ durch $\psi$ in jeder größeren Formel ersetzen, ohne den Wahrheitswert zu ändern.

## Selbsttest

> [!question]- Ist $\varphi \equiv \psi$ dasselbe wie $\varphi \leftrightarrow \psi$?
> Nein. $\varphi \leftrightarrow \psi$ ist eine Formel, die wahr oder falsch sein kann. $\varphi \equiv \psi$ behauptet, dass diese Formel unter **jeder** Belegung wahr ist.

> [!question]- Warum ist $\equiv$ eine Äquivalenzrelation?
> Reflexiv, symmetrisch, transitiv — weil „gleicher Wahrheitswert unter jeder Belegung“ eine Gleichheit ist.

> [!question]- Vereinfache $\neg(A \lor \neg B)$.
> De Morgan: $\neg A \land \neg\neg B \equiv \neg A \land B$.

## Verknüpfungen

- Braucht: [[Wahrheitstabelle]], [[Tautologie]]
- Führt zu: [[Normalform]], [[Beweis]], [[Kontraposition]]
- In Sisyphus: `ws26/Logik/Vorlesungen/A.1. Syntax & Semantik.md`

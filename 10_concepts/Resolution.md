---
title: "Resolution"
aliases: ["resolution", "Resolvente", "Resolutionskalkül"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.2 (Resolution folgt)"
sisyphus: "ws26/Logik/Vorlesungen/A.2. Modellierung, Äquivalenzen und Normalformen.md"
requires: ["[[Normalform]]", "[[Erfüllbarkeit]]"]
leads_to: ["[[Beweis]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.2 — Resolution ist in den Sisyphus-Notizen noch nicht erfasst

# Resolution

**In einem Satz.** Resolution ist ein Beweisverfahren, das aus zwei Klauseln eine Resolvente bildet, bis die leere Klausel entsteht.

## Lesen & Schreiben

- Liest man: „resolviere $C_1$ und $C_2$ über $A$“
- Notation: $C_1 \vee A$, $C_2 \vee \neg A$ $\;\rightsquigarrow\;$ $C_1 \vee C_2$
- $\square$ heißt **leere Klausel** und steht für Unerfüllbarkeit
- Englisch: resolution, resolvent

## Definition

> [!abstract] Resolutionsregel
> Enthält Klausel $C_1$ das Literal $A$ und Klausel $C_2$ das Literal $\neg A$, so ist
> $$
> \frac{C_1 \lor A \qquad C_2 \lor \neg A}{C_1 \lor C_2}
> $$
> eine **Resolvente**. $A$ und $\neg A$ heißen **komplementär**.
>
> Ein Resolutionsbeweis zeigt die **Unerfüllbarkeit** einer Klauselmenge: Man leitet schrittweise Resolventen ab, bis $\square$ entsteht.

## Bild

Resolution ist das Ausschließen von Fällen. $C_1 \lor A$ sagt: „$C_1$ oder $A$“. $C_2 \lor \neg A$ sagt: „$C_2$ oder nicht $A$“. Egal ob $A$ wahr ist — in beiden Fällen muss $C_1$ oder $C_2$ gelten. Der Fall $A$ wird eliminiert.

Deshalb ist Resolution ein **Widerlegungsverfahren**: Man zeigt nicht „$\varphi$ gilt“, sondern „$\neg\varphi$ ist unerfüllbar“.

## Beispiele

> [!example] Unerfüllbare Klauselmenge
> Klauseln: $(A \lor B)$, $(\neg A \lor C)$, $(\neg B \lor C)$, $(\neg C)$.
>
> 1. $(A \lor B)$ und $(\neg A \lor C)$ über $A$ $\;\rightsquigarrow\;$ $(B \lor C)$
> 2. $(B \lor C)$ und $(\neg B \lor C)$ über $B$ $\;\rightsquigarrow\;$ $(C)$
> 3. $(C)$ und $(\neg C)$ über $C$ $\;\rightsquigarrow\;$ $\square$
>
> Die leere Klausel ist abgeleitet — die Menge ist unerfüllbar.

> [!example] Tautologie beweisen
> Um $\varphi$ zu beweisen, resolviere die Klauseln von $\neg\varphi$. Entsteht $\square$, ist $\neg\varphi$ unerfüllbar, also $\varphi$ eine Tautologie.

> [!failure] Keine Resolution
> $(A \lor B)$ und $(\neg A \lor \neg B)$ lassen sich über $A$ zu $(B \lor \neg B)$ resolvieren. Das ist eine Tautologie und liefert **nichts** — kein Schritt in Richtung $\square$. Nicht jede Resolution ist ein Fortschritt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige per Resolution, dass $\varphi$ allgemeingültig ist.“ — erst $\neg\varphi$ negieren, in KNF bringen, dann resolvieren.
- **Falle:** Vergessen zu negieren. Resolution beweist Unerfüllbarkeit; wer $\varphi$ direkt in Klauseln schreibt, zeigt die falsche Richtung.
- **Falle:** KNF nicht hergestellt. Auf Formeln mit $\to$, $\leftrightarrow$ oder Negation vor Klammern ist die Regel nicht anwendbar.
- **Falle:** Nur komplementäre Literale resolvieren. $(A \lor B)$ und $(C \lor D)$ haben keine Resolvente.
- **Falle:** Die Resolvente ist eine **Folgerung** der beiden Klauseln, keine äquivalente Umformung. Man ersetzt die Elternklauseln nicht, man fügt die Resolvente hinzu.

## Selbsttest

> [!question]- Was bedeutet die leere Klausel $\square$?
> Unerfüllbarkeit. Sie ist die Disjunktion über null Literale und damit immer falsch.

> [!question]- Warum reicht es, $\neg\varphi$ zu widerlegen?
> Weil $\varphi$ genau dann allgemeingültig ist, wenn $\neg\varphi$ unerfüllbar ist.

> [!question]- Ist $(B \lor \neg B)$ eine nützliche Resolvente?
> Nein. Sie ist eine Tautologie und damit immer wahr — sie trägt keine Information und bringt den Beweis nicht voran.

## Verknüpfungen

- Braucht: [[Normalform]], [[Erfüllbarkeit]]
- Führt zu: [[Beweis]], [[Tautologie]]
- In Sisyphus: `ws26/Logik/Vorlesungen/A.2. Modellierung, Äquivalenzen und Normalformen.md`

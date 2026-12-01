---
title: "Resolution"
aliases: ["resolution", "Resolvente", "Resolutionskalkül", "resolution calculus"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.3 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_A3_Erfuellbarkeit-aussagenlogischer-Formeln.pdf"
requires: ["[[Normalform]]", "[[Erfüllbarkeit]]"]
leads_to: ["[[Beweisbarkeit]]", "[[Vollständigkeitssatz]]", "[[Folgerung]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.3 (WS26/27)

# Resolution

**In einem Satz.** Resolution ist ein Beweisverfahren, das aus zwei Klauseln eine Resolvente bildet, bis die leere Klausel entsteht.

## Lesen & Schreiben

- Liest man: „resolviere $K_1$ und $K_2$ über $L$“, „$K$ ist Resolvente von $K_1$ und $K_2$“
- Notation: $K_1, K_2 \;\rightsquigarrow\; K$; $\square$ ist die **leere Klausel**
- Eine KNF-Formel wird durch ihre **Klauselmenge** $K(\varphi)$ dargestellt: Klauseln sind Mengen von Literalen, Reihenfolge und Mehrfachvorkommen sind irrelevant
- Englisch: resolution, resolvent, resolution calculus
- Nicht verwechseln mit: [[Erfüllbarkeit]] — Resolution ist ein syntaktischer Test für Unerfüllbarkeit

## Definition

> [!abstract] Resolutionskalkül
> Seien $K_1, K_2$ Klauseln. Eine Klausel $K$ heißt **Resolvente** von $K_1$ und $K_2$, falls es ein Literal $L$ gibt mit
> - $L \in K_1$ und $\neg L \in K_2$ und
> - $K = (K_1 \setminus \{L\}) \cup (K_2 \setminus \{\neg L\})$.
>
> Ein **Resolutionsschritt** bildet eine solche Resolvente; eine Folge von Resolutionsschritten ist ein **Resolutionsbeweis**. Der **Resolutionskalkül** ist die Menge dieser syntaktischen Regeln. $\mathrm{Res}(K)$ bezeichnet $K$ zusammen mit allen Resolventen zweier Klauseln aus $K$, und $\mathrm{Res}^\infty(K)$ die Vereinigung aller Iterationen.

> [!info] Resolutionslemma (A.3.2)
> Seien $K_1, K_2 \in K$ und sei $K$ eine Resolvente von $K_1$ und $K_2$. Dann erfüllt jede Belegung, die $K_1$ und $K_2$ erfüllt, auch $K$. Insbesondere ist $K$ genau dann erfüllbar, wenn $K \cup \{K\}$ erfüllbar ist.

> [!info] Resolutionssatz (A.3.3)
> Eine endliche Klauselmenge $K$ ist genau dann unerfüllbar, wenn $\square \in \mathrm{Res}^\infty(K)$.
> - **Korrektheit:** $\square \in \mathrm{Res}^\infty(K) \Rightarrow K$ ist unerfüllbar.
> - **Vollständigkeit:** $K$ unerfüllbar $\Rightarrow \square \in \mathrm{Res}^\infty(K)$.

## Bild

Resolution ist das Ausschließen von Fällen. $K_1$ sagt „$L$ oder Rest“, $K_2$ sagt „nicht $L$ oder anderer Rest“. Egal ob $L$ wahr ist — in beiden Fällen muss einer der Reste gelten. Der Fall $L$ wird eliminiert. Deshalb ist Resolution ein **Widerlegungsverfahren**: Man zeigt nicht „$\varphi$ gilt“, sondern „$\neg\varphi$ ist unerfüllbar“.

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
> Um $\varphi$ zu beweisen, resolviere die Klauseln von $\neg\varphi$. Entsteht $\square$, ist $\neg\varphi$ unerfüllbar, also $\varphi$ allgemeingültig. Beispiel: $\neg(A \lor \neg A)$ ergibt $\{A\}$ und $\{\neg A\}$, ein Schritt liefert $\square$.

> [!example] Resolutionsalgorithmus
> $K := K(\varphi)$; wiederhole $K' := K$, $K := \mathrm{Res}(K')$, bis $K = K'$ oder $\square \in K$. Aus $n$ Variablen lassen sich höchstens $4^n$ Klauseln bilden, also terminiert das Verfahren. Ausgabe „unerfüllbar“, falls $\square \in K$, sonst „erfüllbar“.

> [!failure] Keine leere Klausel
> $\{A, B\}$ und $\{\neg A, \neg B\}$ lassen sich über $A$ zu $\{B, \neg B\}$ und über $B$ zu $\{A, \neg A\}$ resolvieren. Beides sind Tautologien; $\square$ entsteht nicht. Die Menge ist erfüllbar, und die Resolution liefert keinen Widerspruch.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige per Resolution, dass $\varphi$ allgemeingültig ist.“ — $\neg\varphi$ negieren, in KNF bringen, resolvieren.
- **Aufgabentyp:** „Zeige $\Gamma \models \psi$.“ — $\Gamma \cup \{\neg\psi\}$ auf Unerfüllbarkeit prüfen.
- **Falle:** Vergessen zu negieren. Resolution beweist Unerfüllbarkeit; wer $\varphi$ direkt in Klauseln schreibt, zeigt die falsche Richtung.
- **Falle:** KNF nicht hergestellt. Auf Formeln mit $\Rightarrow$, $\leftrightarrow$ oder Negation vor Klammern ist die Regel nicht anwendbar.
- **Falle:** Nur komplementäre Literale resolvieren. $(A \lor B)$ und $(C \lor D)$ haben keine Resolvente.
- **Falle:** Die Resolvente ist eine **Folgerung** der beiden Klauseln, keine äquivalente Umformung. Man ersetzt die Elternklauseln nicht, man fügt die Resolvente hinzu.
- **Falle:** Korrektheit und Vollständigkeit vertauschen. Korrektheit: $\square$ herleitbar $\Rightarrow$ unerfüllbar. Vollständigkeit: unerfüllbar $\Rightarrow$ $\square$ herleitbar.
- **Falle:** Vollständigkeit mit Effizienz verwechseln. Der Resolutionsalgorithmus ist vollständig, hat aber im schlechtesten Fall exponentielle Laufzeit.

## Selbsttest

> [!question]- Was bedeutet die leere Klausel $\square$?
> Unerfüllbarkeit. Sie ist die Disjunktion über null Literale und damit immer falsch.

> [!question]- Warum reicht es, $\neg\varphi$ zu widerlegen?
> Weil $\varphi$ genau dann allgemeingültig ist, wenn $\neg\varphi$ unerfüllbar ist. Der Resolutionssatz macht daraus einen syntaktischen Test.

> [!question]- Ist $(B \lor \neg B)$ eine nützliche Resolvente?
> Nein. Sie ist eine Tautologie und damit immer wahr — sie trägt keine Information und bringt den Beweis nicht voran.

## Verknüpfungen

- Braucht: [[Normalform]], [[Erfüllbarkeit]]
- Führt zu: [[Beweisbarkeit]], [[Vollständigkeitssatz]], [[Folgerung]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_A3_Erfuellbarkeit-aussagenlogischer-Formeln.pdf`

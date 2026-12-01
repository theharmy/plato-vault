---
title: "Substitution"
aliases: ["substitution", "Substitutionen", "Einsetzung", "Grundsubstitution"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. C.1 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_C1_Grundlagen-der-Praedikatenlogik.pdf"
requires: ["[[Term]]", "[[Freie und gebundene Variablen]]"]
leads_to: ["[[Normalform]]", "[[Resolution]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. C.1 (WS26/27)

# Substitution

**In einem Satz.** Eine Substitution ersetzt freie Variablen durch Terme, wobei gebundene Variablen unberührt bleiben.

## Lesen & Schreiben

- Liest man: „$\sigma = \{x_1 \mapsto t_1,\dots,x_k \mapsto t_k\}$“ als „ersetze $x_i$ durch $t_i$“; „$\sigma(\varphi)$“ als „$\varphi$ nach der Substitution“.
- Alternative Schreibweise: $\varphi[x := t]$ für die Einsetzung eines einzelnen Terms.
- $\sigma$ ist eine partielle Abbildung von Variablen auf Terme; für nicht aufgelistete Variablen ist $\sigma$ undefiniert.
- Synonyme: Einsetzung, Variablenersetzung · englisch: substitution
- Nicht verwechseln mit: [[Freie und gebundene Variablen]] — die Substitution ersetzt nur freie Vorkommen, die Bindung entscheidet, welche das sind.

## Definition

> [!abstract] Substitution
> Eine prädikatenlogische Substitution ist eine partielle Funktion $\sigma \colon PV \rightharpoonup PT$, die jeder Variablen einen Term zuordnet. Für eine Formel $\varphi$ bezeichnet $\sigma(\varphi)$ die Formel, die durch **simultane** Ersetzung aller freien Vorkommen von Variablen $x$ durch $\sigma(x)$ entsteht; Variablen mit undefiniertem $\sigma(x)$ bleiben unverändert.
>
> $\sigma$ heißt **Grundsubstitution**, wenn $\sigma(x)$ für kein $x$ eine Variable enthält.
>
> Bestandteile:
> - **Definitionsbereich**: die endlich vielen Variablen, die tatsächlich ersetzt werden.
> - **Terme** $\sigma(x)$: dürfen selbst Variablen und Funktionsanwendungen enthalten.
> - **Simultanität**: alle Ersetzungen greifen auf das ursprüngliche $\varphi$ zu, nicht auf das Zwischenergebnis.

> [!info] Einordnung und Varianten
> C.1 führt Terme, Formeln und Semantik ein, behandelt aber keine Substitution. Die Definition oben folgt dem späteren Kapitel des Skripts; die Bedingung „capture-avoiding“ ist eine übliche Ergänzung, die dort nicht ausformuliert wird. **Capture-avoiding** heißt: Enthält $\sigma(x)$ eine Variable $y$, die an der Einsetzstelle durch einen Quantor gebunden würde, so werden die gebundenen Variablen vorher umbenannt. Verwendet wird eine frische Variable, die in $\varphi$ und in allen $\sigma(x)$ nicht vorkommt. Die Umbenennung selbst ändert die Bedeutung nicht.

## Bild

Eine Substitution ist ein formulargestütztes Ausfüllen: In jedes freie Feld mit der Beschriftung $x$ wird derselbe Term eingetragen, und zwar auf allen Feldern gleichzeitig. Gebundene Felder gehören dem Formular selbst und werden nicht ausgefüllt. Capture-avoiding bedeutet, dass ein eingetragener Term keine Namenskollision mit einem Raum erzeugt, in den er hineingeschoben wird — im Zweifel wird der Raum umbenannt, nicht der Eintrag verbogen.

## Beispiele

> [!example] Einzelne Ersetzung
> Sei $L = \neg R(x,y,x)$ und $\sigma = \{y \mapsto g(b)\}$. Dann ist
> $$\sigma(L) = \neg R(x, g(b), x).$$
> Nur das Vorkommen von $y$ wird ersetzt; $x$ ist nicht im Definitionsbereich und bleibt stehen.

> [!example] Simultane Ersetzung
> Für $\sigma = \{x \mapsto f(y),\, y \mapsto g(b)\}$ gilt
> $$\sigma(\neg R(x,y,x)) = \neg R(f(y), g(b), f(y)).$$
> Beide Vorkommen von $x$ erhalten denselben Term. Das $y$ in $f(y)$ stammt aus dem eingesetzten Term und wird nicht noch einmal durch $g(b)$ ersetzt.

> [!example] Capture vermeiden
> Sei $\varphi = \exists y\, R(x,y)$ und $\sigma = \{x \mapsto y\}$. Naiv entstünde $\exists y\, R(y,y)$: Das eingesetzte $y$ wäre gebunden, die Aussage änderte sich. Korrekt wird zuerst der Quantor umbenannt:
> $$\sigma(\exists y\, R(x,y)) = \exists z\, R(y,z)$$
> mit frischem $z$. Jetzt bleibt das eingesetzte $y$ frei.

> [!failure] Keine Substitution
> $\sigma = \{x \mapsto y, y \mapsto a\}$ nacheinander anzuwenden ergibt $R(a,a)$ statt $R(y,a)$. Die Ersetzungen sind simultan; wer sie hintereinander ausführt, ersetzt auch die gerade eingesetzte Variable und verfälscht das Ergebnis.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** $\sigma(\varphi)$ berechnen — Definitionsbereich festhalten, alle freien Vorkommen gleichzeitig ersetzen, dann auf Capture prüfen.
- **Falle:** Sequenziell statt simultan ersetzen. $\{x \mapsto y, y \mapsto a\}$ liefert $R(y,a)$, nicht $R(a,a)$.
- **Falle:** Capture übersehen. Enthält der eingesetzte Term eine Variable, die am Zielort gebunden ist, musst du den Quantor umbenennen, sonst ändert sich die Bedeutung.
- **Falle:** Gebundene Vorkommen mitersetzen. $\sigma$ greift nur auf freie Vorkommen zu; $\forall x\, P(x)$ bleibt bei $\sigma = \{x \mapsto c\}$ unverändert.
- **Falle:** Grundsubstitution mit beliebiger Substitution verwechseln. „Grund“ heißt, dass kein $\sigma(x)$ eine Variable enthält.

## Selbsttest

> [!question]- Was ergibt $\{x \mapsto c\}$ auf $\forall x\, R(x) \wedge R(x)$?
> $\forall x\, R(x) \wedge R(c)$. Das gebundene $x$ bleibt, das freie in $R(x)$ wird ersetzt.

> [!question]- Warum ist $\{x \mapsto y\}$ auf $\exists y\, R(x,y)$ nicht direkt anwendbar?
> Das eingesetzte $y$ geriete in den Bereich von $\exists y$ und würde gebunden. Erst nach Umbenennung des Quantors, etwa zu $\exists z$, ist die Substitution capture-avoiding.

> [!question]- Ist $\{x \mapsto f(y), y \mapsto c\}$ eine Grundsubstitution?
> Nein. $\sigma(x) = f(y)$ enthält die Variable $y$. Eine Grundsubstitution verlangt variablenfreie Terme für alle definierten Stellen.

## Verknüpfungen

- Braucht: [[Term]], [[Freie und gebundene Variablen]]
- Führt zu: [[Normalform]], [[Resolution]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_C1_Grundlagen-der-Praedikatenlogik.pdf`

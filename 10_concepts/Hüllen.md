---
title: "Hüllen"
aliases: ["closure", "reflexive Hülle", "transitive Hülle", "symmetrische Hülle"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03a"
sisyphus: "ws26/MafI1/Vorlesungen/03a_Relationen.md"
requires: ["[[Relation]]", "[[Menge]]", "[[Komposition]]"]
leads_to: ["[[Äquivalenzrelation]]", "[[Weg und Zyklus]]", "[[Ordnungsrelation]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03a

# Hüllen

**In einem Satz.** Die Hülle einer Relation ist die kleinste Relation, die die geforderte Eigenschaft hat.

## Lesen & Schreiben

- Liest man: „die reflexive Hülle von $R$“, geschrieben $r(R)$; analog $s(R)$, $t(R)$
- Symbole: $\Delta_A = \{(x,x) \mid x \in A\}$, $R^{-1}$, $R^k = R \circ \dots \circ R$
- Synonyme: Abschluss, closure · englisch: reflexive / symmetric / transitive closure
- Nicht verwechseln mit: [[Komposition]] — $R \circ R$ ist ein Schritt der transitiven Hülle, nicht die Hülle selbst

## Definition

> [!abstract] Hülle
> Sei $R \subset A \times A$ und $E$ eine Eigenschaft von Relationen (reflexiv, symmetrisch, transitiv). Eine Relation $R'$ ist eine **$E$-Hülle von $R$**, wenn
> 1. $R \subseteq R'$,
> 2. $R'$ die Eigenschaft $E$ hat,
> 3. $R'$ unter allen Relationen mit 1. und 2. die kleinste ist, also $R' \subseteq S$ für jede Relation $S \supseteq R$ mit $E$.
>
> Bestandteile:
> - **reflexive Hülle:** $r(R) = R \cup \Delta_A$
> - **symmetrische Hülle:** $s(R) = R \cup R^{-1}$
> - **transitive Hülle:** $t(R) = \bigcup_{k \ge 1} R^k$; für endliches $A$ mit $|A| = n$ genügt $t(R) = R \cup R^2 \cup \dots \cup R^n$

> [!info] Varianten
> Manche Texte nennen $t(R)$ die „erreichbare“ Relation und schreiben $R^+$; die reflexive-transitive Hülle $R^* = r(t(R))$ heißt dann Pfadrelation. Beide Schreibweisen meinen dieselbe Menge.

## Bild

Die Hülle ist das **Auffüllen eines Häkchenmusters bis zur Regelkonformität**: Für Reflexivität kommen alle Diagonalfelder dazu, für Symmetrie zu jedem Häkchen das gespiegelte, für Transitivität jede Abkürzung über eine Zwischenstation. Man fügt nur hinzu, was die Eigenschaft erzwingt — deshalb „kleinste“. Bei Transitivität kann ein einziger Durchgang zu wenig sein: neue Häkchen erzeugen neue Ketten, also wird wiederholt, bis nichts mehr dazukommt.

## Beispiele

> [!example] Alle drei Hüllen einer Kette
> Sei $A = \{1,2,3\}$ und $R = \{(1,2),(2,3)\}$. Dann
> $$r(R) = R \cup \{(1,1),(2,2),(3,3)\},$$
> $$s(R) = R \cup \{(2,1),(3,2)\},$$
> $$t(R) = R \cup \{(1,3)\} = \{(1,2),(2,3),(1,3)\}.$$
> Die Diagonale wird für **alle** Elemente von $A$ ergänzt, auch für $3$, das in $R$ nur als zweite Komponente vorkommt.

> [!example] Transitive Hülle als Erreichbarkeit
> Sei $R = \{(1,2),(2,3),(3,4)\}$ auf $A = \{1,2,3,4\}$. Dann ist
> $$t(R) = R \cup \{(1,3),(2,4)\} \cup \{(1,4)\},$$
> also kommen $(1,3)$ aus $R^2$, $(2,4)$ aus $R^2$ und $(1,4)$ aus $R^3$ hinzu. $t(R)$ enthält genau die Paare $(x,y)$, für die ein Weg von $x$ nach $y$ existiert.

> [!example] Äquivalenzhülle
> Sei $R = \{(1,2),(3,2)\}$ auf $A = \{1,2,3\}$. Reflexiv, symmetrisch und transitiv gemacht:
> $$s(r(R)) = \{(1,1),(2,2),(3,3),(1,2),(2,1),(3,2),(2,3)\},$$
> und $t$ ergänzt $(1,3)$ und $(3,1)$. Ergebnis ist $A \times A$: Alle drei Elemente liegen in einer Klasse. Die Äquivalenzhülle ist stets die von $R$ erzeugte Äquivalenzrelation.

> [!failure] „Hülle“ ohne „enthält $R$“
> Die leere Relation ist symmetrisch und transitiv und in jeder anderen enthalten — sie wäre sonst die Hülle jeder Relation. Deshalb gehört Bedingung 1 zwingend dazu: gesucht ist die kleinste Relation **oberhalb von** $R$, nicht die kleinste überhaupt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** $r(R)$, $s(R)$, $t(R)$ für eine kleine Relation explizit angeben und die Paare begründen.
- **Aufgabentyp:** Zeigen, dass eine angegebene Hülle tatsächlich minimal ist — meist über $R' \subseteq S$ für beliebiges geeignetes $S$.
- **Falle:** Diagonale nur für Elemente aus $R$ ergänzen. $r(R)$ verlangt $(x,x)$ für jedes $x \in A$.
- **Falle:** Bei der transitiven Hülle nur $R \cup R^2$ nehmen. Ketten der Länge $3$ brauchen $R^3$; bei $|A| = n$ genügt $R^n$, weil ein kürzester Weg keine Ecke wiederholt.
- **Falle:** „minimal“ und „kleinst“ verwechseln. Mehrere minimale Relationen mit der Eigenschaft können existieren; die Hülle ist eindeutig und in allen enthalten.
- **Falle:** Reihenfolge der Hüllen für bare Münze nehmen. $r(s(R)) = s(r(R))$ gilt, aber $t(s(R))$ und $s(t(R))$ können verschieden sein; für die Äquivalenzhülle rechnet man $r$, $s$, $t$ nacheinander und prüft am Ende alle drei Eigenschaften.

## Selbsttest

> [!question]- Warum ist die kleinste Relation mit einer Eigenschaft ohne „enthält $R$“ nutzlos?
> Weil die leere Relation symmetrisch und transitiv ist. Sie wäre für jedes $R$ die kleinste und würde nichts über $R$ aussagen.

> [!question]- Warum genügt bei $|A| = n$ die Vereinigung bis $R^n$?
> Jedes Paar in $t(R)$ hat einen kürzesten Weg ohne wiederholte Ecken. Ein solcher Weg hat höchstens $n-1$ Kanten, also liegt das Paar schon in einem $R^k$ mit $k \le n-1$.

> [!question]- Ist die transitive Hülle einer symmetrischen Relation wieder symmetrisch?
> Ja. Mit $(x,y) \in R^k$ liegt auch $(y,x)$ in $R^k$, weil sich jeder Weg umdrehen lässt. Also ist $t(R)$ symmetrisch, und $t(s(R))$ ist bereits eine Äquivalenzrelation, sobald man $r$ ergänzt.

## Verknüpfungen

- Braucht: [[Relation]], [[Menge]], [[Komposition]]
- Führt zu: [[Äquivalenzrelation]], [[Weg und Zyklus]], [[Ordnungsrelation]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03a_Relationen.md`

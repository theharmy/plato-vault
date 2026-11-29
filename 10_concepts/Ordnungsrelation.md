---
title: "Ordnungsrelation"
aliases: ["partial order", "partielle Ordnung", "totale Ordnung", "Halbordnung"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03a"
sisyphus: "ws26/MafI1/Vorlesungen/03a_Relationen.md"
requires: ["[[Relation]]", "[[Menge]]", "[[Potenzmenge]]"]
leads_to: ["[[Hüllen]]", "[[Wohlordnung]]", "[[Teilbarkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03a

# Ordnungsrelation

**In einem Satz.** Eine Ordnungsrelation ist reflexiv, antisymmetrisch und transitiv.

## Lesen & Schreiben

- Liest man: „$x$ ist kleiner oder gleich $y$“, geschrieben $x \le y$ oder $x \sqsubseteq y$
- Symbole: $\le$, $\sqsubseteq$, $\subseteq$, $\mid$; strikt: $x < y :\iff x \le y \land x \neq y$
- Synonyme: partielle Ordnung, Halbordnung; total: lineare Ordnung · englisch: partial order, total order
- Nicht verwechseln mit: [[Äquivalenzrelation]] — dort Symmetrie, hier Antisymmetrie

## Definition

> [!abstract] Partielle Ordnung — Def 1.42
> Sei $R \subset X \times X$ homogen. $R$ heißt **partielle Ordnung**, wenn sie
> - **reflexiv** ist: $\forall x \in X : (x,x) \in R$,
> - **antisymmetrisch** ist: $\forall x,y \in X : (x,y) \in R \land (y,x) \in R \Rightarrow x = y$,
> - **transitiv** ist: $\forall x,y,z \in X : (x,y) \in R \land (y,z) \in R \Rightarrow (x,z) \in R$.
>
> Bestandteile:
> - $(X, \le)$ heißt **partiell geordnete Menge**
> - $x, y$ heißen **vergleichbar**, wenn $x \le y$ oder $y \le x$ gilt
> - Ist jedes Paar vergleichbar, heißt die Ordnung **total** (Def 1.43)

> [!info] Varianten
> In dieser Definition sind Ordnungen reflexiv, also nicht-strikt. Deshalb ist $<$ auf $\mathbb{Z}$ **keine** Ordnung; erst $\le$ ist eine. Andere Texte nennen $<$ eine strenge Ordnung und definieren sie separat.

## Bild

Eine Ordnung ist ein **Stammbaum ohne Zyklen**: $x \le y$ heißt „$x$ kommt vor $y$“ oder „$x$ ist unter $y$“. Antisymmetrie verbietet, dass zwei verschiedene Elemente wechselseitig vor einander liegen; Transitivität erlaubt Abkürzungen. Partiell heißt: Nicht jedes Paar muss vergleichbar sein — zwei Äste können nebeneinander stehen, ohne dass einer vor dem anderen kommt. Total heißt: eine einzige Kette ohne unvergleichbare Paare.

## Beispiele

> [!example] $\le$ auf $\mathbb{Z}$ ist total
> Reflexiv und transitiv ist klar. Antisymmetrie: aus $x \le y$ und $y \le x$ folgt $x = y$. Total: für je zwei ganze Zahlen $x,y$ gilt $x \le y$ oder $y \le x$. Also ist $(\mathbb{Z}, \le)$ eine totale Ordnung.

> [!example] Teilmengenrelation ist nur partiell
> Auf $X = \mathcal{P}(\{1,2,3\})$ sei $A \sqsubseteq B :\iff A \subseteq B$.
> - Reflexiv: $A \subseteq A$.
> - Antisymmetrisch: aus $A \subseteq B$ und $B \subseteq A$ folgt $A = B$.
> - Transitiv: aus $A \subseteq B \subseteq C$ folgt $A \subseteq C$.
>
> Aber $\{1\}$ und $\{2\}$ sind unvergleichbar: keine der beiden Mengen enthält die andere. Also ist $\sqsubseteq$ partiell und nicht total.

> [!example] Teilbarkeit auf $\mathbb{N}_{\ge 1}$
> $a \mid b$ ist reflexiv ($a \mid a$), transitiv (aus $a \mid b$ und $b \mid c$ folgt $a \mid c$) und antisymmetrisch ($a \mid b$ und $b \mid a$ erzwingt $a = b$). $2$ und $3$ sind unvergleichbar, also keine totale Ordnung.

> [!failure] „$<$“ ist keine Ordnung
> Auf $\mathbb{Z}$ ist $<$ transitiv und antisymmetrisch, aber nicht reflexiv: $3 < 3$ gilt nicht. Nach der Definition der Vorlesung fehlt damit eine der drei geforderten Eigenschaften, also ist $<$ keine Ordnung — wohl aber die strikte Variante von $\le$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Die drei Eigenschaften nachweisen; Antisymmetrie oft durch Kürzen oder Gleichheit der Mengen.
- **Aufgabentyp:** Unvergleichbare Paare finden, um „nicht total“ zu zeigen — ein Paar genügt.
- **Falle:** Antisymmetrie mit „nicht symmetrisch“ verwechseln. Antisymmetrie ist eine Implikation, keine Verneinung der Symmetrie.
- **Falle:** Totalität falsch formalisieren. Total heißt $\forall x,y : x \le y \lor y \le x$, nicht $R = X \times X$.
- **Falle:** Strikte und nicht-strikte Variante mischen. Wer $<$ prüft, findet keine Reflexivität und erklärt die Relation vorschnell für ungültig.
- **Falle:** Bei $\subseteq$ auf $\mathcal{P}(\emptyset)$ ist die Ordnung total, weil es nur eine Teilmenge gibt — Sonderfälle prüfen.

## Selbsttest

> [!question]- Warum ist die Teilmengenrelation antisymmetrisch?
> Weil zwei Mengen mit $A \subseteq B$ und $B \subseteq A$ dieselben Elemente haben. Die Extensionalität der Menge liefert $A = B$.

> [!question]- Kann eine Ordnung symmetrisch sein?
> Nur wenn sie die Gleichheit ist. Aus Symmetrie und Antisymmetrie folgt $(x,y) \in R \Rightarrow x = y$, also $R \subseteq {=_X}$; mit Reflexivität folgt $R = {=_X}$.

> [!question]- Ist „$\le$“ auf $\mathbb{Q}$ total?
> Ja. Für zwei Brüche $\frac{a}{b}$ und $\frac{c}{d}$ mit $b,d > 0$ entscheidet das Vorzeichen von $ad - bc$, welche der beiden Ungleichungen gilt.

## Verknüpfungen

- Braucht: [[Relation]], [[Menge]], [[Potenzmenge]]
- Führt zu: [[Hüllen]], [[Wohlordnung]], [[Teilbarkeit]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03a_Relationen.md`

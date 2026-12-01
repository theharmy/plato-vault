---
title: "Lösungsmenge"
aliases: ["solution set", "Lösungsraum", "affiner Unterraum"]
tags: [math/linalg]
status: draft
source: "MafI1 VL19 (WS25)"
sisyphus: "ws26/MafI1/Vorlesungen/WS25/VL19_Lineare-Gleichungssysteme.pdf"
requires: ["[[Lineares Gleichungssystem]]", "[[Kern]]", "[[Untervektorraum]]"]
leads_to: ["[[Homogenes System]]", "[[Gauß-Verfahren]]", "[[Rang]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL19 (WS25) (in WS26 noch nicht gehalten)

# Lösungsmenge

**In einem Satz.** Die Lösungsmenge eines linearen Gleichungssystems ist entweder leer, ein einzelner Punkt oder ein affiner Unterraum.

## Lesen & Schreiben

- Liest man: „die Lösungsmenge von $A\mathbf{x}=\mathbf{b}$“, „Lösungsraum“, „solution set“
- Symbole: $\operatorname{Lös}(A,\mathbf{b})$ · $\mathbf{x}_0+\ker A$ · $\mathbf{x}_0+\mathbf{h}$
- Englisch: solution set · Synonyme: Lösungsraum, Lösungsmenge des Systems
- Nicht verwechseln mit: [[Kern]] — der Kern ist die Lösungsmenge des homogenen Systems, also der Fall $\mathbf{b}=\mathbf{0}$

## Definition

> [!abstract] Lösungsmenge — Def 7.2
> Für $A\in\mathbb{K}^{m\times n}$ und $\mathbf{b}\in\mathbb{K}^m$ heißt
> $$
> \operatorname{Lös}(A,\mathbf{b}):=\{\mathbf{x}\in\mathbb{K}^n \mid A\mathbf{x}=\mathbf{b}\}
> $$
> die **Lösungsmenge** des Systems. Ist $\operatorname{Lös}(A,\mathbf{b})\neq\emptyset$, so heißt das System **lösbar**.
>
> Bestandteile:
> - **Satz 7.5:** Ist $\mathbf{x}_0\in\operatorname{Lös}(A,\mathbf{b})$ eine Lösung, so gilt
> $$
> \operatorname{Lös}(A,\mathbf{b})=\mathbf{x}_0+\ker A=\{\mathbf{x}_0+\mathbf{h} \mid \mathbf{h}\in\ker A\}.
> $$
> - **Korollar 7.6:** Ist $(\mathbf{h}_1,\dots,\mathbf{h}_{n-r})$ eine Basis von $\ker A$ mit $r=\operatorname{rg}A$, so ist
> $$
> \operatorname{Lös}(A,\mathbf{b})=\{\mathbf{x}_0+\lambda_1\mathbf{h}_1+\dots+\lambda_{n-r}\mathbf{h}_{n-r} \mid \lambda_i\in\mathbb{K}\}.
> $$
> - **Affiner Unterraum (Def 7.7):** Eine Teilmenge der Form $\mathbf{x}_0+U$ mit einem Untervektorraum $U$ heißt affiner Unterraum; die leere Menge zählt ebenfalls dazu. Damit ist jede Lösungsmenge affin.

## Bild

Die Lösungsmenge ist ein **verschobener Unterraum**: Man sucht einen einzigen Treffer $\mathbf{x}_0$ und darf dann in alle Richtungen wandern, die das System nicht sieht — das ist der Kern. Ohne Verschiebung geht die affine Menge nur dann durch den Ursprung, wenn $\mathbf{b}=\mathbf{0}$. Deshalb ist „Lösungsmenge = Unterraum“ nur im homogenen Fall richtig; im inhomogenen Fall ist sie ein Unterraum plus einem festen Verschiebungsvektor.

## Beispiele

> [!example] Ein Punkt
> $$
> \begin{aligned}
> x+y &= 3,\\
> x-y &= 1
> \end{aligned}
> \qquad\Longrightarrow\qquad \operatorname{Lös}(A,\mathbf{b})=\{(2,1)\}.
> $$
> Der Rang ist $2$, die Zahl der Unbekannten ebenfalls, also bleibt kein Freiheitsgrad.

> [!example] Eine Ebene
> Für $x+y+z=1$ ist $\operatorname{rg}A=1$ und $n=3$, also $\dim\operatorname{Lös}(A,\mathbf{b})=3-1=2$. Mit $\mathbf{x}_0=(1,0,0)$ und $\ker A=\operatorname{span}\{(-1,1,0),(-1,0,1)\}$ gilt
> $$
> \operatorname{Lös}(A,\mathbf{b})=\{(1,0,0)+s(-1,1,0)+t(-1,0,1) \mid s,t\in\mathbb{R}\}.
> $$

> [!example] Leer
> $$
> \begin{aligned}
> x+y &= 1,\\
> x+y &= 2
> \end{aligned}
> \qquad\Longrightarrow\qquad \operatorname{Lös}(A,\mathbf{b})=\emptyset.
> $$
> Die linken Seiten stimmen überein, die rechten nicht; es gibt keine Partikulärlösung, an die man den Kern anhängen könnte.

> [!failure] Inhomogen und trotzdem Unterraum
> $\operatorname{Lös}(A,\mathbf{b})=\{(2,1)\}$ für $x+y=3$, $x-y=1$ ist kein Untervektorraum: $2\cdot(2,1)=(4,2)$ erfüllt $x+y=6\neq3$. Ein affiner Unterraum ist nur dann ein Unterraum, wenn er den Nullvektor enthält.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** $\operatorname{Lös}(A,\mathbf{b})$ in Parameterform angeben — eine Partikulärlösung und eine Basis von $\ker A$ bestimmen.
- **Aufgabentyp:** zwischen leer, Punkt und höherdimensional entscheiden, ohne die Lösung vollständig zu berechnen: Rang und Konsistenz genügen.
- **Falle:** „Ein Punkt“ mit „eine Lösung pro Gleichung“ verwechseln. Die Lösungsmenge ist eine Teilmenge des $\mathbb{K}^n$, nicht eine Liste von Gleichungslösungen.
- **Falle:** Die Anzahl der Parameter ist $n-\operatorname{rg}A$, nicht $n-m$. Überzählige Gleichungen ändern $n$ nicht.
- **Falle:** Leere Menge und Nullvektor verwechseln. $\{\mathbf{0}\}$ ist ein Punkt, $\emptyset$ enthält gar nichts; nur das homogene System hat immer $\mathbf{0}$ als Lösung.
- **Falle:** Bei einem unlösbaren System trotzdem einen Kern anzuhängen. Ohne Partikulärlösung gibt es keine affine Beschreibung.

## Selbsttest

> [!question]- Warum ist $\operatorname{Lös}(A,\mathbf{b})=\mathbf{x}_0+\ker A$?
> Für $\mathbf{h}\in\ker A$ gilt $A(\mathbf{x}_0+\mathbf{h})=A\mathbf{x}_0+A\mathbf{h}=\mathbf{b}+\mathbf{0}=\mathbf{b}$, also liegt $\mathbf{x}_0+\ker A$ in der Lösungsmenge. Ist umgekehrt $\mathbf{x}$ eine Lösung, so gilt $A(\mathbf{x}-\mathbf{x}_0)=\mathbf{b}-\mathbf{b}=\mathbf{0}$, also $\mathbf{x}-\mathbf{x}_0\in\ker A$.

> [!question]- Wann besteht die Lösungsmenge aus genau einem Punkt?
> Wenn das System lösbar ist und $\operatorname{rg}A=n$ gilt, also $\ker A=\{\mathbf{0}\}$. Dann ist $n-\operatorname{rg}A=0$, und es gibt keinen freien Parameter.

> [!question]- Ist eine Gerade im $\mathbb{R}^2$, die nicht durch den Ursprung geht, Lösungsmenge eines LGS?
> Ja, etwa $x+y=1$. Sie ist ein affiner Unterraum der Dimension $1$, aber kein Untervektorraum, weil $\mathbf{0}$ nicht darauf liegt.

## Verknüpfungen

- Braucht: [[Lineares Gleichungssystem]], [[Kern]], [[Untervektorraum]]
- Führt zu: [[Homogenes System]], [[Gauß-Verfahren]], [[Rang]]
- Karte: [[Lineare Algebra]]
- In Sisyphus: noch nichts

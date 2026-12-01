---
title: Erzeugendensystem
aliases: ["generating set", "Erzeugendensysteme", "Erzeuger", "aufspannende Menge"]
tags: [math/linalg]
status: draft
source: "MafI1 VL08 (WS26/27)"
sisyphus: "ws26/MafI1/Vorlesungen/VL08_lineare-unabhaengigkeit.pdf"
requires: ["[[Spann]]", "[[Vektorraum]]"]
leads_to: ["[[Basis]]", "[[Lineare Unabhängigkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL08 (WS26/27)

# Erzeugendensystem

**In einem Satz.** Ein Erzeugendensystem eines Vektorraums ist eine Menge, deren Spann der ganze Raum ist.

## Lesen & Schreiben

- Liest man: „$E$ erzeugt $V$“, „$E$ ist ein Erzeugendensystem von $V$“, „$V$ wird von $E$ aufgespannt“
- Symbole: $E \subseteq V$ · $\operatorname{span}(E) = V$ · $L(\mathbf{v}_1,\dots,\mathbf{v}_r) = V$ (Vorlesung, für Tupel)
- Synonyme: Erzeuger, aufspannende Menge · englisch: generating set, spanning set
- Nicht verwechseln mit: [[Spann]] — der Spann ist der erzeugte Unterraum, das Erzeugendensystem ist die Menge, die ihn erzeugt; [[Basis]] — eine Basis ist ein Erzeugendensystem mit einer Zusatzforderung

## Definition

> [!abstract] Erzeugendensystem (Ergänzung — kein eigener Term in VL08)
> Sei $V$ ein $\mathbb{K}$-Vektorraum und $E \subseteq V$. Dann heißt $E$ **Erzeugendensystem** von $V$, wenn
> $$ \operatorname{span}(E) = V. $$
> Gleichwertig: Zu jedem $\mathbf{v} \in V$ gibt es endlich viele $\mathbf{e}_1,\dots,\mathbf{e}_r \in E$ und Skalare $\lambda_1,\dots,\lambda_r$ mit $\mathbf{v} = \sum_{i=1}^{r}\lambda_i\mathbf{e}_i$. Für ein Tupel $(\mathbf{v}_1,\dots,\mathbf{v}_r)$ lautet die Bedingung $L(\mathbf{v}_1,\dots,\mathbf{v}_r) = V$.
>
> Bestandteile:
> - $E$ darf redundante Vektoren enthalten; gefordert ist nur, dass nichts fehlt
> - $E$ darf unendlich sein, solange jeder einzelne Vektor durch endlich viele Elemente erreicht wird
> - $V$ selbst ist immer ein Erzeugendensystem von $V$ — nützlich als Existenzaussage, unbrauchbar zum Rechnen

> [!info] Varianten (Ergänzung)
> Das Deck zu VL08 führt den Begriff nicht als eigenen Term ein, sondern formuliert direkt mit der Hülle: Eine Basis ist ein linear unabhängiges Tupel mit $L(\mathbf{v}_1,\dots,\mathbf{v}_r) = V$ (Def 3.6). „$\mathbf{v}_1,\dots,\mathbf{v}_r$ erzeugt $V$“ heißt dort also genau $L(\mathbf{v}_1,\dots,\mathbf{v}_r) = V$. Der Begriff Erzeugendensystem fasst nur diese eine Hälfte der Basisdefinition zusammen.

> [!info] Endlich erzeugt
> Existiert ein endliches Erzeugendensystem, heißt $V$ endlich erzeugt. $\mathbb{R}^n$ und $P_2$ sind es, der Raum aller Polynome nicht: Endlich viele Polynome haben einen beschränkten Grad, also liegt $x^{m+1}$ außerhalb ihres Spanns.

## Bild

Ein Erzeugendensystem ist ein Baukasten, aus dem sich jeder Vektor des Raums zusammensetzen lässt — mit Addition und Streckung als einzigem Werkzeug. Es darf übervoll sein: Überzählige Bausteine schaden nicht, sie machen die Darstellung nur uneindeutig. Die Frage „reicht dieser Baukasten?“ ist damit eine Spann-Frage, keine Frage nach der Anzahl. Erst die Zusatzforderung „nichts ist überflüssig“ führt von hier zur Basis.

## Beispiele

> [!example] Standardbasis in $\mathbb{R}^3$
> $E = \{\mathbf{e}_1,\mathbf{e}_2,\mathbf{e}_3\}$ erzeugt $\mathbb{R}^3$, denn $(x,y,z) = x\mathbf{e}_1+y\mathbf{e}_2+z\mathbf{e}_3$. Auch $E' = \{\mathbf{e}_1,\mathbf{e}_2,\mathbf{e}_3,(1,1,1)\}$ erzeugt $\mathbb{R}^3$ — der vierte Vektor ist überflüssig, aber nicht schädlich.

> [!example] Monome in $P_2$
> $\{1,x,x^2\}$ erzeugt $P_2$, weil jedes Polynom vom Grad höchstens $2$ die Form $a_0+a_1x+a_2x^2$ hat. Die drei Vektoren sind hier sogar unabhängig, also mehr als nur ein Erzeugendensystem.

> [!example] Unendliches Erzeugendensystem
> $E = \{1,x,x^2,x^3,\dots\}$ erzeugt den Raum aller Polynome. Jedes einzelne Polynom ist eine endliche Linearkombination, auch wenn $E$ unendlich viele Elemente hat. Endlich ist dieser Raum trotzdem nicht erzeugbar.

> [!failure] Kein Erzeugendensystem
> $E = \{(1,0),(2,0)\}$ erzeugt $\mathbb{R}^2$ nicht: Jede Linearkombination hat die Form $(\lambda_1+2\lambda_2, 0)$ und liegt auf der $x$-Achse. Für $(0,1)$ gibt es keine Darstellung, also ist $\operatorname{span}(E) \neq \mathbb{R}^2$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige, dass $E$ ein Erzeugendensystem von $V$ ist“ — ein beliebiges $\mathbf{v} \in V$ ansetzen und explizit als Linearkombination aus $E$ schreiben. Für $\mathbb{R}^n$ ist das ein Gleichungssystem mit $n$ Zeilen.
- **Aufgabentyp:** „Verkleinere ein Erzeugendensystem zu einer Basis“ — Vektoren streichen, die im Spann der übrigen liegen; jeder Streichvorgang erhält die Erzeugendeneigenschaft.
- **Falle:** „Erzeugendensystem“ ohne Bezugsraum verwenden. $\{\mathbf{e}_1,\mathbf{e}_2\}$ erzeugt die $xy$-Ebene, aber nicht $\mathbb{R}^3$; dieselbe Menge ist für den einen Raum Erzeugendensystem, für den anderen nicht.
- **Falle:** Minimalität mit Unabhängigkeit verwechseln. „Kein Vektor ist ein Vielfaches eines anderen“ ist nicht die richtige Minimalitätsbedingung; zu prüfen ist, ob ein *echter Teil* noch erzeugt. Erst die lineare Unabhängigkeit macht aus einem Erzeugendensystem eine Basis.
- **Falle:** Aus „$V$ ist ein Erzeugendensystem von $V$“ auf ein endliches schließen. Die Aussage ist wahr, aber leer; für Polynome gibt es kein endliches Erzeugendensystem.

## Selbsttest

> [!question]- Ist $\{(1,0),(0,1),(1,1)\}$ ein Erzeugendensystem von $\mathbb{R}^2$?
> Ja, denn schon $\{(1,0),(0,1)\}$ erzeugt $\mathbb{R}^2$, und ein zusätzlicher Vektor kann den Spann nur vergrößern. Eine Basis ist die Menge aber nicht, weil $(1,1) = (1,0)+(0,1)$ überflüssig ist.

> [!question]- Hat jeder Vektorraum ein Erzeugendensystem?
> Ja, $V$ selbst: jedes $\mathbf{v}$ ist die triviale Linearkombination $1\cdot\mathbf{v}$. Ein *endliches* Erzeugendensystem hat nicht jeder Vektorraum — der Raum aller Polynome ist das Gegenbeispiel.

> [!question]- Ist $\{\mathbf{e}_1,\mathbf{e}_2\}$ ein Erzeugendensystem von $\mathbb{R}^3$?
> Nein. Der Spann ist die $xy$-Ebene; Vektoren mit $z \neq 0$ sind keine Linearkombination der beiden. Es fehlt eine Richtung, nicht ein Koeffizient.

## Verknüpfungen

- Braucht: [[Spann]], [[Vektorraum]]
- Führt zu: [[Basis]], [[Lineare Unabhängigkeit]], [[Dimension]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/VL08_lineare-unabhaengigkeit.pdf`

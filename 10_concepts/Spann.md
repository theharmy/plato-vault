---
title: Spann
aliases: ["Spann", "lineare Hülle", "Aufspann", "linear span"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25/26, 08-lineare-unabhaengigkeit-deck.pdf"
sisyphus: ""
requires: ["[[Linearkombination]]", "[[Untervektorraum]]"]
leads_to: ["[[Erzeugendensystem]]", "[[Basis]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25/26, 08-lineare-unabhaengigkeit-deck.pdf (in WS26 noch nicht gehalten)

# Spann

**In einem Satz.** Der Spann einer Menge $S$ ist die Menge aller endlichen Linearkombinationen von Vektoren aus $S$.

## Lesen & Schreiben

- Liest man: „der Spann von $S$“, „die lineare Hülle von $S$“, „der von $S$ aufgespannte Unterraum“, „$S$ spannt $U$ auf“
- Symbole: $L(\mathbf{v}_1,\dots,\mathbf{v}_r)$ (Vorlesung) · $\operatorname{span}(S)$ · $\langle S \rangle$ · $\operatorname{lin}(S)$; Notation: [[span]]
- Englisch: span, linear span · Synonym: lineare Hülle, Aufspann
- Nicht verwechseln mit: [[Erzeugendensystem]] — dort ist $S$ eine Menge, deren Spann der *ganze* Raum ist; [[Basis]] — ein Erzeugendensystem ohne überflüssige Vektoren

## Definition

> [!abstract] Lineare Hülle / Spann — Def 3.2
> Sei $V$ ein $\mathbb{K}$-Vektorraum, $r \in \mathbb{N}_0$ und $\mathbf{v}_1,\dots,\mathbf{v}_r \in V$. Dann heißt
> $$ L(\mathbf{v}_1,\dots,\mathbf{v}_r) := \{\lambda_1\mathbf{v}_1 + \dots + \lambda_r\mathbf{v}_r \mid \lambda_i \in \mathbb{K}\} \subset V $$
> die **lineare Hülle** des $r$-Tupels $(\mathbf{v}_1,\dots,\mathbf{v}_r)$ von Vektoren. Für das $0$-Tupel $()$ setzt man $L() := \{\mathbf{0}\}$.
>
> Für eine Menge $S \subseteq V$ ist
> $$ \operatorname{span}(S) := \left\{ \sum_{i=1}^{k} \lambda_i \mathbf{s}_i \;\middle|\; k \in \mathbb{N}_0,\ \lambda_i \in \mathbb{K},\ \mathbf{s}_i \in S \right\} $$
> die Menge aller endlichen Linearkombinationen aus $S$; insbesondere $\operatorname{span}(\varnothing) = \{\mathbf{0}\}$.
>
> Bestandteile:
> - Satz 3.3: $L(\mathbf{v}_1,\dots,\mathbf{v}_r)$ ist ein Untervektorraum von $V$
> - $\operatorname{span}(S)$ ist der kleinste Untervektorraum von $V$, der $S$ enthält: jeder Unterraum mit $S$ enthält nach (U2) und (U3) alle Linearkombinationen
> - $S \subseteq \operatorname{span}(S)$, und $\operatorname{span}(S) = \operatorname{span}(\operatorname{span}(S))$

> [!info] Varianten
> Die Vorlesung definiert die Hülle für **Tupel** und schreibt $L(\mathbf{v}_1,\dots,\mathbf{v}_r)$; die Fassung mit Mengen $S$ ist die übliche Verallgemeinerung, weil bei Mengen jede endliche Auswahl erlaubt ist. Jänich schreibt das $0$-Tupel als $\varnothing$ — in der Vorlesung ist $\varnothing$ die leere Menge, deshalb dort $()$ und $L() = \{\mathbf{0}\}$.

> [!info] Eigenschaften
> Aus $S \subseteq T$ folgt $\operatorname{span}(S) \subseteq \operatorname{span}(T)$. Ein Vektor $\mathbf{v} \in \operatorname{span}(S)$ ändert nichts: $\operatorname{span}(S \cup \{\mathbf{v}\}) = \operatorname{span}(S)$. Der Spann hängt vom Körper ab: über $\mathbb{Q}$ ist $\operatorname{span}\{1,\sqrt{2}\} = \{a+b\sqrt{2} \mid a,b \in \mathbb{Q}\}$, über $\mathbb{R}$ ist derselbe Ausdruck ganz $\mathbb{R}$.

## Bild

Der Spann ist die kleinste Bühne, auf der eine Menge spielen kann: Man gibt Vektoren vor und lässt alle Linearkombinationen zu, bis nichts Neues mehr entsteht. Aus einem Vektor wird eine Gerade durch den Ursprung, aus zwei nicht parallelen Vektoren eine Ebene, aus dreien ein Raum. Der Spann ist damit die Antwort auf die Frage „Welcher Unterraum wird von $S$ erzwungen?“ — nicht „Welche Vektoren sind in $S$?“. Dass das Ergebnis tatsächlich ein Unterraum ist, ist Satz 3.3 und wird mit (V1), (V2), (V5), (V7) und (V8) nachgerechnet.

## Beispiele

> [!example] Ein Vektor
> Für $\mathbf{v} = (1,1)$ ist $L(\mathbf{v}) = \{\lambda(1,1) \mid \lambda \in \mathbb{R}\}$ die Gerade $y = x$ durch den Ursprung. Ein einzelner Vektor $\neq \mathbf{0}$ spannt nie mehr als eine Gerade auf.

> [!example] Zwei Vektoren in $\mathbb{R}^3$
> $L(\mathbf{e}_1,\mathbf{e}_2) = \{(x,y,0) \mid x,y \in \mathbb{R}\}$ ist die $xy$-Ebene. Der dritte Einheitsvektor fehlt, also fehlt auch jede Linearkombination mit einer $z$-Komponente.

> [!example] Polynome
> $\operatorname{span}\{1,x,x^2\} = P_2$, denn jedes $a_0+a_1x+a_2x^2$ ist per Definition eine Linearkombination dieser drei. Dass $P_2$ ein Unterraum ist, folgt damit auch aus Satz 3.3.

> [!failure] Kein Beispiel
> $\operatorname{span}\{(1,0),(2,0)\} = \mathbb{R}^2$ ist falsch: Beide Vektoren liegen auf der $x$-Achse, also jede Linearkombination $(\lambda_1+2\lambda_2, 0)$ auch. Ein zweiter Vektor hilft nur, wenn er aus dem bereits Aufgespannten herauszeigt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige $\operatorname{span}(S) = U$“ — zwei Inklusionen. Für $\subseteq$: $S \subseteq U$ und $U$ ist Unterraum, dann liegt der kleinste Unterraum in $U$. Für $\supseteq$: jedes Element von $U$ als Linearkombination aus $S$ schreiben.
- **Aufgabentyp:** „Ist $\mathbf{w} \in \operatorname{span}(S)$?“ — $\mathbf{w} = \sum_i \lambda_i\mathbf{s}_i$ ansetzen und das Gleichungssystem lösen; unlösbar heißt nicht im Spann.
- **Falle:** Spann, Erzeugendensystem und Basis in einen Topf werfen. Der Spann ist eine *Menge*, „$S$ ist Erzeugendensystem von $V$“ eine *Eigenschaft von $S$ bezüglich $V$*, und „Basis“ verlangt zusätzlich lineare Unabhängigkeit. $L(\mathbf{v}_1,\dots,\mathbf{v}_r) = V$ ist genau die Bedingung aus der Basisdefinition.
- **Falle:** $\operatorname{span}(S \cup T) = \operatorname{span}(S) \cup \operatorname{span}(T)$ annehmen. Für die beiden Achsen in $\mathbb{R}^2$ ist links $\mathbb{R}^2$, rechts die Vereinigung zweier Geraden. Richtig ist $\operatorname{span}(S \cup T) = \operatorname{span}(S) + \operatorname{span}(T)$.
- **Falle:** Aus „$S$ enthält $\mathbf{0}$“ auf „$S$ ist ein Spann“ schließen. $\{\mathbf{0},(1,0)\}$ ist kein Unterraum, sein Spann ist die $x$-Achse.
- **Falle:** Beim $0$-Tupel $\varnothing$ und $()$ vertauschen: $L() = \{\mathbf{0}\}$, aber $\varnothing$ ist kein Vektorraum.

## Selbsttest

> [!question]- Was ist $\operatorname{span}(\varnothing)$, und was ist $L()$?
> Beides $\{\mathbf{0}\}$. Die leere Summe ist der Nullvektor; die leere Menge selbst ist kein Vektorraum, ihr Spann aber sehr wohl einer.

> [!question]- Gilt $\operatorname{span}\{(1,0),(2,0)\} = \operatorname{span}\{(1,0)\}$?
> Ja. $(2,0) = 2(1,0)$ liegt bereits im Spann von $(1,0)$ und fügt keine neue Richtung hinzu. Beide Spanns sind die $x$-Achse.

> [!question]- Warum ist $\operatorname{span}(S)$ der kleinste Unterraum, der $S$ enthält?
> Jeder Unterraum $U$ mit $S \subseteq U$ enthält nach (U2) und (U3) jede endliche Linearkombination aus $S$, also $\operatorname{span}(S) \subseteq U$. Andererseits ist $\operatorname{span}(S)$ selbst ein Unterraum: $\mathbf{0}$ ist die leere Summe, Summen und skalare Vielfache von Linearkombinationen sind wieder Linearkombinationen — das ist der Beweis von Satz 3.3.

## Verknüpfungen

- Braucht: [[Linearkombination]], [[Untervektorraum]]
- Führt zu: [[Erzeugendensystem]], [[Basis]], [[Lineare Unabhängigkeit]]
- Notation: [[span]]
- In Sisyphus: — (VL08 im WS25/26, Deck `08-lineare-unabhaengigkeit-deck.pdf`)

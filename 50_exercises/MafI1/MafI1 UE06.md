---
title: "MafI1 UE06"
aliases: ["Übungsblatt 06", "MafI1 UE06", "Blatt 6"]
tags: [math/linalg, uebung]
status: draft
source: "MafI1 Übungsblatt 06 (WS26/27)"
sisyphus: "ws26/MafI1/Uebungen/UE06.pdf"
requires: ["[[Basis]]", "[[Dimension]]", "[[Untervektorraum]]", "[[Lineare Abbildung]]", "[[Rangsatz]]", "[[Beweisformen]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 Übungsblatt 06 (WS26/27). Lösungen sind eigene Rechnungen, keine offizielle Musterlösung. Schema: [[Beweisformen]].

# Übungsblatt 06 — Basis, Dimension, Homomorphismen

**Worum es geht.** Eine Basis aus Gleichungen bauen, Dimension über Abhängigkeiten steuern, die Dimensionsformel anwenden und lineare Abbildungen von „fast linearen“ trennen. Alle vier Aufgaben sind Varianten derselben Frage: **Wie viele unabhängige Richtungen hat der Raum?**

## Aufgabe 1 — Basis eines Unterraums von $\mathbb{R}^5$

> [!question] Aufgabe 1
> $V = \{(x_1,\dots,x_5) \in \mathbb{R}^5 \mid x_1+x_2+x_3=0,\ x_4-x_5=0\}$. Gib eine Basis an und beweise, dass deine Lösung eine Basis ist.

### Zu zeigen

Zwei Dinge, getrennt:
1. $\operatorname{span}(v_1,v_2,v_3) = V$ (Erzeugend),
2. $v_1,v_2,v_3$ sind linear unabhängig.

### Vorwissen

- Basis = linear unabhängiges Erzeugendensystem.
- Linearkombination, Spann, Unabhängigkeit: $\sum \lambda_i v_i=0 \Rightarrow$ alle $\lambda_i=0$.
- → [[Basis]] · [[Lineare Unabhängigkeit]] · [[Spann]]

### Beweisform

Gleichungen als Basis: **freie Variablen wählen**, die abhängigen ausdrücken. Jede freie Variable liefert genau einen Basisvektor. Danach die zwei Basis-Eigenschaften getrennt nachweisen.

> [!example]- Lösung
> Auflösen:
> $$ x_1=-x_2-x_3, \qquad x_5=x_4. $$
> Frei wählbar sind $x_2,x_3,x_4$. Damit ist jeder Vektor in $V$ von der Form
> $$
> (x_1,\dots,x_5)=x_2(-1,1,0,0,0)+x_3(-1,0,1,0,0)+x_4(0,0,0,1,1).
> $$
> Setze
> $$ v_1=(-1,1,0,0,0),\quad v_2=(-1,0,1,0,0),\quad v_3=(0,0,0,1,1). $$
>
> **Erzeugend.** Die Rechnung zeigt: für **jedes** $(x_1,\dots,x_5)\in V$ gibt es Koeffizienten $x_2,x_3,x_4$ mit der Darstellung. Also $V\subseteq\operatorname{span}(v_1,v_2,v_3)$; die andere Inklusion gilt, weil jedes $v_i$ die Gleichungen erfüllt.
>
> **Unabhängig.** Sei $\alpha v_1+\beta v_2+\gamma v_3=0$. Koordinatenweise:
> $$ -\alpha-\beta=0,\quad \alpha=0,\quad \beta=0,\quad \gamma=0,\quad \gamma=0. $$
> Aus der zweiten und dritten Koordinate folgt $\alpha=\beta=0$, aus der vierten $\gamma=0$.
>
> Also ist $(v_1,v_2,v_3)$ eine Basis und $\dim V=3$. $\square$

> [!info]- Warum darf ich das?
> - **Warum liefern die freien Variablen eine Basis?** Weil die allgemeine Lösung die Form „$x_2 v_1+x_3 v_2+x_4 v_3$“ hat: Die Koeffizienten sind frei, also erzeugen die $v_i$ ganz $V$. Dass es **keine weiteren** Lösungen gibt, folgt aus dem Auflösen der beiden Gleichungen.
> - **Warum reicht die Koordinatenrechnung für die Unabhängigkeit?** Eine Linearkombination ist genau dann der Nullvektor, wenn **alle** Koordinaten null sind. Die fünf Gleichungen sind also äquivalent zu $\alpha=\beta=\gamma=0$.
> - **Warum zwei getrennte Nachweise?** „Basis“ ist die Konjunktion zweier Eigenschaften; eine allein genügt nicht.

> [!failure] Typischer Fehler
> Nur die Erzeugendeneigenschaft zeigen („jeder Vektor lässt sich darstellen“) und die Unabhängigkeit weglassen. Oder umgekehrt: drei unabhängige Vektoren angeben, die $V$ nicht aufspannen. Beides ist keine Basis.

**Prüfer-Checkliste:** Gleichungen aufgelöst · freie Variablen benannt · Basisvektoren explizit · beide Inklusionen · Unabhängigkeit koordinatenweise.

**Vertiefung:** [[Basis]] · [[Dimension]] · [[Lineare Unabhängigkeit]]

## Aufgabe 2 — Dimension des Spanns steuern

> [!question] Aufgabe 2
> Sei $(b_1,b_2,b_3)$ eine Basis von $V$ und $U=L(u_1,u_2,u_3)$.
> **(a)** Gib Eigenschaften der $u_i$ an, sodass $\dim U=0,1,2,3$.
> **(b)** Für $u_1=b_1+b_2$, $u_2=3b_1+3b_2+b_3$, $u_3=2b_1+2b_2+b_3$: bestimme $\dim U$.

### Zu zeigen

(a) Eine vollständige Fallunterscheidung: welche Unabhängigkeitsstruktur erzwingt welche Dimension.
(b) Die konkrete Dimension, mit Begründung.

### Vorwissen

- $\dim U$ = maximale Anzahl linear unabhängiger Vektoren in $U$.
- Drei Vektoren erzeugen höchstens einen 3-dimensionalen Raum: $0\le\dim U\le3$.
- Koordinaten bezüglich einer Basis sind eindeutig; die Abbildung $v\mapsto [v]_B$ ist ein Isomorphismus.
- → [[Dimension]] · [[Basis]] · [[Koordinaten bezüglich einer Basis]]

### Beweisform

Dimension über **Anzahl unabhängiger Erzeuger**. Für (b) übersetzt man in Koordinaten, weil Unabhängigkeit dabei erhalten bleibt.

> [!example]- Lösung (a)
> - $\dim U=0$: $u_1=u_2=u_3=0$.
> - $\dim U=1$: nicht alle $u_i$ sind null, und je zwei sind linear abhängig (alle liegen auf einer Geraden).
> - $\dim U=2$: zwei der $u_i$ sind unabhängig, und der dritte liegt im Spann dieser beiden.
> - $\dim U=3$: $u_1,u_2,u_3$ sind unabhängig.
>
> Die Fälle sind erschöpfend, weil $U$ von drei Vektoren erzeugt wird und die Dimension daher in $\{0,1,2,3\}$ liegt.

> [!info]- Warum darf ich das?
> - **Warum ist $\dim U\le3$?** Ein Spann von drei Vektoren hat höchstens drei unabhängige Richtungen; mehr kann nicht entstehen.
> - **Warum reicht „zwei unabhängig, dritter im Spann“ für $\dim=2$?** Dann ist die maximale unabhängige Teilmenge genau zwei Elemente groß, und der Spann hat Dimension zwei.
> - **Warum sind die Fälle vollständig?** Jede mögliche Dimension zwischen 0 und 3 ist abgedeckt; es gibt keine vierte Möglichkeit.

> [!example]- Lösung (b)
> In Koordinaten bezüglich $(b_1,b_2,b_3)$:
> $$ u_1=(1,1,0),\quad u_2=(3,3,1),\quad u_3=(2,2,1). $$
> Es gilt $u_3=u_2-u_1$, also sind die drei abhängig. $u_1$ und $u_2$ sind unabhängig: Aus $\alpha u_1+\beta u_2=0$ folgt in der dritten Koordinate $\beta=0$ und dann $\alpha=0$. Damit
> $$ \dim U=2. $$

> [!info]- Warum darf ich das?
> - **Warum darf ich in Koordinaten rechnen?** Weil $v\mapsto[v]_B$ ein Isomorphismus ist: Linearkombinationen und Unabhängigkeit übertragen sich eins zu eins.
> - **Warum zeigt $u_3=u_2-u_1$ die Abhängigkeit?** Es ist eine nichttriviale Linearkombination ($1\cdot u_1-1\cdot u_2+1\cdot u_3=0$) mit einem Koeffizienten $\neq0$.
> - **Warum reicht $u_1,u_2$ unabhängig für $\dim=2$?** Sie erzeugen zusammen mit $u_3$ denselben Raum wie $u_1,u_2$ (weil $u_3$ in ihrem Spann liegt), und zwei unabhängige Vektoren spannen Dimension zwei auf.

> [!failure] Typischer Fehler
> „Drei Vektoren, also Dimension 3“ — genau dann, wenn sie unabhängig sind. Die Anzahl der Erzeuger ist nur eine **obere** Schranke.

**Prüfer-Checkliste:** vier Fälle vollständig · Begründung über unabhängige Erzeuger · Koordinaten korrekt · $u_3=u_2-u_1$ gezeigt · Dimension begründet.

**Vertiefung:** [[Dimension]] · [[Spann]] · [[Lineare Unabhängigkeit]]

## Aufgabe 3 — Dimensionsformel für Schnitte

> [!question] Aufgabe 3
> $V=\mathbb{R}^n$, $U,W\subseteq V$ Untervektorräume. (a) Beweise $\dim(U\cap W)\ge\dim U+\dim W-n$. (b) Folgere: $\dim U+\dim W>n\Rightarrow\dim(U\cap W)>0$.

### Zu zeigen

(a) Eine Ungleichung zwischen Dimensionen. (b) Eine Folgerung daraus.

### Vorwissen

- Dimensionsformel: $\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$.
- $U+W\subseteq V$ ⇒ $\dim(U+W)\le\dim V=n$.
- → [[Rangsatz]] · [[Dimension]] · [[Untervektorraum]]

### Beweisform

Die Ungleichung ist keine neue Rechnung, sondern die Dimensionsformel plus eine Abschätzung. Erst die Formel hinschreiben, dann $\dim(U+W)\le n$ einsetzen, dann umstellen.

> [!example]- Lösung (a)
> Nach der Dimensionsformel gilt
> $$ \dim(U+W)=\dim U+\dim W-\dim(U\cap W). $$
> Wegen $U+W\subseteq\mathbb{R}^n$ ist $\dim(U+W)\le n$. Einsetzen und umstellen:
> $$ \dim(U\cap W)=\dim U+\dim W-\dim(U+W)\ge\dim U+\dim W-n. $$

> [!info]- Warum darf ich das?
> - **Warum gilt die Dimensionsformel?** Sie ist der Rangsatz für die lineare Abbildung $U\times W\to U+W$, $(u,w)\mapsto u+w$; der Kern ist isomorph zu $U\cap W$.
> - **Warum $\dim(U+W)\le n$?** $U+W$ ist ein Unterraum von $\mathbb{R}^n$; kein Unterraum kann mehr Dimension haben als der ganze Raum.
> - **Warum darf ich umstellen?** Das ist elementare Algebra mit ganzen Zahlen.

> [!example]- Lösung (b)
> Ist $\dim U+\dim W>n$, so ist die rechte Seite in (a) positiv:
> $$ \dim(U\cap W)\ge\dim U+\dim W-n>0. $$
> Also enthält $U\cap W$ mindestens einen Vektor ungleich $0$. $\square$

> [!failure] Typischer Fehler
> $\dim(U\cup W)$ statt $\dim(U+W)$ schreiben. Die Vereinigung ist im Allgemeinen kein Unterraum und hat keine sinnvolle Dimension; die Formel gilt für die **Summe**.

**Prüfer-Checkliste:** Dimensionsformel zitiert · $U+W\subseteq V$ begründet · umgestellt · Folgerung sauber gezogen.

**Vertiefung:** [[Rangsatz]] · [[Dimension]] · [[Untervektorraum]]

## Aufgabe 4 — Homomorphismen erkennen

> [!question] Aufgabe 4
> Welche Abbildungen sind Homomorphismen?
> (a) $f\colon\mathbb{R}^3\to\mathbb{R}^2$, $f(x,y,z)=(x+y,\ y+z)$.
> (b) $g\colon\mathbb{R}^2\to\mathbb{R}^2$, $g(x,y)=(x+1,\ y)$.
> (c) $h\colon\mathbb{C}^2\to\mathbb{C}^2$, $h(x,y)=(x+y,\ x-y)$.

### Zu zeigen

Für jede Abbildung: entweder die **beiden** Linearitätseigenschaften beweisen, oder **eine** mit Gegenbeispiel widerlegen.

### Vorwissen

- Linear: $f(x+y)=f(x)+f(y)$ und $f(\lambda x)=\lambda f(x)$.
- Notwendige Bedingung: $f(0)=0$ (folgt aus $\lambda=0$).
- → [[Lineare Abbildung]] · [[Darstellungsmatrix]]

### Beweisform

**Nulltest zuerst.** Ist $f(0)\neq0$, ist man fertig. Ist $f(0)=0$, muss man die Eigenschaften wirklich zeigen — der Nulltest allein beweist nichts.

> [!example]- Lösung (a)
> $f$ ist linear, denn
> $$ f(x,y,z)=\begin{pmatrix}1&1&0\\0&1&1\end{pmatrix}\begin{pmatrix}x\\y\\z\end{pmatrix}, $$
> und die Multiplikation mit einer Matrix ist linear. Ausgeschrieben:
> $$ f((x,y,z)+(x',y',z'))=f(x+x',y+y',z+z')=(x+x'+y+y',\ y+y'+z+z')=f(x,y,z)+f(x',y',z'), $$
> und analog für $\lambda$.

> [!example]- Lösung (b)
> **Nicht linear.** $g(0,0)=(1,0)\neq(0,0)$. Eine lineare Abbildung muss die Null auf die Null abbilden.

> [!example]- Lösung (c)
> $h$ ist linear: $h(x,y)=\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}$ über $\mathbb{C}$, also Multiplikation mit einer Matrix.

> [!info]- Warum darf ich das?
> - **Warum zeigt die Matrixdarstellung Linearität?** $A(x+y)=Ax+Ay$ und $A(\lambda x)=\lambda Ax$ sind genau die Distributiv- und Skalargesetze der Matrixmultiplikation.
> - **Warum widerlegt $g(0)\neq0$ die Linearität?** Wäre $g$ linear, wäre $g(0)=g(0\cdot0)=0\cdot g(0)=0$. Das ist die Kontraposition.
> - **Warum reicht $f(0)=0$ nicht?** Es gibt Abbildungen mit $f(0)=0$, die trotzdem nicht linear sind (z. B. $x\mapsto x^2$). Der Nulltest ist notwendig, nicht hinreichend.

> [!failure] Typischer Fehler
> „$f(0)=0$, also linear.“ Das ist die häufigste Verwechslung. Bei (a) und (c) muss die Additivität/Homogenität wirklich gezeigt oder auf die Matrixdarstellung verwiesen werden.

**Prüfer-Checkliste:** Nulltest · bei linearen Abbildungen beide Eigenschaften oder Matrix · bei nichtlinearen ein konkretes Gegenbeispiel · Definitions- und Zielmenge beachtet.

**Vertiefung:** [[Lineare Abbildung]] · [[Darstellungsmatrix]] · [[Kern]]

## Was man aus dem Blatt mitnimmt

- **Basis aus Gleichungen:** freie Variablen ⇒ Basisvektoren; dann Erzeugend und Unabhängig getrennt.
- **Dimension** ist die maximale Zahl unabhängiger Vektoren, nicht die Zahl der Erzeuger.
- **Dimensionsformel** ist die einzige Rechnung hinter der Schnitt-Ungleichung.
- **Linearität** prüft man mit dem Nulltest als Filter und dann mit den zwei Eigenschaften; der Nulltest allein ist kein Beweis.

## Verknüpfungen

- Braucht: [[Basis]], [[Dimension]], [[Untervektorraum]], [[Lineare Abbildung]], [[Rangsatz]], [[Beweisformen]]
- Vorher: [[MafI1 UE05]] · Nächstes: [[MafI1 UE07]]
- In Sisyphus: `ws26/MafI1/Uebungen/UE06.pdf`

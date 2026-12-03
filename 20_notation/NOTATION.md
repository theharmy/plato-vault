---
title: Notation
aliases: [Notation, Symbole, Decoder, Symbolverzeichnis]
tags: [meta, notation]
status: draft
source: "MafI1 VL01–07 / Logik-Skript / WRUMS / DAP1"
---

> [!warning]- Ungeprüft · draft
> Zusammengetragen aus MafI1 VL01–07, Logik-Skript, WRUMS und DAP1. Zeilen mit ⚠ sind die, die im Kurs erfahrungsgemäß Kosten.

# Notation — Decoder

> [!info] Benutzung
> Symbol suchen, **laut lesen**. Wenn du eine Zeile nicht laut lesen kannst, ist genau das deine Lücke — nicht das Thema.
>
> Die Spalte *Falle* ist der eigentliche Inhalt. Vier von fünf Lesefehlern sind Verwechslungen, keine Unkenntnis.

## Die fünf teuersten Verwechslungen

1. **$\Rightarrow$ vs. $\Leftrightarrow$** — „daraus folgt“ ist keine Äquivalenz. Wer $\Leftrightarrow$ schreibt, muss beide Richtungen gezeigt haben.
2. **$\subseteq$ vs. $\subset$** — MafI1 benutzt nur $\subset$, und zwar **inklusive** Gleichheit. Viele Bücher meinen mit $\subset$ dagegen die echte Teilmenge. Immer nachschlagen, nie raten.
3. **$|M|$ vs. $a \mid b$ vs. $|x|$** — Mächtigkeit, Teilbarkeit, Betrag. Drei Bedeutungen, ein Strich.
4. **$g \circ f$** — rechts steht zuerst: $(g \circ f)(x) = g(f(x))$.
5. **$[\mathbf{v}]_B$** — das ist **nicht** der Vektor, sondern seine Koordinaten. Der Vektor lebt in $V$, der Koordinatenvektor in $\mathbb{K}^n$.

## 1. Grundzeichen — Logik und Mengen

| Symbol | Liest man | Bedeutung | Falle |
|---|---|---|---|
| $:=$ | „ist definiert als“ | Festlegung, keine Behauptung | Nicht mit $=$ in Beweisen verwechseln |
| $\equiv$ | „kongruent modulo“ / „äquivalent“ | zwei Bedeutungen je nach Kontext | Bei Zahlen: Rest; bei Formeln: gleichwertig |
| $\Rightarrow$ | „daraus folgt“, „wenn … dann“ | Implikation | ⚠ keine Umkehrbarkeit; MafI1 schreibt $\Rightarrow$, Logik $\to$ |
| $\Leftrightarrow$ | „genau dann, wenn“ | Äquivalenz | ⚠ beide Richtungen nötig; Logik schreibt $\leftrightarrow$ |
| $\neg$ | „nicht“ | Negation | $\neg(A \land B) \equiv \neg A \lor \neg B$ |
| $\land$ | „und“ | Konjunktion | |
| $\lor$ | „oder“ | Disjunktion, **inklusiv** | ⚠ nicht „entweder oder“ |
| $\forall$ | „für alle“ | Allquantor | Reihenfolge mit $\exists$ ist entscheidend |
| $\exists$ | „es gibt (mindestens) ein“ | Existenzquantor | |
| $\exists!$ | „es gibt genau ein“ | eindeutige Existenz | |
| $\nexists$ | „es gibt kein“ | negierte Existenz | |
| $\top$, $\bot$ | „wahr“, „falsch“ | Wahrheitswerte | $\bot$ auch: Widerspruch |
| $\in$ | „ist Element von“ | Zugehörigkeit | $\in$ verbindet Element und Menge, nicht Mengen |
| $\notin$ | „ist kein Element von“ | | |
| $\subseteq$ | „ist Teilmenge von“ | auch Gleichheit erlaubt | in MafI1 nicht benutzt |
| $\subset$ | „ist Teilmenge von“ | in MafI1 **inklusive** Gleichheit | ⚠ viele Bücher meinen echt; echt schreibt man $\subsetneq$ |
| $\cup$ | „vereinigt mit“ | Vereinigung | |
| $\cap$ | „geschnitten mit“ | Schnitt | |
| $\setminus$ | „ohne“ | Mengendifferenz | nicht kommutativ |
| $\times$ | „kreuz“ / „kartesisches Produkt“ | Paare $(a,b)$ | ⚠ nicht das Malzeichen |
| $\varnothing$ | „leere Menge“ | $\{\}$ | $\{\varnothing\}$ ist **nicht** leer |
| $\mathcal{P}(M)$ | „Potenzmenge von M“ | alle Teilmengen | hat $2^{|M|}$ Elemente |
| $\lvert M \rvert$ | „Mächtigkeit von M“ | Anzahl der Elemente | ⚠ drei Striche, drei Bedeutungen |
| $a \mid b$ | „a teilt b“ | $\exists k: b = ka$ | ⚠ nicht „a durch b“ |
| $\mapsto$ | „wird abgebildet auf“ | einzelnes Element $\mapsto$ Bild | $\to$ für Mengen, $\mapsto$ für Elemente |
| $\to$ | „nach“ | Definitions- und Zielmenge | |
| $\circ$ | „nach“ | Komposition | ⚠ $g \circ f$: erst $f$ |
| $\operatorname{id}$ | „Identität“ | $x \mapsto x$ | |
| $\square$, $\blacksquare$ | „q.e.d.“ | Beweisende | |

### Formel vs. Aussage über Formeln

| Schreibweise | Ebene | Bedeutung |
|---|---|---|
| $\varphi \leftrightarrow \psi$ | Formel | Junktor; die Formel kann wahr oder falsch sein |
| $\varphi \equiv \psi$ | Metasprache | unter jeder Belegung derselbe Wahrheitswert |
| $\Gamma \models \varphi$ | Semantik | jede Belegung, die $\Gamma$ erfüllt, erfüllt auch $\varphi$ |
| $\Gamma \vdash \varphi$ | Kalkül | $\varphi$ ist aus $\Gamma$ ableitbar |
| $\varphi$ vs. $\Phi$ | — | kleine Buchstaben: Formel; große: Formelmenge |

> [!warning] Kein Junktor
> $\models$ und $\vdash$ stehen **zwischen** Formeln bzw. Formelmengen, nicht **in** einer Formel. $A \models B$ ist eine Aussage über die beiden, kein Bauteil.

### Die drei Nullen

| Symbol | Was | Lebt in | Verwechslung |
|---|---|---|---|
| $0$ | Null des Körpers | $\mathbb{K}$ | nicht der Nullvektor |
| $\mathbf{0}$ | Nullvektor | $V$ | nicht die Zahl $0$ |
| $0_{m\times n}$ | Nullmatrix | $\mathbb{K}^{m\times n}$ | neutral unter $+$, nicht unter $\cdot$ |
| $0(x)$ | Nullpolynom | Funktionenraum | die Funktion, nicht der Wert $0$ |

## 2. Zahlen

| Symbol | Liest man | Bedeutung | Falle |
|---|---|---|---|
| $\mathbb{N}$ | „N“ | natürliche Zahlen | ⚠ in MafI1 **mit** 0 |
| $\mathbb{N}_0$ | „N null“ | natürliche Zahlen mit 0 | nur nötig, wenn $\mathbb{N}$ ohne 0 |
| $\mathbb{Z}$ | „Z“ | ganze Zahlen | |
| $\mathbb{Q}$ | „Q“ | rationale Zahlen | |
| $\mathbb{R}$ | „R“ | reelle Zahlen | |
| $\mathbb{C}$ | „C“ | komplexe Zahlen | |
| $\mathbb{K}$ | „K“ | beliebiger Körper | Skalare kommen von hier |
| $\mathbb{R}^n$ | „R n“ | $n$-Tupel reeller Zahlen | $\mathbb{R}^1 \neq \mathbb{R}$ als Schreibweise, aber isomorph |
| $\le$, $<$, $\ge$, $>$ | „kleiner gleich“ usw. | Ordnung | ⚠ Richtung dreht bei $\cdot(-1)$ |
| $\approx$ | „ungefähr“ | Näherung | keine Aussage über den Fehler |
| $\infty$ | „unendlich“ | Grenzsymbol | ⚠ kein Element von $\mathbb{R}$ |
| $i$ | „i“ | imaginäre Einheit | $i^2 = -1$ |
| $\operatorname{Re} z$, $\operatorname{Im} z$ | „Realteil“, „Imaginärteil“ | $z = a+bi$ | |
| $\bar{z}$ | „z quer“ | komplex konjugiert | $\overline{z w} = \bar z \bar w$ |
| $\lvert z \rvert$ | „Betrag von z“ | $\sqrt{a^2+b^2}$ | bei $\mathbb{C}$: Länge, nicht nur Vorzeichen |

## 3. Summen, Produkte, Folgen

| Symbol | Liest man | Bedeutung | Falle |
|---|---|---|---|
| $\sum_{i=1}^{n} a_i$ | „Summe von i gleich 1 bis n“ | $a_1 + \dots + a_n$ | leer für $n < 1$: Summe $= 0$ |
| $\sum_{i \in I} a_i$ | „Summe über alle i aus I“ | Summe über eine Indexmenge | nur bei endlichem $I$ ohne Zusatz |
| $\prod_{i=1}^{n} a_i$ | „Produkt von i gleich 1 bis n“ | $a_1 \cdots a_n$ | leer: Produkt $= 1$ |
| $n!$ | „n Fakultät“ | $1 \cdot 2 \cdots n$ | $0! = 1$ |
| $\binom{n}{k}$ | „n über k“ | $\frac{n!}{k!(n-k)!}$ | $= 0$ für $k > n$ |
| $\lim_{n \to \infty} a_n$ | „Limes von a n für n gegen unendlich“ | Grenzwert | existiert nicht immer |
| $\sup M$, $\inf M$ | „Supremum“, „Infimum“ | kleinste obere / größte untere Schranke | ⚠ muss nicht in $M$ liegen |
| $\max M$, $\min M$ | „Maximum“, „Minimum“ | größtes / kleinstes Element | existiert nicht immer |
| $\int_a^b f(x)\,dx$ | „Integral von a bis b“ | Fläche unter $f$ | |
| $\partial f / \partial x$ | „partielle Ableitung“ | Ableitung nach einer Variablen | |

## 4. Lineare Algebra

| Symbol | Liest man | Bedeutung | Falle |
|---|---|---|---|
| $\mathbf{v}$, $\vec{v}$ | „Vektor v“ | Element eines Vektorraums | ⚠ kein Punkt, kein Tupel per se |
| $\mathbf{v}^{\mathsf{T}}$ | „v transponiert“ | Zeile wird Spalte | ⚠ $\mathbf{v} \neq \mathbf{v}^{\mathsf{T}}$ |
| $\mathbf{0}$ | „Nullvektor“ | neutrales Element der Addition | ⚠ nicht die Zahl $0$ |
| $\lambda, \mu$ | „Lambda“, „My“ | Skalare | ⚠ $\lambda$ auch Eigenwert |
| $\langle \mathbf{v}, \mathbf{w}\rangle$ | „Skalarprodukt von v und w“ | Zahl, kodiert Winkel und Länge | auch $(\mathbf{v},\mathbf{w})$ oder $\mathbf{v} \cdot \mathbf{w}$ |
| $\lVert \mathbf{v} \rVert$ | „Norm von v“ | Länge | $\lVert \mathbf{v}\rVert^2 = \langle \mathbf{v},\mathbf{v}\rangle$ |
| $\operatorname{span}(S)$ | „Spann von S“ | alle Linearkombinationen | siehe [[span]]; ⚠ nicht „Basis“ |
| $\operatorname{lin}(S)$ | „lineare Hülle von S“ | dasselbe wie span | Synonym |
| $\dim V$ | „Dimension von V“ | Anzahl der Basisvektoren | ⚠ nur bei endlicher Basis eine Zahl |
| $\ker f$ | „Kern von f“ | Urbild des Nullvektors | ⚠ $\ker$ ist ein Unterraum, kein Element |
| $\operatorname{im} f$ | „Bild von f“ | Menge aller Werte | ⚠ nicht die Zielmenge |
| $\operatorname{rg} A$ | „Rang von A“ | $\dim \operatorname{im} A$ | |
| $A^{\mathsf{T}}$ | „A transponiert“ | Zeilen und Spalten getauscht | |
| $A^{-1}$ | „A invers“ | Umkehrabbildung | existiert nur bei $\det A \neq 0$ |
| $I_n$ | „Einheitsmatrix n“ | Diagonale 1, sonst 0 | $I_n A = A I_n = A$ |
| $\det A$ | „Determinante von A“ | Volumenfaktor, Invertierbarkeit | ⚠ nur quadratisch |
| $\chi_A(\lambda)$ | „charakteristisches Polynom von A“ | $\det(A - \lambda I)$ | ⚠ Vorzeichen je nach Konvention |
| $\mathbf{e}_i$ | „i-ter Einheitsvektor“ | 1 an Stelle $i$, sonst 0 | |
| $a_{ij}$ | „a i j“ | Zeile $i$, Spalte $j$ | ⚠ Zeile zuerst |
| $[\mathbf{v}]_B$ | „Koordinaten von v bezüglich B“ | Koeffizientenvektor | ⚠ nicht der Vektor selbst |
| $M_B^C(f)$ | „Darstellungsmatrix von f von B nach C“ | Spalten = Bilder der Basisvektoren | ⚠ welche Basis oben, welche unten |
| $A \oplus B$ | „direkte Summe“ | Blockdiagonalmatrix bzw. Summe ohne Überschneidung | zwei Verwendungen |
| $V \cong W$ | „V isomorph zu W“ | gleiche Struktur, gleiche Dimension | ⚠ Isomorphie ist keine Gleichheit |
| $\mathbf{v} \perp \mathbf{w}$ | „v orthogonal zu w“ | $\langle \mathbf{v},\mathbf{w}\rangle = 0$ | |
| $U^\perp$ | „orthogonales Komplement von U“ | alle Vektoren senkrecht zu $U$ | |

## 5. Stochastik

| Symbol | Liest man | Bedeutung | Falle |
|---|---|---|---|
| $\Omega$ | „Omega“ | Ergebnismenge | |
| $\omega$ | „klein Omega“ | einzelnes Ergebnis | $\omega \in \Omega$ |
| $\mathcal{A}$, $\mathcal{F}$ | „Ereignisalgebra“ | Menge der Ereignisse | nicht jede Teilmenge ist messbar |
| $A^c$, $\bar{A}$ | „A Komplement“, „A quer“ | Gegenereignis | $P(\bar A) = 1 - P(A)$ |
| $P(A)$ | „Wahrscheinlichkeit von A“ | Zahl in $[0,1]$ | |
| $P(A \mid B)$ | „A gegeben B“ | bedingte Wahrscheinlichkeit | ⚠ nicht $P(A \cap B)$ |
| $X$, $X(\omega)$ | „Zufallsvariable X“ | Abbildung $\Omega \to \mathbb{R}$ | ⚠ $X$ ist eine Funktion, kein Wert |
| $F(x)$ | „Verteilungsfunktion“ | $P(X \le x)$ | monoton, rechtsstetig |
| $f(x)$ | „Dichte“ | Ableitung von $F$ | ⚠ $f(x)$ kann $> 1$ sein |
| $\mathbb{E}[X]$, $E[X]$ | „Erwartungswert von X“ | gewichteter Mittelwert | |
| $\operatorname{Var}(X)$ | „Varianz von X“ | $\mathbb{E}[(X-\mu)^2]$ | |
| $\operatorname{Cov}(X,Y)$ | „Kovarianz“ | gemeinsame Streuung | $\operatorname{Cov}(X,X) = \operatorname{Var}(X)$ |
| $\mu$, $\sigma$ | „My“, „Sigma“ | Erwartungswert, Standardabweichung | $\sigma^2$ = Varianz |
| $\Phi$ | „Phi“ | Verteilungsfunktion von $N(0,1)$ | ⚠ Tabelle nötig |
| $X \sim \mathcal{N}(\mu,\sigma^2)$ | „X ist normalverteilt mit My und Sigma Quadrat“ | Verteilung | ⚠ zweiter Parameter ist die Varianz |
| $\operatorname{Bin}(n,p)$, $\operatorname{Po}(\lambda)$ | „binomial“, „poisson“ | Verteilungsfamilien | |
| $X \perp\!\!\!\perp Y$ | „X unabhängig von Y“ | $P(X \in A, Y \in B) = P(X\in A)P(Y\in B)$ | ⚠ nicht dasselbe wie unkorreliert |
| i.i.d. | „unabhängig identisch verteilt“ | gleiche Verteilung, unabhängig | |
| $\to_p$, $\to_d$ | „konvergiert in Wahrscheinlichkeit / in Verteilung“ | Konvergenzarten | ⚠ verschiedene Aussagen |

## 6. Algorithmen

| Symbol | Liest man | Bedeutung | Falle |
|---|---|---|---|
| $O(f)$ | „groß O von f“ | obere Schranke, bis auf Konstante | ⚠ keine Laufzeit, nur Wachstum |
| $\Omega(f)$ | „groß Omega von f“ | untere Schranke | ⚠ nicht die Ergebnismenge |
| $\Theta(f)$ | „groß Theta von f“ | exakte Wachstumsordnung | |
| $o(f)$, $\omega(f)$ | „klein o“, „klein omega“ | echte Ungleichheit im Wachstum | |
| $T(n)$ | „T von n“ | Laufzeit bei Eingabegröße $n$ | |
| $\log n$ | „Logarithmus n“ | in der Informatik meist $\log_2$ | ⚠ Basis klären, ändert nur Konstante |
| $\lfloor x \rfloor$, $\lceil x \rceil$ | „Abrunden“, „Aufrunden“ | größte ganze Zahl $\le x$ / kleinste $\ge x$ | |

## 7. Gruppen und Körper — additiv vs. multiplikativ

Dieselben Axiome (G1, G3, G4; G2 nur bei abelschen Gruppen), andere Symbole. **Additiv** ist Standard für abelsche Gruppen und Vektorräume; **multiplikativ** für allgemeine Gruppen, $S^1$ und wenn die Verknüpfung Hintereinanderausführung ist.

| Rolle | additiv | multiplikativ |
|---|---|---|
| Verknüpfung | $a+b$ | $a\circ b$ |
| neutral | $0$ | $e$ (oder $1$) |
| invers | $-a$ | $a^{-1}$ |
| $n$-fach | $na$ | $a^n$ |
| typisch für | $(K,+)$, Vektorräume | allgemeine Gruppen, $S^1$, Komposition |

> [!info] Körper
> Ein Körper schreibt additiv für $(K,+)$ und multiplikativ für $(K\setminus\{0\},\cdot)$: $0$ und $1$, $-a$ und $a^{-1}$. Ein Ring hat kein multiplikatives Inverses — dort gibt es $a^{-1}$ nur für Einheiten.

> [!warning] Regel
> Notation der Aufgabe übernehmen. Wer wechselt, sagt es in **einem Satz** und übersetzt einmal. Innerhalb eines Beweises wird nicht gemischt — $e+e'$ ist in einer additiven Gruppe kein gültiger Zwischenschritt.

## Verknüpfungen

- Ausführlich: [[span]] · [[Vektor]]
- Karten: [[Fundament]] · [[Lineare Algebra]] · [[Stochastik]]
- Konventionen: [[Konventionen]]

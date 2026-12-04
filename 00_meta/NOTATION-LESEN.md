---
title: "Notation lesen — ganz von vorne"
aliases: ["Notation lesen", "Ganz von vorne", "Lambda lesen"]
tags: [meta, notation]
status: draft
source: "eigene Erklärung, aus UE05 A3 entwickelt"
requires: ["[[MafI1 UE05]]", "[[Aufgaben-Decoder]]", "[[Gruppe]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Vorstufe zu [[Aufgaben-Decoder]]. Kein neuer Stoff — nur wie man die Zeichen liest.

# Notation lesen — ganz von vorne

**Wofür.** Wenn eine Zeile unverständlich wirkt, liegt es fast nie an der Mathematik, sondern an der **Schreibweise**. Diese Seite zerlegt eine echte Zeile aus [[MafI1 UE05]] A3 in ihre Bestandteile.

## Fünf Fragen an jede Formel

Wenn eine Zeile nicht klemmt, fehlt meist eine der fünf Antworten:

1. **Objekte:** Welche Mengen, Elemente, Abbildungen kommen vor?
2. **Operation:** Was wird verknüpft, angewendet, komponiert?
3. **Quantoren:** Steht ein $\forall$, $\exists$, $\Rightarrow$, $\Leftrightarrow$?
4. **Voraussetzung:** Was ist gegeben?
5. **Behauptung:** Was soll gelten — Gleichheit, Inklusion, Eindeutigkeit?

Bei $\lambda_a(x)=x\circ a$: Objekt $x\in M$ und die Abbildung $\lambda_a$; links „anwenden“, rechts „verknüpfen“; keine Quantoren in der Zeile selbst; Voraussetzung $a\in M$; Behauptung: beide Schreibweisen meinen dasselbe.

### Drei Beispiele

| Formel | Objekte | Operation | Quantoren | Behauptung |
|---|---|---|---|---|
| $A\cap B=\{x\mid x\in A\land x\in B\}$ | Mengen $A,B$, Element $x$ | Schnitt, $\in$, $\land$ | „für alle $x$“ in der Mengenschreibweise | Definition, keine Aussage |
| $f(\lambda u+v)=\lambda f(u)+f(v)$ | $V,W$, $u,v\in V$, $\lambda\in\mathbb{K}$ | $+$, Skalarmultiplikation, $f$ | „für alle $u,v,\lambda$“ | Linearität |
| $\sum_{i=1}^n i=\frac{n(n+1)}2$ | $n,i\in\mathbb{N}$ | Summe, Division | „für alle $n\ge1$“ | geschlossene Formel |

**Merke:** Die Quantoren stehen oft **nicht** in der Zeile, sondern im Satz davor. Ohne sie ist die Formel mehrdeutig.

## Die Zeile in Zeitlupe

> **Injektiv.** Seien $x,y\in M$ mit $\lambda_a(x)=\lambda_a(y)$, also $x\circ a=y\circ a$.

Drei Teilaussagen, drei Aufgaben:

1. **„Seien $x,y\in M$“** — Nimm zwei beliebige Elemente aus $M$. Welche, ist egal; sie stehen für „irgendwelche zwei“.
2. **„mit $\lambda_a(x)=\lambda_a(y)$“** — *Angenommen*, diese beiden ergeben dasselbe Ergebnis, wenn man sie in die Abbildung steckt.
3. **„also $x\circ a=y\circ a$“** — Keine neue Information: dieselbe Aussage, nur mit der Definition ausgeschrieben.

Der Schritt ist also: **vorher** redet man über $\lambda_a$, **nachher** über $\circ$. Dazwischen passiert nur Einsetzen.

## Abbildung = Maschine

Eine Abbildung $f\colon M\to M$ ist eine **Maschine**: Du steckst ein Element aus $M$ hinein, es kommt ein Element aus $M$ heraus.

- $f$ = der Name der Maschine.
- $f(x)$ = „stecke $x$ in $f$“ — die Klammer heißt **angewendet auf**, nicht „mal“.
- $M\to M$ = links steht, woher die Eingabe kommt; rechts, wohin die Ausgabe geht.

## $\lambda_a$ ist ein Name, kein Produkt

$\lambda_a$ ist eine Abbildung. Lies: „lambda-a“. Das $a$ ist ein **Etikett**, kein Faktor — es sagt nur, *welche* Verschiebung gemeint ist.

- $\lambda_3$ = Verschiebung um 3.
- $\lambda_a$ = Verschiebung um $a$.

Und $\lambda_a(x)$ heißt: **stecke $x$ in $\lambda_a$**.

> [!warning] Kein $a(y)$
> In der Zeile steht $\lambda_a(y)$ — das zerfällt als $(\lambda_a)(y)$: erst der Name der Abbildung, dann das Argument. Das $a$ gehört zu $\lambda$, nicht zu $y$. Es gibt hier keine Funktion $a$.

## $\circ$ ist eine Zwei-Eingänge-Maschine

$\circ$ ist die **Verknüpfung** der Gruppe: zwei Eingänge, ein Ausgang, und das Ergebnis bleibt in $M$.

$$x\circ a \;=\; \text{„stecke } x \text{ links und } a \text{ rechts hinein“}$$

| Menge | Verknüpfung | $x\circ a$ |
|---|---|---|
| $\mathbb{Z}$ | Addition | $x+a$ |
| $\mathbb{Q}\setminus\{0\}$ | Multiplikation | $x\cdot a$ |
| Uhr $\mathbb{Z}/12$ | Addition modulo 12 | $x+a \bmod 12$ |
| Permutationen | Hintereinanderausführung | erst $x$, dann $a$ |

In der Aufgabe ist $\circ$ **abstrakt**: Du kennst nur die Axiome G1–G4, nicht die konkrete Rechnung. Deshalb schreibt man $\circ$ und nicht $+$ oder $\cdot$.

## Woher $x\circ a$ kommt

Die Aufgabe **definiert**:

$$\lambda_a(x):=x\circ a.$$

Das $:=$ heißt „ist definiert als“. Wörtlich: *Nimm das Argument und verknüpfe es von rechts mit $a$.*

Bild dazu: Nimm die Zwei-Eingänge-Maschine $\circ$, **klebe den rechten Eingang auf $a$ fest** und lass nur den linken Eingang übrig. Was übrig bleibt, ist eine Ein-Eingänge-Maschine — und die heißt $\lambda_a$.

Deshalb gilt für **jede** Eingabe:

$$\lambda_a(\text{irgendwas}) = \text{irgendwas}\circ a.$$

Mit $x$: $\lambda_a(x)=x\circ a$. Mit $y$: $\lambda_a(y)=y\circ a$. **Das ist der ganze „also“-Schritt.**

## Warum der Beweis so anfängt

Weil „injektiv“ genau das verlangt (VL02, Def. 1.21):

> $f$ ist injektiv, wenn für **alle** $x,y$ gilt: $f(x)=f(y)\Rightarrow x=y$.

Also macht man genau das:

1. Nimm zwei beliebige $x,y$.
2. Nimm an, ihre Bilder sind gleich: $\lambda_a(x)=\lambda_a(y)$.
3. Schreibe die Bilder aus: $x\circ a=y\circ a$.
4. Zeige $x=y$ (hier: rechts mit $a^{-1}$ kürzen).

Schritt 2 ist keine Behauptung, die man beweisen muss — das ist die **Voraussetzung** der Implikation.

## Warum zwei Elemente? — und wann drei

### Die logische Form

„Injektiv“ ist keine Eigenschaft eines einzelnen Elements, sondern eine Aussage über **Paare**:

$$\forall x,y\in M:\ \lambda_a(x)=\lambda_a(y)\Rightarrow x=y.$$

Ein „für alle“ und eine Implikation. Beweisskelett:

```
Seien x,y ∈ M beliebig.      ← „für alle“ abgehakt
Angenommen λ_a(x)=λ_a(y).    ← Prämisse der Implikation
...
Also x=y.                    ← Implikation gezeigt
```

- **„Seien“** heißt *wähle beliebig*, nicht „nimm an, dass“.
- **„mit …“** heißt *Prämisse annehmen*, nicht Ergebnis annehmen.
- **Zwei** Elemente, weil eine Kollision zwei braucht: zwei Eingänge, ein Ausgang.

Kontrapositiv ginge auch: $x\neq y\Rightarrow\lambda_a(x)\neq\lambda_a(y)$. Die direkte Form ist nur leichter, weil man eine Gleichung kürzen kann.

### Drei Buchstaben sind nicht drei Rollen

In A1(b) stehen drei Namen: $a,b,c$. Logisch sind es trotzdem **zwei Kandidaten**:

> Sei $a$ fest. Seien $b,c$ beide invers zu $a$. Zeige $b=c$.

- $a$: **fest** — das Objekt, dessen Inverse eindeutig sein soll.
- $b,c$: die **zwei Kandidaten**.

Erst wenn auch $a$ beliebig ist („für jedes $a$“), kommen drei Buchstaben zusammen — die Beweisform bleibt aber „zwei Kandidaten“.

### Wann welche Anzahl?

| Anzahl | Wann | Beispiel | Rollen |
|---|---|---|---|
| 1 | Eigenschaft eines Elements | $a^2=e\Rightarrow a=a^{-1}$ | $a$ beliebig |
| 2 | Kollision / Vergleich | injektiv: $f(x)=f(y)$ | $x,y$ beliebig |
| 2 | Eindeutigkeit eines Objekts | $e,e'$ neutral | beide Kandidaten |
| 2 + 1 fest | Eindeutigkeit bzgl. $a$ | A1(b): $b,c$ invers zu $a$ | $b,c$ Kandidaten, $a$ fest |
| 3 | Gesetz mit drei Slots | G1: $(ab)c=a(bc)$; K9: $a(b+c)=ab+ac$ | $a,b,c$ beliebig |
| 3 | Kürzen | $px=py\Rightarrow x=y$ | $x,y$ beliebig, $p$ fest |
| $n$ | Linearkombination | $\lambda_1v_1+\dots+\lambda_nv_n=0$ | $n$ Vektoren, $n$ Skalare |

**Warum drei bei G1?** Weil zwei **Klammerungen** verglichen werden; mit zwei Faktoren gäbe es nichts zu vergleichen.
**Warum $n$ bei linearer Unabhängigkeit?** Weil eine Linearkombination $n$ Summanden hat — die Definition quantifiziert über alle $n$-Tupel.

### Was dir konkret begegnet

| Aufgabe | Anzahl | Wer ist wer |
|---|---|---|
| A1 Eindeutigkeit | 2 Kandidaten (+1 fest) | $0,0'$ bzw. $b,c$; $a$ fest |
| A2 Tafel | viele Namen, wenige Rollen | $a$ neutral; $b,c,x,y,z$ Elemente |
| A3 Translation | 2 | $x,y$; bei surjektiv $y$ und $x:=y\circ a^{-1}$ |
| UE06 lineare Unabhängigkeit | $n$ | $n$ Vektoren + $n$ Skalare |
| UE06 Homomorphismus | 2 | $x,y$; $x+y$ ist berechnet, kein dritter Fall |

### Wie zähle ich im Testat?

1. **Behauptung lesen:** Steht dort „für alle“? Wie viele Variablen?
2. **Rollen sortieren:** beliebig / fest vorgegeben / selbst konstruiert.
3. **Erst dann** die Beweisform wählen.

> [!tip] Merksatz
> Die Anzahl der Buchstaben sagt nichts über die Anzahl der Fälle. Entscheidend ist die **Rolle**: beliebig, fest oder konstruiert.

## Was darf ich ersetzen?

### Die Annahme betrifft die Produkte

Bei „injektiv“ nimmst du an:

$$x\circ b=y\circ b.$$

Das ist eine Aussage über die **Produkte**, nicht über $x$ und $y$. Es ist **nicht** angenommen, dass $x=y$ — das ist die Behauptung.

### Erlaubt: ganze Terme

Gleichheit erlaubt **Ersetzung ganzer Ausdrücke**:

> Aus $A=B$ folgt: Wo $A$ als **ganzer Term** steht, darfst du $B$ hinschreiben.

- $x\circ b=y\circ b$ ⇒ den **ganzen Term** $x\circ b$ durch $y\circ b$ ersetzen: ja.
- Gleichung umdrehen: $y\circ b=x\circ b$: ja (Symmetrie).
- Das **$x$ allein** durch $y$ ersetzen: **nein** — dafür bräuchtest du $x=y$.

Schulbeispiel: $2+3=5$. „$2+3$“ durch „$5$“ ersetzen ist erlaubt; „$2$“ durch „$5$“ nicht.

### Warum nicht?

$x=y$ ist das **Ergebnis**, nicht die Voraussetzung. Wer es benutzt, argumentiert zirkulär:

> „Angenommen $x\circ b=y\circ b$. Weil $x=y$ ist, folgt $x=y$.“ ← verboten.

### Der Ausweg: kürzen

Aus $x\circ b=y\circ b$ folgt $x=y$ — aber durch **Rechtsmultiplikation mit $b^{-1}$**, nicht durch Ersetzen:

$$(x\circ b)\circ b^{-1}=(y\circ b)\circ b^{-1}
\;\overset{G1}{\Rightarrow}\;
x\circ(b\circ b^{-1})=y\circ(b\circ b^{-1})
\;\overset{G4}{\Rightarrow}\;
x\circ e=y\circ e
\;\overset{G3}{\Rightarrow}\;
x=y.$$

Das ist ein **Satz über Gruppen**, keine allgemeine Logikregel. Er braucht (G1), (G3), (G4).

### Gegenbeispiel: ohne Gruppe gilt es nicht

In $\mathbb{N}$ mit Multiplikation:

$$2\cdot 0=3\cdot 0=0,\qquad\text{aber }2\neq 3.$$

Die Null „schluckt“ den Unterschied. In einer Gruppe kann $b$ nichts schlucken, weil $b^{-1}$ existiert — die Mütze lässt sich abnehmen.

### Der Kreis zu Aufgabe 3

$x\circ b=y\circ b\Rightarrow x=y$ **ist genau** „$\lambda_b$ ist injektiv“. A3 beweist also die Erlaubnis zum Kürzen — und damit auch, warum das Lateinische Quadrat in A2 funktioniert.

### Merksatz

| Willst du … | Erlaubt? | Warum |
|---|---|---|
| ganze Terme ersetzen ($x\circ b$ durch $y\circ b$) | ja | das ist die Gleichung |
| Gleichung umdrehen | ja | Symmetrie von $=$ |
| $x$ durch $y$ ersetzen | **nein** | dafür müsstest du $x=y$ schon haben |
| $b$ rechts wegkürzen | ja, in Gruppen | (G1), (G3), (G4) |

## Lesetraining

| Ausdruck | Sprich | Bedeutung |
|---|---|---|
| $\lambda_a(x)$ | „lambda-a von x“ | $x$ wird gesteckt → $x\circ a$ |
| $\lambda_a(y)$ | „lambda-a von y“ | $y$ wird gesteckt → $y\circ a$ |
| $\lambda_a(y\circ a^{-1})$ | „lambda-a von (y∘a⁻¹)“ | das ganze $y\circ a^{-1}$ wird gesteckt → $(y\circ a^{-1})\circ a$ |

Die dritte Zeile ist der Surjektivitäts-Schritt. Wer die lesen kann, hat die Notation geknackt: **Die Klammer nach $\lambda_a$ ist das, was hineingeht — egal wie kompliziert es aussieht.**

## Konkretes Bild: Uhr

Nimm $M=\mathbb{Z}/12$ und $x\circ a=(x+a)\bmod 12$. Dann ist $\lambda_3$: „drehe um 3 weiter“.

- $\lambda_3(5)=8$.
- $\lambda_3(9)=0$.
- **Injektiv:** $\lambda_3(x)=\lambda_3(y)$ ⇒ $x+3\equiv y+3$ ⇒ $x=y$. Zwei verschiedene Startzeiten können nicht dieselbe Zielzeit haben.
- **Surjektiv:** Um bei 8 zu landen, starte bei 5 — also $8\circ 3^{-1}=8-3=5$.

In der Aufgabe ist $M$ abstrakt, aber die Geschichte ist dieselbe.

## Mini-Index

| Problem | Abschnitt |
|---|---|
| Was bedeutet $\lambda_a(x)$? | „Abbildung = Maschine“ und „$\lambda_a$ ist ein Name“ |
| Was macht $\circ$? | „$\circ$ ist eine Zwei-Eingänge-Maschine“ |
| Darf ich $x$ durch $y$ ersetzen? | „Was darf ich ersetzen?“ |
| Warum zwei oder drei Elemente? | „Warum zwei Elemente? — und wann drei“ |
| Warum ist der Beweis so lang? | „Die Zeile in Zeitlupe“ und „Eine Zeile oder mehrere?“ in [[BEWEISFORMEN]] |

## Merksätze

- Klammer nach einem Abbildungsnamen = „angewendet auf“, **nicht** „mal“.
- Der Index gehört zum Namen: $\lambda_a$ ist eine Maschine; $a(y)$ gibt es hier nicht.
- „also“ heißt in Beweisen meist: **Definition einsetzen**.
- $\circ$ ist die Verknüpfung der Gruppe; konkret wird sie erst durch das Beispiel.
- Wenn eine Zeile unklar ist: **benenne Maschine, Eingabe und Definition** — dann fällt der Rest auseinander.

## Verknüpfungen

- Methode: [[Aufgaben-Decoder]] · [[Beweisformen]]
- Struktur: [[Gruppe]]
- Anwendung: [[MafI1 UE05]] A3 · [[Bijektiv]]

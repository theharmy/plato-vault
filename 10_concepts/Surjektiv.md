---
title: "Surjektiv"
aliases: ["surjective", "Surjektion", "auf"]
tags: [math/discrete]
status: draft
source: "MafI1 VL02"
sisyphus: "ws26/MafI1/Vorlesungen/02_Abbildungen.md"
requires: ["[[Abbildung]]", "[[Bild und Urbild]]"]
leads_to: ["[[Bijektiv]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL02

# Surjektiv

**In einem Satz.** Surjektiv heißt: jedes $b \in B$ wird von mindestens einem $a \in A$ getroffen.

## Lesen & Schreiben

- Liest man: „$f$ ist surjektiv“, „$f$ ist eine Surjektion“, „$f$ trifft ganz $Y$“
- Symbole: $\forall y \in Y \ \exists x \in X \colon y = f(x)$; äquivalent $f(X) = Y$
- Englisch: surjective, onto
- Nicht verwechseln mit: [[Injektiv]] — mehrere Urbilder sind bei Surjektivität erlaubt, bei Injektivität verboten

## Definition

> [!abstract] Surjektiv — Def 1.22
> Eine Abbildung $f \colon X \to Y$ heißt **surjektiv**, wenn es für jedes Element $y \in Y$ ein $x \in X$ gibt, so dass $y = f(x)$ gilt.
>
> Bestandteile:
> - Die Aussage beginnt beim Ziel: jedes $y \in Y$ bekommt mindestens ein Urbild.
> - „Mindestens ein“ schließt mehrere Urbilder nicht aus.
> - Äquivalent ist $\operatorname{Bild}(f) = f(X) = Y$: die Zielmenge wird vollständig ausgeschöpft.

## Bild

Surjektiv heißt: im Ausgabefach bleibt kein Fach leer. Jedes $y$ hat einen Vorfahren, aber es dürfen mehrere sein. Für $f \colon \mathbb{R} \to \mathbb{R}$ heißt das: jede waagerechte Gerade auf Höhe von $Y$ schneidet den Graphen mindestens einmal.

| surjektiv | nicht surjektiv |
|---|---|
| $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^3$ | $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^2$ |
| $f \colon \mathbb{R} \to [0,\infty)$, $x \mapsto x^2$ | $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto e^x$ |

Die zweite Zeile zeigt: dieselbe Vorschrift $x^2$ ist surjektiv oder nicht, je nach Zielmenge.

## Beispiele

> [!example] Lineare Funktion
> $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto 3x-2$. Sei $y \in \mathbb{R}$ beliebig. Dann löst $x = (y+2)/3$ die Gleichung $f(x) = y$, also ist $f$ surjektiv.

> [!example] Quadrat auf der nichtnegativen Halbachse
> $f \colon \mathbb{R} \to [0,\infty)$, $x \mapsto x^2$. Sei $y \ge 0$. Dann ist $x = \sqrt{y}$ definiert und $f(x) = y$. Jedes Element der Zielmenge wird getroffen.

> [!example] Endliche Mengen
> $f \colon \{1,2,3\} \to \{a,b\}$ mit $1 \mapsto a$, $2 \mapsto b$, $3 \mapsto b$. Beide Zielelemente werden getroffen, also ist $f$ surjektiv. Injektiv ist $f$ nicht, weil $b$ zwei Urbilder hat.

> [!failure] Kein Beispiel
> $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^2$ ist nicht surjektiv: $y = -1$ hat kein Urbild, weil Quadrate nie negativ sind. Ebenso ist $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto e^x$ nicht surjektiv, denn $y = 0$ und alle $y < 0$ fehlen im Bild.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Surjektivität zeigen — „sei $y \in Y$ beliebig“ ansetzen und ein $x$ mit $f(x) = y$ konstruieren. Die Konstruktion ist der Beweis.
- **Aufgabentyp:** Surjektivität widerlegen — ein einziges $y \in Y$ angeben, das nicht im Bild liegt. Bei $\mathbb{R} \to \mathbb{R}$ sind negative Werte unter $x^2$ oder $y = 0$ unter $e^x$ typische Zeugen.
- **Falle:** Die Zielmenge entscheidet. $x \mapsto x^2$ ist surjektiv nach $[0,\infty)$ und nicht surjektiv nach $\mathbb{R}$; die Vorschrift ist dieselbe.
- **Falle:** Surjektivität sagt nichts über die Anzahl der Urbilder. „Mindestens ein“ heißt ein oder mehrere, nicht genau ein.
- **Falle:** Aus $\lvert A \rvert < \lvert B \rvert$ folgt, dass keine Abbildung $A \to B$ surjektiv ist. Zu wenige Argumente für zu viele Ziele.
- **Falle:** „$f$ ist surjektiv“ ohne Angabe der Zielmenge ist keine vollständige Aussage. Erst das Paar $(X,Y)$ legt fest, was zu treffen ist.

## Selbsttest

> [!question]- Warum ist $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^3-x$ surjektiv?
> $x^3-x$ ist stetig, strebt für $x \to \infty$ gegen $\infty$ und für $x \to -\infty$ gegen $-\infty$. Nach dem Zwischenwertsatz wird jeder reelle Wert mindestens einmal angenommen.

> [!question]- Ist $f \colon \mathbb{N} \to \mathbb{N}$, $n \mapsto n+1$ surjektiv?
> Nein. Das Urbild von $0$ müsste $n = -1$ sein, und $-1$ liegt nicht in $\mathbb{N}$. Die Abbildung ist injektiv, aber nicht surjektiv.

> [!question]- Ist $f \colon \{1,2\} \to \{a\}$ mit $1 \mapsto a$, $2 \mapsto a$ surjektiv?
> Ja. Das einzige Zielelement $a$ wird getroffen, sogar zweimal. Surjektivität verlangt keine Eindeutigkeit; injektiv ist die Abbildung nicht.

## Verknüpfungen

- Braucht: [[Abbildung]], [[Bild und Urbild]]
- Führt zu: [[Bijektiv]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/02_Abbildungen.md`

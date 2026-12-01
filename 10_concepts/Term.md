---
title: "Term"
aliases: ["term", "Terme", "S-Term", "Grundterm"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. C.1 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_C1_Grundlagen-der-Praedikatenlogik.pdf"
requires: ["[[Struktur]]", "[[Menge]]"]
leads_to: ["[[Prädikatenlogische Formel]]", "[[Substitution]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. C.1 (WS26/27)

# Term

**In einem Satz.** Ein Term ist ein Ausdruck, der ein Objekt des Definitionsbereichs bezeichnet.

## Lesen & Schreiben

- Liest man: „$f(c,x)$“ als „das Objekt, das die Funktion $f$ aus den Objekten $c$ und $x$ bildet“.
- Symbole: Variablen $x,y,z$; Konstantensymbole $a,b,c$; Funktionssymbole $f,g,h$; Anwendung mit Klammern, $f(t_1,\dots,t_k)$.
- Die Vorlesung schreibt $f^A$ für die konkrete Funktion einer Struktur und $f$ für das Symbol.
- Synonyme: S-Term · englisch: term, ground term
- Nicht verwechseln mit: [[Prädikatenlogische Formel]] — ein Term bezeichnet ein Objekt, eine Formel ist wahr oder falsch.

## Definition

> [!abstract] S-Terme
> Sei $S$ eine Signatur. Die Menge $PT(S)$ der $S$-Terme ist induktiv definiert:
>
> 1. Jede Variable ist ein $S$-Term.
> 2. Jedes Konstantensymbol aus $S$ ist ein $S$-Term.
> 3. Ist $f$ ein $k$-stelliges Funktionssymbol aus $S$ und sind $t_1,\dots,t_k$ $S$-Terme, so ist $f(t_1,\dots,t_k)$ ein $S$-Term.
>
> Bestandteile:
> - **Variable**: Platzhalter für ein Objekt; der Wert hängt von der Belegung ab.
> - **Konstante**: benennt ein festes Objekt der Grundmenge.
> - **Funktionsanwendung** $f(t_1,\dots,t_k)$: verlangt genau $k$ Terme; die Stelligkeit steht in $S$.

> [!info] Varianten
> Ein $S$-Term ohne Variablen heißt **Grundterm**; die Menge dieser Terme wird mit $GT(S)$ bezeichnet. Ist die Signatur aus dem Kontext klar, schreibt die Vorlesung nur „Terme“ statt „$S$-Terme“. Für arithmetische Signaturen ist außerdem Infixnotation üblich: $z \times z$ statt $\times(z,z)$.

## Bild

Terme sind Rezepte zur Objektkonstruktion, keine Behauptungen. Eine Konstante ist eine Zutat, eine Variable ein Platzhalter für eine Zutat, ein Funktionssymbol eine Küchenmaschine, die aus $k$ Zutaten ein neues Objekt macht. Ein Term lässt sich deshalb immer weiter verschachteln, und jedes Einsetzen konkreter Objekte liefert wieder ein Objekt — nie einen Wahrheitswert.

## Beispiele

> [!example] Terme über einer kleinen Signatur
> Sei $S = \{R, f, c\}$ mit 1-stelligem $R$ und 2-stelligem $f$. Dann sind
> $$c, \quad x, \quad f(c,c), \quad f(y, f(x,x))$$
> $S$-Terme: $c$ nach Regel 2, $x$ nach Regel 1, die beiden letzten nach zweimaliger Anwendung von Regel 3. Grundterme sind $c$, $f(c,c)$ und $f(c,f(c,c))$, weil sie keine Variablen enthalten.

> [!example] Arithmetik
> Über der Signatur der Peano-Arithmetik ist $\times(z,z)$ ein Term, in Infixschreibweise $z \times z$. Die Formel $\exists y\, (z \times z = y)$ enthält diesen Term als Argument; der Term selbst sagt nur „das Quadrat von $z$“.

> [!example] Wert eines Terms
> In einer Struktur mit $c^A = 0$ und $f^A(n,m) = n+m$ hat der Term $f(c,c)$ den Wert $0+0 = 0$. Der Wert wird rekursiv berechnet: erst die Werte der Argumente, dann die Funktion. Bei Variablen braucht man dafür eine Belegung $\beta$.

> [!failure] Kein Term
> $R(c)$ ist kein Term, sondern eine atomare Formel: $R$ ist ein Prädikat und liefert wahr/falsch. $f(x)$ ist bei 2-stelligem $f$ ebenfalls kein Term, weil ein Argument fehlt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Prüfen, ob ein Ausdruck ein Term ist — Regeln 1–3 von innen nach außen anwenden und bei jeder Funktionsanwendung die Stelligkeit kontrollieren.
- **Falle:** Term und Formel verwechseln. $f(x)$ bezeichnet ein Objekt, $R(f(x))$ behauptet etwas darüber; nur die zweite Zeile hat einen Wahrheitswert.
- **Falle:** Grundterm mit Term gleichsetzen. $f(x,c)$ ist ein Term, aber kein Grundterm; „grund“ heißt variablenfrei.
- **Falle:** Stelligkeit ignorieren. $f(c)$ mit 2-stelligem $f$ ist kein Term, auch wenn es wie eine sinnvolle Abkürzung aussieht.
- **Falle:** Klammern falsch lesen. $f(g(x),c)$ und $g(f(x,c))$ sind verschiedene Terme, auch wenn beide dieselben Symbole verwenden.

## Selbsttest

> [!question]- Ist $y$ ein Grundterm?
> Nein. $y$ ist eine Variable und damit ein Term, aber kein Grundterm, weil der Wert von der Belegung abhängt.

> [!question]- Wie viele unmittelbare Teilterm-Schritte hat $f(g(c), f(x,x))$?
> Die Wurzel ist $f$ mit den Argumenten $g(c)$ und $f(x,x)$; $g(c)$ hat den Teilterm $c$, $f(x,x)$ die Teilterme $x$ und $x$. Der Baum hat fünf Knoten; die genaue Zählung hängt davon ab, ob man Vorkommen oder verschiedene Terme zählt.

> [!question]- Warum ist $R(x)$ kein Term, obwohl $x$ ein Term ist?
> $R$ ist ein Prädikatssymbol. Es erwartet Terme als Argumente und bildet daraus eine Formel; das Ergebnis ist ein Wahrheitswert, kein Objekt.

## Verknüpfungen

- Braucht: [[Struktur]], [[Menge]]
- Führt zu: [[Prädikatenlogische Formel]], [[Substitution]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_C1_Grundlagen-der-Praedikatenlogik.pdf`

---
title: "Injektiv"
aliases: ["injective", "Injektion", "eineindeutig"]
tags: [math/discrete]
status: draft
source: "MafI1 VL02"
sisyphus: "ws26/MafI1/Vorlesungen/02_Abbildungen.md"
requires: ["[[Abbildung]]", "[[Bild und Urbild]]"]
leads_to: ["[[Bijektiv]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL02

# Injektiv

**In einem Satz.** Injektiv heißt: aus $f(a) = f(a')$ folgt $a = a'$.

## Lesen & Schreiben

- Liest man: „$f$ ist injektiv“, „$f$ ist eine Injektion“, „$f$ trennt Argumente“
- Symbole: $f(a) = f(a') \Rightarrow a = a'$; äquivalent $a \neq a' \Rightarrow f(a) \neq f(a')$
- Englisch: injective, one-to-one
- Nicht verwechseln mit: [[Surjektiv]] — injektiv verbietet Kollisionen, surjektiv verlangt Treffer

## Definition

> [!abstract] Injektiv — Def 1.21
> Eine Abbildung $f \colon X \to Y$ heißt **injektiv**, wenn keine zwei Elemente von $X$ auf dasselbe Element von $Y$ abgebildet werden.
>
> Äquivalent: für alle $a, a' \in X$ gilt
> $$ f(a) = f(a') \implies a = a'. $$
>
> Bestandteile:
> - Die Aussage beginnt bei den Werten: gleiche Werte erzwingen gleiche Argumente.
> - Kontrapositiv: $a \neq a'$ erzwingt $f(a) \neq f(a')$.
> - Kein Element von $Y$ wird doppelt getroffen; ob es getroffen wird, ist offen.

## Bild

Injektiv heißt: die Abbildung wirft nichts zusammen. Verschiedene Eingaben landen in verschiedenen Ausgabefächern, also ist $f$ auf ihrem Bild umkehrbar. Für $f \colon \mathbb{R} \to \mathbb{R}$ bedeutet das: keine waagerechte Gerade schneidet den Graphen zweimal.

| injektiv | nicht injektiv |
|---|---|
| $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto 2x+1$ | $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^2$ |
| $f \colon \mathbb{N} \to \mathbb{N}$, $n \mapsto n+1$ | $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto \lvert x \rvert$ |

## Beispiele

> [!example] Lineare Funktion
> $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto 2x+1$. Aus $f(a) = f(a')$ folgt $2a+1 = 2a'+1$, also $2a = 2a'$ und $a = a'$. Damit ist $f$ injektiv.

> [!example] Nachfolger auf $\mathbb{N}$
> $f \colon \mathbb{N} \to \mathbb{N}$, $n \mapsto n+1$. Aus $n+1 = n'+1$ folgt $n = n'$, also ist $f$ injektiv. Surjektiv ist $f$ nicht, weil $0$ kein Urbild hat — die beiden Begriffe sind unabhängig.

> [!example] Endliche Mengen
> $f \colon \{1,2,3\} \to \{a,b,c,d\}$ mit $1 \mapsto a$, $2 \mapsto c$, $3 \mapsto d$ ist injektiv: die drei Bilder sind paarweise verschieden. Das unbenutzte $b$ stört nicht.

> [!failure] Kein Beispiel
> $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^2$ ist nicht injektiv, denn $f(-1) = 1 = f(1)$ mit $-1 \neq 1$. Ebenso scheitert $f \colon \{1,2,3\} \to \{a,b\}$ mit $1 \mapsto a$, $2 \mapsto a$, $3 \mapsto b$: zwei Argumente teilen sich das Bild $a$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Injektivität zeigen — $f(a) = f(a')$ ansetzen und schrittweise $a = a'$ herleiten; bei differenzierbaren Funktionen stattdessen strenge Monotonie nachweisen.
- **Aufgabentyp:** Injektivität widerlegen — genau ein Paar $a \neq a'$ mit $f(a) = f(a')$ angeben. Ein Gegenbeispiel genügt.
- **Falle:** Injektivität hängt am Definitionsbereich. $x \mapsto x^2$ ist auf $[0,\infty)$ injektiv und auf $\mathbb{R}$ nicht; dieselbe Vorschrift, verschiedene Abbildungen.
- **Falle:** „kein $y$ wird doppelt getroffen“ ist nicht „jedes $y$ wird getroffen“. Das zweite ist [[Surjektiv]].
- **Falle:** Aus $\lvert A \rvert > \lvert B \rvert$ folgt, dass keine Abbildung $A \to B$ injektiv ist (Schubfachprinzip). Wer das übersieht, sucht eine Injektion, die es nicht geben kann.
- **Falle:** Ein einzelner Vergleich wie $f(1) \neq f(2)$ beweist nichts. Die Bedingung muss für alle Paare gelten.

## Selbsttest

> [!question]- Warum ist $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto x^3$ injektiv?
> $x \mapsto x^3$ ist auf $\mathbb{R}$ streng monoton wachsend. Aus $a < a'$ folgt $a^3 < a'^3$, also können verschiedene Argumente nie denselben Wert haben.

> [!question]- Gibt es eine injektive Abbildung $\{1,2,3,4\} \to \{a,b,c\}$?
> Nein. Vier Argumente müssten vier verschiedene Bilder haben, aber die Zielmenge hat nur drei Elemente. Das Schubfachprinzip erzwingt eine Kollision.

> [!question]- Ist $f \colon [0,\infty) \to \mathbb{R}$, $x \mapsto x^2$ injektiv?
> Ja. Für $a, a' \ge 0$ folgt aus $a^2 = a'^2$ die Gleichung $(a-a')(a+a') = 0$. Der zweite Faktor ist nur bei $a = a' = 0$ null, in jedem Fall also $a = a'$.

## Verknüpfungen

- Braucht: [[Abbildung]], [[Bild und Urbild]]
- Führt zu: [[Bijektiv]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/02_Abbildungen.md`

---
title: "Primzahl"
aliases: ["prime", "Primzahlen", "prim"]
tags: [math/discrete]
status: draft
source: "Schulstoff (nicht in MafI1 VL01–07)"
sisyphus: ""
requires: ["[[Teilbarkeit]]", "[[Natürliche Zahlen]]"]
leads_to: ["[[Modulare Arithmetik]]", "[[Körper]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Schulstoff (nicht in MafI1 VL01–07)

# Primzahl

**In einem Satz.** Eine Primzahl ist eine natürliche Zahl größer 1, die nur durch 1 und sich selbst teilbar ist.

## Lesen & Schreiben

- Liest man: „$p$ ist prim“, „$p$ prim“, „Primteiler von $n$“
- Symbole: $p \in \mathbb{P}$ · $p \mid n$ · Primfaktorzerlegung $n = p_1^{e_1}\cdots p_r^{e_r}$
- Englisch: prime (number)
- Nicht verwechseln mit: [[Teilbarkeit]] — „unzerlegbar“ ist eine Eigenschaft der Zahl, Teilbarkeit eine Relation zwischen zweien

## Definition

> [!abstract] Primzahl — Definition
> Eine Zahl $p \in \mathbb{N}$ heißt **Primzahl**, wenn
> - $p > 1$ gilt und
> - aus $d \mid p$ mit $d \in \mathbb{N}$ folgt: $d = 1$ oder $d = p$.
>
> Bestandteile:
> - Die Bedingung $p > 1$ schließt $1$ ausdrücklich aus
> - „Nur durch $1$ und sich selbst“ bedeutet: genau zwei positive Teiler
> - $2$ ist die einzige gerade Primzahl; jede weitere Primzahl ist ungerade

> [!info] Varianten
> In Ringen heißt ein Element **irreduzibel**, wenn es keine echte Faktorisierung hat, und **prim**, wenn aus $p \mid ab$ folgt $p \mid a$ oder $p \mid b$. In $\mathbb{Z}$ fallen beide Begriffe zusammen; in allgemeineren Ringen nicht.

## Bild

Primzahlen sind die Atome der Multiplikation: Jede natürliche Zahl größer $1$ lässt sich eindeutig in Primfaktoren zerlegen, und Primzahlen sind genau die Zahlen, die sich nicht weiter zerlegen lassen. Das Bild hat eine Grenze — „Atom“ beschreibt nur die multiplikative Struktur. Additiv verhalten sich Primzahlen unregelmäßig; niemand kennt eine geschlossene Formel für die $n$-te Primzahl.

## Beispiele

> [!example] Primzahlen
> $2, 3, 5, 7, 11, 13, 17, 19, 23, 29$ sind prim. Bei $7$ sind die positiven Teiler $1$ und $7$; bei $2$ sind sie $1$ und $2$. Die Zahl $2$ ist prim, obwohl sie gerade ist.

> [!example] Keine Primzahl
> $9 = 3\cdot 3$ ist nicht prim, denn $3$ ist ein Teiler mit $1 < 3 < 9$. Ebenso $91 = 7 \cdot 13$. Der Test muss nur bis $\lfloor\sqrt{n}\rfloor$ laufen: Hat $n$ einen Teiler $d$ mit $1 < d < n$, so ist einer der beiden Faktoren $\le \sqrt{n}$.

> [!example] Unendlich viele Primzahlen
> Angenommen, es gäbe nur endlich viele: $p_1,\dots,p_r$. Dann ist $N = p_1 p_2 \cdots p_r + 1$ größer als jede dieser Primzahlen. Jeder Primteiler von $N$ ist eine Primzahl, die in der Liste fehlt — denn die Division durch jedes $p_i$ lässt den Rest $1$. Widerspruch.

> [!failure] $1$ ist keine Primzahl
> $1$ hat nur einen positiven Teiler, nicht zwei. Nähme man $1$ auf, wäre die Primfaktorzerlegung nicht mehr eindeutig, weil man beliebig viele Faktoren $1$ anhängen könnte.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Primalität nachweisen — alle Primzahlen $p \le \sqrt{n}$ prüfen; genügt eine, ist $n$ zusammengesetzt.
- **Aufgabentyp:** „Es gibt unendlich viele Primzahlen der Form …“ — Widerspruchsbeweis mit einem konstruierten Produkt plus $1$, wie im Beispiel.
- **Falle:** „ungerade“ und „prim“ gleichsetzen. $9$ und $15$ sind ungerade, aber zusammengesetzt; $2$ ist prim und gerade.
- **Falle:** $1$ als Primzahl zählen. Die Definition verlangt $p > 1$, und dieser Teil ist nicht kosmetisch.
- **Falle:** $\sqrt{n}$ als Schranke vergessen und bis $n-1$ probieren — korrekt, aber unnötig teuer.
- **Falle:** Aus $p \mid ab$ sofort $p \mid a$ oder $p \mid b$ folgern, ohne die Primeigenschaft zu nennen. Das ist genau die Definition von „prim“ im Ring und gilt nicht für zusammengesetzte Teiler.

## Selbsttest

> [!question]- Warum ist $2$ eine Primzahl, obwohl $2$ gerade ist?
> „Gerade“ heißt durch $2$ teilbar. Die positiven Teiler von $2$ sind $1$ und $2$, also erfüllt $2$ die Definition. Geradheit und Primeigenschaft sind verschiedene Aussagen.

> [!question]- Warum reicht es, bis $\sqrt{n}$ zu prüfen?
> Hat $n$ einen echten Teiler $d$, so ist $n = d \cdot e$ mit $d,e > 1$. Mindestens einer der beiden ist $\le \sqrt{n}$; sonst wäre das Produkt größer als $n$.

> [!question]- Wo scheitert der Widerspruchsbeweis für unendlich viele Primzahlen, wenn man $1$ als prim zulässt?
> Dann ist $N$ selbst möglicherweise „prim“ im weiteren Sinn, und der Schritt „$N$ hat einen Primteiler aus der Liste“ verliert seine Eindeutigkeit. Die Konvention $p > 1$ hält den Beweis sauber.

## Verknüpfungen

- Braucht: [[Teilbarkeit]], [[Natürliche Zahlen]]
- Führt zu: [[Modulare Arithmetik]], [[Körper]]
- In Sisyphus: — (nicht in VL01–07)

---
title: "Teilbarkeit"
aliases: ["divisibility", "teilt", "Vielfaches"]
tags: [math/discrete]
status: draft
source: "Schulstoff (nicht in MafI1 VL01–07)"
sisyphus: ""
requires: ["[[Natürliche Zahlen]]"]
leads_to: ["[[Größter gemeinsamer Teiler]]", "[[Primzahl]]", "[[Modulare Arithmetik]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Schulstoff (nicht in MafI1 VL01–07)

# Teilbarkeit

**In einem Satz.** Teilbarkeit: $a$ teilt $b$, wenn es ein $k$ mit $b = ka$ gibt.

## Lesen & Schreiben

- Liest man: „$a$ teilt $b$“, „$b$ ist ein Vielfaches von $a$“, „$a$ ist ein Teiler von $b$“
- Symbole: $a \mid b$ · Gegenrichtung $a \nmid b$ · Quotient $\frac{b}{a}$ · $a \mid b$ heißt nicht $a \le b$
- Englisch: divisibility, $a$ divides $b$
- Nicht verwechseln mit: [[Modulare Arithmetik]] — dort wird zusätzlich der Rest betrachtet, hier nur ob er $0$ ist

## Definition

> [!abstract] Teilbarkeit — Definition
> Seien $a, b \in \mathbb{Z}$ mit $a \neq 0$. Dann heißt $a$ **Teiler** von $b$, geschrieben $a \mid b$, wenn es ein $k \in \mathbb{Z}$ gibt mit
> $$ b = k a. $$
> Andernfalls schreibt man $a \nmid b$.
>
> Bestandteile:
> - $k$ darf negativ sein; $-3 \mid 6$, denn $6 = (-2)\cdot(-3)$
> - Die Bedingung $a \neq 0$ verhindert, dass $0 \mid 0$ als gültig gilt; sonst wäre jedes $k$ Zeuge
> - $a \mid b$ ist eine Relation auf $\mathbb{Z}$, keine Rechenoperation

> [!info] Varianten
> Manche Texte lassen $a = 0$ zu und definieren $0 \mid b$ nur für $b = 0$. Für Rechnungen ist die Fassung mit $a \neq 0$ sauberer, weil dann der Quotient $b/a$ eine ganze Zahl ist.

## Bild

Teilbarkeit ist die Frage, ob man $b$ lückenlos aus Stücken der Länge $a$ legen kann. $6$ lässt sich aus Dreierstücken legen, $7$ nicht — es bleibt ein Rest. Dieses „bleibt ein Rest“ ist der Übergang zur [[Modulare Arithmetik]]: Dort wird der Rest selbst zum Objekt. Teilbarkeit ist damit die schärfste Form des Restvergleichs, nämlich Rest $0$.

## Beispiele

> [!example] Teilt
> $3 \mid 12$, denn $12 = 4 \cdot 3$. Ebenso $5 \mid (-20)$, denn $-20 = (-4)\cdot 5$. Jede Zahl ungleich $0$ teilt sich selbst: $a = 1 \cdot a$.

> [!example] Teilt nicht
> $7 \nmid 12$. Wäre $12 = 7k$ mit $k \in \mathbb{Z}$, so bliebe $12/7 \notin \mathbb{Z}$; die Division geht nicht auf. Der Rest ist $5$, denn $12 = 1\cdot 7 + 5$.

> [!example] Transitivität
> Aus $4 \mid 12$ und $12 \mid 60$ folgt $4 \mid 60$: Es gibt $k = 3$ und $l = 5$ mit $12 = 3\cdot 4$ und $60 = 5 \cdot 12$, also $60 = (5\cdot 3)\cdot 4 = 15 \cdot 4$. Dieselbe Rechnung zeigt: Ist $a \mid b$ und $a \mid c$, so teilt $a$ auch jede Linearkombination $\lambda b + \mu c$.

> [!failure] Teilbarkeit ist keine Äquivalenzrelation
> $2 \mid 6$, aber $6 \nmid 2$. Die Symmetrie fehlt, also ist $\mid$ weder Äquivalenz- noch Ordnungsrelation. Aus $a \mid b$ und $b \mid a$ folgt nur $a = \pm b$, nicht $a = b$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige $a \mid b$“ — ein konkretes $k$ angeben und $b = ka$ vorrechnen; das ist der ganze Beweis.
- **Aufgabentyp:** „Zeige $a \nmid b$“ — meist über den Rest oder über die Größe: Für $b \neq 0$ folgt aus $a \mid b$ schon $|a| \le |b|$.
- **Falle:** Richtung verwechseln. $a \mid b$ heißt „$a$ teilt $b$“, nicht „$a$ ist durch $b$ teilbar“.
- **Falle:** $1$ teilt jede Zahl, $0$ wird von jeder Zahl ungleich $0$ geteilt. Beides sind Grenzfälle, die in Aufgaben gern übersehen werden.
- **Falle:** Teilbarkeit in $\mathbb{Z}$ und in $\mathbb{Q}$ sind verschieden. In $\mathbb{Q}$ ist jede Zahl durch jede Zahl ungleich $0$ teilbar — dort ist der Begriff inhaltsleer.
- **Falle:** Aus $a \mid (b+c)$ folgt nicht $a \mid b$ und $a \mid c$. Gegenbeispiel: $2 \mid (1+3)$, aber $2 \nmid 1$.

## Selbsttest

> [!question]- Warum fordert die Definition $a \neq 0$?
> Sonst wäre $0 \mid 0$ wahr, weil $0 = k\cdot 0$ für jedes $k$ gilt. Der Teiler wäre nicht eindeutig bestimmt und der Quotient $b/a$ nicht definiert.

> [!question]- Gilt $a \mid b \Rightarrow a \mid (-b)$?
> Ja. Aus $b = ka$ folgt $-b = (-k)a$, und mit $k$ ist auch $-k$ ganz.

> [!question]- Ist $\mid$ auf $\mathbb{N}$ antisymmetrisch?
> Ja. Aus $a \mid b$ und $b \mid a$ mit $a,b \in \mathbb{N}$ folgt $a = b$, weil negative Vielfache dort nicht vorkommen. Auf $\mathbb{Z}$ gilt nur $a = \pm b$.

## Verknüpfungen

- Braucht: [[Natürliche Zahlen]]
- Führt zu: [[Größter gemeinsamer Teiler]], [[Primzahl]], [[Modulare Arithmetik]]
- In Sisyphus: — (nicht in VL01–07)

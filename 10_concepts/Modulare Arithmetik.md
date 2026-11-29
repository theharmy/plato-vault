---
title: "Modulare Arithmetik"
aliases: ["modular arithmetic", "Kongruenz", "Restklassen", "Rechnen modulo"]
tags: [math/discrete]
status: draft
source: "Schulstoff / Kryptografie-Grundlagen"
sisyphus: ""
requires: ["[[Teilbarkeit]]", "[[Äquivalenzrelation]]", "[[Größter gemeinsamer Teiler]]"]
leads_to: ["[[Gruppe]]", "[[Ring]]", "[[Körper]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Schulstoff / Kryptografie-Grundlagen (nicht in MafI1 VL01–07)

# Modulare Arithmetik

**In einem Satz.** In der modularen Arithmetik rechnet man mit Resten, wobei $a \equiv b \pmod m$ gilt, wenn $m$ die Differenz teilt.

## Lesen & Schreiben

- Liest man: „$a$ ist kongruent zu $b$ modulo $m$“, „$a$ modulo $m$“, „Rest von $a$ bei Division durch $m$“
- Symbole: $a \equiv b \pmod m$ · $a \bmod m \in \{0,\dots,m-1\}$ · Restklasse $[a]_m$ · $\mathbb{Z}/m\mathbb{Z}$
- Englisch: modular arithmetic, congruence
- Nicht verwechseln mit: [[Teilbarkeit]] — $m \mid (a-b)$ ist die Aussage, $a \bmod m$ ist der gewählte Vertreter

## Definition

> [!abstract] Kongruenz modulo $m$ — Definition
> Sei $m \in \mathbb{N}$, $m \ge 1$. Für $a,b \in \mathbb{Z}$ setze
> $$ a \equiv b \pmod m \;:\iff\; m \mid (a-b). $$
> Die **Restklasse** von $a$ ist $[a]_m = \{a + km \mid k \in \mathbb{Z}\}$; die Menge aller Restklassen ist $\mathbb{Z}/m\mathbb{Z}$.
>
> Bestandteile:
> - $\equiv$ ist eine [[Äquivalenzrelation]]: reflexiv, symmetrisch, transitiv
> - Jede Klasse hat genau einen Vertreter in $\{0,1,\dots,m-1\}$, den **Rest** $a \bmod m$
> - Addition und Multiplikation sind wohldefiniert: $[a]+[b] := [a+b]$ und $[a]\cdot[b] := [ab]$ hängen nicht von den Vertretern ab

> [!info] Varianten
> Für $m = 1$ ist alles kongruent; $\mathbb{Z}/1\mathbb{Z}$ hat ein einziges Element. Für $m = 0$ ist die Kongruenz die Gleichheit, aber $a \bmod 0$ ist nicht definiert. Üblich ist $m \ge 2$.

## Bild

Modulo-Rechnen ist Rechnen auf einem Zifferblatt mit $m$ Stunden: $10$ und $3$ liegen auf demselben Platz, wenn $m = 7$ ist. Man darf addieren und multiplizieren, indem man nach jedem Schritt auf das Blatt zurückfällt. Division ist der Sonderfall: Sie funktioniert nur, wenn der Teiler mit $m$ teilerfremd ist — sonst teilt man durch eine Zahl, die auf dem Blatt mehrfach vorkommt.

## Beispiele

> [!example] Kongruenz prüfen
> $17 \equiv 5 \pmod{12}$, denn $12 \mid (17-5) = 12$. Ebenso $17 \equiv 5 \pmod 6$ und $17 \equiv 2 \pmod 5$. Der Rest ist jeweils der Vertreter in $\{0,\dots,m-1\}$.

> [!example] Große Potenz reduzieren
> Gesucht ist $3^{100} \bmod 7$. Es gilt $3^2 = 9 \equiv 2$, $3^3 \equiv 6 \equiv -1$, also $3^6 \equiv 1$. Mit $100 = 6\cdot 16 + 4$ folgt
> $$ 3^{100} = (3^6)^{16}\cdot 3^4 \equiv 1^{16}\cdot 81 \equiv 81 - 77 = 4 \pmod 7. $$
> Zwischenreduktion hält die Zahlen klein; das Ergebnis ist trotzdem exakt.

> [!example] Inverses modulo $m$
> Modulo $7$ ist $3\cdot 5 = 15 \equiv 1$, also $3^{-1} \equiv 5 \pmod 7$. Allgemein existiert $a^{-1}$ genau dann, wenn $\gcd(a,m) = 1$; den Koeffizienten liefert der erweiterte euklidische Algorithmus aus [[Größter gemeinsamer Teiler]].

> [!failure] Division ist nicht immer erlaubt
> Modulo $6$ gilt $2\cdot 3 = 6 \equiv 0$, obwohl keiner der Faktoren $0$ ist. Aus $2x \equiv 2y$ folgt hier nicht $x \equiv y$; $2$ hat kein Inverses, weil $\gcd(2,6) = 2 \neq 1$. $\mathbb{Z}/6\mathbb{Z}$ ist ein Ring, aber kein Körper.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Potenzen modulo $m$ berechnen — Basis reduzieren, Periode der Potenzen suchen, dann den Exponenten modulo der Periode verkleinern.
- **Aufgabentyp:** Lineare Kongruenz $ax \equiv b \pmod m$ lösen — lösbar genau dann, wenn $\gcd(a,m) \mid b$; dann $\gcd(a,m)$ Lösungen modulo $m$.
- **Falle:** $a \equiv b \pmod m$ mit $a = b \bmod m$ verwechseln. Das eine ist eine Relation zwischen zwei Zahlen, das andere die Auswahl eines Vertreters.
- **Falle:** Kürzen ohne Teilerfremdheit. Aus $ac \equiv bc \pmod m$ folgt nur $a \equiv b \pmod{m/\gcd(c,m)}$.
- **Falle:** Negative Zahlen. $-1 \bmod 7 = 6$, nicht $-1$; der Standardvertreter liegt in $\{0,\dots,m-1\}$.
- **Falle:** $\mathbb{Z}/m\mathbb{Z}$ für automatisch einen Körper halten. Das gilt genau für prime $m$; für $m = 4$ ist $2\cdot 2 \equiv 0$.

## Selbsttest

> [!question]- Warum ist $\equiv \pmod m$ eine Äquivalenzrelation?
> Reflexiv: $m \mid 0$. Symmetrisch: $m \mid (a-b)$ impliziert $m \mid (b-a)$. Transitiv: aus $a-b = km$ und $b-c = lm$ folgt $a-c = (k+l)m$.

> [!question]- Warum darf man bei Produkten schon vorher reduzieren?
> Weil die Restklassenmultiplikation wohldefiniert ist: $(a+km)(b+lm) = ab + m(\dots)$, also ändert ein anderer Vertreter das Ergebnis modulo $m$ nicht.

> [!question]- Wann ist $\mathbb{Z}/m\mathbb{Z}$ ein Körper?
> Genau dann, wenn $m$ prim ist. Dann ist jede Zahl $1,\dots,m-1$ teilerfremd zu $m$ und besitzt ein Inverses; für zusammengesetztes $m$ gibt es Nullteiler.

## Verknüpfungen

- Braucht: [[Teilbarkeit]], [[Äquivalenzrelation]], [[Größter gemeinsamer Teiler]]
- Führt zu: [[Gruppe]], [[Ring]], [[Körper]]
- In Sisyphus: — (nicht in VL01–07)

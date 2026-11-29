---
title: "Indexshift"
aliases: ["index shift", "Indexverschiebung", "Umindizierung"]
tags: [math/discrete]
status: draft
source: "MafI1 / DAP1"
sisyphus: ""
requires: ["[[Summenzeichen]]"]
leads_to: ["[[Teleskopsumme]]", "[[Doppelsumme]]", "[[Vollständige Induktion]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 / DAP1

# Indexshift

**In einem Satz.** Ein Indexshift benennt den Laufindex um, ohne die Summe zu ändern.

## Lesen & Schreiben

- Liest man: „substituiere $j = i-1$“ oder „verschiebe den Index um $1$“
- Symbole: alter Laufindex $i$, neuer Laufindex $j$, Verschiebung $c \in \mathbb{Z}$
- Die Substitution wirkt an **drei** Stellen: im Summanden, in der unteren und in der oberen Grenze.
- Englisch: index shift, change of index
- Nicht verwechseln mit: [[Summenzeichen]] — der Shift ist eine Operation *auf* Summen, keine eigene Schreibweise

## Definition

> [!abstract] Indexshift
> Sei $c \in \mathbb{Z}$ und $j = i + c$, also $i = j - c$. Dann gilt
> $$\sum_{i=m}^{n} a_i = \sum_{j=m+c}^{n+c} a_{j-c}.$$
> Der Summand wird mitverschoben; die Grenzen wandern um dasselbe $c$.
>
> Bestandteile:
> - $c > 0$: Index nach oben verschieben, Grenzen steigen
> - $c < 0$: Index nach unten verschieben, Grenzen fallen
> - Der Name $j$ ist beliebig; entscheidend ist die Beziehung zwischen altem und neuem Index.

Kurz: Wer den Index um $c$ verschiebt, verschiebt beide Grenzen um $c$ und ersetzt im Summanden $i$ durch $j-c$.

## Bild

Ein Indexshift ist ein Umschreiben der Adressen, nicht ein Umordnen der Pakete. Jeder Summand behält seinen Wert, bekommt aber eine neue Nummer. Wer nur die Nummern ändert und die Grenzen stehen lässt, schneidet Pakete ab oder erfindet neue.

## Beispiele

> [!example] Verschiebung um eins
> $$\sum_{i=1}^{n} i^2 = \sum_{j=0}^{n-1} (j+1)^2.$$
> Hier ist $j = i-1$, also $i = j+1$; die Grenzen $1$ und $n$ werden zu $0$ und $n-1$. Beide Summen haben $n$ Summanden.

> [!example] Geometrische Summe
> Mit $j = i+1$ wird aus $\sum_{i=0}^{n} q^i$ die Summe $\sum_{j=1}^{n+1} q^{j-1}$. Das ist nützlich, um beim Beweis der Formel $\frac{q^{n+1}-1}{q-1}$ beide Summen über denselben Index laufen zu lassen.

> [!example] Shift in einer Doppelsumme
> $\sum_{i=1}^{n} \sum_{j=1}^{i} a_{ij} = \sum_{i=1}^{n} \sum_{k=0}^{i-1} a_{i,k+1}$. Der äußere Index bleibt, der innere wird verschoben — die obere Grenze hängt von $i$ ab und wandert mit.

> [!failure] Kein Indexshift
> $\sum_{i=1}^{n} a_i = \sum_{i=0}^{n+1} a_i$ ist kein Indexshift, sondern eine andere Summe: links stehen $n$ Summanden, rechts $n+2$. Mit $j = i-1$ lautet die korrekte Umformung $\sum_{j=0}^{n-1} a_{j+1}$ — Grenzen und Summand wandern gemeinsam.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** zwei Summen auf denselben Laufindex bringen, um sie zu addieren; Induktionsschritt so umformen, dass die Induktionsvoraussetzung passt; Laufindex an eine Formel anpassen.
- **Falle:** Grenzen nicht mitverschieben. Das ist der häufigste Fehler: Der Summand wird korrekt ersetzt, die Grenzen bleiben alt.
- **Falle:** Das Vorzeichen der Verschiebung verwechseln. Aus $j = i-1$ folgt $i = j+1$, nicht $i = j-1$.
- **Falle:** In einer Doppelsumme den falschen Index verschieben. Immer nur einen Laufindex pro Schritt, und die Abhängigkeiten der Grenzen beachten.
- **Falle:** Den Shift als Wertänderung verkaufen. Ein Shift ändert den Wert nie — er ist nur eine Umbenennung.

## Selbsttest

> [!question]- Wie lautet $\sum_{i=1}^{n} a_i$ nach der Substitution $j = i+2$?
> $\sum_{j=3}^{n+2} a_{j-2}$. Die Grenzen steigen um $2$, der Summand bekommt $i = j-2$.

> [!question]- Warum darf man den Laufindex umbenennen, aber nicht die Grenzen weglassen?
> Weil der Laufindex gebunden ist und nur Platzhalter spielt. Die Grenzen legen fest, welche Indizes tatsächlich durchlaufen werden — ohne sie ist die Summe eine andere.

> [!question]- Ändert ein Indexshift den Wert einer Summe?
> Nein. Es werden dieselben Summanden in derselben Reihenfolge addiert, nur anders nummeriert.

## Verknüpfungen

- Braucht: [[Summenzeichen]]
- Führt zu: [[Teleskopsumme]], [[Doppelsumme]], [[Vollständige Induktion]]
- In Sisyphus: —

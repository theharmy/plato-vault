---
title: "Merkmal und Datentyp"
aliases: ["variable and data type", "Merkmal", "Datentyp", "Skalenniveau"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 2–4 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Deskriptive Statistik]]"]
leads_to: ["[[Häufigkeitstabelle]]", "[[Grafische Darstellung]]", "[[Lagemaß]]", "[[Streuungsmaß]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 2–4 (WS26/27)

# Merkmal und Datentyp

**In einem Satz.** Ein Merkmal ist eine Eigenschaft, die an Untersuchungseinheiten erhoben wird; sein Datentyp bestimmt, welche Auswertungen sinnvoll sind.

## Lesen & Schreiben

- Liest man: „Merkmal $X$“, „Merkmalsträger $e_n$“, „Ausprägung $x$“, „Urliste $x_1,\dots,x_N$“
- Symbole: $M_N=\{e_1,\dots,e_N\}$ Population · $W_X=\{x_{(1)},\dots,x_{(J)}\}$ Wertebereich · $D_N=\{x_1,\dots,x_N\}$ Urliste
- Synonyme: Variable, Erhebungsmerkmal · englisch: variable, data type, scale level
- Nicht verwechseln mit: [[Häufigkeitstabelle]] — die zählt Ausprägungen; der Datentyp entscheidet vorher, welche Zählung und welche Kennzahl zulässig ist

## Definition

> [!abstract] Merkmal und Datentyp
> Eine Population $M_N=\{e_1,\dots,e_N\}$ besteht aus Untersuchungseinheiten $e_n$. Ein Merkmal $X$ ordnet jeder Einheit genau eine Merkmalsausprägung $x_n=X(e_n)$ aus dem Wertebereich $W_X=\{x_{(1)},\dots,x_{(J)}\}$ zu. Die gemessenen Werte bilden die Urliste $D_N=\{x_1,\dots,x_N\}$.
>
> Skalentypen:
> - **nominal:** Aussagen nur über Gleichheit und Verschiedenheit,
> - **ordinal:** zusätzlich über Größer und Kleiner,
> - **quantitativ/metrisch, Intervall:** zusätzlich über Differenzen,
> - **quantitativ/metrisch, Verhältnis:** zusätzlich über Verhältnisse.
>
> Datentyp: **diskret**, wenn der Wertebereich endlich oder abzählbar unendlich viele Ausprägungen hat; **stetig**, wenn er überabzählbar viele Ausprägungen hat.

> [!info] Varianten
> Qualitativ heißt im Skript immer diskret. Das Skalenniveau steigt von nominal über ordinal und Intervall bis Verhältnis; jede Stufe erlaubt mehr Rechenoperationen als die vorige.

## Bild

Der Datentyp ist die Auflösung, in der eine Eigenschaft gemessen wird. Nominal unterscheidet nur Etiketten, ordinal bringt eine Reihenfolge, Intervall erlaubt Abstände, Verhältnis zusätzlich Quotienten. Wer eine feinere Skala voraussetzt, als die Daten tragen, rechnet mit Information, die nie erhoben wurde.

## Beispiele

> [!example] Merkmale aus dem Skriptbeispiel
> | Merkmal | Ausprägungen | Wertebereich | Skala |
> |---|---|---|---|
> | Form | Ellipse, Rechteck | $\{\text{Ellipse},\text{Rechteck}\}$ | nominal, dichotom |
> | Farbe | Rot, Blau, Grün, Gelb | $\{\text{Blau},\text{Gelb},\text{Grün},\text{Rot}\}$ | nominal |
> | Linienart | durchgängig, gepunktet, gestrichelt | drei Ausprägungen | ordinal |
> | Breite in cm | $2,1,1,2,1,3$ | $(0,\infty)$ | quantitativ, Verhältnis |
>
> Form und Farbe erlauben nur Gleichheitsvergleiche. Bei der Linienart ist eine Ordnung sinnvoll, der Abstand zwischen zwei Linienarten aber nicht. Breite und Höhe sind metrisch; nur dort sind Mittelwert und Varianz unmittelbar interpretierbar.

> [!example] Skalenniveau senken
> Eine exakt gemessene Breite ist stetig. Wird auf ganze Zentimeter gerundet, entsteht ein diskretes Merkmal; die genauen Werte gehen verloren. Wird nur „schmal, mittel, breit“ notiert, entsteht ein ordinales Merkmal; die Abstände gehen verloren. Wird daraus nur „schmal, breit“ ohne Reihenfolge, entsteht ein nominales Merkmal; die Ordnung geht verloren. Jede Senkung ist zulässig, kostet aber Information.

> [!example] Dichotomes nominales Merkmal
> Eine Farbe mit $W_X=\{\text{Blau},\text{Gelb}\}$ ist nominal mit $J=2$. Die Dummykodierung $d_i(1)=\mathbf{1}_{x_i=\text{Blau}}$ und $d_i(2)=\mathbf{1}_{x_i=\text{Gelb}}$ erzeugt Zahlen, ändert aber den Datentyp nicht. Der Modus bleibt das einzige sinnvolle Lagemaß.

> [!failure] Kein metrisches Merkmal
> Farben als $1,2,3,4$ zu kodieren und daraus einen Mittelwert zu bilden, ergibt eine Zahl ohne Bedeutung. Die Kodierung suggeriert Abstände, die das nominale Merkmal nicht besitzt. Dasselbe scheitert bei Schulnoten, wenn der Abstand von 1 zu 2 als gleich dem von 3 zu 4 behandelt wird.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Skalenniveau bestimmen, Datentyp (diskret/stetig) angeben und die zulässigen Lage- und Streuungsmaße nennen.
- **Falle:** Aus der Zahlendarstellung auf das Skalenniveau schließen. Eine kodierte Kategorie bleibt nominal, auch wenn sie als Zahl im Datensatz steht.
- **Falle:** „qualitativ“ mit „stetig“ verbinden. Qualitativ ist im Skript immer diskret; stetig kann nur ein quantitatives Merkmal sein.
- **Falle:** Bei Verhältnis- und Intervallskala denselben Nullpunkt annehmen. Nur bei der Verhältnisskala sind Quotienten wie „doppelt so breit“ sinnvoll.

## Selbsttest

> [!question]- Warum ist der Modus bei nominalen Daten das einzige Lagemaß?
> Weil nominale Ausprägungen keine sinnvollen Abstände besitzen. Ein Mittelwert oder Median würde eine Ordnung und eine Metrik voraussetzen, die nicht definiert sind; der Modus nutzt nur die Häufigkeit.

> [!question]- Was geht bei der Überführung von stetig nach diskret verloren?
> Die genaue Lage zwischen den Rasterpunkten. Nach dem Runden ist nur noch die Klasse bekannt; unterschiedliche Ausgangswerte können dieselbe gerundete Ausprägung erhalten.

> [!question]- Ist eine dichotome Variable immer nominal?
> Nein. Dichotom heißt nur, dass es zwei Ausprägungen gibt. Ein dichotomes Merkmal kann nominal sein, etwa Farbe, oder ordinal, etwa „klein/groß“ mit Ordnung.

## Verknüpfungen

- Braucht: [[Deskriptive Statistik]]
- Führt zu: [[Häufigkeitstabelle]], [[Grafische Darstellung]], [[Lagemaß]], [[Streuungsmaß]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

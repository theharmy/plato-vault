---
title: "WRUMS UE01"
aliases: ["Übungsblatt 1 WRUMS", "WRUMS UE01", "Statistik Blatt 1"]
tags: [math/stochastik, uebung]
status: draft
source: "WRUMS Übungsblatt 1 (WS26/27)"
sisyphus: "ws26/WRUMS/Uebungen/UE01.pdf"
requires: ["[[Merkmal und Datentyp]]", "[[Häufigkeitstabelle]]", "[[Lagemaß]]", "[[Grafische Darstellung]]", "[[Quantil]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS Übungsblatt 1 (WS26/27). Es gibt keine offizielle Musterlösung; die Lösungen sind eigene Rechnungen.

# WRUMS Blatt 1 — Datentypen und univariate Daten

**Worum es geht.** Datentypen erkennen, Häufigkeiten zählen, ein Histogramm mit korrekten Flächen zeichnen und Lagemaße berechnen. Dazu die Standardaufgabe: eine fehlende Beobachtung aus einer Kennzahl rekonstruieren.

## Aufgabe 1 — Datentypen an Zimmerpflanzen

> [!question] Aufgabe 1
> Nenne für jeden Datentyp ein passendes Merkmal eines Pflanzenexemplars und (außer bei binär) drei sinnvolle Ausprägungen.

> [!example]- Lösung
> | Typ | Merkmal | Ausprägungen |
> |---|---|---|
> | nominal | Pflanzenart | Rose, Tulpe, Farn |
> | ordinal | Pflegeaufwand | niedrig, mittel, hoch |
> | quantitativ diskret | Anzahl Blüten | 0, 3, 7 |
> | quantitativ stetig | Blatthöhe in cm | 12,4 · 15,0 · 18,7 |
> | binär | blüht | ja / nein |
>
> Der Unterschied nominal/ordinal ist die **Ordnung**: Bei „Pflegeaufwand“ ist „hoch“ mehr als „mittel“; bei „Pflanzenart“ gibt es kein Mehr.

**Konzepte:** [[Merkmal und Datentyp]]

## Aufgabe 2 — Der Prüfungsdatensatz

> [!question] Aufgabe 2
> Acht Personen mit Studiengang, Körpergröße (cm) und Anzahl richtiger Antworten.
> (a) absolute und relative Häufigkeiten des Studiengangs, Säulendiagramm.
> (b) ein sinnvolles Lagemaß für den Studiengang.
> (c) Histogramm der Körpergrößen zu den Klassen $(165,170],\dots,(190,195]$ mit Fläche = relative Häufigkeit.
> (d) Stichprobenumfang, Modus, Median, arithmetisches Mittel der richtigen Antworten.
> (e) empirische Verteilungsfunktion der richtigen Antworten.

> [!example]- Lösung (a)
> | Studiengang | absolut | relativ |
> |---|---|---|
> | Geografie | 2 | 0,25 |
> | Geschichte | 5 | 0,625 |
> | Politikwissenschaft | 1 | 0,125 |
>
> Summe 8. Das Säulendiagramm hat drei Säulen; die Höhe ist die absolute Häufigkeit.

> [!example]- Lösung (b)
> Bei nominalen Merkmalen ist der **Modus** das einzige sinnvolle Lagemaß: „Geschichte“ mit 5 von 8 Nennungen. Mittelwert oder Median setzen eine Ordnung voraus.

> [!example]- Lösung (c)
> Größen: 166, 182, 194, 177, 167, 181, 183, 175.
>
> | Klasse | absolut | relativ | Rechteckhöhe (rel. / 5) |
> |---|---|---|---|
> | (165,170] | 2 | 0,250 | 0,050 |
> | (170,175] | 1 | 0,125 | 0,025 |
> | (175,180] | 1 | 0,125 | 0,025 |
> | (180,185] | 3 | 0,375 | 0,075 |
> | (185,190] | 0 | 0,000 | 0,000 |
> | (190,195] | 1 | 0,125 | 0,025 |
>
> Die Höhe ist **nicht** die relative Häufigkeit, sondern relative Häufigkeit geteilt durch die Klassenbreite 5 — sonst stimmt die Fläche nicht.
> Achtung bei den Grenzen: 175 liegt in $(170,175]$, nicht in $(175,180]$.

> [!example]- Lösung (d)
> Werte: $3,1,2,3,1,5,2,3$.
> - $n = 8$.
> - **Modus:** $3$ (dreimal).
> - **Median:** sortiert $1,1,2,2,3,3,3,5$; Mittel der 4. und 5. Beobachtung: $(2+3)/2 = 2{,}5$.
> - **Mittel:** $(3+1+2+3+1+5+2+3)/8 = 20/8 = 2{,}5$.

> [!example]- Lösung (e)
> Empirische Verteilungsfunktion: $F(x)$ ist der Anteil der Werte $\le x$.
>
> | $x$ | 1 | 2 | 3 | 5 |
> |---|---|---|---|---|
> | $F(x)$ | 0,25 | 0,50 | 0,875 | 1,00 |
>
> Dazwischen ist $F$ konstant, an den Sprungstellen springt sie. Zeichnung: Treppenfunktion von 0 bis 1.

**Konzepte:** [[Häufigkeitstabelle]], [[Grafische Darstellung]], [[Lagemaß]], [[Quantil]]

## Aufgabe 3 — Fehlende Beobachtung rekonstruieren

> [!question] Aufgabe 3
> Bestimme $a,b,c$ bzw. grenze ein.
> (a) $(2,6,a,4)$ mit Mittel 4. (b) $(3,1,3,b)$ mit Median 2. (c) $(7,c,1,5)$ mit Modalwerten $1,5,6,7$.

> [!example]- Lösung
> **(a)** $(2+6+a+4)/4 = 4 \Rightarrow 12+a = 16 \Rightarrow a = 4$.
>
> **(b)** Sortiert hängt von $b$ ab. Für $b \le 3$ ist die Mitte $(b+3)/2$. Aus $(b+3)/2 = 2$ folgt $b = 1$. Für $b \ge 3$ wäre der Median 3. Also $b = 1$.
>
> **(c)** Die vier Werte müssen alle gleich häufig sein, damit alle vier Modalwerte sind. Mit $c = 6$ sind $7,6,1,5$ paarweise verschieden, jeder kommt einmal vor — also sind alle vier Modalwerte.

**Konzepte:** [[Lagemaß]], [[Quantil]]

## Aufgabe 4 — Wie viele Werte muss man ändern?

> [!question] Aufgabe 4
> Stichprobe $(1,2,3,4)$, $N=4$. (a) Wie viele Änderungen für Mittel $\ge 100$? (b) für Median $\ge 100$? (c) Regeln für beliebiges $N$.

> [!example]- Lösung
> **(a) Eine.** Setze die größte Beobachtung auf $M$; dann ist der Mittelwert $(1+2+3+M)/4$. Für $M \ge 394$ ist er $\ge 100$.
>
> **(b) Drei.** Der Median ist bei $N=4$ das Mittel der 2. und 3. sortierten Beobachtung. Damit beide $\ge 100$ sind, müssen mindestens drei der vier Werte $\ge 100$ sein. Mit zwei Änderungen bleibt die 2. Beobachtung klein.
>
> **(c)** Mittel: **eine** Änderung genügt immer, weil ein einzelner Wert beliebig groß werden kann. Median: Es brauchen $\lfloor N/2 \rfloor + 1$ Beobachtungen $\ge M$ zu sein; so viele Änderungen sind nötig, wenn alle Werte darunter liegen.

**Konzepte:** [[Lagemaß]], [[Streuungsmaß]]

## Was man aus dem Blatt mitnimmt

- Datentyp entscheidet über zulässige Kennzahlen: nominal nur Modus, ordinal Median, quantitativ alles.
- Histogrammhöhe = relative Häufigkeit / Klassenbreite; die Fläche ist die Aussage.
- Der Median ist robust, der Mittelwert nicht — Aufgabe 4 zeigt den Unterschied in Reinform.
- Klassengrenzen sind rechts abgeschlossen: $(a,b]$ enthält $b$, nicht $a$.

## Verknüpfungen

- Braucht: [[Merkmal und Datentyp]], [[Häufigkeitstabelle]], [[Lagemaß]], [[Grafische Darstellung]], [[Quantil]]
- Nächstes: [[WRUMS UE02]]
- In Sisyphus: `ws26/WRUMS/Uebungen/UE01.pdf`

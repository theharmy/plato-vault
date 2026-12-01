---
title: "WRUMS UE03"
aliases: ["Übungsblatt 3 WRUMS", "WRUMS UE03", "Statistik Blatt 3"]
tags: [math/stochastik, uebung]
status: draft
source: "WRUMS Übungsblatt 3 (WS26/27)"
sisyphus: "ws26/WRUMS/Uebungen/UE03.pdf"
requires: ["[[Häufigkeitstabelle]]", "[[Zusammenhangsmaß]]", "[[Bedingte Wahrscheinlichkeit]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS Übungsblatt 3 (WS26/27). Keine offizielle Musterlösung; eigene Rechnungen.

# WRUMS Blatt 3 — Bedingte Häufigkeiten und $\chi^2$

**Worum es geht.** Dieselbe Kontingenztafel aus drei Blickwinkeln: bedingt auf die Zeile, bedingt auf die Spalte, und schließlich gegen die Unabhängigkeit getestet. Das ist der Übergang von „Tabelle lesen“ zu „Zusammenhang messen“.

## Aufgabe 1 — Katzen, bedingt und unbedingt

> [!question] Aufgabe 1
> Kontingenztafel (absolut):
>
> | Rasse \ Fellfarbe | creme | grau | braun | schwarz | $\Sigma$ |
> |---|---|---|---|---|---|
> | Norwegische Waldkatze | 6 | 0 | 3 | 1 | 10 |
> | Türkisch Angora | 3 | 2 | 0 | 1 | 6 |
> | Ägyptische Mau | 0 | 4 | 3 | 1 | 8 |
> | $\Sigma$ | 9 | 6 | 6 | 3 | 24 |
>
> (a) bedingte relative Häufigkeiten, bedingt auf Rasse. (b) bedingt auf Fellfarbe. (c) graue Haare am Tatort — welche Rasse? (d) schwarze Katze adoptieren — welche Rasse? (e) Mosaikplot. (f) erwartete Häufigkeiten $v_{jk}$. (g) $\chi^2$. (h) korrigierter Kontingenzkoeffizient.

> [!example]- Lösung (a) — bedingt auf Rasse
> Jede Zeile durch ihre Randsumme:
>
> | Rasse | creme | grau | braun | schwarz |
> |---|---|---|---|---|
> | Norwegische Waldkatze | 0,600 | 0,000 | 0,300 | 0,100 |
> | Türkisch Angora | 0,500 | 0,333 | 0,000 | 0,167 |
> | Ägyptische Mau | 0,000 | 0,500 | 0,375 | 0,125 |
>
> Jede Zeile summiert zu 1.

> [!example]- Lösung (b) — bedingt auf Fellfarbe
> Jede Spalte durch ihre Randsumme:
>
> | Rasse | creme | grau | braun | schwarz |
> |---|---|---|---|---|
> | Norwegische Waldkatze | 0,667 | 0,000 | 0,500 | 0,333 |
> | Türkisch Angora | 0,333 | 0,333 | 0,000 | 0,333 |
> | Ägyptische Mau | 0,000 | 0,667 | 0,500 | 0,333 |
>
> Jede Spalte summiert zu 1.

> [!example]- Lösung (c)
> Gesucht ist $P(\text{Rasse} \mid \text{grau})$, also Spalte „grau“ aus (b): Ägyptische Mau 0,667, Türkisch 0,333, Norwegisch 0,000. Der Dieb ist am ehesten eine **Ägyptische Mau**, am wenigsten eine Norwegische Waldkatze (die hat gar keine graue Vertreterin in der Stichprobe).

> [!example]- Lösung (d)
> Gesucht ist $P(\text{schwarz} \mid \text{Rasse})$, also Spalte „schwarz“ aus (a): Norwegisch 0,100, Türkisch 0,167, Ägyptisch 0,125. Am ehesten **Türkisch Angora**.

> [!example]- Lösung (e)
> Mosaikplot: Breiten proportional zu den Fellfarben-Häufigkeiten $9/24=0{,}375$, $6/24=0{,}25$, $6/24=0{,}25$, $3/24=0{,}125$. Innerhalb jeder Spalte Höhen proportional zu den bedingten Rassen aus (b), also z. B. bei „grau“: 0 / 0,333 / 0,667. Drei Schattierungen für die drei Rassen, beide Achsen beschriften.

> [!example]- Lösung (f) — erwartete Häufigkeiten $v_{jk}$
> Bei Unabhängigkeit: $v_{jk} = \dfrac{N_{j\bullet}\,N_{\bullet k}}{N}$, hier $N=24$.
>
> | Rasse \ Fellfarbe | creme | grau | braun | schwarz |
> |---|---|---|---|---|
> | Norwegische Waldkatze | 3,75 | 2,50 | 2,50 | 1,25 |
> | Türkisch Angora | 2,25 | 1,50 | 1,50 | 0,75 |
> | Ägyptische Mau | 3,00 | 2,00 | 2,00 | 1,00 |
>
> Beispiel: $10 \cdot 9 / 24 = 3{,}75$.

> [!example]- Lösung (g) — $\chi^2$
> $$ \chi^2 = \sum_{j,k} \frac{(N_{jk}-v_{jk})^2}{v_{jk}}. $$
> Beiträge:
> - Norwegisch: $1{,}35 + 2{,}50 + 0{,}10 + 0{,}05 = 4{,}00$
> - Türkisch: $0{,}25 + 0{,}167 + 1{,}50 + 0{,}083 = 2{,}00$
> - Ägyptisch: $3{,}00 + 2{,}00 + 0{,}50 + 0 = 5{,}50$
>
> $$ \chi^2 = 11{,}5. $$

> [!example]- Lösung (h)
> Kontingenzkoeffizient:
> $$ K = \sqrt{\frac{\chi^2}{\chi^2+N}} = \sqrt{\frac{11{,}5}{35{,}5}} \approx 0{,}569. $$
> Korrigiert mit $M = \min(3,4) = 3$:
> $$ K^* = \sqrt{\frac{M}{M-1}}\,K = \sqrt{1{,}5}\cdot 0{,}569 \approx 0{,}697. $$
> **Interpretation:** mittlerer bis starker Zusammenhang zwischen Rasse und Fellfarbe in dieser Stichprobe. Die Korrektur ist nötig, weil $K$ sonst nicht bis 1 reichen kann.

**Konzepte:** [[Häufigkeitstabelle]], [[Zusammenhangsmaß]], [[Bedingte Wahrscheinlichkeit]]

## Was man aus dem Blatt mitnimmt

- „Bedingt auf Rasse“ und „bedingt auf Fellfarbe“ sind **verschiedene** Tabellen; die eine normiert Zeilen, die andere Spalten.
- Die Frage „welche Rasse am ehesten?“ entscheidet, welche Richtung man braucht.
- $v_{jk}$ ist die Tafel, die bei Unabhängigkeit zu erwarten wäre — der Vergleich mit $N_{jk}$ ist die Idee von $\chi^2$.
- $K$ ist nach oben beschränkt; $K^*$ korrigiert das. Ohne Korrektur wirken Zusammenhänge schwächer, als sie sind.

## Verknüpfungen

- Braucht: [[Häufigkeitstabelle]], [[Zusammenhangsmaß]], [[Bedingte Wahrscheinlichkeit]]
- Vorher: [[WRUMS UE02]] · Nächstes: [[WRUMS UE04]]
- In Sisyphus: `ws26/WRUMS/Uebungen/UE03.pdf`

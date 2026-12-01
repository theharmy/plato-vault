---
title: "WRUMS UE02"
aliases: ["Übungsblatt 2 WRUMS", "WRUMS UE02", "Statistik Blatt 2"]
tags: [math/stochastik, uebung]
status: draft
source: "WRUMS Übungsblatt 2 (WS26/27)"
sisyphus: "ws26/WRUMS/Uebungen/UE02.pdf"
requires: ["[[Streuungsmaß]]", "[[Boxplot]]", "[[Quantil]]", "[[Zusammenhangsmaß]]", "[[Häufigkeitstabelle]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS Übungsblatt 2 (WS26/27). Keine offizielle Musterlösung; eigene Rechnungen.

# WRUMS Blatt 2 — Streuung, Transformation, Boxplots

**Worum es geht.** Varianz und ihre Verwandten berechnen, ihre Transformationsregeln beweisen, die Fünf-Punkte-Zusammenfassung auf drei Stichproben anwenden und die Kontingenztafel der Katzen aufstellen.

## Aufgabe 1 — Streuungsmaße der richtigen Antworten

> [!question] Aufgabe 1
> Für $3,1,2,3,1,5,2,3$ (mit $\bar x = 2{,}5$): Varianz $s_x^2$, Standardabweichung, Variationskoeffizient, mediane absolute Medianabweichung.

> [!example]- Lösung
> Abweichungen vom Mittel: $0{,}5,\ -1{,}5,\ -0{,}5,\ 0{,}5,\ -1{,}5,\ 2{,}5,\ -0{,}5,\ 0{,}5$.
>
> Quadrate: $0{,}25,\ 2{,}25,\ 0{,}25,\ 0{,}25,\ 2{,}25,\ 6{,}25,\ 0{,}25,\ 0{,}25$; Summe $= 12$.
> $$
> s_x^2 = \frac{12}{8-1} = \frac{12}{7} \approx 1{,}714, \qquad s_x \approx 1{,}309.
> $$
> Variationskoeffizient:
> $$
> v_x = \frac{s_x}{\bar x} = \frac{1{,}309}{2{,}5} \approx 0{,}524.
> $$
> Median: $2{,}5$. Absolute Abweichungen: $0{,}5;1{,}5;0{,}5;0{,}5;1{,}5;2{,}5;0{,}5;0{,}5$. Sortiert sind die mittleren beiden $0{,}5$ und $0{,}5$, also
> $$
> md_x = 0{,}5.
> $$

**Konzepte:** [[Streuungsmaß]], [[Lagemaß]]

## Aufgabe 2 — Lineare Transformation

> [!question] Aufgabe 2
> Sei $y_i = a + b x_i$. Zeige $\bar y = a + b\bar x$ und $s_y^2 = b^2 s_x^2$.

> [!example]- Lösung
> **Mittel:**
> $$
> \bar y = \frac1N \sum_{i=1}^N (a+bx_i) = \frac1N\left(Na + b\sum_i x_i\right) = a + b\bar x.
> $$
>
> **Varianz:** Mit $\bar y = a+b\bar x$ ist $y_i - \bar y = b(x_i-\bar x)$. Also
> $$
> s_y^2 = \frac1{N-1}\sum_i (y_i-\bar y)^2 = \frac1{N-1}\sum_i b^2(x_i-\bar x)^2 = b^2 s_x^2. \;\square
> $$
>
> Konsequenz: Verschieben ändert die Streuung nicht, Skalieren multipliziert sie mit $|b|$ (Standardabweichung) bzw. $b^2$ (Varianz).

**Konzepte:** [[Streuungsmaß]]

## Aufgabe 3 — Krabben: Fünf-Punkte-Zusammenfassung

> [!question] Aufgabe 3
> Panzerbreiten (mm): Weibchen $24,22,25,17,22,25,23,24,22$; Männchen $23,28,21,27,19,22,28,23,26$.
> (a) Fünf-Punkte-Zusammenfassung für alle, Weibchen, Männchen. (b) drei Boxplots. (c) ein gemeinsamer, ein unterschiedlicher Aspekt. (d) Spannweite und IQR der gesamten Stichprobe.

> [!example]- Lösung (a)
> Mit der Quantilregel des Skripts (bei ganzzahligem $Np$ Mittel der Nachbarn, sonst $x_{(\lceil Np\rceil)}$):
>
> | Stichprobe | Min | $Q_{0{,}25}$ | Median | $Q_{0{,}75}$ | Max |
> |---|---|---|---|---|---|
> | Weibchen ($n=9$) | 17 | 22 | 23 | 24 | 25 |
> | Männchen ($n=9$) | 19 | 22 | 23 | 27 | 28 |
> | alle ($n=18$) | 17 | 22 | 23 | 25 | 28 |
>
> Rechenweg Weibchen: sortiert $17,22,22,22,23,24,24,25,25$. $Np=2{,}25 \Rightarrow x_{(3)}=22$; Median $x_{(5)}=23$; $Np=6{,}75 \Rightarrow x_{(7)}=24$.
>
> Rechenweg alle: $N=18$, Median ist das Mittel der 9. und 10. Beobachtung $(23+23)/2=23$; $Q_{0{,}25}$: $Np=4{,}5 \Rightarrow x_{(5)}=22$; $Q_{0{,}75}$: $Np=13{,}5 \Rightarrow x_{(14)}=25$.

> [!example]- Lösung (b)
> Drei Boxen nebeneinander, gleiche y-Achse (Panzerbreite). Whisker bis Min/Max, wie gefordert. Die Männchen-Box ist breiter und höher; die Weibchen-Box liegt kompakter.

> [!example]- Lösung (c)
> **Gleich:** der Median (23 mm) und die untere Quartile (22 mm) — die typische Breite ist in beiden Gruppen ähnlich.
> **Unterschiedlich:** die Streuung. Bei den Männchen reicht die Box von 22 bis 27, bei den Weibchen von 22 bis 24; auch die Spannweite ist größer (9 vs. 8).

> [!example]- Lösung (d)
> $$
> R = 28-17 = 11, \qquad qd = Q_{0{,}75}-Q_{0{,}25} = 25-22 = 3.
> $$

**Konzepte:** [[Boxplot]], [[Quantil]], [[Streuungsmaß]]

## Aufgabe 4 — Katzen: Häufigkeiten und Kontingenz

> [!question] Aufgabe 4
> 24 Katzen, Merkmale Rasse und Fellfarbe. (a) Häufigkeiten der Rasse. (b) Häufigkeiten der Fellfarbe. (c) Kontingenztafel mit Randsummen.

> [!example]- Lösung (a)
> | Rasse | absolut | relativ |
> |---|---|---|
> | Norwegische Waldkatze | 10 | $10/24 \approx 0{,}417$ |
> | Türkisch Angora | 6 | $6/24 = 0{,}25$ |
> | Ägyptische Mau | 8 | $8/24 \approx 0{,}333$ |

> [!example]- Lösung (b)
> | Fellfarbe | absolut | relativ |
> |---|---|---|
> | creme | 9 | $9/24 = 0{,}375$ |
> | grau | 6 | $6/24 = 0{,}25$ |
> | braun | 6 | $6/24 = 0{,}25$ |
> | schwarz | 3 | $3/24 = 0{,}125$ |

> [!example]- Lösung (c)
> | Rasse \ Fellfarbe | creme | grau | braun | schwarz | $\Sigma$ |
> |---|---|---|---|---|---|
> | Norwegische Waldkatze | 6 | 0 | 3 | 1 | 10 |
> | Türkisch Angora | 3 | 2 | 0 | 1 | 6 |
> | Ägyptische Mau | 0 | 4 | 3 | 1 | 8 |
> | $\Sigma$ | 9 | 6 | 6 | 3 | 24 |
>
> Die Randsummen sind die Häufigkeiten aus (a) und (b) — nützliche Kontrolle.

**Konzepte:** [[Häufigkeitstabelle]], [[Merkmal und Datentyp]]

## Was man aus dem Blatt mitnimmt

- Varianz mit $N-1$ (empirisch), nicht mit $N$ — der Unterschied ist bei $N=8$ sichtbar.
- Lineare Transformationen sind die einfachste Art, Streuung zu verstehen: Verschieben ändert nichts, Skalieren quadriert.
- Fünf-Punkte-Zusammenfassung ist mehr als „Min/Median/Max“: die Quartile tragen die Form.
- Kontingenztafeln sind zweidimensionale Häufigkeitstabellen; die Ränder müssen zu den Einzelhäufigkeiten passen.

## Verknüpfungen

- Braucht: [[Streuungsmaß]], [[Boxplot]], [[Quantil]], [[Zusammenhangsmaß]], [[Häufigkeitstabelle]]
- Vorher: [[WRUMS UE01]] · Nächstes: WRUMS UE03
- In Sisyphus: `ws26/WRUMS/Uebungen/UE02.pdf`

---
title: "Zusammenhangsmaß"
aliases: ["association measure", "Korrelation", "Korrelationskoeffizient", "Kontingenzkoeffizient", "Rangkorrelation"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 2–4 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Merkmal und Datentyp]]", "[[Grafische Darstellung]]", "[[Streuungsmaß]]"]
leads_to: ["[[Lineare Regression]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 2–4 (WS26/27)

# Zusammenhangsmaß

**In einem Satz.** Ein Zusammenhangsmaß quantifiziert, wie stark zwei Merkmale gemeinsam variieren, etwa Korrelation oder Kontingenz.

## Lesen & Schreiben

- Liest man: „Zusammenhang“, „Korrelation“, „Kontingenz“, „Rangkorrelation“
- Symbole: $s_{xy}$ Kovarianz · $r_{xy}$ Korrelationskoeffizient nach Bravais-Pearson · $C$ Kontingenzkoeffizient · $r_{xy}^{Sp}$ Spearman-Koeffizient
- Synonyme: Assoziationsmaß, Abhängigkeitsmaß · englisch: association measure, correlation
- Nicht verwechseln mit: [[Lineare Regression]] — die Korrelation misst Stärke und Richtung, die Regression legt zusätzlich eine Gerade fest

## Definition

> [!abstract] Zusammenhangsmaß
> Der Zusammenhang zwischen $X$ und $Y$ ist umso größer, je besser sich $Y$ bei Kenntnis von $X$ vorhersagen lässt. Das Maß hängt vom Skalenniveau ab.
>
> **Nominal.** In der Kontingenztafel mit $f_{jk}$ und Randverteilungen $f_{j\bullet}$, $f_{\bullet k}$ heißt $X$ und $Y$ empirisch unabhängig, wenn $f_{jk}=f_{j\bullet}f_{\bullet k}$ für alle $j,k$. Mit $N_{j\bullet}$, $N_{\bullet k}$ und den erwarteten Häufigkeiten
> $$ v_{jk}=\frac{N_{j\bullet}N_{\bullet k}}{N} $$
> ist die $\chi^2$-Größe
> $$ \chi^2=\sum_{j=1}^{J}\sum_{k=1}^{K}\frac{(N_{jk}-v_{jk})^2}{v_{jk}}, \qquad 0\le\chi^2\le N(\min\{J,K\}-1). $$
> Der korrigierte Kontingenzkoeffizient nach Pearson ist
> $$ C=\sqrt{\frac{\chi^2}{\chi^2+N}\cdot\frac{\min\{J,K\}}{\min\{J,K\}-1}}\in[0,1]. $$
>
> **Quantitativ.** Kovarianz und Bravais-Pearson-Korrelation:
> $$ s_{xy}=\frac{1}{N-1}\sum_{n=1}^{N}(x_n-\bar x)(y_n-\bar y), \qquad r_{xy}=\frac{s_{xy}}{s_x s_y}. $$
> Es gilt $-1\le r_{xy}\le1$, und $|r_{xy}|=1$ genau dann, wenn alle Punkte $(x_n,y_n)$ auf einer Geraden liegen.
>
> **Ordinal.** Der Spearman'sche Rangkorrelationskoeffizient ist der Bravais-Pearson-Koeffizient der Ränge. Ohne Bindungen gilt
> $$ r_{xy}^{Sp}=1-\frac{6}{N(N^2-1)}\sum_{n=1}^{N}\bigl(R(x_n)-R(y_n)\bigr)^2. $$
>
> **Gemischte Niveaus:** ordinal plus nominal über $C$; ordinal plus quantitativ über $r^{Sp}$; nominal plus quantitativ nach Klassierung des quantitativen Merkmals über $C$.

> [!info] Varianten
> Korrelation bedeutet nicht notwendig Kausalität. Aus „$X$ ist Ursache von $Y$“ folgt „$X$ und $Y$ korrelieren“, aber aus Korrelation folgt keine Ursache-Wirkungs-Beziehung. Eine dritte Variable kann beide erzeugen.

## Bild

Zusammenhang ist Vorhersagbarkeit, nicht Ursache. Liegen hohe $X$-Werte gehäuft mit hohen $Y$-Werten zusammen, ist $r_{xy}>0$; liegen hohe $X$-Werte mit niedrigen $Y$-Werten zusammen, ist $r_{xy}<0$. Streuen die Paare ohne Muster, liegt $r_{xy}$ nahe null. Ein starker nichtlinearer Zusammenhang kann trotzdem $r_{xy}=0$ ergeben, wenn sich die Richtungen aufheben.

## Beispiele

> [!example] Kontingenztafel $2\times2$
> Mit $N=100$:
>
> | | $Y=0$ | $Y=1$ | $\sum$ |
> |---|---|---|---|
> | $X=0$ | 40 | 10 | 50 |
> | $X=1$ | 10 | 40 | 50 |
> | $\sum$ | 50 | 50 | 100 |
>
> Alle $v_{jk}=50\cdot50/100=25$. Damit ist
> $$ \chi^2=4\cdot\frac{(40-25)^2}{25}=4\cdot9=36. $$
> Wegen $\min\{J,K\}=2$ folgt
> $$ C=\sqrt{\frac{36}{136}\cdot\frac{2}{1}}=\sqrt{0.5294}\approx0.728. $$
> Der Wert liegt deutlich über null, die bedingten Verteilungen weichen stark von den Randverteilungen ab.

> [!example] Perfekte lineare Korrelation
> Für $x=(1,2,3)$ und $y=(3,5,7)$ gilt $y=2x+1$. Alle Punkte liegen auf einer Geraden, also $r_{xy}=1$. Für $y=(7,5,3)$ ist die Steigung negativ und $r_{xy}=-1$. Beide Fälle zeigen maximalen linearen Zusammenhang, aber in verschiedene Richtungen.

> [!example] Rangkorrelation bei monotonem Zusammenhang
> Für $x=(1,2,3,4)$ und $y=(1,4,9,16)$ wächst $y$ streng monoton mit $x$. Die Ränge sind jeweils $1,2,3,4$, also $r_{xy}^{Sp}=1$. Der Bravais-Pearson-Koeffizient ist kleiner als $1$, weil die Punkte nicht auf einer Geraden liegen. Spearman misst hier die monotone, nicht die lineare Beziehung.

> [!failure] Korrelation als Kausalität
> Aus einem hohen $r_{xy}$ zu schließen, $X$ verursache $Y$, ist kein gültiger Schluss. Beide Größen können von einer dritten Variable abhängen, oder die Richtung kann umgekehrt sein. Die Korrelation quantifiziert nur die gemeinsame Bewegung, nicht den Mechanismus.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Skalenniveau der beiden Merkmale bestimmen, passendes Maß wählen, Kontingenztafel aufstellen und $\chi^2$ beziehungsweise $C$ berechnen, $r_{xy}$ aus Urlisten bestimmen.
- **Falle:** $r_{xy}=0$ als „kein Zusammenhang“ lesen. Das gilt nur für lineare Zusammenhänge; ein U-förmiger Zusammenhang kann $r_{xy}=0$ haben.
- **Falle:** Bei ordinalen Daten mit vielen Bindungen die vereinfachte Spearman-Formel ohne Durchschnittsränder verwenden. Mit Bindungen ist der Koeffizient über die Ränge zu berechnen.
- **Falle:** $C$ über verschiedene Tabellengrößen vergleichen, ohne die Korrektur zu beachten. Die Normierung auf $[0,1]$ ist gerade der Zweck des korrigierten Koeffizienten.

## Selbsttest

> [!question]- Warum ist Korrelation nicht gleich Kausalität?
> Weil eine gemeinsame Bewegung durch eine dritte Größe, durch Selektion oder durch Zufall entstehen kann. Nur ein kontrolliertes Design oder eine begründete Theorie stützt einen Ursache-Wirkungs-Schluss.

> [!question]- Was bedeutet $r_{xy}=1$?
> Alle Punkte liegen exakt auf einer Geraden mit positiver Steigung. Die Beziehung ist perfekt linear; das schließt nicht aus, dass die Gerade nur zufällig aus wenigen Punkten entsteht.

> [!question]- Wann verwendet man Spearman statt Bravais-Pearson?
> Wenn mindestens ordinale Daten vorliegen oder der Zusammenhang monoton, aber nicht linear ist. Spearman arbeitet mit Rängen und ist daher gegen monotone Transformationen unempfindlich.

## Verknüpfungen

- Braucht: [[Merkmal und Datentyp]], [[Grafische Darstellung]], [[Streuungsmaß]]
- Führt zu: [[Lineare Regression]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

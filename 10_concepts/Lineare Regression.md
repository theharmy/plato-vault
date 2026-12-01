---
title: "Lineare Regression"
aliases: ["linear regression", "Regressionsgerade", "Kleinste-Quadrate-Schätzer", "KQ-Schätzer", "Bestimmtheitsmaß"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 2–4 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Zusammenhangsmaß]]", "[[Streuungsmaß]]"]
leads_to: ["[[Deskriptive Statistik]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 2–4 (WS26/27)

# Lineare Regression

**In einem Satz.** Die lineare Regression beschreibt den Zusammenhang zweier Merkmale durch eine Gerade.

## Lesen & Schreiben

- Liest man: „Regressionsgerade“, „Kleinste-Quadrate-Gerade“, „Steigung $d$“, „Achsenabschnitt $c$“
- Symbole: $y=c+dx$ Gerade · $Q(c,d)$ Fehlerquadratsumme · $d=s_{xy}/s_x^2$ · $c=\bar y-d\bar x$ · $R^2=r_{xy}^2$
- Synonyme: KQ-Regression, OLS (ordinary least squares) · englisch: linear regression
- Nicht verwechseln mit: [[Zusammenhangsmaß]] — die Korrelation ist dimensionslos, die Regression liefert eine Gerade mit Einheiten

## Definition

> [!abstract] Lineare Regression
> Zu den Paaren $(x_n,y_n)$, $n=1,\dots,N$, wird die Gerade $y=c+dx$ gesucht, die die Fehlerquadratsumme
> $$ Q(c,d)=\sum_{n=1}^{N}(y_n-c-dx_n)^2 $$
> minimiert. Das ist die Methode der kleinsten Quadrate; gemessen werden die vertikalen Abstände zur Geraden, nicht die senkrechten.
>
> Nullsetzen der partiellen Ableitungen liefert die Normalgleichungen
> $$ c+d\bar x-\bar y=0, \qquad cN\bar x+d\sum_{n=1}^{N}x_n^2-\sum_{n=1}^{N}x_ny_n=0, $$
> und daraus die KQ-Schätzer
> $$ d=\frac{s_{xy}}{s_x^2}, \qquad c=\bar y-d\bar x. $$
> Die Gerade geht durch den Punkt $(\bar x,\bar y)$. Für die Residuen $\varepsilon_n=y_n-c-dx_n$ gilt
> $$ \sum_{n=1}^{N}\varepsilon_n^2=(N-1)\bigl(s_y^2-r_{xy}^2s_y^2\bigr)=(N-1)s_y^2(1-r_{xy}^2). $$
> Der Anteil der durch die Gerade erklärten Streuung ist daher
> $$ R^2=r_{xy}^2. $$

> [!info] Varianten
> Das Skript entwickelt $R^2$ über die Zerlegung der Fehlerquadratsumme und nicht als eigenes Symbol. Wegen $0\le r_{xy}^2\le1$ gilt $0\le R^2\le1$; $R^2=1$ genau bei perfekter linearer Anpassung. Die Regression von $x$ auf $y$ ist eine andere Gerade als die von $y$ auf $x$, außer bei perfekter Korrelation.

## Bild

Die Regression legt ein Lineal durch den Punkteschwarm und dreht es so, dass die Summe der quadrierten vertikalen Abstände minimal wird. Die Steigung $d$ sagt, um wie viele Einheiten $y$ im Mittel wächst, wenn $x$ um eine Einheit wächst. Das Bestimmtheitsmaß $R^2$ sagt, welcher Anteil der Streuung von $y$ durch diese lineare Beziehung erklärt wird.

## Beispiele

> [!example] KQ-Gerade aus drei Punkten
> Für $x=(1,2,3)$ und $y=(1,3,2)$ ist $\bar x=2$, $\bar y=2$. Die Kovarianz ist
> $$ s_{xy}=\frac12\bigl[(-1)(-1)+0\cdot1+1\cdot0\bigr]=0.5, $$
> und $s_x^2=\frac12(1+0+1)=1$. Also $d=0.5$ und $c=2-0.5\cdot2=1$. Die Gerade lautet $y=1+0.5x$. Die Residuen sind $-0.5,1,-0.5$; ihre Quadratsumme ist $1.5$. Mit $s_y^2=1$ und $N-1=2$ ist $R^2=1-1.5/2=0.25$.

> [!example] Perfekte Anpassung
> Für $x=(1,2,3)$ und $y=(3,5,7)$ gilt $y=2x+1$, also $d=2$ und $c=1$. Alle Residuen sind null, $Q(1,2)=0$ und $R^2=1$. Die Steigung ist positiv, weil $r_{xy}=1$.

> [!example] Negative Steigung
> Für $x=(1,2,3)$ und $y=(5,3,1)$ ist $y=7-2x$, also $d=-2$ und $c=7$. Auch hier ist $R^2=1$, aber die Gerade fällt. Das Vorzeichen von $d$ stimmt mit dem Vorzeichen von $s_{xy}$ und damit von $r_{xy}$ überein.

> [!failure] $R^2$ als Anteil der Punkte
> $R^2=0.25$ zu lesen als „$25\%$ der Punkte liegen auf der Geraden“, ist falsch. $R^2$ ist der Anteil der erklärten **Streuung**, nicht der Anteil der Beobachtungen. Im Beispiel liegen alle drei Punkte nicht auf $y=1+0.5x$, obwohl $R^2$ positiv ist.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** $d$ und $c$ aus $\bar x,\bar y,s_x^2,s_{xy}$ berechnen, Gerade angeben, Prognose für ein $x$ einsetzen, $R^2$ bestimmen.
- **Falle:** $x$ und $y$ vertauschen. Die Gerade von $x$ auf $y$ minimiert andere Abstände und hat eine andere Steigung; nur bei $|r_{xy}|=1$ fallen beide zusammen.
- **Falle:** Weit außerhalb des beobachteten $x$-Bereichs extrapolieren. Die Gerade ist nur lokal an die Daten angepasst; ein linearer Verlauf jenseits der Daten ist eine Annahme, keine Messung.
- **Falle:** Aus $R^2$ auf Kausalität schließen. Ein hoher erklärter Anteil zeigt nur, dass eine Gerade gut passt; er sagt nichts über die Richtung des Einflusses.

## Selbsttest

> [!question]- Warum geht die KQ-Gerade durch $(\bar x,\bar y)$?
> Aus der ersten Normalgleichung folgt $c=\bar y-d\bar x$. Einsetzen in $y=c+dx$ ergibt $y=\bar y+d(x-\bar x)$; für $x=\bar x$ ist $y=\bar y$.

> [!question]- Was minimiert die Methode der kleinsten Quadrate?
> Die Summe der quadrierten vertikalen Abstände zwischen Beobachtung $y_n$ und Geradenwert $c+dx_n$. Nicht minimiert werden die horizontalen oder die senkrechten Abstände.

> [!question]- Was bedeutet $R^2=0.81$?
> $81\%$ der Streuung von $y$ werden durch die lineare Regression auf $x$ erklärt; $19\%$ bleiben als Residuenstreuung. Wegen $R^2=r_{xy}^2$ ist $|r_{xy}|=0.9$.

## Verknüpfungen

- Braucht: [[Zusammenhangsmaß]], [[Streuungsmaß]]
- Führt zu: [[Deskriptive Statistik]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

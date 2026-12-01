---
title: "Quantil"
aliases: ["quantile", "p-Quantil", "Perzentil", "Quartil", "Fraktil"]
tags: [math/stochastik]
status: draft
source: "WRUMS, Skript Kap. 2–4 (WS26/27)"
sisyphus: "ws26/WRUMS/Vorlesungen/Skript.pdf"
requires: ["[[Lagemaß]]", "[[Streuungsmaß]]"]
leads_to: ["[[Boxplot]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS, Skript Kap. 2–4 (WS26/27)

# Quantil

**In einem Satz.** Das $p$-Quantil ist der Wert, unter dem mindestens ein Anteil $p$ der sortierten Daten liegt.

## Lesen & Schreiben

- Liest man: „$p$-Quantil $Q_p$“, „$25\%$-Quantil“, „unteres Quartil“, „$0.9$-Perzentil“
- Symbole: $Q_p=\tilde x_p$ mit $p\in[0,1]$ · $q_{0.25}$ unteres Quartil · $q_{0.75}$ oberes Quartil
- Synonyme: Perzentil (Vielfache von $0.01$), Dezil (Vielfache von $0.1$), Quartil (Viertel) · englisch: quantile
- Nicht verwechseln mit: [[Lagemaß]] — der Median ist ein spezielles Quantil, aber nicht jedes Quantil ist ein Lagemaß im engeren Sinn

## Definition

> [!abstract] Quantil
> Sei $x_{(1)}\le x_{(2)}\le\dots\le x_{(N)}$ die geordnete Urliste und $p\in[0,1]$. Ein $p$-Quantil $Q_p$ ist eine Zahl, für die $100\cdot p\%$ der Merkmalswerte kleiner oder gleich $Q_p$ und $100\cdot(1-p)\%$ größer oder gleich $Q_p$ sind.
>
> Das Skript berechnet es mit der Regel
> $$ Q_p= \begin{cases} x_{(j)}, & j=\lceil Np\rceil,\ \text{falls } Np\notin\mathbb{N},\\[2mm] \dfrac{x_{(j)}+x_{(j+1)}}{2}, & j=Np,\ \text{falls } Np\in\mathbb{N}. \end{cases} $$
> Diese Regel entspricht der Medianberechnung und wird im Skript als „Standard“ bezeichnet; in R ist dafür `type=2` zu wählen.

> [!info] Varianten
> Andere Software verwendet lineare Interpolation zwischen zwei Ordnungsstatistiken, etwa $(N-1)p+1$. Dann ist ein Quantil im Allgemeinen kein Datenwert. Die Skriptregel liefert bei nicht ganzzahligem $Np$ immer eine Beobachtung und bei ganzzahligem $Np$ den Mittelwert zweier benachbarter Beobachtungen.

## Bild

Das Quantil schneidet die sortierte Reihe an einer Stelle. $Q_{0.5}$ halbiert sie, $Q_{0.25}$ und $Q_{0.75}$ vierteln sie. Je nach $p$ wandert der Schnitt nach rechts; $Q_0$ ist das Minimum, $Q_1$ das Maximum. Die Regel legt fest, was passiert, wenn der Schnitt genau zwischen zwei Positionen fällt: dann wird gemittelt.

## Beispiele

> [!example] $N=10$, Daten $1,\dots,10$
> Für $p=0.25$ ist $Np=2.5$ nicht ganzzahlig, also $j=\lceil2.5\rceil=3$ und $Q_{0.25}=x_{(3)}=3$.
>
> Für $p=0.5$ ist $Np=5$ ganzzahlig, also $Q_{0.5}=\tfrac12(x_{(5)}+x_{(6)})=5.5$.
>
> Für $p=0.75$ ist $Np=7.5$, also $Q_{0.75}=x_{(8)}=8$.
>
> Für $p=0.9$ ist $Np=9$ ganzzahlig, also $Q_{0.9}=\tfrac12(9+10)=9.5$.

> [!example] $N=8$, Daten $2,4,4,4,5,5,7,9$
> Für $p=0.25$ ist $Np=2$, also $Q_{0.25}=\tfrac12(x_{(2)}+x_{(3)})=\tfrac12(4+4)=4$.
>
> Für $p=0.75$ ist $Np=6$, also $Q_{0.75}=\tfrac12(x_{(6)}+x_{(7)})=\tfrac12(5+7)=6$.
>
> Der Interquartilsabstand ist damit $qd=6-4=2$. Der Median als $0.5$-Quantil ist $\tfrac12(x_{(4)}+x_{(5)})=\tfrac12(4+5)=4.5$.

> [!example] $N=5$, Daten $1,3,4,8,10$
> Für $p=0.25$ ist $Np=1.25$, also $Q_{0.25}=x_{(2)}=3$. Für $p=0.6$ ist $Np=3$, also $Q_{0.6}=\tfrac12(x_{(3)}+x_{(4)})=\tfrac12(4+8)=6$. Für $p=0.75$ ist $Np=3.75$, also $Q_{0.75}=x_{(4)}=8$.

> [!failure] Falsche Interpolation
> Bei $N=10$ und $p=0.25$ liefert die verbreitete Formel $1+(N-1)p=1+2.25=3.25$ das Ergebnis $3.25$. Die Skriptregel liefert $3$, weil $Np=2.5$ nicht ganzzahlig ist und aufgerundet wird. Beide Zahlen sind Quantile im weiteren Sinn, aber nur $3$ folgt der hier geltenden Definition.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Urliste sortieren, $Np$ berechnen, Fall „ganzzahlig/nicht ganzzahlig“ unterscheiden und $Q_p$ ablesen; Quartile für den Boxplot bestimmen.
- **Falle:** $p$ als Prozentzahl einsetzen. $p=25$ ist nicht erlaubt; gemeint ist $p=0.25$.
- **Falle:** Bei ganzzahligem $Np$ die Beobachtung $x_{(Np)}$ allein nehmen. Die Skriptregel mittelt dann $x_{(Np)}$ und $x_{(Np+1)}$.
- **Falle:** Annehmen, ein Quantil sei immer ein beobachteter Wert. Das gilt nur bei nicht ganzzahligem $Np$; sonst entsteht ein Mittelwert.

## Selbsttest

> [!question]- Warum ist der Median ein Quantil?
> Er ist das $0.5$-Quantil. Die allgemeine Definition mit $p=0.5$ verlangt, dass mindestens $50\%$ der Werte darunter und mindestens $50\%$ darüber liegen; genau das leistet der Median.

> [!question]- Was sind $Q_0$ und $Q_1$?
> Das Minimum und das Maximum der Daten. Für $p=0$ ist $Np=0$ ganzzahlig; die Regel wird für den Rand separat als $x_{(1)}$ beziehungsweise $x_{(N)}$ gelesen.

> [!question]- Warum weicht die Skriptregel von R ab?
> R verwendet standardmäßig `type=7` mit linearer Interpolation. Das Skript definiert eine andere, an der Medianberechnung orientierte Regel und verlangt in R ausdrücklich `type=2`. Die Zahlen können sich daher unterscheiden.

## Verknüpfungen

- Braucht: [[Lagemaß]], [[Streuungsmaß]]
- Führt zu: [[Boxplot]]
- In Sisyphus: `ws26/WRUMS/Vorlesungen/Skript.pdf`

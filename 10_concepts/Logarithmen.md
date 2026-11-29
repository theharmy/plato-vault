---
title: "Logarithmen"
aliases: ["logarithm", "Logarithmus", "ln", "log"]
tags: [math/discrete]
status: draft
source: "Schulstoff / Brückenstoff"
sisyphus: ""
requires: ["[[Potenzen und Wurzeln]]"]
leads_to: ["[[O-Notation]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Schulstoff / Brückenstoff

# Logarithmen

**In einem Satz.** Der Logarithmus beantwortet die Frage, mit welchem Exponenten man die Basis potenzieren muss.

## Lesen & Schreiben

- $\log_b a$ liest man „Logarithmus von $a$ zur Basis $b$“ und meint die Zahl $x$ mit $b^x = a$.
- $\ln a = \log_e a$ (natürlicher Logarithmus, $e \approx 2{,}718$), $\lg a = \log_{10} a$, $\log_2 a$ in der Informatik.
- Ohne Basis ist $\log$ mehrdeutig: In der Schule meist $\lg$, in der Analysis meist $\ln$. Die Basis immer dazuschreiben.
- Englisch: logarithm · base · natural logarithm

## Definition

> [!abstract] Logarithmus
> Sei $b > 0$, $b \neq 1$. Für $a > 0$ ist $\log_b a$ die eindeutige reelle Zahl $x$ mit
> $$
> b^x = a \iff x = \log_b a.
> $$
> Damit gilt $b^{\log_b a} = a$ und $\log_b(b^x) = x$.
>
> Rechenregeln für $a, c > 0$ und $r \in \mathbb{R}$:
> $$
> \log_b(ac) = \log_b a + \log_b c, \qquad
> \log_b \frac{a}{c} = \log_b a - \log_b c, \qquad
> \log_b(a^r) = r \log_b a.
> $$
> Basiswechsel:
> $$
> \log_b a = \frac{\log_c a}{\log_c b} \qquad (c > 0,\ c \neq 1).
> $$

> [!info] Varianten
> Für $a \le 0$ ist $\log_b a$ im Reellen nicht definiert, weil $b^x > 0$ für alle $x$ gilt. Die Basis $b = 1$ ist ausgeschlossen, weil $1^x = 1$ nie $a \neq 1$ erreicht.

## Bild

Der Logarithmus ist der Exponent, den man „auspackt“: Wer $2^5 = 32$ kennt, bekommt $\log_2 32 = 5$ geschenkt. Die Potenz wächst sehr schnell, der Logarithmus entsprechend langsam — Verdopplung der Zahl bedeutet bei $\log_2$ nur einen Schritt mehr. Deshalb misst man Größenordnungen logarithmisch: pH-Wert, Dezibel, Erdbebenstärke.

## Beispiele

> [!example] Direkt ablesen
> $$
> \log_2 8 = 3, \qquad \log_{10} 1000 = 3, \qquad \log_5 1 = 0, \qquad \log_7 7 = 1.
> $$
> Jede dieser Zeilen ist nur die Potenzschreibweise: $2^3 = 8$, $10^3 = 1000$, $5^0 = 1$, $7^1 = 7$.

> [!example] Produktregel
> $$
> \log_2(8 \cdot 4) = \log_2 8 + \log_2 4 = 3 + 2 = 5,
> $$
> denn $8 \cdot 4 = 32 = 2^5$. Die Regel macht aus Multiplikation eine Addition — genau das war der historische Nutzen für Rechenschieber und Logarithmentafeln.

> [!example] Exponentialgleichung
> Für $2^x = 5$ hilft kein Raten. Anwenden von $\log_2$ liefert
> $$
> x = \log_2 5 = \frac{\ln 5}{\ln 2} \approx \frac{1{,}609}{0{,}693} \approx 2{,}32.
> $$
> Die Probe $2^{2{,}32} \approx 5$ bestätigt den Wert. Der Basiswechsel ist nötig, weil der Taschenrechner nur $\ln$ und $\lg$ kennt.

> [!failure] Logarithmus einer Summe
> $\log(a+b) = \log a + \log b$ ist falsch. Für $a = b = 1$ und $\log = \log_{10}$ stünde links $\log 2 \approx 0{,}30$, rechts $0 + 0 = 0$. Die Produktregel gilt für das Produkt, nicht für die Summe.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Exponentialgleichungen lösen — beide Seiten logarithmieren, dann $\log_b(b^x) = x$ verwenden.
- **Aufgabentyp:** Terme vereinfachen, etwa $\log_2 6 - \log_2 3 = \log_2 2 = 1$; oder $\log_4 8 = \frac{\log_2 8}{\log_2 4} = \frac{3}{2}$.
- **Falle:** Du setzt $\log(a+b) = \log a + \log b$. Es gibt keine Regel für Summen; höchstens Ausklammern hilft.
- **Falle:** Du übersiehst den Definitionsbereich. $\log(x-2)$ verlangt $x > 2$; eine Lösung $x \le 2$ ist keine.
- **Falle:** Du schreibst $\log(x^2) = 2\log x$. Das gilt nur für $x > 0$; für $x \neq 0$ ist $\log(x^2) = 2\log|x|$.
- **Falle:** Du verwechselst $\log_b a$ mit $\frac{\log b}{\log a}$. Der Basiswechsel ist $\frac{\log a}{\log b}$; die beiden Werte sind Kehrwerte.
- **Falle:** $\log_b a$ mit $b \le 0$ oder $b = 1$ ist nicht definiert, auch wenn der Taschenrechner eine Zahl liefert.

## Selbsttest

> [!question]- Warum ist $\log_2 0$ nicht definiert?
> Weil $2^x > 0$ für jedes reelle $x$ gilt. Kein Exponent führt auf 0; $-\infty$ ist keine reelle Zahl.

> [!question]- Ist $\log_3 9 \cdot \log_9 3$ gleich 1?
> Ja. $\log_3 9 = 2$ und $\log_9 3 = \frac{1}{2}$; allgemein sind $\log_b a$ und $\log_a b$ Kehrwerte.

> [!question]- Wie löst du $3^{2x} = 12$?
> Logarithmieren: $2x \log 3 = \log 12$, also $x = \frac{\log 12}{2\log 3} = \log_9 12 \approx 1{,}13$.

## Verknüpfungen

- Braucht: [[Potenzen und Wurzeln]]
- Führt zu: [[O-Notation]]
- In Sisyphus: —

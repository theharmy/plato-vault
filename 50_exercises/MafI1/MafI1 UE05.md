---
title: "MafI1 UE05"
aliases: ["Übungsblatt 05", "MafI1 UE05", "Blatt 5"]
tags: [math/linalg, uebung]
status: draft
source: "MafI1 Übungsblatt 05 (WS26/27)"
sisyphus: "ws26/MafI1/Uebungen/UE05.pdf"
requires: ["[[Gruppe]]", "[[Körper]]", "[[Bijektiv]]", "[[Komplexe Zahlen]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 Übungsblatt 05 (WS26/27). Lösungen sind eigene Rechnungen, keine offizielle Musterlösung.

# Übungsblatt 05 — Gruppen und Körper

**Worum es geht.** Die Gruppenaxiome einmal wirklich benutzen: Eindeutigkeit, Verknüpfungstafel, Translation, Körperidentitäten und die Einheitskreisgruppe. Das Blatt ist die Brücke von [[Gruppe]] und [[Körper]] zu den Vektorraum-Axiomen.

## Aufgabe 1 — Neutrales und Inverses sind eindeutig

> [!question] Aufgabe 1
> Sei $(M,+)$ eine abelsche Gruppe. (a) Zeige, dass das neutrale Element eindeutig ist. (b) Zeige, dass zu jedem $a$ das inverse Element eindeutig ist.

> [!example]- Lösung
> **(a)** Seien $0$ und $0'$ neutral. Dann
> $$ 0 = 0 + 0' = 0', $$
> wobei das erste Gleichheitszeichen $0'$ neutral und das zweite $0$ neutral benutzt.
>
> **(b)** Seien $b,c$ invers zu $a$. Dann
> $$ b = b+0 = b+(a+c) = (b+a)+c = 0+c = c. $$
> Benutzt: neutrales Element, $c$ invers zu $a$, Assoziativität, $b$ invers zu $a$, neutrales Element.
>
> **Muster:** Zwei Kandidaten annehmen, mit dem neutralen Element verbinden, Assoziativität dazwischen, Inverse kürzen. Mehr braucht es nie.

**Vertiefung:** [[Gruppe]] · [[Beweis]]

## Aufgabe 2 — Verknüpfungstafel

> [!question] Aufgabe 2
> $M=\{a,b,c,x,y,z\}$. Die Tafel ist auf genau eine Weise vervollständigbar. Ergänze sie und begründe die Eindeutigkeit.

> [!example]- Lösung — Schritt 1: neutrales Element
> Es ist $a\circ a=a$. In einer Gruppe folgt aus $g^2=g$ sofort $g=e$: Multipliziere von links mit $g^{-1}$. Also ist $a$ das neutrale Element, und Zeile/Spalte $a$ sind die Kopfzeile.

> [!example]- Lösung — Schritt 2: Struktur
> Aus den Vorgaben:
> - $b\circ b=c$, also $c=b^2$.
> - $z\circ z=a=e$, also $z^2=e$; ebenso $x^2=e$.
> - $b\circ y=z$ und $c\circ z=y$, also $y=b^{-1}z$ und $b^2z=b^{-1}z$. Kürzen von $z$ liefert $b^3=e$.
>
> Damit ist $b^{-1}=b^2=c$ und $y=cz$. Die übrigen Zellen sind durch das **lateinische Quadrat** (jede Zeile und jede Spalte enthält jedes Element genau einmal) eindeutig bestimmt: In jeder leeren Zelle bleibt genau ein Kandidat.
>
> Die entstehende Tafel ist die von $S_3$ mit
> $$ a=e,\quad b=(123),\quad c=(132),\quad z=(12),\quad y=(23),\quad x=(13). $$

> [!example]- Lösung — vollständige Tafel
> | $\circ$ | $a$ | $b$ | $c$ | $x$ | $y$ | $z$ |
> |---|---|---|---|---|---|---|
> | **$a$** | $a$ | $b$ | $c$ | $x$ | $y$ | $z$ |
> | **$b$** | $b$ | $c$ | $a$ | $y$ | $z$ | $x$ |
> | **$c$** | $c$ | $a$ | $b$ | $z$ | $x$ | $y$ |
> | **$x$** | $x$ | $z$ | $y$ | $a$ | $c$ | $b$ |
> | **$y$** | $y$ | $x$ | $z$ | $b$ | $a$ | $c$ |
> | **$z$** | $z$ | $y$ | $x$ | $c$ | $b$ | $a$ |
>
> Probe an den Vorgaben: $b\circ b=c$, $b\circ y=z$, $c\circ z=y$, $x\circ x=a$, $x\circ y=c$, $y\circ x=b$, $z\circ b=y$, $z\circ z=a$. Alle stimmen.
>
> **Eindeutigkeit:** $a$ ist erzwungen neutral, $b^2=c$ und $b^3=e$ sind erzwungen, damit auch $y=cz$. Jede weitere Zelle ist die einzige, die die Zeilen-/Spaltenbedingung noch zulässt.

**Vertiefung:** [[Gruppe]] · [[Vollständige Induktion]] (für $b^3=e$ nicht nötig, aber verwandt)

## Aufgabe 3 — Rechtstranslation ist bijektiv

> [!question] Aufgabe 3
> Sei $(M,\circ)$ abelsch, $a\in M$, $\lambda_a(x)=x\circ a$. Zeige: $\lambda_a$ ist bijektiv.

> [!example]- Lösung
> **Injektiv:** Sei $\lambda_a(x)=\lambda_a(y)$, also $x\circ a=y\circ a$. Multipliziere von rechts mit $a^{-1}$:
> $$ x = (x\circ a)\circ a^{-1} = (y\circ a)\circ a^{-1} = y. $$
>
> **Surjektiv:** Sei $y\in M$. Setze $x=y\circ a^{-1}$. Dann
> $$ \lambda_a(x) = (y\circ a^{-1})\circ a = y\circ(a^{-1}\circ a)=y. $$
>
> Also ist $\lambda_a$ bijektiv. Die Kommutativität wird nicht gebraucht — die Aussage gilt in jeder Gruppe.
>
> **Muster:** injektiv durch Kürzen, surjektiv durch explizites Urbild.

**Vertiefung:** [[Bijektiv]] · [[Gruppe]] · [[Umkehrabbildung]]

## Aufgabe 4 — Körperidentitäten

> [!question] Aufgabe 4
> Sei $(K,+,\cdot)$ ein Körper. Beweise für $a,b\in K$:
> (a) $-a=(-1)a$, (b) $a(-b)=(-a)b=-(ab)$, (c) $-(-a)=a$, (d) $(-a)(-b)=ab$.
> Nenne alle benutzten Axiome; benutze für (a) nicht Satz 2.24(5).

> [!example]- Lösung (a)
> Es gilt
> $$ 0 = 0\cdot a = (1+(-1))\cdot a = 1\cdot a + (-1)\cdot a = a + (-1)a, $$
> mit $0\cdot a=0$, K4 ($1+(-1)=0$), K9 und K7. Also ist $(-1)a$ ein inverses Element zu $a$; da das inverse Element eindeutig ist, folgt $(-1)a=-a$.
>
> **Axiome:** K4, K7, K9; dazu $0\cdot a=0$ (aus K3/K9 herleitbar).

> [!example]- Lösung (b)
> $$ a(-b)+ab = a((-b)+b) = a\cdot 0 = 0, $$
> also $a(-b)=-(ab)$ (Eindeutigkeit des Inversen). Analog
> $$ (-a)b+ab = ((-a)+a)b = 0\cdot b=0, $$
> also $(-a)b=-(ab)$.

> [!example]- Lösung (c)
> $(-a)+a=0$ nach K4. Damit ist $a$ invers zu $-a$; die Eindeutigkeit des Inversen liefert $a=-(-a)$.

> [!example]- Lösung (d)
> Mit (b) und (c):
> $$ (-a)(-b) = -\bigl(a(-b)\bigr) = -\bigl(-(ab)\bigr) = ab. $$

**Vertiefung:** [[Körper]] · [[Gruppe]]

## Aufgabe 5 — Der Einheitskreis als Gruppe

> [!question] Aufgabe 5
> $S^1=\{a+bi\in\mathbb{C}\mid a^2+b^2=1\}$. (a) Das Produkt zweier Elemente liegt wieder in $S^1$. (b) $(S^1,\cdot)$ ist eine abelsche Gruppe.

> [!example]- Lösung (a)
> Für $z_1,z_2\in S^1$ gilt $|z_1|=|z_2|=1$. Wegen $|z_1z_2|=|z_1||z_2|$ ist auch $|z_1z_2|=1$, also $z_1z_2\in S^1$.

> [!example]- Lösung (b)
> - **Abgeschlossen:** (a).
> - **Assoziativ:** Die Multiplikation in $\mathbb{C}$ ist assoziativ; $S^1\subseteq\mathbb{C}$ erbt das.
> - **Neutral:** $1=1+0i\in S^1$.
> - **Invers:** Für $z\in S^1$ ist $z\neq 0$ und $z^{-1}=\bar z/|z|^2=\bar z$. Wegen $|\bar z|=1$ liegt $z^{-1}\in S^1$.
> - **Kommutativ:** Die Multiplikation in $\mathbb{C}$ ist kommutativ.
>
> Also ist $(S^1,\cdot)$ eine abelsche Gruppe — die **Kreisgruppe**.

**Vertiefung:** [[Komplexe Zahlen]] · [[Gruppe]] · [[Körper]]

## Was man aus dem Blatt mitnimmt

- Eindeutigkeitsbeweise sind immer dieselbe Figur: zwei Kandidaten, neutrales Element, Assoziativität, kürzen.
- Eine Verknüpfungstafel ist ein Lateinisches Quadrat; die Gruppenaxiome legen die fehlenden Zellen fest.
- Translationen sind die einfachsten Bijektionen einer Gruppe — injektiv durch Kürzen, surjektiv durch $y\circ a^{-1}$.
- Körperidentitäten beweist man über $0$ und die Eindeutigkeit des Inversen, nicht durch „Vorzeichenregeln“.
- $S^1$ ist der Prototyp einer Untergruppe, die selbst wieder eine Gruppe ist.

## Verknüpfungen

- Braucht: [[Gruppe]], [[Körper]], [[Bijektiv]], [[Komplexe Zahlen]]
- Testat: [[Testat03]] · Vorher: [[MafI1 UE04]] · Nächstes: [[MafI1 UE06]]
- In Sisyphus: `ws26/MafI1/Uebungen/UE05.pdf`

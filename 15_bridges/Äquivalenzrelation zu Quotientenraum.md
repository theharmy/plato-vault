---
title: Äquivalenzrelation zu Quotientenraum
aliases: ["equivalence relation to quotient space", "cosets as vectors"]
tags: [fundament]
status: draft
source: "Standard-LA — Quotientenräume kommen in MafI1 VL01–07 nicht vor"
sisyphus: ""
requires: ["[[Äquivalenzrelation]]", "[[Äquivalenzklasse]]", "[[Untervektorraum]]"]
leads_to: ["[[Rangsatz]]", "[[Kern]]", "[[Modulare Arithmetik]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Standard-LA — Quotientenräume kommen in MafI1 VL01–07 nicht vor

# Äquivalenzrelation → Quotientenraum

**In einem Satz.** Ein Quotientenraum ist die Menge der Äquivalenzklassen eines Untervektorraums, und die Vektorraumstruktur überträgt sich auf die Klassen.

## Was du schon kennst

[[Äquivalenzrelation]] — Def 1.41: reflexiv, symmetrisch, transitiv. Die Klassen $[x] = \{y \mid y \sim x\}$ zerlegen die Grundmenge in disjunkte Teile, den Quotienten $X/{\sim}$. Bisher ist $X$ beliebig; über die Klassen wird nicht gerechnet.

## Was daraus wird

Sei $U \subset V$ ein [[Untervektorraum]]. Setze

$$
\mathbf{v} \sim \mathbf{w} :\iff \mathbf{v}-\mathbf{w} \in U.
$$

Die drei Eigenschaften kommen direkt aus den Unterraumaxiomen: $0 \in U$ macht $\sim$ reflexiv, $U$ abgeschlossen unter $-$ macht sie symmetrisch, abgeschlossen unter $+$ macht sie transitiv. Die Klasse von $\mathbf{v}$ ist die Nebenklasse $\mathbf{v}+U$. Auf $V/U$ definiert man

$$
[\mathbf{v}]+[\mathbf{w}] := [\mathbf{v}+\mathbf{w}], \qquad \lambda[\mathbf{v}] := [\lambda\mathbf{v}].
$$

Der Nullvektor ist $[0] = U$; für endlichdimensionales $V$ gilt $\dim V/U = \dim V - \dim U$.

## Was genau übernommen wird

| Äquivalenzrelation | Quotientenraum | Was es bedeutet |
|---|---|---|
| Grundmenge $X$ | Vektorraum $V$ | die Menge trägt selbst Struktur |
| $x \sim y$ | $\mathbf{v}-\mathbf{w} \in U$ | verglichen wird die Differenz |
| Klasse $[x]$ | Nebenklasse $\mathbf{v}+U$ | affiner Teilraum, kein Unterraum außer $U$ |
| Quotient $X/{\sim}$ | $V/U$ | Elemente sind Klassen, keine Vektoren |
| Partition | parallele Nebenklassen | alle Klassen haben dieselbe Richtung |
| Repräsentant | beliebiger Vektor der Klasse | Rechnungen müssen repräsentantenfrei sein |
| — | Wohldefiniertheit von $+$ und $\cdot$ | die eigentliche Arbeit |

## Wo es ohne die Voraussetzung schiefgeht

Die Forderung „Unterraum“ ist keine Bequemlichkeit. Nimm $U = \{(\lambda,0) \mid \lambda \in \mathbb{R}\} \cup \{(0,\mu) \mid \mu \in \mathbb{R}\}$, die beiden Achsen. $0 \in U$, $U$ ist symmetrisch, aber nicht transitiv: $(1,0) \sim (0,0)$ und $(0,0) \sim (0,1)$, doch $(1,0)-(0,1) = (1,-1) \notin U$. Es gibt also keine Partition.

Fehlt nur die Abgeschlossenheit unter Skalarmultiplikation, scheitert die Klassenaddition nicht, aber die Skalarmultiplikation. Sei $U = \mathbb{Z}^2 \subset \mathbb{R}^2$; das ist eine additive Untergruppe. Für $\mathbf{v} = (0,0)$ und $\mathbf{w} = (1,0)$ gilt $\mathbf{v} \sim \mathbf{w}$. Mit $\lambda = \tfrac12$ folgt aber $[\lambda\mathbf{v}] = [\mathbf{0}] \neq [(\tfrac12,0)] = [\lambda\mathbf{w}]$: derselbe Skalar ergibt je nach Repräsentant eine andere Klasse. $\mathbb{R}^2/\mathbb{Z}^2$ ist als Gruppe wohldefiniert, als $\mathbb{R}$-Vektorraum nicht.

## Vorkommen

- **MafI1 VL03a:** Äquivalenzrelationen und Klassen als Partition.
- **Nicht in MafI1:** Quotientenräume $V/U$ kommen in VL01–07 nicht vor; der Rangsatz wird dort ohne sie bewiesen.
- **MafI1, Modulare Arithmetik:** $\mathbb{Z}/m\mathbb{Z}$ ist derselbe Bau für die Untergruppe $m\mathbb{Z}$.
- **Lineare Gleichungssysteme:** die Lösungsmenge ist eine Nebenklasse der homogenen Lösung.

## Selbsttest

> [!question]- Welche Unterraumeigenschaft liefert welche Eigenschaft von $\sim$?
> $0 \in U$ die Reflexivität, $U$ abgeschlossen unter $-$ die Symmetrie, abgeschlossen unter $+$ die Transitivität. Alle drei zusammen machen aus $\sim$ eine Äquivalenzrelation.

> [!question]- Warum ist $\mathbf{v}+U$ für $\mathbf{v} \notin U$ kein Untervektorraum?
> Weil $\mathbf{0}$ fehlt: aus $\mathbf{v}+\mathbf{u} = \mathbf{0}$ folgte $\mathbf{v} = -\mathbf{u} \in U$. Eine Nebenklasse ist ein affiner Teilraum, kein linearer.

> [!question]- Warum ist $\mathbb{R}^2/\mathbb{Z}^2$ kein $\mathbb{R}$-Vektorraum?
> Die Klassenbildung ist nur unter Addition verträglich. Ein reeller Skalar wie $\tfrac12$ führt aus $\mathbb{Z}^2$ heraus, und $[\lambda\mathbf{v}]$ hängt vom gewählten Repräsentanten ab.

## Verknüpfungen

- Braucht: [[Äquivalenzrelation]], [[Äquivalenzklasse]], [[Untervektorraum]]
- Führt zu: [[Rangsatz]], [[Kern]], [[Modulare Arithmetik]]
- In Sisyphus: —

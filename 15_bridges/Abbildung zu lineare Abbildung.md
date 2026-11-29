---
title: Abbildung zu lineare Abbildung
aliases: ["function to linear map", "map to homomorphism"]
tags: [fundament]
status: draft
source: "MafI1 VL02 / VL10"
sisyphus: ""
requires: ["[[Abbildung]]", "[[Vektorraum]]"]
leads_to: ["[[Lineare Abbildung]]", "[[Darstellungsmatrix]]", "[[Kern]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL02 / VL10

# Abbildung → lineare Abbildung

**In einem Satz.** Eine lineare Abbildung ist eine Abbildung zwischen Vektorräumen, die die Struktur erhält, statt nur Elemente zuzuordnen.

## Was du schon kennst

[[Abbildung]] — Def 1.16: $f \colon X \to Y$ ordnet jedem $x \in X$ genau ein $f(x) \in Y$ zu. Über $X$ und $Y$ wird nichts weiter verlangt; es sind beliebige Mengen. „Genau ein“ ist der ganze Inhalt: kein $x$ ohne Wert, kein $x$ mit zwei Werten.

## Was daraus wird

[[Lineare Abbildung]] — dieselbe Zuordnung, aber zwischen Vektorräumen $V$ und $W$ über demselben Körper $\mathbb{K}$, mit zwei Verträglichkeitsforderungen:

$$
f(\mathbf{u}+\mathbf{v}) = f(\mathbf{u})+f(\mathbf{v}), \qquad f(\lambda\mathbf{v}) = \lambda f(\mathbf{v}).
$$

Zusammengefasst ist das $f(\lambda\mathbf{u}+\mu\mathbf{v}) = \lambda f(\mathbf{u})+\mu f(\mathbf{v})$. Eine Abbildung verschiebt einzelne Punkte; eine lineare Abbildung verschiebt ganze Linearkombinationen und ist deshalb schon durch die Bilder einer [[Basis]] festgelegt.

## Was genau übernommen wird

| Abbildung | lineare Abbildung | Was es bedeutet |
|---|---|---|
| $f \colon X \to Y$ | $f \colon V \to W$ | beide Mengen tragen Struktur |
| jedem $x$ genau ein $f(x)$ | ebenso | Wohldefiniertheit bleibt die erste Pflicht |
| keine Bedingung an Summen | $f(\mathbf{u}+\mathbf{v}) = f(\mathbf{u})+f(\mathbf{v})$ | Summen bleiben Summen |
| keine Bedingung an Skalare | $f(\lambda\mathbf{v}) = \lambda f(\mathbf{v})$ | Streckfaktoren wandern heraus |
| $f(x)$ einzeln | $f(\lambda\mathbf{u}+\mu\mathbf{v}) = \lambda f(\mathbf{u})+\mu f(\mathbf{v})$ | eine Gleichung für alle Linearkombinationen |
| Bild eines Punktes | Bild einer Basis | $f$ ist durch Basisbilder eindeutig bestimmt |

## Wo es ohne die Voraussetzung schiefgeht

Nimm $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = x+1$. Als Abbildung ist das einwandfrei. Linear ist sie nicht:

$$
f(0 \cdot 0) = f(0) = 1 \neq 0 = 0 \cdot f(0).
$$

Die Forderung mit $\lambda = 0$ erzwingt $f(\mathbf{0}) = \mathbf{0}$; jede Verschiebung um $b \neq 0$ fällt damit heraus. Ebenso scheitert $x \mapsto x^2$ an $f(2 \cdot 3) = 36 \neq 18 = 2 \cdot f(3)$.

Die zweite Voraussetzung ist der gemeinsame Körper. Die Konjugation $z \mapsto \bar z$ ist $\mathbb{R}$-linear, aber nicht $\mathbb{C}$-linear: $\overline{i \cdot 1} = -i \neq i = i \cdot \bar 1$. „Linear“ ist also relativ zum Skalarkörper.

## Vorkommen

- **MafI1 VL02:** Definition der Abbildung, danach injektiv, surjektiv, Bild und Urbild.
- **MafI1 VL12:** lineare Abbildungen, Kern und Bild.
- **Übungen:** „Ist $f$ linear?“ — zuerst $f(\mathbf{0}) = \mathbf{0}$ prüfen, dann die beiden Gleichungen.

## Selbsttest

> [!question]- Warum folgt $f(\mathbf{0}) = \mathbf{0}$ schon aus der zweiten Gleichung?
> Setze $\lambda = 0$: $f(0\mathbf{v}) = 0 \cdot f(\mathbf{v}) = \mathbf{0}$, und $0\mathbf{v} = \mathbf{0}$. Der Nullvektor wird also zwangsläufig auf den Nullvektor abgebildet.

> [!question]- Ist $x \mapsto x+1$ linear?
> Nein. $f(0) = 1 \neq 0$; jede affine Abbildung $x \mapsto ax+b$ mit $b \neq 0$ scheitert an dieser Stelle.

> [!question]- Ist $z \mapsto \bar z$ eine lineare Abbildung $\mathbb{C} \to \mathbb{C}$?
> Über $\mathbb{R}$ ja, über $\mathbb{C}$ nein: $\overline{iz} = -i\bar z \neq i\bar z$ für $z \neq 0$. Der Skalarkörper gehört zur Aussage.

## Verknüpfungen

- Braucht: [[Abbildung]], [[Vektorraum]]
- Führt zu: [[Lineare Abbildung]], [[Darstellungsmatrix]], [[Kern]]
- In Sisyphus: —

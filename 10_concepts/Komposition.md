---
title: "Komposition"
aliases: ["composition", "Verkettung", "zusammengesetzte Abbildung"]
tags: [math/discrete]
status: draft
source: "MafI1 VL02"
sisyphus: "ws26/MafI1/Vorlesungen/02_Abbildungen.md"
requires: ["[[Abbildung]]"]
leads_to: ["[[Umkehrabbildung]]", "[[Bijektiv]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL02

# Komposition

**In einem Satz.** Die Komposition $g \circ f$ wendet zuerst $f$ und dann $g$ an.

## Lesen & Schreiben

- Liest man: „$g$ nach $f$“, „$g$ verkettet mit $f$“, „$g$ Kreis $f$“
- Symbole: $(g \circ f)(x) = g(f(x))$; kürzer $gf$
- Voraussetzung: $f \colon X \to Y$ und $g \colon Y \to Z$; die Zielmenge von $f$ muss in die Definitionsmenge von $g$ passen
- Englisch: composition · Nicht verwechseln mit: [[Matrizenmultiplikation]] — diese ist die Komposition der zugehörigen linearen Abbildungen

## Definition

> [!abstract] Zusammengesetzte Abbildung — Def 1.24
> Seien $f \colon X \to Y$ und $g \colon Y \to Z$ Abbildungen. Dann ist die **zusammengesetzte Abbildung** $g \circ f$ definiert durch
> $$ g \circ f \colon X \to Z, \qquad x \mapsto g(f(x)). $$
>
> Bestandteile:
> - Zuerst wird $f$ ausgewertet, danach $g$ auf das Ergebnis angewandt.
> - Der Definitionsbereich von $g \circ f$ ist $X$, der Zielbereich $Z$.
> - Die Reihenfolge in der Schreibweise ist rückwärts zur Leserichtung: $g \circ f$ heißt $f$ zuerst.

## Bild

Komposition ist Hintereinanderhängen von Maschinen: $x$ läuft durch $f$, das Ergebnis direkt weiter durch $g$. Die Zwischenstation $Y$ muss beide Male dieselbe Menge sein, sonst passt der Ausgang von $f$ nicht in den Eingang von $g$. Assoziativität erlaubt, Klammern zu verschieben; Kommutativität gilt nicht.

$$ x \xrightarrow{\ f\ } f(x) \xrightarrow{\ g\ } g(f(x)) $$

| Eigenschaft | Aussage |
|---|---|
| assoziativ | $(h \circ g) \circ f = h \circ (g \circ f)$ |
| neutral | $f \circ Id_X = f = Id_Y \circ f$ |
| nicht kommutativ | $g \circ f \neq f \circ g$ im Allgemeinen |

## Beispiele

> [!example] Reihenfolge zählt
> $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = x+1$, und $g \colon \mathbb{R} \to \mathbb{R}$, $g(x) = 2x$. Dann ist $(g \circ f)(x) = 2(x+1) = 2x+2$, aber $(f \circ g)(x) = 2x+1$. Die beiden Kompositionen sind verschieden.

> [!example] Wurzel nach Quadrat
> $f \colon \mathbb{R} \to [0,\infty)$, $x \mapsto x^2$, und $g \colon [0,\infty) \to \mathbb{R}$, $y \mapsto \sqrt{y}$. Dann ist $(g \circ f)(x) = \sqrt{x^2} = \lvert x \rvert$. Ohne den Betrag wäre das Ergebnis für negative $x$ falsch.

> [!example] Matrizen
> Sei $f(\mathbf{v}) = A\mathbf{v}$ mit $A \in \mathbb{R}^{m \times n}$ und $g(\mathbf{w}) = B\mathbf{w}$ mit $B \in \mathbb{R}^{k \times m}$. Dann gilt $(g \circ f)(\mathbf{v}) = B(A\mathbf{v}) = (BA)\mathbf{v}$. Die Komposition entspricht dem Matrixprodukt in derselben Reihenfolge.

> [!failure] Kein Beispiel
> $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = x-2$, und $g \colon [0,\infty) \to \mathbb{R}$, $g(y) = \sqrt{y}$, lassen sich nicht komponieren: für $x = 0$ ist $f(x) = -2$, und $g(-2)$ ist nicht definiert. $g \circ f$ existiert hier nur nach Einschränkung auf $[2,\infty)$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** $g \circ f$ berechnen und den Definitionsbereich prüfen — erst $\operatorname{Bild}(f) \subseteq \operatorname{Definitionsbereich}(g)$ sicherstellen, dann einsetzen.
- **Aufgabentyp:** Eigenschaften von Kompositionen untersuchen — aus Eigenschaften von $g \circ f$ auf $f$ oder $g$ zurückschließen.
- **Falle:** Reihenfolge. $g \circ f$ heißt $f$ zuerst, obwohl $g$ links steht. Wer von links nach rechts liest, berechnet $f \circ g$.
- **Falle:** $g \circ f$ und $f \circ g$ sind verschiedene Abbildungen, oft mit verschiedenen Definitionsbereichen. Nur bei Sonderfällen stimmen sie überein.
- **Falle:** Aus $g \circ f$ injektiv folgt nur, dass $f$ injektiv ist — nicht, dass $g$ injektiv ist. Beispiel: $f(x) = e^x$ und $g(y) = y^2$; dann ist $g \circ f = e^{2x}$ injektiv, aber $g$ auf $\mathbb{R}$ nicht.
- **Falle:** Aus $g \circ f$ surjektiv folgt nur, dass $g$ surjektiv ist — nicht, dass $f$ surjektiv ist. Die letzte Strecke muss alle Ziele erreichen, die erste nicht.
- **Falle:** Assoziativität erlaubt das Weglassen von Klammern, nicht das Vertauschen der Faktoren.

## Selbsttest

> [!question]- Was sind $g \circ f$ und $f \circ g$ für $f(x) = x^2$ und $g(x) = x+3$?
> $(g \circ f)(x) = x^2+3$ und $(f \circ g)(x) = (x+3)^2 = x^2+6x+9$. Die Ergebnisse unterscheiden sich, also ist die Komposition nicht kommutativ.

> [!question]- Warum folgt aus $g \circ f$ surjektiv, dass $g$ surjektiv ist?
> Sei $z \in Z$. Weil $g \circ f$ surjektiv ist, gibt es $x \in X$ mit $g(f(x)) = z$. Dann ist $y = f(x)$ ein Element von $Y$ mit $g(y) = z$, also ist $g$ surjektiv.

> [!question]- Gilt $(g \circ f)^{-1} = g^{-1} \circ f^{-1}$?
> Nein. Die Reihenfolge dreht sich: $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$. Zuerst muss der letzte Schritt rückgängig gemacht werden, also $g$, danach $f$.

## Verknüpfungen

- Braucht: [[Abbildung]]
- Führt zu: [[Umkehrabbildung]], [[Bijektiv]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/02_Abbildungen.md`

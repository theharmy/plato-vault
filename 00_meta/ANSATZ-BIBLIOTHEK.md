---
title: "Ansatz-Bibliothek"
aliases: ["Ansätze", "Aufgabentypen", "Musteranfänge"]
tags: [meta, methode]
status: draft
source: "eigene Kartei der Aufgabentypen, aus UE05/UE06 entwickelt"
sisyphus: ""
requires: ["[[Aufgaben-Decoder]]", "[[Beweisformen]]", "[[MafI1 UE05]]", "[[MafI1 UE06]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Dauerhafte Kartei, kein Testat-Blatt. Ein Eintrag pro Aufgabentyp; nach jedem Übungsblatt ergänzen.

# Ansatz-Bibliothek

**Wofür.** Im Testat und in den Übungen entscheidet der **erste Satz**. Diese Kartei sammelt pro Typ: woran du ihn erkennst, wie du anfängst, welche Werkzeuge du brauchst und welcher Fehler typisch ist.

> [!info] So pflegst du sie
> - Nach jedem Übungsblatt: **eine Karte pro neuem Typ**.
> - Vor dem nächsten Blatt: Ansatz abdecken und aus dem Kopf schreiben.
> - Wöchentlich: drei Karten wiederholen.
> - Ausführliche Fassung für MafI1: [[Testat03-Crunch]].

## Vorlage

```markdown
### <Typ>

- **Erkennen:** …
- **Ansatz:** …
- **Werkzeuge:** …
- **Falle:** …
- **Beispiel:** [[…]]
```

---

# MafI1 — Lineare Algebra

## A1 — Eindeutigkeit

- **Erkennen:** „zeigen Sie, dass … eindeutig ist“.
- **Ansatz:** Zwei Kandidaten annehmen; neutral einschieben; Assoziativität; kürzen.
- **Werkzeuge:** (G1), (G3), (G4); Satz 2.24(3) für Inverse.
- **Falle:** Nur eine Seite der Inverseigenschaft; „weil es 0 heißt“.
- **Beispiel:** [[MafI1 UE05]] A1.

## A2 — Verknüpfungstafel

- **Erkennen:** „Vervollständigen Sie die Tafel“, „begründen Sie die Eindeutigkeit“.
- **Ansatz:** Neutrales über $g^2=g\Rightarrow g=e$; Vorgaben als Gleichungen; Zelle für Zelle über das Lateinische Quadrat.
- **Werkzeuge:** Kürzungsregel; Zeile = linker Faktor, Spalte = rechter Faktor.
- **Falle:** Zeile/Spalte verwechseln; raten statt Kürzungsregel zitieren.
- **Beispiel:** [[MafI1 UE05]] A2.

## A3 — Translation ist bijektiv

- **Erkennen:** $\lambda_a(x)=x\circ a$ oder $\rho_a(x)=a\circ x$; „bijektiv“.
- **Ansatz:** Injektiv: gleiche Bilder annehmen, auf der richtigen Seite mit $a^{-1}$ kürzen. Surjektiv: $x:=y\circ a^{-1}$ konstruieren.
- **Werkzeuge:** (G1), (G3), (G4); Umkehrung $\lambda_a^{-1}=\lambda_{a^{-1}}$.
- **Falle:** Falsche Seite kürzen; (G2) benutzen, obwohl nicht abelsch.
- **Beispiel:** [[MafI1 UE05]] A3.

## A4 — Körperidentitäten

- **Erkennen:** „Beweisen Sie im Körper …“, Vorzeichenregeln, „nennen Sie alle Axiome“.
- **Ansatz:** $x=-y$ über $x+y=0$ und **Satz 2.24(3)**. Für $0\cdot a=0$: K3-Trick $0=0+0$, dann K6, K9.
- **Werkzeuge:** K1–K9; Satz 2.24; K6 vor K9, wenn der Faktor rechts steht.
- **Falle:** 2.24(5) für (a) zitieren; K4 statt 2.24(3); K6 vergessen.
- **Beispiel:** [[MafI1 UE05]] A4.

## A5 — $S^1$ ist eine Gruppe

- **Erkennen:** $S^1=\{z\in\mathbb{C}:|z|=1\}$; „zeigen Sie, dass … eine Gruppe ist“.
- **Ansatz:** Abgeschlossenheit $|z_1z_2|=1$; neutral $1$; invers $z^{-1}=\bar z$; Rest von $\mathbb{C}$ erben.
- **Werkzeuge:** Betrag, Konjugation, $z\bar z=|z|^2$.
- **Falle:** „Teilmenge von $\mathbb{C}$ ⇒ automatisch Gruppe“; $z\neq0$ vergessen.
- **Beispiel:** [[MafI1 UE05]] A5.

## B1 — Basis aus Gleichungen

- **Erkennen:** „Geben Sie eine Basis von $V$ an“, $V$ durch Gleichungen definiert.
- **Ansatz:** Gleichungen nach abhängigen Variablen auflösen; jede freie Variable gibt einen Basisvektor.
- **Werkzeuge:** [[Basis]], [[Dimension]].
- **Falle:** Nur Erzeugendensystem **oder** nur Unabhängigkeit zeigen.
- **Beispiel:** [[MafI1 UE06]] A1.

## B2 — Dimension, Spann, Schnitt

- **Erkennen:** „Bestimme $\dim L(\dots)$“, „$\dim(U\cap W)$“, Dimensionsformel.
- **Ansatz:** Linearkombination $=0$ lösen, unabhängige Vektoren zählen; für Schnitt/Summe $\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$.
- **Werkzeuge:** [[Dimension]], [[Rangsatz]].
- **Falle:** Anzahl der Vektoren mit Dimension verwechseln; Richtung der Ungleichung.
- **Beispiel:** [[MafI1 UE06]] A2/A3.

## B3 — Lineare Abbildung

- **Erkennen:** „Ist $f$ linear?“, „Bestimme Kern, Bild, Rang“.
- **Ansatz:** Zuerst $f(0)=0$ prüfen; dann Additivität und Homogenität. Kern: $f(v)=0$ lösen. Bild: Spalten der Matrix. Rang: unabhängige Spalten.
- **Werkzeuge:** [[Lineare Abbildung]] (Lemma 4.2), [[Kern]], [[Bild]], [[Rangsatz]].
- **Falle:** $f(0)\neq0$ übersehen; Kern mit falschen Parametern.
- **Beispiel:** [[MafI1 UE06]] A4.

---

# Weitere Fächer

Bewusst noch leer. Lege eine Karte erst an, wenn du ein Blatt bearbeitet hast — nicht auf Vorrat. Die Vorlage oben gilt für jedes Fach; Werkzeuge und Beispiele kommen aus der jeweiligen Vorlesung.

## Verknüpfungen

- Methode: [[Aufgaben-Decoder]] · [[Beweisformen]]
- Vorwissen verstreut: [[LERNPFAD]]
- MafI1 ausführlich: [[Testat03-Crunch]] · [[Testat03-Crunch-Beispiele]]
- Nummern nachschlagen: [[SAETZE]]

---
title: Lineare Algebra
aliases: ["LA", "MafI1", "Linear Algebra"]
tags: [math/linalg, moc]
status: draft
source: "MafI1 Themenplan / Vorlesungs-PDFs VL01–07"
---

> [!warning]- Ungeprüft · draft
> Gerüst für den Pilot. Verlinkte Notizen ohne eigene Datei sind geplant, nicht kaputt.

# Lineare Algebra — Einstiegskarte

> [!info] Wie du diese Karte benutzt
> Nicht von oben nach unten lesen. Such in der Tabelle dein Symptom, öffne die Notiz. Hilft sie nicht, geh eine Stufe tiefer — fast jedes „ich verstehe das nicht“ ist ein fehlendes Voraussetzungsstück.

## Wenn du hier hängst

| Symptom | Öffne |
|---|---|
| „Was ist ein Vektor eigentlich, und warum hat er drei Definitionen?“ | [[Vektor]] |
| „Ich kann die Symbole in der Vorlesung nicht lesen“ | [[Notation]] |
| „Ich kann eine Aufgabe nicht starten“ | [[ANSATZ-BIBLIOTHEK]] |
| „Ich kann $\mathbb{R}^n$, $\in$, $\operatorname{span}$ nicht lesen“ | [[span]], [[Vektor]] |
| „Warum braucht ein Vektorraum einen Körper?“ | [[Körper zu Vektorraum]] |
| „Woran erkenne ich einen Untervektorraum?“ | [[Untervektorraum]] |
| „Was heißt ‚linear unabhängig‘ anschaulich?“ | [[Lineare Unabhängigkeit]] |
| „Ich weiß nie, ob etwas eine Basis ist“ | [[Basis]], [[Zwei Vektoren als Basis]] |
| „Dimension — ich kann es ausrechnen, aber was ist es?“ | [[Dimension]] |
| „Ich verwechsle einen Vektor mit seinen Koordinaten“ | [[Koordinaten bezüglich einer Basis]] |
| „Gauß kann ich, aber ich weiß nicht, was ich damit beantworte“ | [[Lineares Gleichungssystem]], [[Gauß-Verfahren]] |
| „Matrix mal Vektor — ich rechne, verstehe aber nichts“ | [[Matrix]], [[Lineare Abbildung]] |
| „Kern und Bild sagen mir nichts“ | [[Kern]], [[Bild]] |
| „Determinante — wozu überhaupt?“ | [[Determinante]] |
| „Eigenwerte fühlen sich wie Zauberei an“ | [[Eigenwert]] |
| „Was ist ein Polynom, und warum ist $\mathbb{R}[x]$ ein Vektorraum?“ | [[Polynom]] |

**Übungen:** [[Übungsmatrix MafI1]] — welches Blatt welches Konzept braucht.

## Fünf Ideen

1. **Strukturen.** Gruppe, Körper, Vektorraum — was man zum Rechnen braucht. → [[Gruppe]], [[Körper]], [[Vektorraum]]
2. **Erzeugen.** Linearkombination, Spann, Unabhängigkeit — aus wenigen Vektoren viele; wann kommt nichts Neues. → [[Linearkombination]], [[Spann]], [[Lineare Unabhängigkeit]]
3. **Beschreiben.** Basis und Dimension — wie viel Information braucht ein Raum? → [[Basis]], [[Dimension]]
4. **Abbilden.** Kern und Bild — was bleibt unter einer linearen Abbildung, was geht verloren? → [[Lineare Abbildung]], [[Kern]], [[Bild]], [[Rangsatz]]
5. **Rechnen.** Matrizen, Gauß, Inverse — Abbildungen als Tabellen. → [[Matrix]], [[Matrizenmultiplikation]], [[Inverse Matrix]]

## Die Stufen

**Stufe 0 — Zahlen und Geometrie.** Womit gerechnet wird, bevor das Wort „Vektorraum“ fällt.
- [[Tupel]] · [[Komplexe Zahlen]]

**Stufe 1 — Die Bühne.** Was ein Vektorraum ist und warum die Axiome genau so aussehen.
- [[Vektor]] · [[Vektorraum]] · [[Polynom]] · [[Untervektorraum]] · [[Körper zu Vektorraum]]

**Stufe 2 — Erzeugen.** Aus wenigen Vektoren viele machen, und merken, wann das nichts Neues liefert.
- [[Linearkombination]] · [[Spann]] · [[Erzeugendensystem]] · [[Lineare Unabhängigkeit]]

**Stufe 3 — Struktur.** Wie viel Information ein Raum wirklich hat.
- [[Basis]] · [[Dimension]] · [[Koordinaten bezüglich einer Basis]] · [[Basiswechsel]]

**Stufe 4 — Rechnen.** Statt Räume zu beschreiben, Gleichungen lösen.
- [[Lineares Gleichungssystem]] · [[Gauß-Verfahren]] · [[Matrix]] · [[Matrizenmultiplikation]] · [[Elementare Umformung]] · [[Inverse Matrix]]

**Stufe 5 — Abbilden.** Der eigentliche Gegenstand der Vorlesung: lineare Abbildungen.
- [[Lineare Abbildung]] · [[Darstellungsmatrix]] · [[Kern]] · [[Bild]] · [[Rang]] · [[Rangsatz]]

**Stufe 6 — Messen.** Eine Zahl, die Invertierbarkeit und Volumen zusammenfasst.
- [[Determinante]]

**Stufe 7 — Zerlegen.** Richtungen, die eine Abbildung nur streckt.
- [[Eigenwert]] · [[Eigenvektor]] · [[Charakteristisches Polynom]] · [[Diagonalisierbarkeit]]

**Stufe 8 — Geometrie.** Länge, Winkel, Orthogonalität.
- [[Skalarprodukt]] · [[Norm]] · [[Orthogonalität]] · [[Gram-Schmidt]] · [[Projektion]]

## Stand der Vorlesung

> [!info] MafI1, Stand VL15 (Inverse Matrix)
> **Gehalten:** Mengen, Abbildungen, Relationen, Formeln/Junktoren/Quantoren, reelle Vektorräume, komplexe Zahlen, Untervektorräume, Körper, lineare Unabhängigkeit, Dimension/Basis, lineare Abbildungen, Matrizen, Rang, elementare Umformungen, Inverse Matrix.
>
> **Damit abgedeckt:** Stufen 0–4 vollständig, Stufe 5 (Abbildungen) und Teile von Stufe 4 (Matrizen).
>
> **Noch nicht gehalten:** LGS/Gauß, Determinante, Eigenwerte, Skalarprodukt — dort sind die Notizen Vorlauf aus den WS25-Folien und tragen den Banner „in WS26 noch nicht gehalten“.

## Der eine Satz

Alles in dieser Vorlesung ist eine Antwort auf dieselbe Frage: **Wie viel Information braucht man, um einen Vektorraum vollständig zu beschreiben?** Basis und Dimension antworten darauf. Alles danach beschreibt Abbildungen zwischen solchen Räumen und sucht Richtungen, die dabei erhalten bleiben.

> [!info] Legende
> - Notiz verlinkt, aber nicht vorhanden = geplant (Spine-Phase), kein Fehler.
> - `status: draft` = ungeprüft, Banner oben in der Notiz.
> - Notizen ab Stufe 2 sind aus den WS25/26-Decks **vorausgearbeitet** und in WS26 noch nicht gehalten.
> - Diese Karte selbst ist ein Entwurf; die Reihenfolge folgt der Vorlesung, nicht dem Buch.

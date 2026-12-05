---
title: "Testat03"
aliases: ["Testat 3", "Testat Vorbereitung", "MafI1 Testat 03"]
tags: [math/linalg, uebung]
status: draft
source: "MafI1 Testat 03 (Blätter 05–06, WS26/27)"
sisyphus: "ws26/MafI1/Uebungen/"
requires: ["[[Gruppe]]", "[[Körper]]", "[[Basis]]", "[[Dimension]]", "[[Lineare Abbildung]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Eigene Vorbereitung, keine offizielle Information. Das Testat enthält laut Blatt „zufällige Aufgabentypen aus Übungsblatt 05 und 06“, angeblich vereinfacht.

# Testat 03 — Vorbereitung

**Was „vereinfacht“ heißt.** Fast immer: dieselbe Beweisfigur, kleinere Objekte. Statt $\mathbb{R}^5$ ein $\mathbb{R}^3$, statt sechs Gruppenelementen vier, statt vier Körperidentitäten zwei. Die **ersten zwei Zeilen** jedes Beweises bleiben gleich.

**Methodik:** [[Beweisformen]] — welche Figur zu welcher Behauptung, und warum.

## Die neun Typen

| # | Typ | Aufgabe | Musteranfang | Vertiefung |
|---|---|---|---|---|
| 1 | Eindeutigkeit neutral/invers | [[MafI1 UE05]] A1 | „Seien $0,0'$ neutral. Dann $0=0+0'=0'$.“ | [[Gruppe]] |
| 2 | Verknüpfungstafel | [[MafI1 UE05]] A2 | „$a\circ a=a$ ⇒ $a=e$; dann Lateinisches Quadrat.“ | [[Gruppe]] |
| 3 | Translation bijektiv | [[MafI1 UE05]] A3 | „injektiv: von rechts mit $a^{-1}$ kürzen; surjektiv: $y\circ a^{-1}$.“ | [[Bijektiv]] |
| 4 | Körperidentitäten | [[MafI1 UE05]] A4 | „$(1+(-1))a=0$ ⇒ $(-1)a=-a$.“ | [[Körper]] |
| 5 | $S^1$ ist Gruppe | [[MafI1 UE05]] A5 | „$|z_1z_2|=|z_1||z_2|=1$; inverses $\bar z$.“ | [[Komplexe Zahlen]] |
| 6 | Basis aus Gleichungen | [[MafI1 UE06]] A1 | „freie Variablen wählen, abhängige ausdrücken.“ | [[Basis]] |
| 7 | Dimension des Spanns | [[MafI1 UE06]] A2 | „Koordinaten bezüglich einer Basis.“ | [[Dimension]] |
| 8 | Schnitt-Ungleichung | [[MafI1 UE06]] A3 | „Dimensionsformel, $\dim(U+W)\le n$.“ | [[Rangsatz]] |
| 9 | Homomorphismus prüfen | [[MafI1 UE06]] A4 | „Nulltest zuerst, dann Additivität.“ | [[Lineare Abbildung]] |

## Wenn du hängst

| Symptom | Gehe zu |
|---|---|
| „Ich komme nicht in den Beweis rein“ | [[Aufgaben-Decoder]] — Objekt, Werkzeug, Text |
| „Ich weiß nicht, welches Axiom ich zitieren soll“ | [[Körper]] (K1–K9), [[Gruppe]] (G1, G3, G4; G2 nur abelsch), [[Vektorraum]] (V1–V8) |
| „Eindeutigkeit — ich weiß nicht, wie ich anfange“ | [[MafI1 UE05]] A1, dann [[Beweis]] |
| „Die Tafel hat zu viele Lücken“ | [[MafI1 UE05]] A2, Abschnitt „Schritt 1/2“ |
| „Bijektiv heißt was genau?“ | [[Bijektiv]], [[Injektiv]], [[Surjektiv]] |
| „Körperidentitäten mit Vorzeichen“ | [[MafI1 UE05]] A4 |
| „Basis finden, aber wie begründen?“ | [[Basis]], [[Lineare Unabhängigkeit]], [[Spann]] |
| „Dimension — welche Formel?“ | [[Dimension]], [[Rangsatz]] |
| „Homomorphismus oder nicht?“ | [[Lineare Abbildung]] |

## Die Axiome, die zitiert werden müssen

- **Gruppe:** (G1) Assoziativität, (G3) neutrales Element, (G4) inverses Element. (G2) Kommutativität nur, wenn „abelsch“ gefordert ist.
- **Körper:** K1–K9. Für die Testat-Aufgaben reichen meist K3 (neutral $+$), K4 (invers $+$), K7 (neutral $\cdot$), K9 (Distributiv). Wenn die Aufgabe „alle benutzten Axiome“ sagt: jede Zeile einzeln belegen.
- **Vektorraum:** V1–V8; für Untervektorräume U1–U3 (nichtleer, $+$, $\cdot$).

## 60-Minuten-Strategie

1. **5 min:** Aufgabe lesen, Typ bestimmen, Musteranfang hinschreiben.
2. **10 min:** Definitionen/Bezeichnungen sauber aufschreiben („Sei $e$ neutral“, „Sei $b$ invers zu $a$“).
3. **30 min:** Beweis in Zeilen, jede mit Begründung.
4. **10 min:** Probe / Gegenbeispiel / Eindeutigkeit prüfen.
5. **5 min:** Axiome nachtragen, die du benutzt hast.

## Mock

- [[Testat03-Mock]] — neun Varianten mit gefalteten Lösungen, 60 Minuten.
- [[Testat03-Mock-2]] — acht Varianten, 75 Minuten **mit Notizen**.
- [[Testat03-Crunch]] — Anfänge, Notfall-Regeln und „wo schauen“ für die letzten Stunden.
- [[Testat03-Crunch-Beispiele]] — Beispielaufgaben mit direkten Lösungen zu jedem Typ.

## Nachbereitung

- [[Testat03-Nachbereitung]] — die beiden Testat-Aufgaben (Körper-Identitäten) mit Lösung.

## Verknüpfungen

- Blätter: [[MafI1 UE05]] · [[MafI1 UE06]]
- Konzepte: [[Gruppe]] · [[Körper]] · [[Basis]] · [[Dimension]] · [[Lineare Abbildung]]
- In Sisyphus: `ws26/MafI1/Uebungen/`

---
title: Review-Leitfaden
aliases: [Review, Prüfleitfaden, T1, Review-Leitfaden]
tags: [meta]
status: checked
source: "eigene Arbeitsanleitung"
---

# Review-Leitfaden

> [!info] Wozu
> Diese Seite begleitet das Durcharbeiten. Sie sagt **in welcher Reihenfolge**, **wie** geprüft wird und **wie** eine Notiz von `draft` nach `checked` kommt. Die aktuelle Queue steht in [[OFFEN]], der Fortschritt unten.

## Reihenfolge

Nicht alphabetisch, nicht nach Ordner — nach Abhängigkeit und danach, was die Vorlesung schon gehalten hat.

### Block 1 — gehaltene Vorlesung (VL01–15)

| # | Cluster | Prüffrage |
|---|---|---|
| 1 | Mengen | Kann ich eine Mengengleichheit über zwei Inklusionen beweisen? |
| 2 | Abbildungen | Kann ich injektiv/surjektiv/bijektiv an einem Beispiel unterscheiden? |
| 3 | Relationen | Kann ich die drei Eigenschaften einer Äquivalenzrelation prüfen? |
| 4 | Beweistechniken | Weiß ich, wann Induktion, wann Widerspruch die richtige Figur ist? |
| 5 | Vektorräume | Kann ich die acht Axiome an einem Beispiel nachweisen? |
| 6 | Erzeugen | Kann ich Spann und lineare Unabhängigkeit auseinanderhalten? |
| 7 | Basis und Dimension | Kann ich eine Basis in einem Unterraum finden und begründen? |
| 8 | Lineare Abbildungen | Kann ich Kern und Bild berechnen und den Rangsatz anwenden? |
| 9 | Matrizen | Kann ich eine Abbildung als Matrix schreiben und umgekehrt? |

### Block 2 — Vorlauf (VL16+)

LGS, Determinante, Eigenwerte, Skalarprodukt. Diese Notizen sind aus den WS25-Folien; prüfe sie gegen das Deck, nicht gegen eine gehaltene Vorlesung. Der Banner sagt es.

### Block 3 — andere Kurse

Rechnerstrukturen (9), Stochastik (15 geschrieben), Übungen (18).

## Die drei Schritte

1. **Blind reproduzieren.** Überschrift lesen, Notiz schließen, Definition in einem Satz und ein Beispiel aufs Papier. Dann vergleichen.
2. **Gegen die Quelle.** Das Zitat im Banner öffnen und die Definition wortgleich prüfen. Abweichungen sind der häufigste Fehler.
3. **Gegen eine Aufgabe.** Eine Aufgabe aus der [[Übungsmatrix MafI1]] bzw. [[Übungsmatrix Logik]] lösen, ohne die Notiz zu benutzen.

Erst wenn 1–3 sitzen: `review.py "<Titel>"`.

### T1.5 — Rechenprobe (vor dem Commit einer Lösung)

`check.py` prüft Struktur, nicht Mathematik. Für jede neue oder geänderte Aufgabe:

- [ ] **Eine konkrete Probe:** Zahlen oder ein kleines Beispiel einsetzen und die Kette einmal durchrechnen.
- [ ] **Jede Zeile hat eine Quelle:** Definition, Axiom (Nummer), Voraussetzung, Satz, Algebra.
- [ ] **Jede Nummer ist nachschlagbar:** im [[SAETZE|Satz-Register]] oder in der Notiz selbst erklärt.
- [ ] **Jede Ergänzung markiert:** was nicht im Skript steht, trägt **(Ergänzung)**.
- [ ] **Tafel-Probe:** Zeile/Spalte einmal explizit benennen und alle Vorgaben abhaken.

## Worauf beim Lesen achten

- **Definition** gegen die Vorlesung: Quantoren, „genau ein“, $\subset$ inklusive, $0 \in \mathbb{N}$.
- **Nicht-Beispiel**: erfüllt es die Definition wirklich nicht? Das ist der schnellste Fehlerdetektor.
- **Beispiele** nachrechnen, nicht nicken.
- **Fallen**: trifft die Verwechslung auf dich zu?
- Erst dann Bild und Selbsttest.

## Markieren

```bash
python3 00_meta/review.py --list          # Queue aktualisieren
python3 00_meta/review.py "Menge"         # draft → checked, Banner weg
python3 00_meta/review.py --progress      # Fortschritt
```

`verified` setzt du nur, wenn du die Notiz in einer Übung benutzt oder aus dem Kopf reproduziert hast. Dafür gibt es keinen Befehl — das ist eine bewusste Entscheidung.

## Wenn du korrigierst

- **Inhaltlich:** Notiz ändern. Wenn der Glossar-Satz betroffen ist, auch `00_meta/plan/*.yml` ändern und `build.py` laufen lassen — sonst schlägt `check.py` an.
- **Register:** Nach neuen oder umbenannten `[!abstract]`-Titeln `python3 00_meta/register.py` laufen lassen.
- **Lernpfade:** Nach neuen oder geänderten Pfaden `python3 00_meta/lernpfad.py --index` und `--check` laufen lassen.
- **Strukturell:** `python3 00_meta/check.py`, dann `python3 00_meta/check_sources.py`, dann `python3 00_meta/audit.py --site`.
- **Nach jeder Session:** ein Commit `review: <Cluster>`.

## Fortschritt

<!-- progress:start -->

| Strang | geprüft | offen | gesamt |
|---|---|---|---|
| Fundament | 0 | 105 | 105 |
| Lineare Algebra | 0 | 44 | 44 |
| Rechnerstrukturen | 0 | 9 | 9 |
| Stochastik | 0 | 40 | 40 |
| Brücken | 0 | 10 | 10 |
| Karten | 0 | 3 | 3 |
| Übungen | 0 | 21 | 21 |

Stand: 2026-12-02
<!-- progress:end -->

## Verknüpfungen

- Queue: [[OFFEN]] · Bauplan: [[Plan]] · Befunde: [[Vollständigkeitsbericht]]
- Konventionen: [[Konventionen]] · Methodik: [[Beweisformen]]

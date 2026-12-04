---
title: "Struktur-Steckbrief"
aliases: ["Steckbrief", "Strukturen", "Was ist drin"]
tags: [meta, methode]
status: draft
source: "eigene Vorlage, aus VL07 (Gruppe/Körper) und VL04–06 (Vektorraum)"
sisyphus: ""
requires: ["[[Gruppe]]", "[[Körper]]", "[[Vektorraum]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Vorlage, kein Lehrtext. Kanonischer Ort ist die jeweilige Notiz; hier steht das Schema und der Vergleich.

# Struktur-Steckbrief

**Wofür.** „Was ist ein Körper eigentlich?“ beantwortet man nicht mit einer Definition, sondern mit einem **Steckbrief**: Was ist die Menge, welche Operationen, was ist neutral, was ist invers, welche Axiome, was ist drin. Diese Seite ist die Vorlage — und die Vergleichstabelle.

## Die acht Felder

| Feld | Frage | Beispiel Körper |
|---|---|---|
| Grundmenge | Was ist die Menge? | $\mathbb{K}$ |
| Verknüpfungen | Welche Operationen? | $+$ und $\cdot$ |
| Neutral | Was ist „nichts tun“? | $0$ für $+$, $1$ für $\cdot$ |
| Invers | Wie macht man rückgängig? | $-a$; $a^{-1}$ für $a\neq0$ |
| Axiome | Nummern + was sie erlauben | K1–K9 |
| Beispiele / Nicht-Beispiel | je eins | $\mathbb{Q}$; $\mathbb{Z}$ (kein Körper) |
| „Was ist drin?“ | Bauplan | $(K,+)$ und $(K\setminus\{0\},\cdot)$ abelsche Gruppen + Distributivität |
| Wofür? | ein Satz | Rechnen mit vier Grundrechenarten ohne Ausnahmen außer $/0$ |

## Vergleich: Gruppe, Körper, Vektorraum

| Struktur | Grundmenge | Verknüpfungen | neutral | invers | zusätzlich |
|---|---|---|---|---|---|
| **Gruppe** | $G$ | $\circ$ | $e$ | $a^{-1}$ | G1, G3, G4; abelsch mit G2 |
| **Körper** | $\mathbb{K}$ | $+,\cdot$ | $0$, $1$ | $-a$, $a^{-1}$ ($a\neq0$) | K1–K9; $0\neq1$ |
| **Vektorraum** | $V$ über $\mathbb{K}$ | $+$, Skalarmultiplikation | $\mathbf{0}$ | $-\mathbf{v}$ | V1–V8; $(V,+)$ abelsche Gruppe |
| **Ring** | $R$ | $+,\cdot$ | $0$, $1$ | $-a$; $a^{-1}$ nur für Einheiten | Assoziativität, Distributivität; kein allgemeines Inverses |

**Merke:** Der Unterschied liegt nie in der Grundmenge, sondern in dem, was **erlaubt** ist. Ein Ring hat keine allgemeinen multiplikativen Inversen; ein Körper schon. Ein Vektorraum hat zusätzlich einen Körper im Rücken.

## So füllst du einen Steckbrief

1. **Aus dem Kopf** die acht Felder hinschreiben — ohne Notiz.
2. **Gegen die Notiz prüfen** ([[Gruppe]], [[Körper]], [[Vektorraum]]).
3. **Lücken ergänzen** — und zwar in der Notiz, nicht nur hier.
4. **Ein Beispiel und ein Nicht-Beispiel** dazuschreiben; ohne beide ist die Struktur nicht verstanden.

> [!tip] Nicht-algebraische Strukturen
> Dasselbe Schema funktioniert auch für [[Graph]], [[Baum]] oder [[Zustandsautomat]]: Grundmenge (Knoten, Zustände), Operationen (Kanten, Übergänge), neutraler Zustand, Umkehrbarkeit, Axiome/Eigenschaften, Beispiele.

## Verknüpfungen

- Strukturen: [[Gruppe]] · [[Körper]] · [[Vektorraum]] · [[Ring]]
- Bauplan Körper: [[Körper#Sätze|Körper → Sätze]] (Satz 2.32)
- Methode: [[Aufgaben-Decoder]] · [[ANSATZ-BIBLIOTHEK|Ansatz-Bibliothek]]

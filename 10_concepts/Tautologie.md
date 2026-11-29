---
title: "Tautologie"
aliases: ["tautology", "allgemeingültig"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.1"
sisyphus: "ws26/Logik/Vorlesungen/A.1. Syntax & Semantik.md"
requires: ["[[Wahrheitstabelle]]"]
leads_to: ["[[Äquivalenz von Formeln]]", "[[Erfüllbarkeit]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.1

# Tautologie

**In einem Satz.** Eine Tautologie ist eine Formel, die unter jeder Belegung wahr ist.

## Lesen & Schreiben

- Liest man: „$\varphi$ ist allgemeingültig“, „$\varphi$ ist eine Tautologie“, „$\models \varphi$“
- Symbol: $\models \varphi$ (ohne linke Seite: unter jeder Belegung wahr)
- Gegenteil: **Kontradiktion** — unter jeder Belegung falsch
- Englisch: tautology, valid formula

## Definition

> [!abstract] Tautologie
> Eine Formel $\varphi$ heißt **Tautologie** oder **allgemeingültig**, wenn sie unter jeder Belegung ihrer Variablen wahr ist.
>
> Sie heißt **erfüllbar**, wenn es mindestens eine Belegung gibt, unter der sie wahr ist, und **Kontradiktion**, wenn sie unter keiner Belegung wahr ist.

## Bild

Drei Kategorien, nicht zwei:

| | unter allen Belegungen wahr | unter mindestens einer wahr | unter keiner wahr |
|---|---|---|---|
| Tautologie | ✓ | ✓ | — |
| erfüllbar, aber keine Tautologie | — | ✓ | — |
| Kontradiktion | — | — | ✓ |

Die meisten Formeln liegen in der Mitte. „Tautologie“ ist ein starker Anspruch, „erfüllbar“ ein schwacher.

## Beispiele

> [!example] Satz vom ausgeschlossenen Dritten
> $A \lor \neg A$ ist unter beiden Belegungen wahr — eine Tautologie.

> [!example] Nicht ganz offensichtlich
> $(A \to B) \lor (B \to A)$ ist eine Tautologie. In Worten: Für zwei beliebige Aussagen gilt mindestens eine der beiden Implikationen. Prüfe es mit vier Zeilen.

> [!example] Kontradiktion
> $A \land \neg A$ ist unter keiner Belegung wahr.

> [!failure] Keine Tautologie
> $A \lor B$ ist erfüllbar, aber nicht allgemeingültig: Für $A = f$, $B = f$ ist sie falsch. „Erfüllbar“ und „Tautologie“ werden ständig verwechselt.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Ist $\varphi$ allgemeingültig?“ — Wahrheitstabelle, letzte Spalte prüfen. Bei vielen Variablen: Gegenbelegung suchen statt alle Zeilen.
- **Falle:** „$\varphi$ ist wahr“ ist keine Aussage über alle Belegungen. Tautologie heißt: **jede** Belegung.
- **Falle:** $\models \varphi$ (allgemeingültig) und $\varphi \vdash \psi$ (ableitbar) sind verschiedene Ebenen: Semantik vs. Kalkül.
- **Falle:** Eine Tautologie kann nutzlos sein. $A \to A$ ist wahr und sagt nichts.

## Selbsttest

> [!question]- Ist $A \to (B \to A)$ eine Tautologie?
> Ja. Ist $A$ falsch, ist die Implikation wahr. Ist $A$ wahr, ist $B \to A$ wahr. Also in allen vier Zeilen wahr.

> [!question]- Kann eine Formel weder Tautologie noch Kontradiktion sein?
> Ja, genau dann, wenn sie erfüllbar und falsifizierbar ist — das ist der Normalfall. $A \land B$ ist ein Beispiel.

> [!question]- Wie hängen Tautologie und Erfüllbarkeit zusammen?
> $\varphi$ ist Tautologie $\iff$ $\neg\varphi$ ist nicht erfüllbar. Das ist die Brücke zur [[Resolution]].

## Verknüpfungen

- Braucht: [[Wahrheitstabelle]]
- Führt zu: [[Äquivalenz von Formeln]], [[Erfüllbarkeit]], [[Resolution]]
- In Sisyphus: `ws26/Logik/Vorlesungen/A.1. Syntax & Semantik.md`

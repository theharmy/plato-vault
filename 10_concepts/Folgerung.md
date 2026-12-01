---
title: "Folgerung"
aliases: ["logical consequence", "semantische Folgerung", "folgt aus", "entailment"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.4 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_A4_Vollstaendigkeitssatz-und-Endlichkeitssatz.pdf"
requires: ["[[Erfüllbarkeit]]", "[[Implikation]]", "[[Tautologie]]"]
leads_to: ["[[Beweisbarkeit]]", "[[Vollständigkeitssatz]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.4 (WS26/27)

# Folgerung

**In einem Satz.** Eine Formel $\varphi$ folgt aus einer Formelmenge $\Gamma$, wenn jede Belegung, die $\Gamma$ erfüllt, auch $\varphi$ erfüllt.

## Lesen & Schreiben

- Liest man: „$\varphi$ folgt aus $\Gamma$“, „$\Gamma$ zieht $\varphi$ nach sich“, „$\varphi$ ist eine Folgerung von $\Gamma$“
- Symbole: $\Gamma \models \varphi$; in den Folien heißt die Formelmenge $\Phi$, also $\Phi \models \psi$
- $\models$ ist die **semantische** Folgerungsbeziehung, kein Junktor
- Englisch: logical consequence, entailment
- Nicht verwechseln mit: [[Implikation]] — $A \Rightarrow B$ ist eine Formel, $A \models B$ eine Aussage über alle Belegungen

## Definition

> [!abstract] Folgerung
> Sei $\Gamma$ eine Menge von AL-Formeln und $\varphi$ eine AL-Formel. $\varphi$ **folgt** aus $\Gamma$, geschrieben $\Gamma \models \varphi$, wenn jede zu $\Gamma \cup \{\varphi\}$ passende Belegung, die Modell von $\Gamma$ ist, auch Modell von $\varphi$ ist.
>
> $\Gamma$ darf unendlich sein. Ist $\Gamma = \{\psi\}$, schreibt man auch $\psi \models \varphi$.

> [!info] Proposition A.4.1
> Sei $\Gamma$ eine Menge von AL-Formeln und $\varphi$ eine AL-Formel. Dann gilt:
> - (a) $\Gamma \models \varphi \iff \Gamma \cup \{\neg\varphi\}$ ist unerfüllbar.
> - (b) Ist $\Gamma$ endlich, so gilt $\Gamma \models \varphi \iff \left(\bigwedge_{\psi \in \Gamma} \psi\right) \Rightarrow \varphi$ ist allgemeingültig.

## Bild

Folgerung ist ein Test auf Gegenbeispiele. $\Gamma \models \varphi$ behauptet: Es gibt keine Situation, in der alle Formeln aus $\Gamma$ wahr sind und $\varphi$ trotzdem falsch. Ein einziges Gegenbeispiel — eine Belegung mit $\alpha \models \Gamma$ und $\alpha \not\models \varphi$ — widerlegt die Folgerung bereits. Deshalb ist die Umformulierung (a) so nützlich: Statt alle Situationen zu vergleichen, sucht man ein Modell von $\Gamma \cup \{\neg\varphi\}$.

## Beispiele

> [!example] Modus ponens
> $\{A, A \Rightarrow B\} \models B$. Jede Belegung, die $A$ und $A \Rightarrow B$ wahr macht, muss $B$ wahr machen — sonst wäre die Implikation falsch.

> [!example] Kettenregel
> $\{A \Rightarrow B, B \Rightarrow C\} \models A \Rightarrow C$. Ein Gegenbeispiel bräuchte $A = 1$ und $C = 0$; dann erzwingt die erste Implikation $B = 1$, die zweite aber $C = 1$ — Widerspruch.

> [!example] Leere Voraussetzung
> $\emptyset \models \varphi$ gilt genau dann, wenn $\varphi$ eine [[Tautologie]] ist. Die Bedingung „jede Belegung, die $\emptyset$ erfüllt“ ist für jede Belegung erfüllt, also muss $\varphi$ unter jeder Belegung wahr sein.

> [!failure] Umkehrung ist keine Folgerung
> $\{A \Rightarrow B\} \not\models B \Rightarrow A$. Für $A = 0$, $B = 1$ ist $A \Rightarrow B$ wahr, aber $B \Rightarrow A$ falsch. Die Belegung ist ein Gegenbeispiel.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Gilt $\Gamma \models \varphi$?“ — ein Gegenbeispiel suchen oder $\Gamma \cup \{\neg\varphi\}$ auf Unerfüllbarkeit prüfen.
- **Aufgabentyp:** „Zeige die Folgerung mit Resolution.“ — $\neg\varphi$ zu $\Gamma$ nehmen, in KNF bringen, $\square$ herleiten.
- **Falle:** $\models$ und $\Rightarrow$ vertauschen. $\Gamma \models \varphi$ ist eine metasprachliche Aussage, $(\bigwedge \Gamma) \Rightarrow \varphi$ eine Formel.
- **Falle:** Aus $\Gamma \models \varphi$ auf die Allgemeingültigkeit von $\varphi$ schließen. Das gilt nur für $\Gamma = \emptyset$; sonst ist $\varphi$ nur unter den Modellen von $\Gamma$ wahr.
- **Falle:** Nur eine erfüllende Belegung prüfen. Für eine Folgerung müssen **alle** Modelle von $\Gamma$ betrachtet werden; ein Modell von $\varphi$, das $\Gamma$ nicht erfüllt, ist irrelevant.
- **Falle:** Bei unendlichem $\Gamma$ die Endlichkeit von $\Gamma$ in Proposition A.4.1(b) übersehen; Teil (a) gilt dagegen auch für unendliche Mengen.

## Selbsttest

> [!question]- Warum ist $\Gamma \models \varphi$ äquivalent zur Unerfüllbarkeit von $\Gamma \cup \{\neg\varphi\}$?
> Gäbe es ein Modell von $\Gamma \cup \{\neg\varphi\}$, so erfüllte es $\Gamma$, aber nicht $\varphi$ — ein Gegenbeispiel. Umgekehrt liefert jedes Gegenbeispiel ein solches Modell.

> [!question]- Gilt $\{A \lor B\} \models A$?
> Nein. Die Belegung $A = 0$, $B = 1$ erfüllt $A \lor B$, aber nicht $A$.

> [!question]- Was bedeutet $\emptyset \models \varphi$ anschaulich?
> $\varphi$ gilt ohne Voraussetzung, ist also unter jeder Belegung wahr — eine Tautologie.

## Verknüpfungen

- Braucht: [[Erfüllbarkeit]], [[Implikation]], [[Tautologie]]
- Führt zu: [[Beweisbarkeit]], [[Vollständigkeitssatz]], [[Endlichkeitssatz]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_A4_Vollstaendigkeitssatz-und-Endlichkeitssatz.pdf`

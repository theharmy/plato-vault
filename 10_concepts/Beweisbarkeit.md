---
title: "Beweisbarkeit"
aliases: ["provability", "beweisbar", "syntaktisches Beweisen", "Ableitbarkeit"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.4 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_A4_Vollstaendigkeitssatz-und-Endlichkeitssatz.pdf"
requires: ["[[Resolution]]", "[[Folgerung]]"]
leads_to: ["[[Vollständigkeitssatz]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.4 (WS26/27)

# Beweisbarkeit

**In einem Satz.** Eine Formel ist beweisbar, wenn sie sich mit den Regeln eines Kalküls aus den Axiomen herleiten lässt.

## Lesen & Schreiben

- Liest man: „$\varphi$ ist aus $\Gamma$ beweisbar“, „$\Gamma$ leitet $\varphi$ ab“, „es gibt einen Beweis für $\varphi$ aus $\Gamma$“
- Symbole: $\Gamma \vdash \varphi$; der senkrechte Strich trennt Voraussetzungen und Behauptung
- $\vdash$ ist **syntaktisch**: Es wird nur mit Zeichen und Regeln gearbeitet, nicht mit Belegungen
- Englisch: provability, derivability, syntactic entailment
- Nicht verwechseln mit: [[Folgerung]] — $\models$ fragt nach allen Belegungen, $\vdash$ nach einer Ableitung

## Definition

> [!abstract] Kalkül und Beweisbarkeit
> Ein **Kalkül** ist eine Menge syntaktischer Regeln, mit denen sich aus gegebenen Aussagen neue Aussagen herleiten lassen. $\Gamma \vdash \varphi$ bedeutet: $\varphi$ lässt sich aus $\Gamma$ mit den Regeln des Kalküls **beweisen**.
>
> Für den [[Resolution|Resolutionskalkül]] ist dies konkret:
> $$\Gamma \vdash \varphi \iff \square \in \mathrm{Res}^\infty\!\left(K(\Gamma \cup \{\neg\varphi\})\right),$$
> wobei $K(\cdot)$ die Klauselmenge der in KNF gebrachten Formeln bezeichnet.

> [!info] Korrektheit und Vollständigkeit
> Ein Beweissystem heißt **korrekt**, wenn $\Gamma \vdash \varphi \Rightarrow \Gamma \models \varphi$ gilt, und **vollständig**, wenn $\Gamma \models \varphi \Rightarrow \Gamma \vdash \varphi$ gilt. Korrektheit ist die Mindestanforderung: Ein korrektes System beweist nichts Falsches. Der Resolutionskalkül ist korrekt und, für endliche $\Gamma$, auch vollständig (Satz A.4.2).

## Bild

Beweisbarkeit ist Handwerk, Folgerung ist Wahrheit. $\Gamma \models \varphi$ sagt, dass $\varphi$ in jeder Situation gilt, in der $\Gamma$ gilt; $\Gamma \vdash \varphi$ sagt, dass man $\varphi$ mit endlich vielen Regelanwendungen aus $\Gamma$ erzeugen kann. Der Vollständigkeitssatz ist die Brücke: Für die Aussagenlogik fällt beides zusammen. Ein Beweis ist damit ein endliches Zertifikat für eine semantische Aussage.

## Beispiele

> [!example] Kettenregel
> $\{A \Rightarrow B, B \Rightarrow C\} \vdash A \Rightarrow C$. Die Klauselmenge von $\Gamma \cup \{\neg(A \Rightarrow C)\}$ ist
> $$\{\{\neg A, B\}, \{\neg B, C\}, \{A\}, \{\neg C\}\}.$$
> Resolution über $A$ liefert $\{B\}$, über $B$ dann $\{C\}$, über $C$ schließlich $\square$.

> [!example] Konjunktion
> $A \land B \vdash A$. Die Klauselmenge von $\{A \land B, \neg A\}$ ist $\{\{A\}, \{B\}, \{\neg A\}\}$; ein Schritt über $A$ ergibt $\square$.

> [!example] Tautologie ohne Voraussetzung
> $\emptyset \vdash A \lor \neg A$. Die Negation $A \land \neg A$ hat die Klauselmenge $\{\{A\}, \{\neg A\}\}$; ein Resolutionsschritt liefert $\square$. Allgemeingültige Formeln sind also ohne Voraussetzungen beweisbar.

> [!failure] Erfüllbar ist nicht beweisbar
> $A$ ist erfüllbar, aber $\emptyset \nvdash A$: $A$ ist keine Tautologie, also gibt es kein Modell von $\neg A$ zu widerlegen. Beweisbarkeit ohne Voraussetzungen verlangt Allgemeingültigkeit, nicht bloße Erfüllbarkeit.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige $\Gamma \vdash \varphi$ per Resolution.“ — $\Gamma \cup \{\neg\varphi\}$ in KNF bringen, Klauselmenge bilden, bis $\square$ resolvieren.
- **Aufgabentyp:** „Ist der Kalkül korrekt/vollständig?“ — die Richtung der Implikation prüfen; korrekt ist $\vdash \Rightarrow \models$, vollständig $\models \Rightarrow \vdash$.
- **Falle:** $\vdash$ und $\models$ vertauschen. Ein Beweis ist syntaktisch; die semantische Begründung liefert erst die Korrektheit.
- **Falle:** Aus $\Gamma \nvdash \varphi$ schließen, $\varphi$ sei falsch. Unbeweisbarkeit heißt nur, dass die Folgerung nicht gilt — $\varphi$ kann in einzelnen Modellen trotzdem wahr sein.
- **Falle:** Die Negation der Behauptung vergessen. Ohne $\neg\varphi$ in der Klauselmenge entsteht kein Widerspruchsbeweis.
- **Falle:** „beweisbar“ mit „effizient beweisbar“ verwechseln. Der Resolutionskalkül ist vollständig, aber im schlechtesten Fall exponentiell.

## Selbsttest

> [!question]- Was bedeutet $\Gamma \vdash \varphi$ im Resolutionskalkül konkret?
> Die Klauselmenge von $\Gamma \cup \{\neg\varphi\}$ lässt sich durch Resolutionsschritte bis zur leeren Klausel $\square$ erweitern.

> [!question]- Warum ist Korrektheit die Mindestanforderung an einen Kalkül?
> Ein inkorrekter Kalkül könnte Formeln beweisen, die nicht folgen. Dann wäre $\Gamma \vdash \varphi$ kein Zertifikat für $\Gamma \models \varphi$ und damit nutzlos.

> [!question]- Gilt $A \vdash A \lor B$?
> Ja. $\{A, \neg(A \lor B)\}$ ergibt die Klauseln $\{\{A\}, \{\neg A\}, \{\neg B\}\}$; Resolution über $A$ liefert $\square$. Semantisch ist die Folgerung ohnehin klar.

## Verknüpfungen

- Braucht: [[Resolution]], [[Folgerung]]
- Führt zu: [[Vollständigkeitssatz]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_A4_Vollstaendigkeitssatz-und-Endlichkeitssatz.pdf`

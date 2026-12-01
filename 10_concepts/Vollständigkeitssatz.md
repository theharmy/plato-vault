---
title: "Vollständigkeitssatz"
aliases: ["completeness theorem", "Vollständigkeit", "completeness"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.4 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_A4_Vollstaendigkeitssatz-und-Endlichkeitssatz.pdf"
requires: ["[[Beweisbarkeit]]", "[[Folgerung]]"]
leads_to: ["[[Endlichkeitssatz]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.4 (WS26/27)

# Vollständigkeitssatz

**In einem Satz.** Der Vollständigkeitssatz besagt, dass jede allgemeingültige Formel auch beweisbar ist.

## Lesen & Schreiben

- Liest man: „semantisches Folgern und syntaktisches Beweisen fallen zusammen“, „$\models$ und $\vdash$ sind äquivalent“
- Symbole: $\Gamma \models \varphi \iff \Gamma \vdash \varphi$
- „vollständig“ bezieht sich auf den **Kalkül**, nicht auf die Formelmenge
- Englisch: completeness theorem
- Nicht verwechseln mit: [[Beweisbarkeit]] — der Satz ist die Brücke zwischen Beweisbarkeit und [[Folgerung]], nicht die Definition eines der beiden Begriffe

## Definition

> [!abstract] Vollständigkeitssatz (endliche Version, A.4.2)
> Sei $\Gamma$ eine endliche Menge aussagenlogischer Formeln und $\varphi$ eine aussagenlogische Formel. Dann sind äquivalent:
> - $\Gamma \models \varphi$
> - $\Gamma \vdash \varphi$
>
> Für abzählbar unendliche $\Gamma$ gilt der Satz ebenfalls (A.4.5). Der Fall $\Gamma = \emptyset$ besagt: $\varphi$ ist genau dann allgemeingültig, wenn $\varphi$ beweisbar ist.

> [!info] Beweisidee
> Für endliches $\Gamma = \{\psi_1, \dots, \psi_n\}$ setzt man $\psi = \psi_1 \land \dots \land \psi_n$. Dann gilt:
> $$\Gamma \models \varphi \iff \Gamma \cup \{\neg\varphi\} \text{ unerfüllbar} \iff \psi \land \neg\varphi \text{ unerfüllbar} \iff \square \in \mathrm{Res}^\infty(K(\psi \land \neg\varphi)) \iff \Gamma \vdash \varphi.$$
> Die mittlere Äquivalenz ist der Resolutionssatz (A.3.3), die letzte die Definition der Beweisbarkeit. Für unendliches $\Gamma$ liefert der [[Endlichkeitssatz]] eine endliche unerfüllbare Teilmenge.

## Bild

Der Satz schließt die Lücke zwischen „wahr in allen Situationen“ und „mit Regeln herleitbar“. Semantik beantwortet die Frage mit Belegungen, Syntax mit Zeichen; der Vollständigkeitssatz sagt, dass beide Antworten für die Aussagenlogik übereinstimmen. Damit ist ein Resolutionsbeweis ein vollwertiger Ersatz für eine Fallunterscheidung über alle Belegungen — nur eben ein endlicher.

## Beispiele

> [!example] Tautologie
> $A \lor \neg A$ ist allgemeingültig, also nach dem Satz beweisbar: $\emptyset \vdash A \lor \neg A$. Der Beweis ist die Resolution von $\{A\}$ und $\{\neg A\}$ zu $\square$.

> [!example] Folgerung wird Beweis
> Aus $\{A \Rightarrow B, B \Rightarrow C\} \models A \Rightarrow C$ folgt $\{A \Rightarrow B, B \Rightarrow C\} \vdash A \Rightarrow C$. Die semantische Überlegung und der Resolutionsbeweis sind nach dem Satz gleichwertig.

> [!example] Äquivalenz
> $A \Rightarrow B$ und $\neg B \Rightarrow \neg A$ sind äquivalent. Also sind beide Implikationen wechselseitig beweisbar; der Vollständigkeitssatz erlaubt es, die semantische Äquivalenz in zwei Resolutionsbeweise zu übersetzen.

> [!failure] Erfüllbar statt allgemeingültig
> $A \land B$ ist erfüllbar, aber nicht allgemeingültig. Der Vollständigkeitssatz liefert deshalb **keinen** Beweis für $A \land B$ ohne Voraussetzungen. Wer „vollständig“ als „jede erfüllbare Formel ist beweisbar“ liest, verwechselt Erfüllbarkeit mit Allgemeingültigkeit.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige $\Gamma \models \varphi$ mit dem Vollständigkeitssatz.“ — einen Resolutionsbeweis für $\Gamma \cup \{\neg\varphi\}$ führen und daraus auf die semantische Folgerung schließen.
- **Aufgabentyp:** „Ist der Kalkül vollständig?“ — die Richtung $\models \Rightarrow \vdash$ prüfen, nicht $\vdash \Rightarrow \models$ (das ist Korrektheit).
- **Falle:** Korrektheit und Vollständigkeit vertauschen. Korrektheit: Was beweisbar ist, folgt. Vollständigkeit: Was folgt, ist beweisbar.
- **Falle:** Den Zusatz „endlich“ bzw. „abzählbar“ übersehen. Die endliche Version A.4.2 setzt endliches $\Gamma$ voraus; die Erweiterung auf unendliche Mengen leistet der Endlichkeitssatz.
- **Falle:** Aus der Vollständigkeit auf einen effizienten Beweiser schließen. Der Satz garantiert die Existenz eines Beweises, nicht eine kurze Laufzeit; Resolution kann exponentiell viele Schritte brauchen.
- **Falle:** $\Gamma \models \varphi$ mit der Allgemeingültigkeit von $\varphi$ gleichsetzen. Nur für $\Gamma = \emptyset$ ist beides dasselbe.

## Selbsttest

> [!question]- Warum ist der Vollständigkeitssatz für $\Gamma = \emptyset$ genau die Aussage des Glossars?
> Ohne Voraussetzungen bedeutet $\models \varphi$ die Allgemeingültigkeit von $\varphi$, und $\vdash \varphi$ die Beweisbarkeit. Die Äquivalenz beider Aussagen ist die Behauptung.

> [!question]- Welche Rolle spielt der Resolutionssatz im Beweis?
> Er liefert die entscheidende Äquivalenz: $\psi \land \neg\varphi$ ist genau dann unerfüllbar, wenn $\square$ aus der Klauselmenge herleitbar ist. Damit wird aus der semantischen Unerfüllbarkeit ein syntaktischer Beweis.

> [!question]- Gilt der Vollständigkeitssatz auch für unendliche $\Gamma$?
> Ja, für abzählbare Variablenmengen (Satz A.4.5). Der Beweis benutzt den Endlichkeitssatz, um auf eine endliche unerfüllbare Teilmenge überzugehen. Für beliebige unendliche Mengen gilt er unter Annahme des Auswahlaxioms.

## Verknüpfungen

- Braucht: [[Beweisbarkeit]], [[Folgerung]], [[Resolution]]
- Führt zu: [[Endlichkeitssatz]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_A4_Vollstaendigkeitssatz-und-Endlichkeitssatz.pdf`

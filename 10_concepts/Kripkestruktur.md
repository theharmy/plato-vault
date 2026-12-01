---
title: "Kripkestruktur"
aliases: ["Kripke structure", "Kripke-Struktur", "Kripkemodell"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. B.1 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_B1_Grundlagen-der-Modallogik.pdf"
requires: ["[[Graph]]", "[[Modallogik]]"]
leads_to: ["[[Modaloperator]]", "[[Modallogisches Tableau]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. B.1 (WS26/27)

# Kripkestruktur

**In einem Satz.** Eine Kripkestruktur ist ein gerichteter Graph mit einer Bewertung der Knoten durch Aussagenvariablen.

## Lesen & Schreiben

- Liest man: „$\mathcal{K}$ ist eine Kripkestruktur“, „$w$ ist eine Welt in $\mathcal{K}$“, „$(w,w')\in R$“
- Symbole: $\mathcal{K}=(W,R,v)$, $W$ Welten, $R$ Übergangsrelation, $v$ Bewertung
- Synonyme: Kripkemodell, mögliche-Welten-Struktur · englisch: Kripke structure
- Nicht verwechseln mit: [[Graph]] — eine Kripkestruktur ist ein Graph **plus** Bewertung; der Graph allein heißt Rahmen.

## Definition

> [!abstract] Kripkestruktur
> Eine Kripkestruktur $\mathcal{K}=(W,R,v)$ besteht aus
> - einer Menge $W$ von Welten,
> - einer zweistelligen Übergangsrelation $R\subseteq W\times W$,
> - einer Bewertung $v\colon W\to\mathcal{P}(AV)$, die jeder Welt $w$ die Menge $v(w)$ der in $w$ wahren Aussagenvariablen zuordnet; $v(w)$ ist endlich.
>
> Gilt $(w,w')\in R$, so heißt $w'$ ein **Nachfolger** von $w$. Die Relation $R$ darf leer sein, muss aber nicht reflexiv, transitiv oder serial sein. Ein **Rahmen** ist ein Paar $(W,R)$ ohne Bewertung.

> [!info] Varianten
> Die Vorlesung notiert $\mathcal{K}=(V,E,P)$ und schreibt $P(s)$ für die Menge der in $s$ wahren Variablen. Das ist dieselbe Struktur mit anderen Buchstaben. In dieser Notiz steht $W$ für die Weltmenge, $R$ für die Relation und $v$ für die Bewertung.

## Bild

Welten sind die möglichen Zustände eines Systems, Kanten sind Übergänge oder — bei epistemischer Lesart — die von einem Akteur für möglich gehaltenen Zustände. Die Bewertung klebt an jeder Welt ein Etikett: welche Aussagenvariablen dort gelten. Die Form einer Kripkestruktur ist damit ein gerichteter Graph mit beschrifteten Knoten; die Beschriftung der Kanten ist in der Modallogik zunächst nicht vorgesehen.

## Beispiele

> [!example] Muddy Children
> Im Modell $K_1$ gibt es acht Welten, die den möglichen Kombinationen von schmutzigen Gesichtern entsprechen. Welt 1 trägt das Etikett $\{A,B,C\}$, Welt 2 das Etikett $\{A,B\}$ und so weiter. Eine Kante von Welt 1 nach Welt 4 bedeutet: Alfred hält in Welt 1 auch Welt 4 für möglich. Die Kante ist mit $A$ beschriftet, weil sie Alfreds Möglichkeitsrelation darstellt.

> [!example] Murmelspiel
> Im Murmelspiel $K_M$ repräsentiert Welt 1 die Grundstellung, in der beide Schalter nach links zeigen. Die Kanten sind die möglichen Einwürfe; nach einem Einwurf ändert sich die Schalterstellung, also die Bewertung der neuen Welt. Hier ist die Kante keine epistemische Relation, sondern ein echter Systemübergang.

> [!failure] Ein Rahmen ist noch keine Kripkestruktur
> Das Paar $(\{1,2\},\{(1,2)\})$ ist ein gerichteter Graph, aber ohne Bewertung $v$ keine Kripkestruktur. Erst $v(1)=\{A\}$, $v(2)=\varnothing$ macht daraus ein Modell, in dem modallogische Formeln ausgewertet werden können.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Zu einer Beschreibung eine Kripkestruktur zeichnen — Welten für Situationen, Kanten für Übergänge oder Möglichkeitsbeziehungen, Etiketten für geltende Variablen.
- **Falle:** Die Knoten sind keine Aussagenvariablen. Die Variablen stehen in den Etiketten $v(w)$; mehrere Welten können dasselbe Etikett tragen.
- **Falle:** $R$ ist nicht automatisch reflexiv. Eine Welt muss keinen Nachfolger haben; $\Box\varphi$ ist dort leer wahr.
- **Falle:** Bei epistemischen Beispielen ist die Kante gerichtet und oft nicht symmetrisch. Wenn du Richtung und Beschriftung vertauschst, änderst du das Modell.

## Selbsttest

> [!question]- Was ist der Unterschied zwischen einem Rahmen und einer Kripkestruktur?
> Ein Rahmen $(W,R)$ legt nur Welten und Übergänge fest. Eine Kripkestruktur ergänzt die Bewertung $v$, die jeder Welt ihre wahren Variablen zuordnet.

> [!question]- Darf eine Kripkestruktur eine Welt ohne Nachfolger haben?
> Ja. Die Definition verlangt keine Serialität. Für die Semantik ist eine solche Welt zulässig; $\Box\varphi$ gilt dort für jedes $\varphi$.

> [!question]- Warum reicht ein ungerichteter Graph nicht als Modell?
> Weil die Semantik von der Richtung der Kanten abhängt: $\Box\varphi$ spricht über die Nachfolger, nicht über alle Nachbarn. Eine ungerichtete Kante müsste erst als gerichtete Relation festgelegt werden.

## Verknüpfungen

- Braucht: [[Graph]], [[Modallogik]]
- Führt zu: [[Modaloperator]], [[Modallogisches Tableau]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_B1_Grundlagen-der-Modallogik.pdf`

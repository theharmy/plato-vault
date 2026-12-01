---
title: "Korrektheit des Tableaukalküls"
aliases: ["soundness of the tableau calculus", "Korrektheit", "Soundness"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. B.2 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_B2_Erfuellbarkeit-modallogischer-Formeln.pdf"
requires: ["[[Modallogisches Tableau]]", "[[Tableaukalkül]]"]
leads_to: ["[[Einfaches Modell]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. B.2 (WS26/27)

# Korrektheit des Tableaukalküls

**In einem Satz.** Korrektheit heißt: Was der Tableaukalkül als unerfüllbar ausweist, ist tatsächlich unerfüllbar.

## Lesen & Schreiben

- Liest man: „Der Kalkül ist korrekt“, „Der Kalkül ist vollständig“, „Das Tableau ist geschlossen“
- Symbole: geschlossenes Tableau $\Rightarrow$ unerfüllbar; offenes Blatt $\Rightarrow$ Modell
- Synonyme: Soundness, Korrektheit · englisch: soundness
- Nicht verwechseln mit: [[Vollständigkeitssatz]] — Vollständigkeit ist die Umkehrung: Jede unerfüllbare Formel wird auch tatsächlich geschlossen.

## Definition

> [!abstract] Korrektheit des Tableaukalküls
> Der Tableaukalkül heißt **korrekt**, wenn gilt:
> 1. Für jedes offene Blatt eines saturierten Tableaus induzieren die Literale und Kanten seines Pfades ein Modell der Wurzelformel.
> 2. Ist $\varphi$ unerfüllbar, so ist jedes saturierte Tableau zu $\varphi$ geschlossen.
>
> Die zweite Aussage ist die Kontraposition der ersten: Gäbe es ein offenes Blatt, gäbe es ein Modell, im Widerspruch zur Unerfüllbarkeit.
>
> **Vollständigkeit** ist die Umkehrung: Ist $\varphi$ erfüllbar, so ist jedes saturierte Tableau zu $\varphi$ offen. Zusammen mit der **Terminierung** ergibt sich ein Entscheidungsverfahren für die Erfüllbarkeit.

> [!info] Varianten
> Die Vorlesung beweist die Korrektheit ausführlich für den aussagenlogischen Kalkül (Satz B.2.1) und überträgt das Argument auf den modallogischen Fall (Satz B.2.2). Der modallogische Beweis ist analog; zusätzlich müssen die Weltnamen und Kanten konsistent gelesen werden.

## Bild

Korrektheit ist die Sicherheitsrichtung: Der Kalkül behauptet nie fälschlich „unerfüllbar“. Wenn alle Zweige geschlossen sind, gibt es keinen offenen Pfad und damit kein Modell. Vollständigkeit ist die Findungsrichtung: Der Kalkül übersieht keine unerfüllbare Formel. Beide Richtungen zusammen sagen, dass „geschlossen“ und „unerfüllbar“ dieselbe Menge beschreiben.

## Beispiele

> [!example] Offenes Blatt liefert ein Modell
> Für $\varphi=B\land\Diamond\Diamond A$ bleibt der Pfad $s_1,B$, $s_1,\Diamond\Diamond A$, $(s_1,s_2)\in R$, $s_2,\Diamond A$, $(s_2,s_3)\in R$, $s_3,A$ offen. Die induzierte Struktur hat $v(s_1)=\{B\}$, $v(s_2)=\varnothing$, $v(s_3)=\{A\}$ und erfüllt $\varphi$ in $s_1$. Das ist die Richtung „offen $\Rightarrow$ erfüllbar“.

> [!example] Geschlossenes Tableau für eine Folgerung
> Um $\Box(\neg A\lor B)\land\Diamond A\land\Box\neg B$ zu testen, erzeugt $\Diamond A$ eine Welt $s_2$ mit $A$; $\Box\neg B$ verlangt dort $\neg B$, $\Box(\neg A\lor B)$ verlangt $\neg A\lor B$. Die Verzweigung führt zu $s_2,\neg A$ oder $s_2,B$; beide Zweige widersprechen $s_2,A$ bzw. $s_2,\neg B$. Also ist die Formel unerfüllbar.

> [!failure] Korrektheit ist nicht Vollständigkeit
> Ein korrekter Kalkül könnte trotzdem viele unerfüllbare Formeln offen lassen; er würde dann nichts Falsches beweisen, aber auch nicht alles finden. Die Aussage „jedes geschlossene Tableau zeugt von Unerfüllbarkeit“ ist daher schwächer als „jede unerfüllbare Formel hat ein geschlossenes Tableau“.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Korrektheit eines Tableaus begründen — aus einem offenen Pfad ein Modell konstruieren oder aus der Unerfüllbarkeit auf Geschlossenheit schließen.
- **Falle:** Korrektheit und Vollständigkeit werden vertauscht. Korrektheit: geschlossen $\Rightarrow$ unerfüllbar. Vollständigkeit: unerfüllbar $\Rightarrow$ geschlossen.
- **Falle:** Ein offenes Blatt beweist nur Erfüllbarkeit, nicht Allgemeingültigkeit. Für Allgemeingültigkeit wird die Negation getestet.
- **Falle:** Die Induktion läuft über den Pfad, nicht über das gesamte Tableau. Ein Widerspruch in einem anderen Zweig sagt nichts über diesen Pfad.

## Selbsttest

> [!question]- Warum folgt die Korrektheit aus der Existenz eines Modells für jedes offene Blatt?
> Wäre $\varphi$ unerfüllbar und das Tableau hätte ein offenes Blatt, so gäbe es nach der Modellkonstruktion eine Struktur, die $\varphi$ erfüllt. Das widerspricht der Unerfüllbarkeit. Also muss jedes saturierte Tableau geschlossen sein.

> [!question]- Was müsste man zusätzlich zeigen, damit der Kalkül ein Entscheidungsverfahren ist?
> Terminierung und Vollständigkeit. Die Terminierung liefert nach endlich vielen Schritten ein saturiertes Tableau; die Vollständigkeit garantiert, dass ein offenes Blatt genau im erfüllbaren Fall entsteht.

> [!question]- Ist ein geschlossenes Tableau ein Beweis für die Allgemeingültigkeit von $\varphi$?
> Nicht direkt. Geschlossenheit zeigt die Unerfüllbarkeit der Wurzelformel. Für die Allgemeingültigkeit von $\varphi$ baut man das Tableau für $\neg\varphi$; ist es geschlossen, ist $\neg\varphi$ unerfüllbar, also $\varphi$ allgemeingültig.

## Verknüpfungen

- Braucht: [[Modallogisches Tableau]], [[Tableaukalkül]]
- Führt zu: [[Einfaches Modell]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_B2_Erfuellbarkeit-modallogischer-Formeln.pdf`

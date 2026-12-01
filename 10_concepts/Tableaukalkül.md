---
title: "Tableaukalkül"
aliases: ["tableau calculus", "Tableau", "Tableauverfahren"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. B.2 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_B2_Erfuellbarkeit-modallogischer-Formeln.pdf"
requires: ["[[Erfüllbarkeit]]", "[[Normalform]]"]
leads_to: ["[[Modallogisches Tableau]]", "[[Korrektheit des Tableaukalküls]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. B.2 (WS26/27)

# Tableaukalkül

**In einem Satz.** Ein Tableaukalkül ist ein Beweisverfahren, das eine Formel durch systematisches Zerlegen in Zweige auf Unerfüllbarkeit prüft.

## Lesen & Schreiben

- Liest man: „Das Tableau ist offen“, „Das Tableau ist geschlossen“, „Das Tableau ist saturiert“
- Symbole: $\varphi\lor\psi$ verzweigt, $\varphi\land\psi$ verlängert den Pfad, $X$ und $\neg X$ schließen
- Synonyme: Tableauverfahren, analytisches Tableau · englisch: tableau calculus
- Nicht verwechseln mit: [[Resolution]] — beide testen Unerfüllbarkeit, aber der Tableaukalkül zerlegt die Formel in einen Baum statt in Klauseln.

## Definition

> [!abstract] Tableaukalkül — aussagenlogische Fassung
> Ein Tableau für eine aussagenlogische Formel $\varphi$ in Negationsnormalform ist ein Baum, dessen Knoten mit Formeln beschriftet sind. Die Wurzel trägt $\varphi$. Solange ein unmarkierter Knoten mit einer Nicht-Literal-Formel existiert, wird eine der Regeln angewandt:
> - **$\lor$-Regel:** Ein Knoten mit $\varphi_1\lor\varphi_2$ wird markiert; an jedes Blatt des Teilbaums werden zwei Kinder mit $\varphi_1$ bzw. $\varphi_2$ angehängt.
> - **$\land$-Regel:** Ein Knoten mit $\varphi_1\land\varphi_2$ wird markiert; an jedes Blatt wird $\varphi_1$ und darunter $\varphi_2$ angehängt.
>
> Ein Tableau ist **saturiert**, wenn alle Nicht-Literal-Knoten markiert sind. Ein Blatt ist **geschlossen**, wenn auf dem Pfad zur Wurzel eine Variable $X$ und ihre Negation $\neg X$ vorkommen; sonst ist es **offen**. Das Tableau ist offen, wenn es ein offenes Blatt hat.
>
> Für eine Formel $\varphi$ in NNF gilt: $\varphi$ ist genau dann erfüllbar, wenn $\varphi$ ein offenes saturiertes Tableau hat.

> [!info] Varianten
> Die Vorlesung formuliert den Kalkül zunächst für die Aussagenlogik und erweitert ihn in B.2 auf die Modallogik. Die Erweiterung steht in [[Modallogisches Tableau]]; die Grundidee — Zweige als Fallunterscheidungen, geschlossene Zweige als Widersprüche — bleibt gleich.

## Bild

Der Kalkül ist ein Beweis durch Widerspruch in Baumform. Jede Verzweigung ist eine Fallunterscheidung: Damit $\varphi_1\lor\varphi_2$ gilt, muss einer der beiden Fälle gelten. Eine Konjunktion wird dagegen als Kette abgearbeitet, weil beide Teile gleichzeitig gelten müssen. Ein Zweig, der $X$ und $\neg X$ enthält, ist unmöglich; bleibt ein Zweig ohne Widerspruch übrig, liefert er eine erfüllende Belegung.

## Beispiele

> [!example] Geschlossenes Tableau
> Für $\varphi=A\land\neg A$ wird die Wurzel nach der $\land$-Regel zu $A$ und $\neg A$ verlängert. Auf dem einzigen Pfad stehen $A$ und $\neg A$; das Blatt ist geschlossen, das ganze Tableau ebenfalls. Also ist $A\land\neg A$ unerfüllbar.

> [!example] Offenes Tableau mit zwei Zweigen
> Für $\varphi=(A\land B)\lor(\neg A\land C)$ verzweigt die $\lor$-Regel. Der linke Zweig enthält $A,B$, der rechte $\neg A,C$. Beide sind offen; aus dem linken Zweig liest man die Belegung $A=1$, $B=1$ ab, aus dem rechten $A=0$, $C=1$. Die Formel ist erfüllbar.

> [!failure] Ein geschlossener Zweig schließt nicht das ganze Tableau
> Wenn ein Zweig $X$ und $\neg X$ enthält, ist nur dieser Zweig unmöglich. Das Tableau ist erst geschlossen, wenn **alle** Blätter geschlossen sind. Ein offener Zweig daneben liefert weiterhin eine erfüllende Belegung.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Erfüllbarkeit testen — Formel in NNF bringen, Tableau vollständig aufbauen, offene und geschlossene Blätter unterscheiden.
- **Falle:** Ein Blatt ist geschlossen, wenn $X$ und $\neg X$ auf demselben Pfad liegen. Ein Widerspruch in zwei verschiedenen Zweigen zählt nicht.
- **Falle:** Das Tableau muss saturiert sein. Wer vorzeitig aufhört, weil ein Zweig offen aussieht, hat die Formel nicht vollständig zerlegt.
- **Falle:** Aus einem offenen Tableau gewinnt man eine Belegung, nicht automatisch eine Allgemeingültigkeit. Der Kalkül testet Erfüllbarkeit; für Allgemeingültigkeit testet man die Negation.

## Selbsttest

> [!question]- Warum verzweigt die $\lor$-Regel, die $\land$-Regel aber nicht?
> Bei $\varphi_1\lor\varphi_2$ genügt einer der beiden Fälle, also braucht man zwei Zweige. Bei $\varphi_1\land\varphi_2$ müssen beide gelten, also werden beide Formeln hintereinander auf denselben Pfad geschrieben.

> [!question]- Was bedeutet ein offenes saturiertes Tableau für $\varphi$?
> Es bedeutet, dass $\varphi$ erfüllbar ist. Die Literale eines offenen Pfades legen eine Belegung fest, die $\varphi$ wahr macht.

> [!question]- Testet der Tableaukalkül direkt Allgemeingültigkeit?
> Nein, er testet Erfüllbarkeit. $\varphi$ ist allgemeingültig genau dann, wenn $\neg\varphi$ unerfüllbar ist; also baut man das Tableau für $\neg\varphi$ und prüft, ob es geschlossen ist.

## Verknüpfungen

- Braucht: [[Erfüllbarkeit]], [[Normalform]]
- Führt zu: [[Modallogisches Tableau]], [[Korrektheit des Tableaukalküls]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_B2_Erfuellbarkeit-modallogischer-Formeln.pdf`

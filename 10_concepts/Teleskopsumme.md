---
title: "Teleskopsumme"
aliases: ["telescoping sum", "Teleskopreihe"]
tags: [math/discrete]
status: draft
source: "MafI1 / DAP1"
sisyphus: ""
requires: ["[[Summenzeichen]]", "[[Indexshift]]"]
leads_to: ["[[Vollständige Induktion]]", "[[Doppelsumme]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 / DAP1

# Teleskopsumme

**In einem Satz.** Eine Teleskopsumme ist eine Summe, in der sich aufeinanderfolgende Terme gegenseitig aufheben.

## Lesen & Schreiben

- Liest man: „die Summe kollabiert“, „alles kürzt sich weg bis auf die Ränder“
- Form: Summand als **Differenz** zweier aufeinanderfolgender Glieder schreiben: $a_i = b_{i+1} - b_i$
- Symbole: $b_i$ Stammfunktion im diskreten Sinn, $b_{n+1}$ und $b_m$ sind die überlebenden Ränder
- Englisch: telescoping sum
- Nicht verwechseln mit: [[Indexshift]] — der Shift ist das Werkzeug, das die Form herstellt

## Definition

> [!abstract] Teleskopsumme
> Sei $(b_i)$ eine Folge. Dann gilt
> $$\sum_{i=m}^{n} (b_{i+1} - b_i) = b_{n+1} - b_m.$$
> Alle Zwischenglieder $b_{m+1}, \dots, b_n$ treten einmal positiv und einmal negativ auf und heben sich auf.
>
> Bestandteile:
> - $b_{i+1}$: positives Glied
> - $b_i$: negatives Glied des Vorgängers
> - Übrig bleiben nur $b_{n+1}$ (letztes positives Glied) und $-b_m$ (erstes negatives Glied)

Die umgekehrte Richtung ist genauso nützlich: Lässt sich ein Summand als $b_i - b_{i+1}$ schreiben, kollabiert die Summe zu $b_m - b_{n+1}$.

## Bild

Ein zusammenschiebbares Fernrohr: Jedes Segment schiebt sich in das nächste, am Ende bleibt nur das Rohr an beiden Enden. In der Summe ist jedes Zwischenglied ein Segment, das zweimal mit entgegengesetztem Vorzeichen vorkommt.

## Beispiele

> [!example] Einfache Differenz
> $$\sum_{i=1}^{n} \bigl(i^2 - (i-1)^2\bigr) = n^2 - 0^2 = n^2.$$
> Der Summand ist bereits eine Differenz mit $b_i = (i-1)^2$. Alle Zwischenterme heben sich auf.

> [!example] Partialbruchzerlegung
> Wegen $\frac{1}{i(i+1)} = \frac{1}{i} - \frac{1}{i+1}$ gilt
> $$\sum_{i=1}^{n} \frac{1}{i(i+1)} = 1 - \frac{1}{n+1} = \frac{n}{n+1}.$$
> Hier ist $b_i = \frac{1}{i}$, und die Summe läuft von $b_1$ bis $b_{n+1}$.

> [!example] Geometrische Summe
> $$(q-1)\sum_{i=0}^{n} q^i = \sum_{i=0}^{n} \bigl(q^{i+1} - q^i\bigr) = q^{n+1} - 1.$$
> Das ist die Teleskopform der geometrischen Summe; der Faktor $q-1$ wird vorher herausgezogen.

> [!failure] Keine Teleskopsumme
> $\sum_{i=1}^{n} \frac{1}{i}$ kollabiert nicht. Die Summanden sind keine Differenzen aufeinanderfolgender Glieder, und es gibt keine geschlossene Formel mit elementaren Funktionen. Wer hier „alles kürzt sich weg“ behauptet, hat die Struktur nicht geprüft.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Summen der Form $\sum \frac{1}{i(i+1)}$ oder $\sum \bigl(\sqrt{i+1}-\sqrt{i}\bigr)$ ausrechnen; Induktionsbeweise verkürzen, indem die Summe vorher kollabiert wird.
- **Falle:** Die Differenzrichtung vertauschen. Bei $b_i - b_{i+1}$ überlebt $b_m - b_{n+1}$, bei $b_{i+1} - b_i$ überlebt $b_{n+1} - b_m$.
- **Falle:** Nur *einen* Teil kürzen. Die Teleskopform verlangt, dass **jedes** Zwischenglied zweimal mit entgegengesetztem Vorzeichen auftritt; sonst bleibt ein Rest.
- **Falle:** Die Grenzen nicht mitzählen. Das letzte positive Glied ist $b_{n+1}$, nicht $b_n$.
- **Falle:** Den Summanden gewaltsam als Differenz schreiben, obwohl er es nicht ist. Erst prüfen, dann umformen.

## Selbsttest

> [!question]- Was bleibt von $\sum_{i=3}^{7} (b_{i+1}-b_i)$ übrig?
> $b_8 - b_3$. Die Summe beginnt bei $i=3$ mit $-b_3$ und endet bei $i=7$ mit $+b_8$.

> [!question]- Warum funktioniert $\sum_{i=1}^{n} \frac{1}{i(i+1)}$, aber $\sum_{i=1}^{n} \frac{1}{i}$ nicht?
> Weil $\frac{1}{i(i+1)}$ sich als Differenz $\frac{1}{i} - \frac{1}{i+1}$ schreiben lässt. Bei $\frac{1}{i}$ fehlt dieser zweite Term; die Summe ist die harmonische Reihe und hat keine einfache geschlossene Form.

> [!question]- Wie prüft man schnell, ob eine Summe teleskopiert?
> Summanden für kleine $i$ ausschreiben und schauen, ob ein Glied als negativer Nachfolger des vorigen auftaucht. Wenn ja, Ränder ablesen.

## Verknüpfungen

- Braucht: [[Summenzeichen]], [[Indexshift]]
- Führt zu: [[Vollständige Induktion]], [[Doppelsumme]]
- In Sisyphus: —

---
title: "Widerspruchsbeweis"
aliases: ["proof by contradiction", "reductio ad absurdum", "Beweis durch Widerspruch"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03b, Satz 1.57"
sisyphus: "ws26/MafI1/Vorlesungen/03b_Beweise.md"
requires: ["[[Beweis]]", "[[Kontraposition]]"]
leads_to: ["[[Vollständige Induktion]]", "[[Diagonalisierung]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03b, Satz 1.57

# Widerspruchsbeweis

**In einem Satz.** Ein Widerspruchsbeweis zeigt, dass die Negation der Behauptung zu einem Widerspruch führt.

## Lesen & Schreiben

- Muster: „**Angenommen**, $\neg B$. … **Widerspruch.** Also gilt $B$. $\square$“
- Das Widerspruchszeichen ist $\bot$ oder $\lightning$; oft reicht „$0 = 1$“ oder „$C$ und $\neg C$“
- Englisch: proof by contradiction, reductio ad absurdum

## Definition

> [!abstract] Widerspruchsbeweis
> Um $B$ zu beweisen, nimmt man $\neg B$ an und leitet daraus einen Widerspruch ab, also eine Aussage der Form $C \land \neg C$. Da $\neg B$ unmöglich ist, muss $B$ gelten.
>
> Für $A \Rightarrow B$ nimmt man $A$ **und** $\neg B$ an.

## Bild

Man versucht, das Gegenteil zu leben, und stellt fest, dass die Welt dann zusammenbricht. Der Widerspruch ist der Beweis: Eine Annahme, die Unmögliches erzwingt, kann nicht stimmen.

Wichtig: Der Widerspruch muss **explizit** sein. „Das kann nicht sein“ ist kein Widerspruch, „$p$ gerade und $p$ ungerade“ schon.

## Beispiele

> [!example] $\sqrt{2}$ ist irrational
> **Behauptung.** Es gibt keine rationalen $p, q$ mit $\sqrt{2} = p/q$.
>
> **Beweis.** Angenommen, $\sqrt{2} = p/q$ mit $p, q \in \mathbb{N}$, teilerfremd. Dann
> $$
> 2q^2 = p^2.
> $$
> Also ist $p^2$ gerade, und mit [[Kontraposition]] folgt, dass $p$ gerade ist: $p = 2r$. Einsetzen:
> $$
> 2q^2 = 4r^2 \;\Rightarrow\; q^2 = 2r^2.
> $$
> Damit ist auch $q$ gerade. Also sind $p$ und $q$ beide durch 2 teilbar — im Widerspruch zur Annahme, teilerfremd zu sein. $\square$

> [!example] Unendlich viele Primzahlen
> Angenommen, es gibt nur endlich viele: $p_1,\dots,p_n$. Dann ist $N = p_1 \cdots p_n + 1$ durch keine $p_i$ teilbar, hat aber einen Primteiler — der nicht in der Liste steht. Widerspruch.

> [!failure] Kein Widerspruchsbeweis
> $\neg B$ annehmen und daraus $\neg A$ folgern, wobei $A$ die Voraussetzung ist. Das ist ein Beweis per [[Kontraposition]] — kein Widerspruch, solange $A$ nicht zusätzlich benutzt wird, um $\bot$ zu erzeugen.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Irrationalität, Unendlichkeit, „es gibt kein Objekt mit …“, Eindeutigkeit.
- **Falle:** Den Widerspruch nicht aussprechen. Der Beweis endet erst mit einer expliziten widersprüchlichen Aussage.
- **Falle:** Voraussetzungen ungenutzt lassen. Wenn $A$ nie eingeht, ist der „Widerspruch“ oft nur $\neg B \Rightarrow \neg A$ — dann war es Kontraposition.
- **Falle:** Widerspruchsbeweis erzwingen. Viele Aussagen gehen direkt kürzer; ein Widerspruch ist kein Qualitätsmerkmal.
- **Falle:** Bei Existenzaussagen: Ein Widerspruch zeigt, dass etwas existiert, aber nicht **was**. Für ein Beispiel braucht man einen konstruktiven Beweis.

## Selbsttest

> [!question]- Was nimmt man an, um $B$ per Widerspruch zu beweisen?
> Genau $\neg B$. Nicht $B$ und nicht „das Gegenteil von allem“.

> [!question]- Warum braucht man im $\sqrt{2}$-Beweis die Teilerfremdheit?
> Ohne sie ist „$p$ und $q$ beide gerade“ kein Widerspruch — man könnte den Bruch einfach kürzen. Die Teilerfremdheit macht die Eigenschaft unumkehrbar.

> [!question]- Worin unterscheidet sich Widerspruch von Kontraposition?
> Kontraposition beweist $\neg B \Rightarrow \neg A$ und ist damit eine Implikation. Widerspruch nimmt $\neg B$ (und $A$) an und erzeugt $\bot$ — oft ohne Bezug auf $\neg A$ als Ziel.

## Verknüpfungen

- Braucht: [[Beweis]], [[Kontraposition]]
- Führt zu: [[Vollständige Induktion]], [[Diagonalisierung]], [[Erfüllbarkeit]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03b_Beweise.md`

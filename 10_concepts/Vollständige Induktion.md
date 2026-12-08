---
title: "Vollständige Induktion"
aliases: ["induction", "Induktionsbeweis"]
tags: [math/discrete]
status: draft
source: "MafI1 VL03b, Baukasten"
sisyphus: "ws26/MafI1/Vorlesungen/03b_Beweise.md"
requires: ["[[Beweis]]", "[[Natürliche Zahlen]]"]
leads_to: ["[[Starke Induktion]]", "[[Rekurrenz]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03b, Baukasten

# Vollständige Induktion

**In einem Satz.** Vollständige Induktion beweist eine Aussage für alle natürlichen Zahlen durch Induktionsanfang und Induktionsschritt.

## Lesen & Schreiben

- **Induktionsanfang (IA):** $A(0)$ zeigen (oder $A(1)$, je nach Start)
- **Induktionsvoraussetzung (IV):** $A(n)$ gilt für ein festes, beliebiges $n$
- **Induktionsschritt (IS):** $A(n) \Rightarrow A(n+1)$ zeigen
- Englisch: mathematical induction
- Nicht verwechseln mit: [[Starke Induktion]] — dort darf man alle kleineren Fälle benutzen

## Definition

> [!abstract] Vollständige Induktion
> Sei $A(n)$ eine Aussage für $n \in \mathbb{N}$. Gilt
> 1. $A(0)$,
> 2. für alle $n \in \mathbb{N}$: $A(n) \Rightarrow A(n+1)$,
>
> so gilt $A(n)$ für alle $n \in \mathbb{N}$.

## Bild

Eine Dominokette: Der erste Stein fällt (Anfang), und jeder Stein stößt den nächsten um (Schritt). Beides ist nötig — ohne Anfang fällt nichts, ohne Schritt nur der erste Stein.

Der Schritt ist **kein** Beweis von $A(n+1)$ für ein konkretes $n$, sondern die Implikation „falls $A(n)$, dann $A(n+1)$“.

## Der Bauplan

1. **Behauptung:** $A(n)$ für alle $n\ge n_0$.
2. **Induktionsanfang (IA):** $A(n_0)$ zeigen.
3. **Induktionsvoraussetzung (IV):** $A(n)$ für ein festes, beliebiges $n$ annehmen.
4. **Induktionsschritt (IS):** $A(n)\Rightarrow A(n+1)$ zeigen.
5. **Schluss:** Also $A(n)$ für alle $n\ge n_0$.

> [!warning] Die IV ist nicht „für alle $n$“
> Sie gilt für **ein festes** $n$. Wer „für alle“ annimmt, setzt die Behauptung voraus.

### Übertragung auf UE08 A1(a)

| Induktion | A1(a) |
|---|---|
| $A(n)$ | Aussage über $b_0,\dots,b_n$ |
| IA | $n=1$: $b_0=b_1x$ für $x=1$ und $x=2$ |
| IV | $A(n-1)$ |
| IS | $Q(2x)-Q(x)$ auswerten |
| Schluss | $b_n=0$ |

**Lesepfad für A1(a):** dieser Abschnitt → [[Aufgaben-Decoder]] „In 60 Sekunden“ und „Beweisform“ → [[Beweisformen]] „Was eine Zeile erlaubt“.

## Beispiele

> [!example] Gaußsche Summenformel
> **Behauptung.** $\forall n \in \mathbb{N} : \sum_{i=0}^{n} i = \frac{n(n+1)}{2}$.
>
> **IA.** $n = 0$: $\sum_{i=0}^{0} i = 0 = \frac{0\cdot1}{2}$. ✓
>
> **IS.** Sei $n \in \mathbb{N}$ beliebig mit $\sum_{i=0}^{n} i = \frac{n(n+1)}{2}$. Dann
> $$
> \sum_{i=0}^{n+1} i = \underbrace{\sum_{i=0}^{n} i}_{= \frac{n(n+1)}{2}} + (n+1)
> = \frac{n(n+1) + 2(n+1)}{2}
> = \frac{(n+1)(n+2)}{2}.
> $$
> Das ist die Formel für $n+1$. $\square$

> [!example] Ungleichung
> **Behauptung.** $\forall n \ge 1 : 2^n > n$.
>
> **IA.** $n = 1$: $2 > 1$. ✓
>
> **IS.** $2^{n+1} = 2 \cdot 2^n > 2n \ge n+1$ für $n \ge 1$. $\square$

> [!failure] Kein Induktionsbeweis
> Nur den Anfang zu prüfen, oder im Schritt $A(n+1)$ bereits vorauszusetzen. Beides ist kein Beweis — das eine ist eine Stichprobe, das andere ein Zirkelschluss.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Summenformeln, Teilbarkeit ($n^3 - n$ ist durch 6 teilbar), Ungleichungen, Rekurrenzen, Aussagen über $n$-stellige Objekte.
- **Falle:** Induktionsanfang vergessen. Ohne ihn ist der Schritt wertlos — die Aussage „alle $n$ sind gerade“ erfüllt den Schritt für gerade $n$, aber nicht den Anfang.
- **Falle:** Die IV nicht benutzen. Wenn der Schritt ohne $A(n)$ funktioniert, war die Aussage wahrscheinlich direkt beweisbar — oder der Schritt ist falsch.
- **Falle:** Startindex. Gilt die Aussage erst ab $n = 2$, muss der Anfang bei 2 liegen.
- **Falle:** Im Schritt mit $n$ und $n+1$ durcheinanderkommen. Die IV gilt für **ein festes** $n$, nicht für alle.

## Selbsttest

> [!question]- Was genau ist die Induktionsvoraussetzung?
> $A(n)$ für ein festes, aber beliebiges $n$ — nicht „für alle $n$“. Wer „für alle“ annimmt, setzt die Behauptung voraus.

> [!question]- Warum reicht der Induktionsanfang allein nicht?
> Er zeigt nur $A(0)$. Ohne Schritt folgt nichts über $A(1), A(2), \dots$

> [!question]- Wo steckt der Fehler in „alle Pferde haben dieselbe Farbe“?
> Der Schritt von $n=1$ auf $n=2$ scheitert: Die Induktionsvoraussetzung für $n=1$ sagt nichts über das zweite Pferd. Der Anfang stimmt, der Schritt nicht.

## Verknüpfungen

- Braucht: [[Beweis]], [[Natürliche Zahlen]]
- Führt zu: [[Starke Induktion]], [[Strukturelle Induktion]], [[Rekurrenz]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03b_Beweise.md`

---
title: "Zählprinzip"
aliases: ["counting principle", "Produktregel", "Multiplikationsregel"]
tags: [math/discrete]
status: draft
source: "WRUMS / DAP1"
sisyphus: ""
requires: ["[[Menge]]", "[[Kartesisches Produkt]]"]
leads_to: ["[[Permutation]]", "[[Kombination]]", "[[Binomialkoeffizient]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: WRUMS / DAP1

# Zählprinzip

**In einem Satz.** Das Zählprinzip besagt, dass bei unabhängigen Entscheidungen die Anzahlen multipliziert werden.

## Lesen & Schreiben

- Liest man: „dafür gibt es $a$ Möglichkeiten, danach $b$, also $a \cdot b$“
- Auch **Produktregel** oder **Multiplikationsregel** genannt.
- Gegenstück: **Summenregel** — bei sich ausschließenden Fällen werden die Anzahlen addiert.
- Englisch: counting principle, product rule, multiplication rule
- Nicht verwechseln mit: [[Summenzeichen]] — die Summenregel addiert Anzahlen, sie summiert keine Terme

## Definition

> [!abstract] Zählprinzip
> Wird ein Objekt in $r$ aufeinanderfolgenden Schritten konstruiert und gibt es für Schritt $k$ genau $n_k$ Möglichkeiten — **unabhängig** davon, was in den früheren Schritten gewählt wurde —, so gibt es insgesamt
> $$n_1 \cdot n_2 \cdots n_r = \prod_{k=1}^{r} n_k$$
> verschiedene Objekte.
>
> Summenregel: Zerfällt eine Menge in disjunkte Teile $A_1, \dots, A_r$, so ist $|A_1 \cup \dots \cup A_r| = |A_1| + \dots + |A_r|$.
>
> Bestandteile:
> - Schritte: eine feste Reihenfolge der Konstruktion
> - $n_k$: Anzahl der Wahlmöglichkeiten im Schritt $k$
> - Unabhängigkeit: $n_k$ darf nicht davon abhängen, was vorher gewählt wurde

## Bild

Ein Entscheidungsbaum: Jede Verzweigung ist ein Schritt, und jeder Pfad von der Wurzel zu einem Blatt ist ein Objekt. Die Blätter zählt man, indem man die Verzweigungsbreiten entlang eines Pfades multipliziert — vorausgesetzt, jede Ebene hat überall gleich viele Äste.

## Beispiele

> [!example] PIN
> Ein vierstelliger PIN aus Ziffern $0$–$9$: $10$ Möglichkeiten pro Stelle, also $10^4 = 10000$. Die Wahl der ersten Stelle schränkt die zweite nicht ein.

> [!example] Menü
> Drei Vorspeisen, vier Hauptgerichte, zwei Nachspeisen: $3 \cdot 4 \cdot 2 = 24$ Menüs. Jede Kombination ist genau ein Pfad im Entscheidungsbaum.

> [!example] Gitterpfade
> Ein Weg von $(0,0)$ nach $(m,n)$ mit Schritten nach rechts und oben besteht aus $m+n$ Schritten, von denen genau $m$ nach rechts gehen. Anzahl: $\binom{m+n}{m}$ — die Positionen der Rechtsschritte werden gewählt, siehe [[Binomialkoeffizient]].

> [!failure] Kein Zählprinzip
> „Zwei aus fünf Personen wählen: $5 \cdot 4 = 20$“ zählt jede Paarung doppelt, denn $(A,B)$ und $(B,A)$ sind dieselbe Auswahl. Hier ist die Anzahl im zweiten Schritt von der ersten Wahl abhängig — das Zählprinzip liefert nur die **geordneten** Paare. Die richtige Zahl ist $\frac{5\cdot4}{2} = 10$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Anzahlen von Passwörtern, Sitzordnungen, Wegen, Auswahlen; Entscheidungsbäume aufstellen und Blätter zählen.
- **Falle:** Addieren statt multiplizieren. Bei hintereinander ausgeführten Schritten wird multipliziert; addiert wird nur bei sich ausschließenden Alternativen.
- **Falle:** Unabhängigkeit übersehen. Wenn die zweite Wahl von der ersten abhängt, ist $n_2$ keine Konstante mehr — dann erst die Fälle trennen.
- **Falle:** Geordnet und ungeordnet verwechseln. Wer Reihenfolgen mitzählt, muss später durch die Anzahl der Anordnungen teilen, siehe [[Kombination]].
- **Falle:** Mehrfachzählung durch Überlappung. Die Summenregel verlangt disjunkte Teile; sonst braucht man [[Inklusion-Exklusion]].

## Selbsttest

> [!question]- Wie viele dreistellige Zahlen gibt es, die mit einer ungeraden Ziffer beginnen?
> Erste Ziffer: $5$ Möglichkeiten ($1,3,5,7,9$), zweite und dritte je $10$. Also $5 \cdot 10 \cdot 10 = 500$.

> [!question]- Wann addiert man statt zu multiplizieren?
> Wenn die Fälle sich gegenseitig ausschließen und man die Gesamtzahl als Vereinigung disjunkter Teile zählt. Nacheinander ausgeführte Schritte werden multipliziert.

> [!question]- Warum ist „$5 \cdot 4$“ für zwei aus fünf Personen falsch?
> Weil die Reihenfolge der Auswahl keine Rolle spielt. $5 \cdot 4$ zählt geordnete Paare; jedes ungeordnete Paar erscheint zweimal. Richtig ist $\frac{5\cdot4}{2!} = 10$.

## Verknüpfungen

- Braucht: [[Menge]], [[Kartesisches Produkt]]
- Führt zu: [[Permutation]], [[Kombination]], [[Binomialkoeffizient]]
- In Sisyphus: —

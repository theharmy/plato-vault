---
title: Beweisformen
aliases: [Beweisformen, Wie beweist man, Methodik]
tags: [meta]
status: checked
source: "eigene Methodik, abgeleitet aus MafI1 VL03b"
---

# Beweisformen — welche Figur, und warum

> [!info] Der eine Satz
> Die **Form der Behauptung** bestimmt die Beweisfigur. Wer die äußere Struktur der Aussage liest, muss nicht raten, wie er anfängt.

## Die Tabelle

| Behauptung hat die Form … | Figur | Warum das die richtige Figur ist |
|---|---|---|
| $A \Rightarrow B$ | $A$ annehmen, $B$ ableiten | Das **ist** die Definition der Implikation |
| $A \Leftrightarrow B$ | zwei Richtungen | Äquivalenz heißt beide Implikationen |
| $\forall x \in M : P(x)$ | „Sei $x \in M$ beliebig“, dann $P(x)$ | Der Allquantor sagt: für **jedes** |
| $\exists x \in M : P(x)$ | ein $x$ angeben und $P(x)$ nachweisen | Existenz braucht einen Zeugen |
| $\exists! x : P(x)$ | Existenz **und** Eindeutigkeit getrennt | „genau ein“ = mindestens ein + höchstens ein |
| $X = Y$ (Mengen) | $X \subseteq Y$ und $Y \subseteq X$ | Gleichheit von Mengen |
| $f$ injektiv | $f(a)=f(a') \Rightarrow a=a'$ | Definition |
| $f$ surjektiv | zu $y$ ein $x$ mit $f(x)=y$ konstruieren | Definition |
| $f$ bijektiv | injektiv + surjektiv | Definition |
| $U$ ist Untervektorraum | $0 \in U$; $x,y \in U \Rightarrow x+y \in U$; $\lambda x \in U$ | U1–U3 |
| $\dim V = k$ | eine Basis mit $k$ Elementen | Definition der Dimension |
| $A \neq B$ | ein Gegenbeispiel | Negation einer Allaussage |

## Eindeutigkeit — der häufigste Stolperstein

„Das inverse Element ist eindeutig“ heißt **nicht** „es gibt eines“ (das ist ein Axiom), sondern:

> Für alle $b,c$: wenn $b$ und $c$ beide invers zu $a$ sind, dann $b=c$.

Zwei Kandidaten anzunehmen ist deshalb **kein Zirkelschluss** — es ist das Hinschreiben der Behauptung. Man nimmt nicht das Ergebnis an, sondern die Form „höchstens ein“.

## Was eine Zeile erlaubt

Jede Zeile eines Beweises braucht eine **Berechtigung**. Erlaubt sind genau:

1. **Definition** — „$f$ injektiv“ heißt …
2. **Axiom** — G1, K3, V6 … (mit Nummer, wenn der Kurs sie nummeriert)
3. **Voraussetzung** — was in der Aufgabe angenommen wurde
4. **Bereits bewiesener Satz** — mit Namen/Nummer
5. **Elementare Algebra** — dieselbe Zahl/Seite auf beiden Seiten addieren, Klammern nach Assoziativität verschieben

Axiom-Nummern des Kurses (VL07, Def. 2.31): **G1** assoziativ · **G2** kommutativ · **G3** neutral · **G4** invers. Eine beliebige Gruppe hat nur G1, G3, G4; G2 ist die Zusatzforderung „abelsch“. Details: [[Gruppe]].

Nicht erlaubt: „offensichtlich“, „man sieht“, ein Beispiel, eine Skizze, die Umkehrung.

## Wie man den Ansatz findet

Lies die Behauptung von **außen nach innen**:

1. Steht ein $\forall$? → beliebiges Element.
2. Steht ein $\exists$? → konstruieren.
3. Steht „eindeutig“? → zwei Kandidaten.
4. Steht eine Implikation? → Vordersatz annehmen.
5. Steht eine Gleichheit? → beide Richtungen oder eine Gleichungskette.

Der Rest ist Handwerk.

## Notation

- Übernimm die Notation der Aufgabe: additiv ($+$, $0$, $-a$) oder multiplikativ ($\circ$, $e$, $a^{-1}$).
- Wechselst du die Notation, sage es **vorher** in einem Satz und übersetze einmal.
- Innerhalb eines Beweises wird nicht gemischt: $e+e'$ ist in einer additiven Gruppe kein gültiger Schritt.
- Warum: Die Struktur ist invariant, die Symbole sind Konvention. Gemischte Symbole suggerieren einen Unterschied, der nicht existiert, und kosten in der Korrektur Punkte.

## Schreiben in der Abgabe

Eine Gleichungskette mit Begründungsspalte ist kein Luxus, sondern die Punktequelle:

$$
\begin{aligned}
b &= b\circ e && \text{neutral (G3)}\\
  &= b\circ(a\circ c) && a\circ c = e\\
  &= (b\circ a)\circ c && \text{Assoziativität (G1)}\\
  &= e\circ c && b\circ a = e\\
  &= c && \text{neutral (G3)}.
\end{aligned}
$$

Jede Zeile nennt ihren Grund. Wer die Begründung weglässt, verliert die Punkte, auch wenn das Ergebnis stimmt.

## Eine Zeile oder mehrere?

- **Reine Gleichungskette** ($A=B=C$): darf in eine Zeile, solange sie kurz bleibt. Bei mehr als drei Gliedern oder breiten Termen umbrechen.
- **Neue Idee pro Schritt** („auf beiden Seiten addieren“, „setze“, Fallunterscheidung): neue Zeile oder neuer Satz — das ist kein weiteres `=`.
- **Faustregel:** eine Zeile = eine Idee. Lieber mehr Zeilen mit Quelle als eine lange ohne.
- Der Unterschied ist Darstellung, nicht Mathematik: dieselbe Kette, nur anders umbrochen.

## Verknüpfungen

- Anwendung: [[MafI1 UE05]] · [[MafI1 UE06]] · [[Testat03]]
- Reihenfolge beim Bearbeiten: [[Aufgaben-Decoder]]
- Grundlagen: [[Beweis]] · [[Direkter Beweis]] · [[Widerspruchsbeweis]] · [[Vollständige Induktion]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/03b_beweise.pdf`

---
title: "Aufgaben-Decoder"
aliases: ["Vom Blatt zum Beweis", "Aufgaben lesen"]
tags: [meta, methode]
status: draft
source: "eigene Methode, aus UE05 A1–A3 entwickelt"
requires: ["[[Beweisformen]]", "[[Gruppe]]", "[[MafI1 UE05]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Methode, kein Lehrsatz. Entstanden aus den Stellen, an denen es zuletzt gehakt hat: Tafel, Axiom-Nummern, Translation.

# Vom Blatt zum Beweis — der Aufgaben-Decoder

**Wofür.** Nicht noch mehr Stoff, sondern eine **Reihenfolge**, in der du eine Aufgabe abarbeitest. Die meisten Hänger sind keine Rechenfehler, sondern eine falsch gewählte Brücke.

> [!tip] Schritt 0 — wenn schon die Schreibweise klemmt
> Was ist $\lambda_a(x)$? Was macht $\circ$? Warum steht da $\lambda_a(y)$ und nicht $a(y)$? Das steht in [[NOTATION-LESEN|Notation lesen]] — die A3-Zeile Wort für Wort. Lies das zuerst, wenn du bei „Seien $x,y\in M$ mit …“ aussteigst.

## In 60 Sekunden

Beantworte drei Fragen, bevor du rechnest:

1. **Gegeben:** Welche Struktur? Welche Operation? Welche Abbildung?
2. **Gesucht:** Was genau soll gezeigt werden — und was heißt das wörtlich?
3. **In einem Satz:** Was ist die Idee? („Verschieben ist umkehrbar“, „zwei Kandidaten müssen gleich sein“.)

Wenn du Nr. 3 nicht in einem Satz sagen kannst, fehlt noch das Bild — nicht die Rechnung.

## Die drei Brücken

| Brücke | Frage | Werkzeug |
|---|---|---|
| **Objekt** | Was ist das überhaupt? | Definition, Bild, Beispiel |
| **Werkzeug** | Welcher Schritt ist erlaubt? | Axiome G1–G4, Sätze |
| **Text** | Wie schreibe ich es? | Beweisform, Quelle pro Zeile |

Die Reihenfolge ist wichtig: Erst das Objekt, dann das Werkzeug, dann der Text. Wer bei „Text“ anfängt, schreibt Ketten ohne Motivation.

> [!tip] Wenn das Vorwissen verstreut ist
> Baue einen [[LERNPFAD|Lernpfad]]: nur die Stellen, die diese Aufgabe braucht, mit „lesen“ und „überspringen“.

## Schritt 1 — Objekt

- **Struktur:** Gruppe, Körper, Vektorraum? Welche Verknüpfung, welches neutrale Element, welches Inverse?
- **Abbildung:** Definitionsbereich, Ziel, Vorschrift. Was macht sie mit einem Element?
- **Bild:** Dreieck (Drehungen), Uhr (Verschiebung), Tafel (Zeilen/Spalten). Ein Bild ersetzt drei Sätze.

**Beispiel A3.** $\lambda_a(x)=x\circ a$ heißt: „Hänge an jedes $x$ von rechts ein $a$ an.“ Bild: alle Zeiger der Uhr gleichzeitig um $a$ weiterdrehen. Damit ist klar, was „bijektiv“ bedeuten soll: nichts kollidiert, jedes Ziel ist erreichbar.

## Schritt 2 — Werkzeugkasten

Die Axiome stehen in **VL07, Def. 2.31**: (G1) Assoziativität, (G2) Kommutativität, (G3) neutrales Element, (G4) inverses Element. Eine beliebige Gruppe hat **G1, G3, G4**; G2 ist die Zusatzforderung „abelsch“.

| Was du tun willst | Zug | Erlaubt durch |
|---|---|---|
| Klammern verschieben | $(a\circ b)\circ c=a\circ(b\circ c)$ | G1 |
| Faktoren tauschen | $a\circ b=b\circ a$ | G2 — **nur abelsch** |
| $e$ einfügen oder entfernen | $a\circ e=a$ | G3 |
| $a^{-1}$ einfügen | $a\circ a^{-1}=e$ | G4 |
| **links** kürzen | $p\circ x=p\circ y\Rightarrow x=y$ | $p^{-1}$ von links |
| **rechts** kürzen | $x\circ p=y\circ p\Rightarrow x=y$ | $p^{-1}$ von rechts |
| Gleichung lösen | $p\circ x=q\Rightarrow x=p^{-1}\circ q$ | links multiplizieren |
| Gleichung lösen | $x\circ p=q\Rightarrow x=q\circ p^{-1}$ | rechts multiplizieren |

> [!warning] Die einzige Regel, die zählt
> Gekürzt wird auf der Seite, auf der der Faktor **steht** — nicht auf der Seite, auf der die Unbekannte steht. Und: dieselbe Operation auf **beiden** Seiten, nie in der Mitte dazwischen.

## Schritt 3 — Beweisform

| Ziel der Aufgabe | Form |
|---|---|
| „eindeutig“ | zwei Kandidaten annehmen, Gleichheit zeigen |
| „injektiv“ | $f(x)=f(y)$ annehmen, $x=y$ zeigen |
| „surjektiv“ | zu $y$ ein Urbild **konstruieren** |
| „bijektiv“ | beides, getrennt |
| „für alle“ | beliebiges Element wählen |
| „es gibt“ | eines konstruieren |
| „genau dann“ | zwei Richtungen |
| „nicht“ | Gegenbeispiel oder Widerspruch |

Details und Varianten: [[Beweisformen]].

## Schritt 4 — Jede Zeile eine Quelle

Erlaubt sind genau fünf Berechtigungen:

1. **Definition** — „injektiv heißt …“
2. **Axiom** — G1, G3, K4, V6 … (mit Nummer)
3. **Voraussetzung** — was in der Aufgabe steht
4. **Bewiesener Satz** — mit Namen/Nummer
5. **Elementare Algebra** — dieselbe Operation auf beiden Seiten

**Beispiel A3, Injektivität.** Statt der langen Kette reicht die Kurzform, wenn jede Umformung ihre Quelle trägt:

$$x\circ a=y\circ a \;\overset{\text{Vor.}}{\Longrightarrow}\; (x\circ a)\circ a^{-1}=(y\circ a)\circ a^{-1} \;\overset{G1}{\Longrightarrow}\; x\circ(a\circ a^{-1})=y\circ(a\circ a^{-1}) \;\overset{G4}{\Longrightarrow}\; x\circ e=y\circ e \;\overset{G3}{\Longrightarrow}\; x=y.$$

Jede Zeile sagt, **warum** sie gilt. Genau das ist die Punktequelle — nicht die Länge.

## Schritt 5 — Der Text

Ein Gerüst, das fast immer passt:

> **Zu zeigen:** … (wörtlich, mit Definition)
> **Beweis.** Sei … (Voraussetzung wählen).
> … (Kette oder Konstruktion, jede Zeile mit Quelle)
> Also … $\square$

Für „eindeutig“ und „injektiv“ beginnt der Beweis mit **„Seien …“**; für „surjektiv“ mit **„Sei $y$ beliebig, setze $x:=\dots$“**.

## Zwei durchgerechnete Fälle

> [!example]- Fall 1: Translation (UE05 A3)
> **Objekt:** $\lambda_a(x)=x\circ a$ — Verschiebung um $a$.
> **Werkzeug:** rechts kürzen (G1, G3, G4); G2 wird nicht gebraucht.
> **Injektiv:** $x\circ a=y\circ a$ ⇒ rechts mit $a^{-1}$ ⇒ $x=y$.
> **Surjektiv:** $x:=y\circ a^{-1}$ ⇒ $\lambda_a(x)=y$.
> **Merksatz:** Verschieben ist umkehrbar; die Umkehrung ist $\lambda_{a^{-1}}$.

> [!example]- Fall 2: Verknüpfungstafel (UE05 A2)
> **Objekt:** endliche Gruppe, Tafel mit Zeile = linker Faktor, Spalte = rechter Faktor.
> **Werkzeug:** Vorgaben sind **Gleichungen**; jede Zeile/Spalte ist eine Permutation (Kürzen).
> **Vorgehen:** neutrales Element erzwingen ($g^2=g\Rightarrow g=e$), dann Struktur ($b^2=c$, $b^3=e$), dann Zelle für Zelle das fehlende Element.
> **Merksatz:** Nicht raten — jede Zelle ist durch Zeile **und** Spalte erzwungen.

## Fehler-Checkliste

- [ ] Falsche Seite gekürzt? (Faktor steht rechts → rechts kürzen)
- [ ] (G2) benutzt, obwohl die Gruppe nicht abelsch ist?
- [ ] „Offensichtlich“ statt Definition/Axiom?
- [ ] Zeile und Spalte verwechselt? (Zeile $g$: $g\circ x$; Spalte $h$: $x\circ h$)
- [ ] Urbild konstruiert, aber nicht probesetzt?
- [ ] Zwei Kandidaten angenommen, aber nie beide Eigenschaften benutzt?

## Spickzettel

| Thema | Kern |
|---|---|
| Gruppe | G1 Klammern · G2 tauschen (nur abelsch) · G3 $e$ · G4 $a^{-1}$ |
| Kürzen | links: $px=py$ · rechts: $xp=yp$ · Seite des Faktors |
| Eindeutig | zwei Kandidaten, dann Gleichheit |
| Injektiv | $f(x)=f(y)\Rightarrow x=y$ |
| Surjektiv | Urbild $x$ konstruieren und einsetzen |
| Bijektiv | beides; Umkehrung angeben |
| Tafel | Zeile links, Spalte rechts; Lateinisches Quadrat |
| Translation | $\lambda_a(x)=x\circ a$; Umkehrung $\lambda_{a^{-1}}$ |
| Notation | Aufgabe übernehmen; Wechsel in einem Satz ansagen |

## Verknüpfungen

- Methode: [[Beweisformen]]
- Lernpfad: [[LERNPFAD]]
- Schreibweise: [[NOTATION-LESEN|Notation lesen]]
- Aufgabentypen: [[ANSATZ-BIBLIOTHEK|Ansatz-Bibliothek]]
- Strukturen: [[Gruppe]] · [[Körper]] · [[Vektorraum]]
- Anwendung: [[MafI1 UE05]] · [[Testat03]]

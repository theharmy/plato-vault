---
title: "Gruppe"
aliases: ["group", "Gruppen", "abelsche Gruppe", "kommutative Gruppe"]
tags: [math/discrete]
status: draft
source: "MafI1 VL07"
sisyphus: "ws26/MafI1/Vorlesungen/VL07_koerper.pdf"
requires: ["[[Menge]]", "[[Abbildung]]"]
leads_to: ["[[Ring]]", "[[Körper]]", "[[Vektorraum]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL07 · Axiome (K1)–(K4)

# Gruppe

**In einem Satz.** Eine Gruppe ist eine Menge mit einer assoziativen Verknüpfung, einem neutralen Element und inversen Elementen.

## Lesen & Schreiben

- Liest man: „$G$ ist eine Gruppe unter $\ast$“, „die Gruppe $(G,\ast)$“, „abelsch“ für kommutativ
- Symbole: $(G,\ast)$ | **neutrales Element** $e$ oder $1$ | Inverses $a^{-1}$ | **additiv**: $0$ und $-a$
- Englisch: group; abelian group
- Nicht verwechseln mit: [[Ring]] — dort kommen eine zweite Verknüpfung und Distributivität hinzu

## Definition

> [!abstract] Gruppe — Definition
> Sei $G$ eine nichtleere Menge und $\ast \colon G \times G \to G$ eine Verknüpfung. Das Paar $(G,\ast)$ heißt **Gruppe**, wenn gilt:
> - **Assoziativität:** $(a \ast b) \ast c = a \ast (b \ast c)$ für alle $a,b,c \in G$,
> - **neutrales Element:** es gibt $e \in G$ mit $e \ast a = a \ast e = a$ für alle $a \in G$,
> - **inverses Element:** zu jedem $a \in G$ gibt es $a^{-1} \in G$ mit $a \ast a^{-1} = a^{-1} \ast a = e$.
>
> Gilt zusätzlich $a \ast b = b \ast a$ für alle $a,b$, so heißt die Gruppe **abelsch** (kommutativ).
>
> Bestandteile:
> - Die Abgeschlossenheit steckt in der Forderung $\ast \colon G \times G \to G$
> - $e$ und $a^{-1}$ sind eindeutig bestimmt
> - Additive Schreibweise: $+$, $0$, $-a$; multiplikative: $\cdot$, $1$, $a^{-1}$

> [!info] Was die Eindeutigkeit trägt
> Dass $e$ und $a^{-1}$ eindeutig sind, ist kein Detail — erst dadurch wird die Schreibweise benutzbar:
> - „**das** neutrale Element“ und „**das** Inverse“ sind wohldefiniert.
> - **Kürzen:** $a\circ b=a\circ c\Rightarrow b=c$ (von links mit $a^{-1}$ multiplizieren).
> - **Gleichungen lösen:** $a\circ x=b$ hat genau eine Lösung, $x=a^{-1}\circ b$.
> - $x\mapsto x^{-1}$ ist wohldefiniert.
>
> Beweis: [[MafI1 UE05]] A1.

> [!info] Anbindung an VL07
> In VL07 sind (K1)–(K4) genau die Axiome dafür, dass $(K,+)$ eine abelsche Gruppe ist: (K1) Assoziativität, (K2) Kommutativität, (K3) neutrales Element $0$, (K4) inverses Element $-a$. Die Gruppenaxiome ohne (K2) beschreiben eine beliebige Gruppe; (K2) macht sie abelsch.

> [!info] Notation
> | Rolle | additiv | multiplikativ |
> |---|---|---|
> | Verknüpfung | $a+b$ | $a\circ b$ |
> | neutral | $0$ | $e$ |
> | invers | $-a$ | $a^{-1}$ |
>
> VL07 schreibt additiv ($0$, $-a$, K1–K4). Die Gruppenaxiome G1–G4 sind in beiden Schreibweisen dieselben; die Struktur ist invariant, nur die Symbole wechseln. Siehe [[Notation]].

## Bild

Eine Gruppe ist eine Menge von **Aktionen**, die man hintereinander ausführen darf, ohne die Menge zu verlassen: Drehungen eines Quadrats, Addition von ganzen Zahlen, Vertauschungen von Objekten. Das neutrale Element ist „nichts tun“, das Inverse „rückgängig machen“. Assoziativität sagt, dass die Reihenfolge der Klammerung beim Hintereinanderausführen egal ist — mehr nicht. Kommutativität ist eine Zusatzforderung und bei Drehungen typischerweise falsch.

## Beispiele

> [!example] $(\mathbb{Z},+)$
> Die ganzen Zahlen mit Addition: $a+(b+c) = (a+b)+c$, neutral ist $0$, invers zu $a$ ist $-a$. Die Gruppe ist abelsch, denn $a+b = b+a$. Dieselbe Struktur liegt in jedem Körper als $(K,+)$ vor, also auch in $\mathbb{R}$ und $\mathbb{C}$.

> [!example] $(\mathbb{Q}\setminus\{0\},\cdot)$
> Die rationalen Zahlen ohne Null mit Multiplikation: assoziativ, neutral ist $1$, invers zu $a$ ist $1/a$. Die Null muss entfernt werden, weil sie kein Inverses besitzt. Auch diese Gruppe ist abelsch.

> [!example] $(\mathbb{Z}/m\mathbb{Z},+)$
> Die Restklassen modulo $m$ mit $[a]+[b] := [a+b]$ bilden eine abelsche Gruppe der Ordnung $m$: neutral ist $[0]$, invers zu $[a]$ ist $[-a]$. Mit der Multiplikation bilden die zu $m$ teilerfremden Klassen eine Gruppe; für primes $m$ sind das alle Klassen außer der Nullklasse.

> [!failure] $(\mathbb{N},+)$ ist keine Gruppe
> Neutral ist $0$, aber zu $2$ gibt es kein $n \in \mathbb{N}$ mit $2+n = 0$. Die additiven Inversen fehlen; genau deshalb erweitert man $\mathbb{N}$ zu $\mathbb{Z}$.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Ist $(G,\ast)$ eine Gruppe?“ — die drei Axiome einzeln prüfen; ein einziges Gegenbeispiel genügt zum Widerlegen.
- **Aufgabentyp:** Neutrales Element und Inverse in einer konkreten Gruppe berechnen, etwa in $\mathbb{Z}/m\mathbb{Z}$ oder in einer Permutationsgruppe.
- **Falle:** „Gruppe“ mit „abelsche Gruppe“ gleichsetzen. Die Kommutativität ist ein eigenes Axiom (K2) und nicht selbstverständlich.
- **Falle:** Das neutrale Element aus der umgebenden Menge übernehmen. In $(\mathbb{Q}\setminus\{0\},\cdot)$ ist $1$ neutral, in $(\mathbb{Z},+)$ ist es $0$ — nicht die leere Summe verwechseln.
- **Falle:** Für $a \ast b = e$ nur einseitig kürzen. In einer Gruppe folgt aus $a \ast b = e$ bereits $b = a^{-1}$; in einer Halbgruppe nicht.
- **Falle:** Die Ordnung eines Elements mit der Gruppenordnung verwechseln. Die Ordnung von $a$ ist die kleinste positive Zahl $n$ mit $a^n = e$, nicht $|G|$.

## Selbsttest

> [!question]- Warum ist $(\mathbb{Z},\cdot)$ keine Gruppe?
> Zwar ist $1$ neutral und die Multiplikation assoziativ, aber $2$ hat in $\mathbb{Z}$ kein multiplikatives Inverses: $2x = 1$ hat keine ganzzahlige Lösung.

> [!question]- Ist jede Gruppe mit endlich vielen Elementen abelsch?
> Nein. Die Drehungen und Spiegelungen eines Quadrats bilden die Diedergruppe $D_4$ mit acht Elementen; zwei Spiegelungen hintereinander ergeben je nach Reihenfolge verschiedene Drehungen.

> [!question]- Warum ist das neutrale Element eindeutig?
> Sind $e$ und $e'$ neutral, so gilt $e = e \ast e' = e'$. Die erste Gleichheit nutzt $e'$ als neutral, die zweite $e$.

## Verknüpfungen

- Braucht: [[Menge]], [[Abbildung]]
- Führt zu: [[Ring]], [[Körper]], [[Vektorraum]]
- In Sisyphus: `ws26/MafI1/Vorlesungen/VL07_koerper.pdf`

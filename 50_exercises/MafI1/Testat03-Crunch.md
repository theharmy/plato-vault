---
title: "Testat03-Crunch"
aliases: ["Crunch-Blatt", "Testat Crunch", "Notfallblatt Testat"]
tags: [math/linalg, uebung]
status: draft
source: "eigene Zusammenfassung für die letzten Stunden vor Testat 03"
sisyphus: ""
requires: ["[[Testat03]]", "[[MafI1 UE05]]", "[[MafI1 UE06]]", "[[Aufgaben-Decoder]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Crunch-Blatt, kein Lehrtext. Ziel: **Anfänge und Notfall-Regeln**, nicht neuer Stoff.

# Testat03 — Crunch-Blatt

**Die Idee.** Im Testat entscheidet der erste Satz. Du hast UE05 schon zerlegt — also trainierst du nur, den Typ zu erkennen und den Ansatz hinzuschreiben. Die Rechnung ist danach meist Routine.

> [!tip] Beispielaufgaben
> Zu jedem Typ mehrere kurze Aufgaben mit direkter Lösung: [[Testat03-Crunch-Beispiele]].

## Der Plan

| Zeit | Was | Ziel |
|---|---|---|
| 0:00–0:25 | Die neun Typen aus [[Testat03]]: Musteranfang aus dem Kopf, Lösung abdecken | 9/9 Anfänge |
| 0:25–1:25 | **4 × 15 min**: UE05 A2, A3, A4, A5 — erst Ansatz, dann vollständig | die vier Schwachstellen |
| 1:25–1:35 | Pause, Wasser | — |
| 1:35–2:05 | UE06-Sicherheitsnetz: Basis, Dimension, lineare Abbildung — nur Ansätze | Typen wiedererkennen |
| 2:05–2:20 | [[Testat03-Crunch#Notfall-Regeln\|Notfall-Regeln]] laut durchgehen | nicht wiederholen |
| 2:20–2:30 | **eine** Aufgabe, die du am meisten fürchtest | Sicherheit |

**Nur 90 Minuten?** 25 min Ansätze · 45 min zwei Aufgaben · 20 min Notfall-Regeln. Mehr nicht.

> [!tip] Nur 20 Minuten?
> Lies nur die [[Testat03-Crunch#Notfall-Regeln|Notfall-Regeln]] und die „Erkennen“-Zeilen der fünf UE05-Typen.

## Der 10-Minuten-Zyklus

1. **1 min:** Typ benennen, Ansatz hinschreiben.
2. **6 min:** rechnen.
3. **2 min:** gegen die Notiz prüfen.
4. **1 min:** Fehler notieren.

Kein ganzer Mock jetzt. Acht Aufgaben am Stück ermüden, und die Rückmeldung kommt zu spät.

---

# Teil 1 — UE05: die fünf Typen

## A1 — Eindeutigkeit

**Erkennen:** „zeigen Sie, dass das neutrale Element / das inverse Element **eindeutig** ist“.

**Ansatz:** Zwei Kandidaten annehmen, Gleichheit zeigen.

> [!tip]- Ausführlich
> **Neutrales Element:** Seien $0,0'$ neutral. Dann
> $$0=0+0'=0'.$$
> Die erste Gleichheit nutzt $0'$ als neutral (angewandt auf $x=0$), die zweite $0$ (angewandt auf $x=0'$).
>
> **Inverses Element:** Seien $b,c$ invers zu $a$, also $b+a=a+b=0$ und $c+a=a+c=0$. Dann
> $$b=b+0=b+(a+c)=(b+a)+c=0+c=c.$$
> Genutzt: (G3), Einsetzen, (G1), Einsetzen, (G3).

> [!tip]- Wenn du hängst
> - [[MafI1 UE05]] A1, Abschnitte „Lösung (a)“, „Lösung (b)“, „Warum darf ich das?“
> - [[Gruppe]] → „Was die Eindeutigkeit trägt“
> - [[Aufgaben-Decoder]] → „Beweisform“ (Zeile „eindeutig“)

> [!failure] Typischer Fehler
> Nur eine Seite der Inverseigenschaft benutzen. In einer nicht-abelschen Gruppe braucht man $b+a=0$ **und** $a+b=0$; hier ist die Gruppe abelsch, aber sauber ist beides. Und: „Es gibt nur ein neutrales Element, weil es 0 heißt“ ist die Behauptung, nicht der Beweis.

## A2 — Verknüpfungstafel

**Erkennen:** „Vervollständigen Sie die Tafel“, „begründen Sie die Eindeutigkeit“.

**Ansatz:** Erst das neutrale Element, dann die Vorgaben als Gleichungen, dann Zelle für Zelle.

> [!tip]- Ausführlich
> **1. Neutrales Element.** Suche $a$ mit $a\circ a=a$. In einer Gruppe folgt daraus $a=e$: von links mit $a^{-1}$ multiplizieren,
> $$a=e\circ a=(a^{-1}\circ a)\circ a=a^{-1}\circ(a\circ a)=a^{-1}\circ a=e.$$
>
> **2. Vorgaben als Gleichungen.** $b\circ b=c$ heißt $c=b^2$; $z\circ z=a=e$ heißt $z^2=e$; $b\circ y=z$ heißt $y=b^{-1}z$. Gleiche Seiten kürzen, nie die Reihenfolge tauschen.
>
> **3. Zelle für Zelle.** In jeder Zeile und Spalte kommt jedes Element genau einmal vor (Kürzungsregel). Das Element, das in **Zeile und Spalte zugleich** noch fehlt, ist erzwungen.

> [!tip]- Wenn du hängst
> - [[MafI1 UE05]] A2 → „So liest man eine Verknüpfungstafel“, „Schritt 1“, „Schritt 2“, „Schritt 3“
> - [[Gruppe]] → Kürzen und Eindeutigkeit
> - [[Aufgaben-Decoder]] → „Werkzeugkasten“ (links/rechts kürzen)

> [!failure] Typischer Fehler
> Zeile und Spalte verwechseln. Zeile $g$: $g\circ x$ (linker Faktor variiert nicht); Spalte $h$: $x\circ h$. Und: Zellen nach Gefühl füllen, ohne die Kürzungsregel zu zitieren — die Eindeutigkeit gibt die Punkte.

## A3 — Translation ist bijektiv

**Erkennen:** $\lambda_a(x)=x\circ a$ oder $\rho_a(x)=a\circ x$; „bijektiv“.

**Ansatz:** Injektiv: $\lambda_a(x)=\lambda_a(y)$ annehmen, also $x\circ a=y\circ a$, und **rechts** mit $a^{-1}$ kürzen. Surjektiv: $x:=y\circ a^{-1}$ konstruieren.

> [!tip]- Ausführlich
> **Injektiv:**
> $$x\circ a=y\circ a\;\Longrightarrow\;(x\circ a)\circ a^{-1}=(y\circ a)\circ a^{-1}\;\Longrightarrow\;x=y.$$
> **Surjektiv:** Zu $y$ setze $x:=y\circ a^{-1}$. Dann
> $$\lambda_a(x)=(y\circ a^{-1})\circ a=y\circ(a^{-1}\circ a)=y\circ e=y.$$
> **Umkehrung:** $\lambda_a^{-1}=\lambda_{a^{-1}}$.

> [!tip]- Wenn du hängst
> - [[MafI1 UE05]] A3 → „Was ist eine Rechtstranslation?“, „Lösung“, „Warum darf ich das?“
> - [[NOTATION-LESEN]] → „λ_a ist ein Name“, „Lesetraining“
> - [[Bijektiv]] · [[Umkehrabbildung]]

> [!failure] Typischer Fehler
> Falsche Seite kürzen. Bei $x\circ a$ steht das $a$ rechts — also rechts mit $a^{-1}$ multiplizieren. Die Aussage gilt in jeder Gruppe; (G2) wird nicht gebraucht.

## A4 — Körperidentitäten

**Erkennen:** „Beweisen Sie im Körper …“, Vorzeichenregeln, „nennen Sie alle Axiome“.

**Ansatz:** Um $x=-y$ zu zeigen, zeige $x+y=0$; dann **Satz 2.24(3)** (Eindeutigkeit des additiven Inversen).

> [!tip]- Ausführlich
> **$0\cdot a=0$ (K3-Trick):** $0=0+0$, also
> $$0\cdot a=(0+0)\cdot a\overset{K6}{=}a\cdot(0+0)\overset{K9}{=}a\cdot0+a\cdot0.$$
> Addiere $-(a\cdot0)$ auf beiden Seiten (K1, K3, K4, K6): $0=a\cdot0$.
>
> **$(-1)a=-a$:** $0=0\cdot a=(1+(-1))a=a+(-1)a$ (K4, K6, K9, K7). Also ist $(-1)a$ invers zu $a$; Satz 2.24(3).
>
> **$a(-b)=-(ab)$:** $a(-b)+ab=a((-b)+b)=a\cdot0=0$ (K9, K2, K4, oben). Satz 2.24(3).
>
> **$(-a)b=-(ab)$:** $(-a)b+ab\overset{K6,K9}{=}b((-a)+a)=b\cdot0=0$. Satz 2.24(3).
>
> **$(-a)(-b)=ab$:** $(-a)(-b)=-(a(-b))=-(-(ab))=ab$ (bekannte Identität + $-(-a)=a$).
>
> **$-(-a)=a$:** $(-a)+a=0$ (K2, K4); Satz 2.24(3).

> [!tip]- Wenn du hängst
> - [[Körper#Sätze|Körper → Sätze]]: **Satz 2.24** (alle 7 Regeln) und **Satz 2.32** (was ein Körper ist)
> - [[MafI1 UE05]] A4 → Boxen „K3-Trick“, „Auf beiden Seiten“, „Warum darf ich das?“
> - [[Aufgaben-Decoder]] → „Werkzeugkasten“
> - [[BEWEISFORMEN]] → „Eine Zeile oder mehrere?“

> [!failure] Typischer Fehler
> Für (a) Satz 2.24(5) zitieren — das **ist** die Behauptung. K9 liefert nur $a(b+c)$; für $(b+c)a$ erst K6. „Minus mal minus ist plus“ ist keine Begründung. Eindeutigkeit ist Satz 2.24(3), nicht K4.

## A5 — $S^1$ ist eine Gruppe

**Erkennen:** $S^1=\{z\in\mathbb{C}:|z|=1\}$; „zeigen Sie, dass $S^1$ eine Gruppe ist“.

**Ansatz:** Abgeschlossenheit und Inverse prüfen; Assoziativität und Kommutativität von $\mathbb{C}$ erben.

> [!tip]- Ausführlich
> **Abgeschlossen:** $|z_1z_2|=|z_1|\,|z_2|=1$.
> **Neutral:** $1\in S^1$.
> **Invers:** Für $z\in S^1$ ist $z\neq0$ und $z^{-1}=\bar z/|z|^2=\bar z$; wegen $|\bar z|=1$ liegt $z^{-1}$ in $S^1$.
> **Assoziativ/kommutativ:** erben sich von $\mathbb{C}$, weil $S^1\subseteq\mathbb{C}$ dieselbe Multiplikation benutzt.
> Also ist $(S^1,\cdot)$ eine abelsche Gruppe.

> [!tip]- Wenn du hängst
> - [[MafI1 UE05]] A5 → „Lösung (a)/(b)“, „Warum darf ich das?“
> - [[Komplexe Zahlen]] → Betrag, Konjugation, $z\bar z=|z|^2$
> - [[Gruppe]] → Definition

> [!failure] Typischer Fehler
> „$S^1$ ist Teilmenge von $\mathbb{C}$, also automatisch Gruppe.“ Falsch: Abgeschlossenheit und Inverse müssen geprüft werden. Und: $z^{-1}$ existiert nur, weil $z\neq0$ — das ist der Grund, warum $0$ nicht in $S^1$ liegt.

---

# Teil 2 — UE06: Sicherheitsnetz (nur Ansätze)

## B1 — Basis aus Gleichungen

**Erkennen:** „Gib eine Basis von $V$ an“, $V$ durch Gleichungen gegeben.

**Ansatz:** Gleichungen nach abhängigen Variablen auflösen; jede freie Variable gibt einen Basisvektor.

> [!tip]- Ausführlich
> Beispiel $x+y+z=0$: $z=-x-y$, also
> $$(x,y,z)=x(1,0,-1)+y(0,1,-1).$$
> Basis $b_1,b_2$. **Erzeugend:** die Darstellung gilt für alle $x,y$. **Unabhängig:** $\alpha b_1+\beta b_2=0$ komponentenweise lösen.

> [!tip]- Wenn du hängst
> [[Basis]] · [[Dimension]] · [[MafI1 UE06]] A1

> [!failure] Typischer Fehler
> Nur Erzeugendensystem **oder** nur Unabhängigkeit zeigen. Beides gehört zur Basis.

## B2 — Dimension, Spann, Schnitt

**Erkennen:** „Bestimme $\dim L(v_1,\dots)$“, „$\dim(U\cap W)$“, „Dimensionsformel“.

**Ansatz:** Abhängigkeiten finden (Linearkombination $=0$), dann Anzahl unabhängiger Vektoren. Für Schnitt/Summe:
$$\dim(U+W)=\dim U+\dim W-\dim(U\cap W).$$

> [!tip]- Wenn du hängst
> [[Dimension]] · [[Rangsatz]] · [[MafI1 UE06]] A2/A3

> [!failure] Typischer Fehler
> Anzahl der Vektoren mit Dimension verwechseln. Und: $\dim(U\cap W)\ge\dim U+\dim W-n$ — die Richtung merken.

## B3 — Lineare Abbildung

**Erkennen:** „Ist $f$ linear?“, „Bestimme Kern, Bild, Rang“.

**Ansatz:** Zuerst $f(0)=0$ prüfen (notwendig). Dann Additivität und Homogenität. Kern: $f(v)=0$ lösen. Bild: Spalten der Matrix. Rang: Anzahl unabhängiger Spalten. Dimensionsformel:
$$\dim\ker f+\operatorname{rg}f=\dim V.$$

> [!tip]- Wenn du hängst
> [[Lineare Abbildung]] (inkl. Lemma 4.2) · [[Kern]] · [[Bild]] · [[Rangsatz]] · [[MafI1 UE06]] A4

> [!failure] Typischer Fehler
> $f(0)\neq0$ übersehen — dann ist $f$ sofort nicht linear. Und: Kern mit falschen Parametern; prüfe die Lösung in beiden Komponenten.

---

# Notfall-Regeln

> [!important] Letzte 10 Minuten
> - **„eindeutig“** → zwei Kandidaten annehmen, Gleichheit zeigen.
> - **„injektiv“** → $f(x)=f(y)\Rightarrow x=y$.
> - **„surjektiv“** → Urbild konstruieren.
> - **„bijektiv“** → beides, getrennt.
> - **Körper-Identität** → $x+y=0$ zeigen, dann **Satz 2.24(3)**.
> - **Tafel** → neutral, Vorgaben als Gleichungen, Lateinisches Quadrat.
> - **Basis** → freie Variablen.
> - **Linear?** → $f(0)=0$ zuerst.
> - **K3** → $0=0+0$ zum **Verdoppeln**.
> - **K6** → Reihenfolge, wenn K9 nicht direkt passt.

## Wo schauen, wenn stuck

| Problem | Notiz |
|---|---|
| Ich weiß nicht, wie ich anfange | [[Aufgaben-Decoder]] |
| Welche Beweisform? | [[Beweisformen]] |
| Was bedeutet $\lambda_a$? | [[NOTATION-LESEN]] |
| Gruppe, Axiome, Kürzen | [[Gruppe]] |
| Satz 2.24 / Satz 2.32 | [[Körper#Sätze\|Körper → Sätze]] |
| Tafel | [[MafI1 UE05]] A2 |
| Translation | [[MafI1 UE05]] A3 |
| Körper-Identitäten | [[MafI1 UE05]] A4 |
| $S^1$ | [[Komplexe Zahlen]] · [[MafI1 UE05]] A5 |
| Basis / Dimension | [[Basis]] · [[Dimension]] |
| Kern / Bild / Rang | [[Lineare Abbildung]] · [[Kern]] · [[Bild]] · [[Rangsatz]] |

## Die letzten 60 Minuten

Essen, trinken, **aufhören**. Kein neuer Stoff, keine Panik-Nachlese. Was jetzt nicht sitzt, sitzt in 30 Minuten auch nicht mehr — aber die Anfänge können sitzen.

## Verknüpfungen

- Hub: [[Testat03]] · Mocks: [[Testat03-Mock]] · [[Testat03-Mock-2]]
- Blätter: [[MafI1 UE05]] · [[MafI1 UE06]]

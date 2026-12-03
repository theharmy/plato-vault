---
title: Note-Skelett
aliases: [Skeleton, Vorlage Konzept]
tags: [meta]
status: checked
---

# Note-Skelett — Konzept

> [!info] Benutzung
> Kopieren, Platzhalter ersetzen, Zusätze löschen, die leer bleiben. Reihenfolge nicht ändern — die Abschnitte sind absichtlich in dieser Ordnung: erst formal, dann Bild, dann Fälle, dann Prüfung.
> Sätze nur, wenn die Notiz sie zentral braucht; sonst im [[SAETZE|Register]] verlinken.

```markdown
---
title: BEGINN
aliases: [begriff, englischer Begriff]
tags: [math/STRANG]
status: draft
source: "MafI1 VL14, Def 5.20 (Folie 3)"
sisyphus: ""
requires: []
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: QUELLE

# BEGINN

**In einem Satz.** SATZ AUS DEM GLOSSAR, WÖRTLICH.

## Lesen & Schreiben

- **Notation der Vorlesung:** … (hier: …; abweichend: …)
- Liest man: „…“
- Symbole: $…$, $…$
- Synonyme: … · englisch: …
- Nicht verwechseln mit: [[…]]

## Definition

> [!abstract] BEGINN — Def X.Y
> DEFINITION IN DER FORMULIERUNG DER VORLESUNG.
>
> Bestandteile:
> - …

> [!info] Varianten
> Abweichung im Buch / andere Schreibweise — nur wenn sie wirklich abweicht.

## Sätze

> [!abstract] Satz X.Y — NAME
> AUSSAGE IN DER FORMULIERUNG DER VORLESUNG.

## Bild

EIN ABSATZ INTUITION. Höchstens ein Bild, höchstens eine Analogie.

## Beispiele

> [!example] BEISPIEL 1
> RECHNUNG MIT BEGRÜNDUNG JE SCHRITT.

> [!example] BEISPIEL 2
> …

> [!failure] KEIN BEISPIEL
> WAS ES NICHT IST — UND WARUM ES SCHEITERT. Maximal drei Sätze.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** …
- **Falle:** … (was du verwechselst / was du übersiehst)

## Selbsttest

> [!question]- 1. FRAGE
> ANTWORT

> [!question]- 2. FRAGE
> ANTWORT

> [!question]- 3. FRAGE
> ANTWORT

## Verknüpfungen

- Braucht: [[…]], [[…]]
- Führt zu: [[…]], [[…]]
- In Sisyphus: `PFAD`
```

## Abweichungen je Typ

- **Notation:** Abschnitte *Lesen & Schreiben* → *Definition* → *Beispiele* → *Fallen* → *Selbsttest*. Kein *Bild*.
- **Brücke:** *Was du schon kennst* → *Was daraus wird* → *Was genau übernommen wird* (Zuordnungstabelle) → *Wo es ohne die Voraussetzung schiefgeht* → *Vorkommen*.
- **Beispiel:** *Frage* → *Was zu zeigen ist* → *Lösung* (Schritte gefaltet) → *Variante* → *Rechenkontrolle* → *Was man daraus mitnimmt*.

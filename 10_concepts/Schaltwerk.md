---
title: "Schaltwerk"
aliases: ["sequential circuit", "sequenzielle Schaltung", "Schaltwerk"]
tags: [rs]
status: draft
source: "RS, VL07 (WS26/27)"
sisyphus: "ws26/RS/Vorlesungen/VL07.pdf"
requires: ["[[Schaltnetz]]", "[[Bistabile Kippstufe]]"]
leads_to: ["[[Zustandsautomat]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: RS, VL07 (WS26/27)

# Schaltwerk

**In einem Satz.** Ein Schaltwerk ist eine Schaltung mit Speicherzuständen, deren Ausgänge von Eingängen und aktuellem Zustand abhängen.

## Lesen & Schreiben

- Liest man: „sequenzielle Schaltung“, „synchrones Schaltwerk“, „Zustand $z_t$“, „Taktflanke“
- Symbole: Zustand $z$, Eingabe $x$, Ausgabe $y$, Übergang $\delta$, Ausgabe $\lambda$
- Englisch: sequential circuit · state · clock · synchronous
- Nicht verwechseln mit: [[Schaltnetz]] — dort ist der Ausgang allein durch die aktuellen Eingaben bestimmt

## Definition

> [!abstract] Schaltwerk — Kap. 8
> Ein Schaltwerk ist eine Schaltung, deren Ausgänge nicht nur von den aktuellen Eingängen, sondern auch von einem gespeicherten **Zustand** abhängen. Dazu enthält es Rückkopplungen oder explizite Speicherelemente.
>
> Formal beschrieben wird es durch:
> - eine endliche Zustandsmenge $Z$,
> - ein Eingabealphabet $X$ und ein Ausgabealphabet $Y$,
> - eine Übergangsfunktion $\delta \colon Z \times X \to Z$,
> - eine Ausgabefunktion $\lambda$.
>
> Bei einem **Mealy-Schaltwerk** ist $\lambda \colon Z \times X \to Y$, die Ausgabe hängt also vom Zustand und von der aktuellen Eingabe ab. Bei einem **Moore-Schaltwerk** ist $\lambda \colon Z \to Y$, die Ausgabe hängt nur vom Zustand ab.
>
> Ein **synchrones Schaltwerk** übernimmt den nächsten Zustand nur zu einem Taktsignal $T$: bei Pegelsteuerung, solange $T = 1$ gilt, oder bei Flankensteuerung genau beim Wechsel $0 \to 1$ beziehungsweise $1 \to 0$. Ein **asynchrones Schaltwerk** hat keinen solchen Takt; dort bestimmen die Gatterlaufzeiten das Verhalten.

> [!info] Varianten
> Die ungetaktete NAND-Kippstufe ist ein asynchrones Schaltwerk. Durch vorgeschaltete NAND-Gatter mit Taktsignal entsteht daraus ein getaktetes RS-Flip-Flop. Erst die Taktung macht das Verhalten berechenbar und unterdrückt unkontrolliertes Schwingen.

## Bild

Ein Schaltwerk ist ein Schaltnetz mit Gedächtnis: Der aktuelle Zustand wird über eine Rückkopplung oder ein Flip-Flop gehalten und zusammen mit den Eingaben verarbeitet. Der Takt gibt vor, wann der neue Zustand übernommen wird. Ohne Takt kann eine Rückkopplung dagegen unkontrolliert schwingen, weil die Laufzeiten der Gatter das Ergebnis bestimmen.

## Beispiele

> [!example] NAND-Kippstufe als 1-Bit-Speicher
> Zwei NAND-Gatter sind über Kreuz verbunden. Für die Eingänge $(R,S) = (0,1)$ wird der Ausgang $P$ auf 1 gesetzt, für $(1,0)$ auf 0, und für $(1,1)$ bleibt der vorherige Wert erhalten. Damit hat die Schaltung zwei stabile Zustände und speichert ein Bit. Die Eingabe $(0,0)$ ist gesperrt, weil dann beide Ausgänge auf 1 gehen.

> [!example] Getaktetes RS-Flip-Flop
> Werden $R$ und $S$ über je ein NAND-Gatter mit dem Taktsignal $T$ geführt, kann der Zustand nur bei aktivem Takt wechseln. Die Zustandstabelle ist dann: $(R,S) = (0,0)$ hält, $(0,1)$ setzt auf 1, $(1,0)$ setzt auf 0, $(1,1)$ ist nicht erlaubt. Das ist ein synchrones Schaltwerk mit zwei Zuständen.

> [!example] Serienaddierer
> Ein Volladdierer addiert zwei Bitströme von der niederwertigsten Stelle aus. Sein Ausgangsübertrag wird in einem Flip-Flop gespeichert und im nächsten Takt als $c_{\mathrm{in}}$ zurückgeführt. Der Zustand ist genau dieses eine Übertragsbit. Der Serienaddierer ist damit ein Schaltwerk, obwohl der Volladdierer selbst ein Schaltnetz ist.

> [!failure] Flimmerschaltung als Speicher
> Eine einzelne Rückkopplung über ein NICHT-Gatter und ein ODER-Gatter hat keinen stabilen Zustand, sondern schwingt bei konstanten Eingaben. Sie ist zwar ein Schaltwerk, aber kein brauchbarer Speicher. Ein Speicher braucht mindestens zwei stabile Zustände, zwischen denen kontrolliert gewechselt werden kann.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Ein Schaltwerk als Automaten modellieren: Zustände, Eingaben, Ausgaben und Übergänge angeben.
- **Aufgabentyp:** Zustandstabelle eines Flip-Flops aufstellen und daraus die Übergänge ablesen.
- **Falle:** Du behandelst ein Schaltwerk wie ein Schaltnetz und erwartest, dass der Ausgang sofort aus den Eingaben folgt. Der gespeicherte Zustand wirkt mit.
- **Falle:** Du verwechselst Mealy und Moore. Bei Mealy steht die Ausgabe an der Kante, bei Moore am Zustand.
- **Falle:** Du ignorierst den Takt. Ohne Takt ist das Verhalten von den Laufzeiten abhängig und damit nicht durch eine reine Zustandstabelle beschrieben.
- **Falle:** Du hältst jede Rückkopplung für einen Speicher. Erst stabile Zustände und eine kontrollierte Ansteuerung machen daraus einen Speicher.
- **Falle:** Du zählst den Zustand als Eingabe. Der Zustand ist intern gespeichert; die Eingabe kommt von außen.

## Selbsttest

> [!question]- Worin unterscheidet sich ein Schaltwerk von einem Schaltnetz?
> Ein Schaltnetz ist kreisfrei und hat keinen Zustand; sein Ausgang ist eine Funktion der aktuellen Eingaben. Ein Schaltwerk speichert einen Zustand und verarbeitet ihn zusammen mit den Eingaben.

> [!question]- Warum ist ein getaktetes Flip-Flop besser analysierbar als eine ungetaktete Kippstufe?
> Weil der Zustandswechsel nur zu definierten Taktzeitpunkten erfolgt. Die Gatterlaufzeiten innerhalb des Takts beeinflussen dann nicht mehr die Reihenfolge der Zustandsänderungen.

> [!question]- Ist ein Serienaddierer ein Schaltnetz oder ein Schaltwerk?
> Ein Schaltwerk. Der Volladdierer ist ein Schaltnetz, aber das gespeicherte Übertragsbit macht die Gesamtschaltung zustandsbehaftet.

## Verknüpfungen

- Braucht: [[Schaltnetz]], [[Bistabile Kippstufe]]
- Führt zu: [[Zustandsautomat]]
- In Sisyphus: `ws26/RS/Vorlesungen/VL07.pdf`

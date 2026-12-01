---
title: "Prädikat"
aliases: ["predicate", "Prädikate", "Prädikatssymbol", "Relationssymbol"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. C.1 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_C1_Grundlagen-der-Praedikatenlogik.pdf"
requires: ["[[Relation]]", "[[Kartesisches Produkt]]"]
leads_to: ["[[Prädikatenlogische Formel]]", "[[Struktur]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. C.1 (WS26/27)

# Prädikat

**In einem Satz.** Ein Prädikat ist eine Eigenschaft oder Beziehung, die auf Objekte zutrifft oder nicht.

## Lesen & Schreiben

- Liest man: „$D(x)$“ als „$x$ ist Bewohner von Schloss Dreadsbury“, „$K(x,y)$“ als „$x$ hat $y$ ermordet“.
- Symbole: $D, K, H, R$ sind Prädikatssymbole, die Argumente stehen in Klammern und werden durch Komma getrennt: $R(t_1,\dots,t_k)$.
- $k$ heißt **Stelligkeit** des Prädikats; $D$ ist 1-stellig, $K$ ist 2-stellig.
- Synonyme: Prädikatssymbol, Relationssymbol · englisch: predicate, relation symbol
- Nicht verwechseln mit: [[Relation]] — die Relation ist die konkrete Menge von Tupeln in einer Struktur, das Prädikatssymbol steht in der Formel dafür.

## Definition

> [!abstract] Prädikat
> Ein $k$-stelliges Prädikat über einer Grundmenge $A$ ist eine Teilmenge $R \subseteq A^k$. In Formeln steht ein Prädikatssymbol $R$ für eine solche Teilmenge; die Formel $R(t_1,\dots,t_k)$ ist wahr, wenn das Tupel der Werte von $t_1,\dots,t_k$ in $R$ liegt.
>
> Bestandteile:
> - **Stelligkeit** $k$: Anzahl der Argumente. Sie gehört zum Symbol und wird in der Signatur festgelegt.
> - **Argumente** $t_1,\dots,t_k$: Terme, die Objekte der Grundmenge bezeichnen; keine Formeln.
> - **Wahrheitswert**: Nach Einsetzen konkreter Objekte ist der Ausdruck wahr oder falsch. Ein Prädikat allein ist daher noch keine Aussage.

> [!info] Varianten
> Die Vorlesung nennt Relationssymbole auch Prädikatssymbole und Prädikate; der Name „Prädikatenlogik“ stammt aus dieser Tradition. In Formeln wird $R(x,y)$ geschrieben, nicht $(x,y) \in R$. Ein 0-stelliges Prädikat ist als Teilmenge von $A^0$ entweder $\emptyset$ oder $\{()\}$ und wirkt wie eine Wahrheitskonstante (Ergänzung; in C.1 ist $k=0$ nur als Sonderfall zugelassen).

## Bild

Ein Prädikat ist ein Formular mit $k$ Feldern und einem Stempel „wahr“ oder „falsch“: Man füllt die Felder mit Objekten, dann entscheidet die konkrete Relation, welcher Stempel fällt. Die Stelligkeit ist die Zahl der Felder — sie steht am Formular, nicht an der Ausfüllung. Deshalb ist $K(x)$ kein 2-stelliges Prädikat mit einem vergessenen Argument, sondern ein anderes Symbol.

## Beispiele

> [!example] Ein Bewohner sein
> Sei $U = \{\text{Agatha}, \text{Ben}, \text{Chris}, \text{Diana}\}$ und $D = \{\text{Agatha}, \text{Ben}, \text{Chris}\}$. Dann ist $D$ ein 1-stelliges Prädikat, also $D \subseteq U$. Es gilt $D(\text{Agatha})$, aber nicht $D(\text{Diana})$; Diana wohnt nicht im Schloss.

> [!example] Eine Beziehung mit Richtung
> Sei $K = \{(\text{Agatha},\text{Ben}), (\text{Chris},\text{Diana})\}$ die 2-stellige Relation „hat ermordet“. Dann ist $K(\text{Agatha},\text{Ben})$ wahr und $K(\text{Ben},\text{Agatha})$ falsch. Die Reihenfolge der Argumente ist Teil der Bedeutung, nicht Schreibweise.

> [!example] Ordnung auf den natürlichen Zahlen
> Über $A = \mathbb{N}$ ist $R = \{(m,n) \in \mathbb{N}^2 \mid m < n\}$ ein 2-stelliges Prädikat. Die Formel $\forall x \exists y\, R(x,y)$ besagt: Zu jeder Zahl gibt es eine größere. Sie ist in dieser Struktur wahr, weil $y = x+1$ gewählt werden kann.

> [!failure] Kein Prädikat
> $f(x) = x+1$ ist kein Prädikat, sondern eine Funktion: Sie liefert ein Objekt, keinen Wahrheitswert. Ebenso ist $x+1$ kein Prädikat, weil nach dem Einsetzen kein wahr/falsch entsteht.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Einen Satz der Form „Jeder Student liest ein Buch“ formalisieren — Prädikate wählen, Stelligkeit festlegen, Argumente in der Reihenfolge der Beziehung einsetzen.
- **Falle:** Stelligkeit aus dem Kontext raten. $D$ aus dem Dreadsbury-Beispiel ist 1-stellig; ein zweites Argument macht daraus ein anderes Symbol.
- **Falle:** Argumente vertauschen. „$x$ hasst $y$“ und „$y$ hasst $x$“ sind verschiedene Formeln, auch wenn beide Prädikate $H$ heißen.
- **Falle:** Prädikat und Funktion verwechseln. Ein Prädikat liefert wahr/falsch, eine Funktion ein Element der Grundmenge; nur das Prädikat darf direkt in einer Formel stehen.
- **Falle:** Prädikatssymbol und konkrete Relation gleichsetzen. Das Symbol $R$ allein hat keinen Inhalt; erst eine Struktur legt $R^A$ fest.

## Selbsttest

> [!question]- Ist „$x$ ist größer als 3“ ein 1-stelliges oder ein 2-stelliges Prädikat?
> 1-stellig, wenn $3$ als Konstante im Symbol steckt: $G(x)$. Soll die Zahl ein Argument sein, braucht man das 2-stellige Prädikat $R(x,y)$ mit $R = \{(m,n) \mid m > n\}$.

> [!question]- Warum ist $K(\text{Ben})$ keine wohlgeformte Formel, wenn $K$ 2-stellig ist?
> Die Stelligkeit ist Teil der Signatur. $K$ verlangt zwei Terme; mit einem Argument ist der Ausdruck nach der Syntaxdefinition nicht bildbar.

> [!question]- Kann ein Prädikat ohne Grundmenge einen Wahrheitswert liefern?
> Nein. Erst die Struktur legt fest, welche Tupel in der Relation liegen. Dasselbe Symbol kann über $\mathbb{N}$ etwas anderes bedeuten als über einer Personenmenge.

## Verknüpfungen

- Braucht: [[Relation]], [[Kartesisches Produkt]]
- Führt zu: [[Prädikatenlogische Formel]], [[Struktur]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_C1_Grundlagen-der-Praedikatenlogik.pdf`

---
title: Determinantenregeln
aliases: ["determinant rules", "Rechenregeln für Determinanten", "Multiplikativität"]
tags: [math/linalg]
status: draft
source: "MafI1 WS25, VL16 / VL17 / VL18 (GTUW-Notizen, werden neu geschrieben)"
sisyphus: ""
provenance: ["GodTierUniWork/20_Projects/WS25_MaFI1/Vorlesung/VL16_Determinante.md", "GodTierUniWork/20_Projects/WS25_MaFI1/Vorlesung/VL17_Berechnung_Determinanten.md", "GodTierUniWork/20_Projects/WS25_MaFI1/Vorlesung/VL18_Determinante_Produkt.md"]
requires: ["[[Determinante]]", "[[Entwicklungssatz]]", "[[Rang]]"]
leads_to: ["[[Eigenwert]]", "[[Inverse Matrix]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 WS25, VL16 / VL17 / VL18 (GTUW-Notizen, werden neu geschrieben)

# Determinantenregeln

**In einem Satz.** Die Determinante ist multilinear und alternierend, verschwindet bei linearer Abhängigkeit und multipliziert sich bei Produkten.

## Lesen & Schreiben

- Liest man: „Determinante ist multilinear“, „alternierend“, „$\det(AB) = \det(A)\det(B)$“
- Symbole: $\det(A)$, $\det(AB)$, $\det(A^{\mathsf{T}})$, $\det(A^{-1})$, $P_{ij}$, $Q_{\lambda i}$, $R_{\lambda i j}$
- Englisch: determinant rules · Nicht verwechseln mit: [[Entwicklungssatz]] — der liefert einen Rechenweg, die Regeln liefern Umformungen ohne Neuentwicklung

## Definition

> [!abstract] Determinantenregeln
> Sei $A \in \mathbb{K}^{n \times n}$. Die Determinante ist durch drei Axiome eindeutig festgelegt:
> 1. **Normiert:** $\det(E_n) = 1$.
> 2. **Multilinear:** $\det$ ist linear in jeder einzelnen Spalte, wenn die übrigen fest bleiben.
> 3. **Alternierend:** Vertauschen zweier Spalten ändert das Vorzeichen; zwei gleiche Spalten erzwingen $\det(A) = 0$.
>
> Daraus folgen:
> - **Additionsregel:** Addiert man ein Vielfaches einer Spalte zu einer anderen, bleibt $\det(A)$ unverändert.
> - **Skalierung:** Multiplikation einer Spalte mit $c$ multipliziert $\det(A)$ mit $c$; insgesamt $\det(cA) = c^n \det(A)$.
> - **Produkt (VL18):** $\det(AB) = \det(A)\det(B)$.
> - **Transposition:** $\det(A^{\mathsf{T}}) = \det(A)$; alle Spaltenregeln gelten auch für Zeilen.
> - **Dreiecksform:** Bei oberer oder unterer Dreiecksmatrix ist $\det(A)$ das Produkt der Diagonaleinträge.
> - **Inverse und Potenzen:** $\det(A^{-1}) = 1/\det(A)$ und $\det(A^k) = \det(A)^k$.
> - **Ähnlichkeit:** $\det(T^{-1}AT) = \det(A)$.
> - **Blockdreiecksform:** $\det \begin{pmatrix} A & * \\ 0 & B \end{pmatrix} = \det(A)\det(B)$.
>
> Für die Elementarmatrizen gilt $\det(P_{ij}) = -1$, $\det(Q_{\lambda i}) = \lambda$ und $\det(R_{\lambda i j}) = 1$. Sind die Spalten linear abhängig, so ist $\det(A) = 0$; insbesondere ist $\det(A) \neq 0$ genau dann, wenn die Spalten eine [[Basis]] von $\mathbb{K}^n$ bilden.

## Bild

Eine Determinante misst einen Volumenfaktor. Hintereinander ausgeführte Abbildungen multiplizieren ihre Faktoren — das ist der Multiplikationssatz. Eine Scherung verschiebt eine Kante parallel zu einer anderen und ändert das Volumen nicht — das ist die Additionsregel. Das Vertauschen zweier Kanten spiegelt das Parallelotop und dreht die Orientierung — das ist das Vorzeichen. Fällt eine Kante in die Ebene der anderen, wird das Volumen null — das ist die lineare Abhängigkeit.

## Beispiele

> [!example] Gauß bis zur Dreiecksform
> $$ A = \begin{pmatrix} 1 & 2 & 3 \\ 2 & 5 & 8 \\ 3 & 8 & 14 \end{pmatrix}. $$
> $Z_2 \leftarrow Z_2 - 2Z_1$ und $Z_3 \leftarrow Z_3 - 3Z_1$ ändern $\det(A)$ nicht:
> $$ \begin{pmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \\ 0 & 2 & 5 \end{pmatrix}. $$
> Dann $Z_3 \leftarrow Z_3 - 2Z_2$ ergibt die obere Dreiecksmatrix mit Diagonale $1,1,1$. Also $\det(A) = 1$.

> [!example] Produktregel
> Mit $A = \begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}$ und $B = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ ist $\det(A) = 6$, $\det(B) = 1$. Nachrechnen liefert $AB = \begin{pmatrix} 2 & 2 \\ 0 & 3 \end{pmatrix}$ und $\det(AB) = 6 = 6 \cdot 1$.

> [!example] Elementarmatrizen
> Vertauschen der Zeilen $1$ und $2$ in $E_3$ ergibt $P_{12}$ mit $\det(P_{12}) = -1$. Skalieren der zweiten Zeile mit $5$ ergibt $Q_{5,2}$ mit $\det(Q_{5,2}) = 5$. Addieren des $3$-fachen der ersten zur dritten Zeile ergibt $R_{\lambda i j}$ mit $\lambda=3$, $i=1$, $j=3$ und $\det(R_{\lambda i j}) = 1$. Die drei Faktoren entsprechen genau den drei Umformungstypen aus VL17.

> [!failure] Falsche Additivität
> $\det(A+B) = \det(A) + \det(B)$ ist kein Satz, sondern ein häufiger Fehler. Schon $A = B = E_2$ widerlegt ihn: $\det(2E_2) = 4$, aber $\det(E_2) + \det(E_2) = 2$. Multilinear heißt „linear in einer Spalte“, nicht „additiv in der Matrix“.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Determinante durch Zeilenumformungen auf Dreiecksform bringen — nur die Additionsregel verwenden, dann die Diagonale multiplizieren.
- **Falle:** Zeilentausch ist erlaubt, kostet aber ein Vorzeichen. Wer tauscht und das nicht notiert, erhält $-\det(A)$.
- **Falle:** Eine Zeile mit $c$ zu multiplizieren ist **keine** erlaubte Umformung ohne Buchführung; sie ändert die Determinante um den Faktor $c$.
- **Falle:** Aus $\det(AB) = \det(A)\det(B)$ folgt nicht $AB = BA$. Die Determinanten sind gleich, die Matrizen im Allgemeinen nicht.
- **Falle:** $\det(A) \neq 0$ ist äquivalent zur Invertierbarkeit, nicht zu „alle Einträge ungleich null“. Eine Matrix mit vielen Nullen kann invertierbar sein.

## Selbsttest

> [!question]- Warum ändert das Addieren eines Spaltenvielfachen die Determinante nicht?
> Die neue Spalte ist $S_i + cS_k$. Nach Multilinearität zerfällt die Determinante in $\det(\dots,S_i,\dots) + c\det(\dots,S_k,\dots)$. Der zweite Term hat zwei gleiche Spalten und ist null.

> [!question]- Was folgt aus $\det(A) = 0$ für die Spalten?
> Sie sind linear abhängig. Damit ist $\operatorname{rg}(A) < n$, das Bild hat kleinere Dimension, und $A$ ist nicht invertierbar.

> [!question]- Ist $\det(A^{-1})$ bestimmbar, ohne $A^{-1}$ zu berechnen?
> Ja: Aus $AA^{-1} = E_n$ und dem Multiplikationssatz folgt $\det(A)\det(A^{-1}) = 1$, also $\det(A^{-1}) = 1/\det(A)$ — sofern $\det(A) \neq 0$.

## Verknüpfungen

- Braucht: [[Determinante]], [[Entwicklungssatz]], [[Rang]]
- Führt zu: [[Eigenwert]], [[Inverse Matrix]]
- In Sisyphus: —
- Vorlesung: `GodTierUniWork/20_Projects/WS25_MaFI1/Vorlesung/VL16_Determinante.md`, `GodTierUniWork/20_Projects/WS25_MaFI1/Vorlesung/VL17_Berechnung_Determinanten.md`, `GodTierUniWork/20_Projects/WS25_MaFI1/Vorlesung/VL18_Determinante_Produkt.md`

---
title: Glossar
aliases: [Glossary, Definitionen]
tags: [meta]
status: draft
---

> [!warning]- Ungeprüft · draft
> Saat für den Pilot. Erst nach T1 (gegen Vorlesung gelesen) wird der Banner entfernt.

# Glossar — kanonische Ein-Satz-Definitionen

> [!info] Regel
> Der Satz hier ist **verbindlich**. Die erste Zeile jeder Konzeptnotiz unter *In einem Satz* ist dieser Satz, wörtlich. Weicht eine Notiz ab, ist die Notiz falsch — nicht das Glossar.
>
> Saat für den Pilot: 32 Begriffe. Die Spine-Phase erweitert auf ~180.

## Fundament

| Begriff | Kanonischer Satz |
|---|---|
| [[Menge]] | Eine Menge ist eine Zusammenfassung unterscheidbarer Objekte, ohne Reihenfolge und ohne Mehrfachzählung. |
| [[Tupel]] | Ein $n$-Tupel ist eine geordnete Liste von $n$ Objekten; $(1,2) \neq (2,1)$. |
| [[Abbildung]] | Eine Abbildung $f \colon A \to B$ ordnet jedem $a \in A$ genau ein $f(a) \in B$ zu. |
| [[Injektiv]] | Injektiv heißt: aus $f(a) = f(a')$ folgt $a = a'$. |
| [[Surjektiv]] | Surjektiv heißt: jedes $b \in B$ wird von mindestens einem $a \in A$ getroffen. |
| [[Bijektiv]] | Bijektiv heißt injektiv und surjektiv, also umkehrbar. |
| [[Relation]] | Eine Relation auf $A$ ist eine Teilmenge von $A \times A$. |
| [[Äquivalenzrelation]] | Eine Äquivalenzrelation ist reflexiv, symmetrisch und transitiv. |
| [[Körper]] | Ein Körper ist eine Menge mit zwei Verknüpfungen, in der man addieren, subtrahieren, multiplizieren und — außer durch 0 — dividieren kann. |
| [[Gruppe]] | Eine Gruppe ist eine Menge mit einer assoziativen Verknüpfung, einem neutralen Element und inversen Elementen. |

## Lineare Algebra

| Begriff | Kanonischer Satz |
|---|---|
| [[Vektor]] | Ein Vektor ist ein Element eines Vektorraums. |
| [[Vektorraum]] | Ein Vektorraum ist eine abelsche Gruppe, auf der zusätzlich ein Körper skalar multipliziert, verträglich mit den Körpergesetzen. |
| [[Untervektorraum]] | Ein Untervektorraum ist eine Teilmenge eines Vektorraums, die den Nullvektor enthält und unter Addition und Skalarmultiplikation abgeschlossen ist. |
| [[Linearkombination]] | Eine Linearkombination von $\mathbf{v}_1,\dots,\mathbf{v}_k$ ist $\lambda_1\mathbf{v}_1 + \dots + \lambda_k\mathbf{v}_k$ mit Skalaren $\lambda_i$. |
| [[Spann]] | Der Spann einer Menge $S$ ist die Menge aller endlichen Linearkombinationen von Vektoren aus $S$. |
| [[Lineare Unabhängigkeit]] | Die Vektoren $\mathbf{v}_1,\dots,\mathbf{v}_k$ sind linear unabhängig, wenn $\lambda_1\mathbf{v}_1+\dots+\lambda_k\mathbf{v}_k=\mathbf{0}$ nur mit allen $\lambda_i=0$ gilt. |
| [[Erzeugendensystem]] | Ein Erzeugendensystem eines Vektorraums ist eine Menge, deren Spann der ganze Raum ist. |
| [[Basis]] | Eine Basis ist ein linear unabhängiges Erzeugendensystem. |
| [[Dimension]] | Die Dimension ist die Anzahl der Vektoren in einer Basis. |
| [[Koordinaten bezüglich einer Basis]] | Die Koordinaten eines Vektors bezüglich einer Basis sind die eindeutigen Skalare, mit denen er als Linearkombination der Basisvektoren dargestellt wird. |
| [[Lineares Gleichungssystem]] | Ein lineares Gleichungssystem ist eine Menge linearer Gleichungen in denselben Unbekannten. |
| [[Matrix]] | Eine Matrix ist ein rechteckiges Schema von Skalaren, das eine lineare Abbildung beschreibt. |
| [[Lineare Abbildung]] | Eine lineare Abbildung ist eine Abbildung zwischen Vektorräumen, die Addition und Skalarmultiplikation erhält. |
| [[Kern]] | Der Kern einer linearen Abbildung ist die Menge der Vektoren, die auf den Nullvektor abgebildet werden. |
| [[Bild]] | Das Bild einer linearen Abbildung ist die Menge aller Werte, die tatsächlich angenommen werden. |
| [[Rang]] | Der Rang einer Matrix ist die Dimension ihres Bildes. |
| [[Determinante]] | Die Determinante ist diejenige Zahl, die angibt, ob eine quadratische Matrix invertierbar ist und wie sie das Volumen skaliert. |
| [[Skalarprodukt]] | Das Skalarprodukt ordnet zwei Vektoren einen Skalar zu, der Längen und Winkel kodiert. |
| [[Norm]] | Die Norm eines Vektors ist seine Länge. |
| [[Orthogonalität]] | Zwei Vektoren sind orthogonal, wenn ihr Skalarprodukt 0 ist. |
| [[Eigenwert]] | Ein Eigenwert von $A$ ist ein $\lambda$, für das $A\mathbf{v} = \lambda\mathbf{v}$ mit $\mathbf{v} \neq \mathbf{0}$ gilt. |
| [[Eigenvektor]] | Ein Eigenvektor zu $\lambda$ ist ein Vektor $\mathbf{v} \neq \mathbf{0}$ mit $A\mathbf{v} = \lambda\mathbf{v}$. |
| [[Komplexe Zahlen]] | Die komplexen Zahlen sind $\mathbb{C} = \{a + bi \mid a,b \in \mathbb{R}\}$ mit $i^2 = -1$. |

## Stochastik

| Begriff | Kanonischer Satz |
|---|---|
| [[Wahrscheinlichkeitsraum]] | Ein Wahrscheinlichkeitsraum ist ein Tripel $(\Omega, \mathcal{F}, P)$ aus Ergebnismenge, Ereignisalgebra und Wahrscheinlichkeitsmaß. |
| [[Zufallsvariable]] | Eine Zufallsvariable ordnet jedem Ergebnis eine reelle Zahl zu. |
| [[Erwartungswert]] | Der Erwartungswert ist der mit den Wahrscheinlichkeiten gewichtete Mittelwert. |
| [[Varianz]] | Die Varianz ist der Erwartungswert der quadrierten Abweichung vom Erwartungswert. |

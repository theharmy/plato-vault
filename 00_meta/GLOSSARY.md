---
title: Glossar
aliases: [Glossary, Definitionen, Glossar]
tags: [meta]
status: draft
---

> [!warning]- Ungeprüft · draft
> Generiert aus `00_meta/plan/*.yml` — nicht von Hand editieren.

# Glossar — kanonische Ein-Satz-Definitionen

> [!info] Regel
> Der Satz hier ist **verbindlich**. Die erste Zeile jeder Konzeptnotiz unter
> *In einem Satz* ist dieser Satz, wörtlich. Weicht eine Notiz ab, ist die Notiz
> falsch — nicht das Glossar.
>
> 198 Einträge. Quelle: `00_meta/plan/`.

## Fundament

| Begriff | Kanonischer Satz |
|---|---|
| [[Aussage]] | Eine Aussage ist ein Satz, der entweder wahr oder falsch ist. |
| [[Junktor]] | Ein Junktor verknüpft Aussagen zu einer neuen Aussage. |
| [[Wahrheitstabelle]] | Eine Wahrheitstabelle listet für jede Belegung der Variablen den Wahrheitswert auf. |
| [[Tautologie]] | Eine Tautologie ist eine Formel, die unter jeder Belegung wahr ist. |
| [[Äquivalenz von Formeln]] | Zwei Formeln sind äquivalent, wenn sie unter jeder Belegung denselben Wahrheitswert haben. |
| [[Implikation]] | Die Implikation $A \Rightarrow B$ ist nur falsch, wenn $A$ wahr und $B$ falsch ist. |
| [[Kontraposition]] | Die Kontraposition von $A \Rightarrow B$ ist $\neg B \Rightarrow \neg A$ und ist dazu äquivalent. |
| [[Normalform]] | Eine Normalform ist eine standardisierte Darstellung einer Formel als Konjunktion von Disjunktionen oder umgekehrt. |
| [[Erfüllbarkeit]] | Eine Formel ist erfüllbar, wenn es mindestens eine Belegung gibt, unter der sie wahr ist. |
| [[Resolution]] | Resolution ist ein Beweisverfahren, das aus zwei Klauseln eine Resolvente bildet, bis die leere Klausel entsteht. |
| [[Erfüllbarkeitsäquivalente Umformung]] | Zwei Formeln sind erfüllbarkeitsäquivalent, wenn sie unter denselben Belegungen erfüllbar sind. |
| [[Hornformel]] | Eine Hornformel ist eine KNF, in der jede Klausel höchstens ein positives Literal enthält. |
| [[Markierungsalgorithmus]] | Der Markierungsalgorithmus testet Erfüllbarkeit von Hornformeln, indem er aus Fakten schrittweise alle erzwingbaren Variablen markiert. |
| [[Folgerung]] | Eine Formel $\varphi$ folgt aus einer Formelmenge $\Gamma$, wenn jede Belegung, die $\Gamma$ erfüllt, auch $\varphi$ erfüllt. |
| [[Beweisbarkeit]] | Eine Formel ist beweisbar, wenn sie sich mit den Regeln eines Kalküls aus den Axiomen herleiten lässt. |
| [[Vollständigkeitssatz]] | Der Vollständigkeitssatz besagt, dass jede allgemeingültige Formel auch beweisbar ist. |
| [[Endlichkeitssatz]] | Der Endlichkeitssatz besagt, dass eine Formelmenge genau dann erfüllbar ist, wenn jede endliche Teilmenge erfüllbar ist. |
| [[Modallogik]] | Die Modallogik erweitert die Aussagenlogik um Operatoren für Notwendigkeit und Möglichkeit. |
| [[Kripkestruktur]] | Eine Kripkestruktur ist ein gerichteter Graph mit einer Bewertung der Knoten durch Aussagenvariablen. |
| [[Modaloperator]] | Ein Modaloperator drückt aus, ob eine Aussage in allen oder in mindestens einem erreichbaren Zustand gilt. |
| [[Modallogische Äquivalenz]] | Zwei modallogische Formeln sind äquivalent, wenn sie in jeder Kripkestruktur an jedem Knoten denselben Wahrheitswert haben. |
| [[Modallogische Normalform]] | Eine modallogische Normalform bringt eine Formel in eine standardisierte Gestalt aus Literalen sowie Box- und Diamond-Ausdrücken. |
| [[Tableaukalkül]] | Ein Tableaukalkül ist ein Beweisverfahren, das eine Formel durch systematisches Zerlegen in Zweige auf Unerfüllbarkeit prüft. |
| [[Modallogisches Tableau]] | Das modallogische Tableau erweitert den Tableaukalkül um Regeln für Box und Diamond und arbeitet über erreichbare Knoten. |
| [[Korrektheit des Tableaukalküls]] | Korrektheit heißt: Was der Tableaukalkül als unerfüllbar ausweist, ist tatsächlich unerfüllbar. |
| [[Bisimulation]] | Eine Bisimulation ist eine Relation zwischen Kripkestrukturen, die Knoten mit denselben modallogischen Eigenschaften verbindet. |
| [[Bisimulationsspiel]] | Das Bisimulationsspiel ist ein Spiel, in dem ein Spieler Knoten angleicht und der andere einen Unterschied nachweist. |
| [[Einfaches Modell]] | Ein einfaches Modell ist ein endliches Baummodell; jede erfüllbare modallogische Formel besitzt eines. |
| [[Prädikat]] | Ein Prädikat ist eine Eigenschaft oder Beziehung, die auf Objekte zutrifft oder nicht. |
| [[Term]] | Ein Term ist ein Ausdruck, der ein Objekt des Definitionsbereichs bezeichnet. |
| [[Prädikatenlogische Formel]] | Eine prädikatenlogische Formel ist aus Termen, Prädikaten, Junktoren und Quantoren aufgebaut. |
| [[Struktur]] | Eine Struktur legt fest, welche Objekte es gibt und wie Prädikate und Funktionen auf ihnen interpretiert werden. |
| [[Freie und gebundene Variablen]] | Eine Variable ist gebunden, wenn sie in einem Quantor steht, sonst frei. |
| [[Substitution]] | Eine Substitution ersetzt freie Variablen durch Terme, wobei gebundene Variablen unberührt bleiben. |
| [[Beweis]] | Ein Beweis ist eine lückenlose Kette von Schlüssen von den Voraussetzungen zur Behauptung. |
| [[Direkter Beweis]] | Ein direkter Beweis leitet die Behauptung Schritt für Schritt aus den Voraussetzungen ab. |
| [[Fallunterscheidung]] | Eine Fallunterscheidung beweist eine Aussage, indem sie alle möglichen Fälle abdeckt und jeden einzeln beweist. |
| [[Widerspruchsbeweis]] | Ein Widerspruchsbeweis zeigt, dass die Negation der Behauptung zu einem Widerspruch führt. |
| [[Ringschluss]] | Ein Ringschluss beweist mehrere äquivalente Aussagen, indem er die Implikationen einmal im Kreis zeigt. |
| [[Vollständige Induktion]] | Vollständige Induktion beweist eine Aussage für alle natürlichen Zahlen durch Induktionsanfang und Induktionsschritt. |
| [[Starke Induktion]] | Starke Induktion darf im Induktionsschritt alle kleineren Fälle verwenden, nicht nur den unmittelbaren Vorgänger. |
| [[Strukturelle Induktion]] | Strukturelle Induktion beweist Aussagen über rekursiv aufgebaute Objekte entlang ihres Aufbaus. |
| [[Wohlordnung]] | Das Wohlordnungsprinzip besagt, dass jede nichtleere Menge natürlicher Zahlen ein kleinstes Element hat. |
| [[Schubfachprinzip]] | Das Schubfachprinzip besagt, dass bei mehr Objekten als Fächern mindestens ein Fach zwei Objekte enthält. |
| [[Diagonalisierung]] | Diagonalisierung konstruiert ein Objekt, das sich von jedem Element einer abzählbaren Liste in mindestens einer Stelle unterscheidet. |
| [[Menge]] | Eine Menge ist eine Zusammenfassung unterscheidbarer Objekte, ohne Reihenfolge und ohne Mehrfachzählung. |
| [[Mengenoperation]] | Schnitt, Vereinigung und Differenz verknüpfen Mengen elementweise. |
| [[Potenzmenge]] | Die Potenzmenge von $M$ ist die Menge aller Teilmengen von $M$. |
| [[Kartesisches Produkt]] | Das kartesische Produkt $A \times B$ ist die Menge aller geordneten Paare $(a,b)$ mit $a \in A$ und $b \in B$. |
| [[Tupel]] | Ein $n$-Tupel ist eine geordnete Liste von $n$ Objekten; $(1,2) \neq (2,1)$. |
| [[Mengenfamilie]] | Eine Mengenfamilie ist eine durch eine Indexmenge beschriftete Sammlung von Mengen. |
| [[Mengengesetze]] | De Morgan, Distributivität und Assoziativität gelten für Mengenoperationen wie für Junktoren. |
| [[Relation]] | Eine Relation auf $A$ ist eine Teilmenge von $A \times A$. |
| [[Äquivalenzrelation]] | Eine Äquivalenzrelation ist reflexiv, symmetrisch und transitiv. |
| [[Äquivalenzklasse]] | Die Äquivalenzklasse von $a$ ist die Menge aller Elemente, die zu $a$ äquivalent sind. |
| [[Ordnungsrelation]] | Eine Ordnungsrelation ist reflexiv, antisymmetrisch und transitiv. |
| [[Hüllen]] | Die Hülle einer Relation ist die kleinste Relation, die die geforderte Eigenschaft hat. |
| [[Abbildung]] | Eine Abbildung $f \colon A \to B$ ordnet jedem $a \in A$ genau ein $f(a) \in B$ zu. |
| [[Injektiv]] | Injektiv heißt: aus $f(a) = f(a')$ folgt $a = a'$. |
| [[Surjektiv]] | Surjektiv heißt: jedes $b \in B$ wird von mindestens einem $a \in A$ getroffen. |
| [[Bijektiv]] | Bijektiv heißt injektiv und surjektiv, also umkehrbar. |
| [[Komposition]] | Die Komposition $g \circ f$ wendet zuerst $f$ und dann $g$ an. |
| [[Umkehrabbildung]] | Die Umkehrabbildung $f^{-1}$ existiert genau dann, wenn $f$ bijektiv ist. |
| [[Bild und Urbild]] | Das Bild einer Menge ist die Menge der Funktionswerte, das Urbild die Menge der Argumente, die in sie abbilden. |
| [[Mächtigkeit]] | Die Mächtigkeit einer Menge ist die Anzahl ihrer Elemente. |
| [[Abzählbarkeit]] | Eine Menge ist abzählbar, wenn sie endlich ist oder sich bijektiv auf die natürlichen Zahlen abbilden lässt. |
| [[Cantors Diagonalargument]] | Cantors Diagonalargument zeigt, dass die reellen Zahlen nicht abzählbar sind. |
| [[Hilberts Hotel]] | Hilberts Hotel zeigt, dass eine unendliche Menge echt zu einer echten Teilmenge gleichmächtig sein kann. |
| [[Natürliche Zahlen]] | Die natürlichen Zahlen sind $0, 1, 2, \dots$ mit Addition und Multiplikation. |
| [[Teilbarkeit]] | Teilbarkeit: $a$ teilt $b$, wenn es ein $k$ mit $b = ka$ gibt. |
| [[Größter gemeinsamer Teiler]] | Der GGT zweier Zahlen ist der größte gemeinsame Teiler. |
| [[Primzahl]] | Eine Primzahl ist eine natürliche Zahl größer 1, die nur durch 1 und sich selbst teilbar ist. |
| [[Modulare Arithmetik]] | In der modularen Arithmetik rechnet man mit Resten, wobei $a \equiv b \pmod m$ gilt, wenn $m$ die Differenz teilt. |
| [[Gruppe]] | Eine Gruppe ist eine Menge mit einer assoziativen Verknüpfung, einem neutralen Element und inversen Elementen. |
| [[Ring]] | Ein Ring ist eine Menge mit Addition und Multiplikation, in der die Addition eine Gruppe bildet und die Distributivgesetze gelten. |
| [[Körper]] | Ein Körper ist eine Menge mit zwei Verknüpfungen, in der man addieren, subtrahieren, multiplizieren und — außer durch 0 — dividieren kann. |
| [[Komplexe Zahlen]] | Die komplexen Zahlen sind $\mathbb{C} = \{a + bi \mid a,b \in \mathbb{R}\}$ mit $i^2 = -1$. |
| [[Bruchrechnung]] | Brüche werden durch Erweitern auf einen Nenner gebracht und durch Multiplikation von Zähler und Nenner multipliziert. |
| [[Potenzen und Wurzeln]] | Potenzgesetze fassen wiederholte Multiplikation zusammen, Wurzeln sind ihre Umkehrung. |
| [[Logarithmen]] | Der Logarithmus beantwortet die Frage, mit welchem Exponenten man die Basis potenzieren muss. |
| [[Betrag]] | Der Betrag einer Zahl ist ihr Abstand zur Null. |
| [[Ungleichungen]] | Ungleichungen löst man wie Gleichungen, aber die Richtung dreht sich bei Multiplikation mit einer negativen Zahl. |
| [[Binomische Formeln]] | Die binomischen Formeln sind $(a+b)^2 = a^2+2ab+b^2$, $(a-b)^2 = a^2-2ab+b^2$ und $(a+b)(a-b) = a^2-b^2$. |
| [[Polynom]] | Ein Polynom ist eine endliche Summe $a_0+a_1x+\dots+a_nx^n$ mit Koeffizienten aus einem Körper. |
| [[Polynomdivision]] | Polynomdivision zerlegt ein Polynom in ein Vielfaches des Teilers plus einen Rest. |
| [[Summenzeichen]] | Das Summenzeichen $\sum_{i=1}^{n} a_i$ schreibt die Summe $a_1 + \dots + a_n$ abkürzend. |
| [[Produktzeichen]] | Das Produktzeichen $\prod_{i=1}^{n} a_i$ schreibt das Produkt $a_1 \cdots a_n$ abkürzend. |
| [[Indexshift]] | Ein Indexshift benennt den Laufindex um, ohne die Summe zu ändern. |
| [[Teleskopsumme]] | Eine Teleskopsumme ist eine Summe, in der sich aufeinanderfolgende Terme gegenseitig aufheben. |
| [[Doppelsumme]] | Eine Doppelsumme summiert über zwei Indizes; bei endlichen Grenzen ist die Reihenfolge egal. |
| [[Zählprinzip]] | Das Zählprinzip besagt, dass bei unabhängigen Entscheidungen die Anzahlen multipliziert werden. |
| [[Permutation]] | Eine Permutation ist eine Anordnung von $n$ unterscheidbaren Objekten; es gibt $n!$ davon. |
| [[Kombination]] | Eine Kombination ist eine Auswahl ohne Reihenfolge; es gibt $\binom{n}{k}$ davon. |
| [[Binomialkoeffizient]] | Der Binomialkoeffizient $\binom{n}{k}$ zählt die $k$-elementigen Teilmengen einer $n$-elementigen Menge. |
| [[Inklusion-Exklusion]] | Inklusion-Exklusion zählt Vereinigungen, indem Überlappungen abgezogen und mehrfache Überlappungen wieder addiert werden. |
| [[Graph]] | Ein Graph besteht aus Knoten und Kanten zwischen ihnen. |
| [[Grad]] | Der Grad eines Knotens ist die Anzahl der Kanten, die ihn berühren. |
| [[Weg und Zyklus]] | Ein Weg ist eine Folge benachbarter Knoten, ein Zyklus ein Weg, der zum Start zurückkehrt. |
| [[Baum]] | Ein Baum ist ein zusammenhängender Graph ohne Zyklus. |
| [[Spannbaum]] | Ein Spannbaum ist ein Baum, der alle Knoten des Graphen enthält. |
| [[Kürzeste Wege]] | Kürzeste Wege berechnen den minimalen Abstand zwischen Knoten, etwa mit dem Algorithmus von Dijkstra. |
| [[Zusammenhang]] | Ein Graph ist zusammenhängend, wenn zwischen je zwei Knoten ein Weg existiert. |
| [[O-Notation]] | Die O-Notation beschreibt eine obere Schranke für das Wachstum einer Funktion bis auf konstante Faktoren. |
| [[Landau-Familien]] | $\Omega$, $\Theta$ und $o$ beschreiben untere Schranken, exaktes Wachstum und echtes Kleinersein. |
| [[Rekurrenz]] | Eine Rekurrenz definiert eine Folge durch frühere Glieder. |
| [[Master-Theorem]] | Das Master-Theorem löst Rekurrenzen der Form $T(n) = aT(n/b) + f(n)$ in drei Fällen. |

## Lineare Algebra

| Begriff | Kanonischer Satz |
|---|---|
| [[Vektor]] | Ein Vektor ist ein Element eines Vektorraums. |
| [[Vektorraum]] | Ein Vektorraum ist eine abelsche Gruppe, auf der zusätzlich ein Körper skalar multipliziert, verträglich mit den Körpergesetzen. |
| [[Untervektorraum]] | Ein Untervektorraum ist eine Teilmenge eines Vektorraums, die den Nullvektor enthält und unter Addition und Skalarmultiplikation abgeschlossen ist. |
| [[Linearkombination]] | Eine Linearkombination von $\mathbf{v}_1,\dots,\mathbf{v}_k$ ist $\lambda_1\mathbf{v}_1 + \dots + \lambda_k\mathbf{v}_k$ mit Skalaren $\lambda_i$. |
| [[Spann]] | Der Spann einer Menge $S$ ist die Menge aller endlichen Linearkombinationen von Vektoren aus $S$. |
| [[Erzeugendensystem]] | Ein Erzeugendensystem eines Vektorraums ist eine Menge, deren Spann der ganze Raum ist. |
| [[Lineare Unabhängigkeit]] | Die Vektoren $\mathbf{v}_1,\dots,\mathbf{v}_k$ sind linear unabhängig, wenn $\lambda_1\mathbf{v}_1+\dots+\lambda_k\mathbf{v}_k=\mathbf{0}$ nur mit allen $\lambda_i=0$ gilt. |
| [[Basis]] | Eine Basis ist ein linear unabhängiges Erzeugendensystem. |
| [[Dimension]] | Die Dimension ist die Anzahl der Vektoren in einer Basis. |
| [[Koordinaten bezüglich einer Basis]] | Die Koordinaten eines Vektors bezüglich einer Basis sind die eindeutigen Skalare, mit denen er als Linearkombination der Basisvektoren dargestellt wird. |
| [[Basiswechsel]] | Ein Basiswechsel rechnet Koordinaten von einer Basis in eine andere um. |
| [[Austauschsatz]] | Der Austauschsatz besagt, dass man Vektoren eines Erzeugendensystems gegen linear unabhängige Vektoren austauschen kann, ohne die Erzeugendeneigenschaft zu verlieren. |
| [[Lineares Gleichungssystem]] | Ein lineares Gleichungssystem ist eine Menge linearer Gleichungen in denselben Unbekannten. |
| [[Gauß-Verfahren]] | Das Gauß-Verfahren formt ein Gleichungssystem durch elementare Zeilenumformungen in Stufenform um, ohne die Lösungsmenge zu ändern. |
| [[Lösungsmenge]] | Die Lösungsmenge eines linearen Gleichungssystems ist entweder leer, ein einzelner Punkt oder ein affiner Unterraum. |
| [[Homogenes System]] | Ein homogenes System hat die rechte Seite 0, und seine Lösungsmenge ist ein Untervektorraum. |
| [[Matrix]] | Eine Matrix ist ein rechteckiges Schema von Skalaren, das eine lineare Abbildung beschreibt. |
| [[Matrizenmultiplikation]] | Die Matrizenmultiplikation verknüpft Abbildungen: $(AB)\mathbf{v} = A(B\mathbf{v})$. |
| [[Inverse Matrix]] | Die inverse Matrix $A^{-1}$ macht die Abbildung rückgängig; sie existiert genau dann, wenn $\det A \neq 0$. |
| [[Transponierte]] | Die Transponierte $A^{\mathsf{T}}$ vertauscht Zeilen und Spalten. |
| [[Elementare Umformung]] | Eine elementare Umformung ist das Vertauschen von Zeilen oder Spalten, die Multiplikation mit einem Skalar ungleich 0 oder die Addition eines Vielfachen einer Zeile zu einer anderen. |
| [[Elementarmatrix]] | Eine Elementarmatrix entsteht aus der Einheitsmatrix durch eine einzelne Zeilenumformung. |
| [[Lineare Abbildung]] | Eine lineare Abbildung ist eine Abbildung zwischen Vektorräumen, die Addition und Skalarmultiplikation erhält. |
| [[Darstellungsmatrix]] | Die Darstellungsmatrix einer linearen Abbildung enthält die Bilder der Basisvektoren als Spalten. |
| [[Kern]] | Der Kern einer linearen Abbildung ist die Menge der Vektoren, die auf den Nullvektor abgebildet werden. |
| [[Bild]] | Das Bild einer linearen Abbildung ist die Menge aller Werte, die tatsächlich angenommen werden. |
| [[Rang]] | Der Rang einer Matrix ist die Dimension ihres Bildes. |
| [[Rangsatz]] | Der Rangsatz besagt $\dim V = \dim \ker f + \dim \operatorname{im} f$. |
| [[Isomorphismus]] | Ein Isomorphismus ist eine bijektive lineare Abbildung. |
| [[Determinante]] | Die Determinante ist diejenige Zahl, die angibt, ob eine quadratische Matrix invertierbar ist und wie sie das Volumen skaliert. |
| [[Entwicklungssatz]] | Der Entwicklungssatz berechnet die Determinante durch Entwicklung nach einer Zeile oder Spalte. |
| [[Determinantenregeln]] | Die Determinante ist multilinear und alternierend, verschwindet bei linearer Abhängigkeit und multipliziert sich bei Produkten. |
| [[Eigenwert]] | Ein Eigenwert von $A$ ist ein $\lambda$, für das $A\mathbf{v} = \lambda\mathbf{v}$ mit $\mathbf{v} \neq \mathbf{0}$ gilt. |
| [[Eigenvektor]] | Ein Eigenvektor zu $\lambda$ ist ein Vektor $\mathbf{v} \neq \mathbf{0}$ mit $A\mathbf{v} = \lambda\mathbf{v}$. |
| [[Charakteristisches Polynom]] | Das charakteristische Polynom ist $\det(A - \lambda I)$; seine Nullstellen sind die Eigenwerte. |
| [[Diagonalisierbarkeit]] | Eine Matrix ist diagonalisierbar, wenn sie eine Basis aus Eigenvektoren besitzt. |
| [[Vielfachheiten]] | Die algebraische Vielfachheit ist die Nullstellenordnung im charakteristischen Polynom, die geometrische die Dimension des Eigenraums. |
| [[Skalarprodukt]] | Das Skalarprodukt ordnet zwei Vektoren einen Skalar zu, der Längen und Winkel kodiert. |
| [[Norm]] | Die Norm eines Vektors ist seine Länge. |
| [[Orthogonalität]] | Zwei Vektoren sind orthogonal, wenn ihr Skalarprodukt 0 ist. |
| [[Orthonormalbasis]] | Eine Orthonormalbasis ist eine Basis aus paarweise orthogonalen Vektoren der Länge 1. |
| [[Gram-Schmidt]] | Gram-Schmidt erzeugt aus einer Basis schrittweise eine Orthonormalbasis. |
| [[Projektion]] | Die Projektion eines Vektors auf einen Unterraum ist der nächstgelegene Punkt dieses Unterraums. |
| [[Orthogonale Matrix]] | Eine orthogonale Matrix erhält Längen und Winkel; ihre Spalten bilden eine Orthonormalbasis. |

## Rechnerstrukturen

| Begriff | Kanonischer Satz |
|---|---|
| [[Schaltnetz]] | Ein Schaltnetz ist eine Schaltung aus Gattern, deren Ausgänge eindeutig durch die aktuellen Eingänge bestimmt sind. |
| [[Gatter]] | Ein Gatter ist ein Bauelement, das eine boolesche Grundfunktion wie AND, OR oder NOT realisiert. |
| [[Addierer]] | Ein Addierer ist ein Schaltnetz, das zwei Binärzahlen bitweise addiert und den Übertrag weiterreicht. |
| [[Karnaugh-Veitch-Diagramm]] | Ein Karnaugh-Veitch-Diagramm ist eine tabellarische Anordnung der Wahrheitstabelle, in der benachbarte Einsen zu Blöcken zusammengefasst werden. |
| [[Quine-McCluskey]] | Das Verfahren von Quine-McCluskey minimiert boolesche Funktionen systematisch durch wiederholtes Zusammenfassen von Termen, die sich in genau einem Bit unterscheiden. |
| [[Programmierbare Bausteine]] | Programmierbare Bausteine sind Chips, deren interne AND-/OR-Verknüpfungen nachträglich festgelegt werden können. |
| [[Schaltwerk]] | Ein Schaltwerk ist eine Schaltung mit Speicherzuständen, deren Ausgänge von Eingängen und aktuellem Zustand abhängen. |
| [[Bistabile Kippstufe]] | Eine bistabile Kippstufe ist eine Schaltung mit zwei stabilen Zuständen, die ein Bit speichert. |
| [[Zustandsautomat]] | Ein Zustandsautomat beschreibt ein Schaltwerk durch Zustände, Eingaben, Ausgaben und Übergänge. |

## Stochastik

| Begriff | Kanonischer Satz |
|---|---|
| [[Merkmal und Datentyp]] | Ein Merkmal ist eine Eigenschaft, die an Untersuchungseinheiten erhoben wird; sein Datentyp bestimmt, welche Auswertungen sinnvoll sind. |
| [[Häufigkeitstabelle]] | Eine Häufigkeitstabelle zählt, wie oft jede Ausprägung eines Merkmals vorkommt. |
| [[Grafische Darstellung]] | Grafische Darstellungen machen die Verteilung eines Merkmals sichtbar, etwa als Balken-, Kreis- oder Histogramm. |
| [[Lagemaß]] | Ein Lagemaß beschreibt, wo die Daten typischerweise liegen, etwa Mittelwert, Median oder Modus. |
| [[Streuungsmaß]] | Ein Streuungsmaß beschreibt, wie weit die Daten um ihr Zentrum streuen, etwa Varianz, Standardabweichung oder Spannweite. |
| [[Quantil]] | Das $p$-Quantil ist der Wert, unter dem mindestens ein Anteil $p$ der sortierten Daten liegt. |
| [[Boxplot]] | Ein Boxplot stellt Median, Quartile und Ausreißer einer Verteilung grafisch dar. |
| [[Zusammenhangsmaß]] | Ein Zusammenhangsmaß quantifiziert, wie stark zwei Merkmale gemeinsam variieren, etwa Korrelation oder Kontingenz. |
| [[Lineare Regression]] | Die lineare Regression beschreibt den Zusammenhang zweier Merkmale durch eine Gerade. |
| [[Wahrscheinlichkeitsraum]] | Ein Wahrscheinlichkeitsraum ist ein Tripel $(\Omega, \mathcal{F}, P)$ aus Ergebnismenge, Ereignisalgebra und Wahrscheinlichkeitsmaß. |
| [[Ereignis]] | Ein Ereignis ist eine Teilmenge der Ergebnismenge. |
| [[Wahrscheinlichkeitsmaß]] | Ein Wahrscheinlichkeitsmaß ordnet Ereignissen Zahlen zwischen 0 und 1 zu, additiv für disjunkte Ereignisse. |
| [[Laplace-Experiment]] | Ein Laplace-Experiment hat endlich viele gleich wahrscheinliche Ergebnisse; dann ist $P(A) = |A|/|\Omega|$. |
| [[Kolmogorov-Axiome]] | Die Kolmogorov-Axiome fordern Nichtnegativität, Normiertheit und Additivität für disjunkte Ereignisse. |
| [[Gegenereignis]] | Das Gegenereignis $\bar{A}$ tritt genau dann ein, wenn $A$ nicht eintritt, und es gilt $P(\bar{A}) = 1 - P(A)$. |
| [[Bedingte Wahrscheinlichkeit]] | Die bedingte Wahrscheinlichkeit $P(A \mid B)$ ist die Wahrscheinlichkeit von $A$ unter der Information, dass $B$ eingetreten ist. |
| [[Unabhängigkeit]] | Zwei Ereignisse sind unabhängig, wenn $P(A \cap B) = P(A)P(B)$. |
| [[Satz von Bayes]] | Der Satz von Bayes dreht die Bedingung um: $P(A \mid B) = P(B \mid A)P(A)/P(B)$. |
| [[Totale Wahrscheinlichkeit]] | Die totale Wahrscheinlichkeit zerlegt $P(B)$ in die Summe über eine vollständige Fallunterscheidung. |
| [[Zufallsvariable]] | Eine Zufallsvariable ordnet jedem Ergebnis eine reelle Zahl zu. |
| [[Verteilung]] | Die Verteilung einer Zufallsvariable beschreibt, mit welcher Wahrscheinlichkeit sie welche Werte annimmt. |
| [[Verteilungsfunktion]] | Die Verteilungsfunktion $F(x) = P(X \le x)$ gibt die aufsummierte Wahrscheinlichkeit bis $x$ an. |
| [[Dichte]] | Eine Dichte $f$ beschreibt eine stetige Verteilung über $P(a \le X \le b) = \int_a^b f(x)\,dx$. |
| [[Erwartungswert]] | Der Erwartungswert ist der mit den Wahrscheinlichkeiten gewichtete Mittelwert. |
| [[Varianz]] | Die Varianz ist der Erwartungswert der quadrierten Abweichung vom Erwartungswert. |
| [[Kovarianz]] | Die Kovarianz misst, ob zwei Zufallsvariablen gemeinsam über oder unter ihrem Erwartungswert liegen. |
| [[Bernoulli-Verteilung]] | Die Bernoulli-Verteilung beschreibt einen einzelnen Versuch mit Erfolgswahrscheinlichkeit $p$. |
| [[Binomialverteilung]] | Die Binomialverteilung zählt Erfolge in $n$ unabhängigen Bernoulli-Versuchen. |
| [[Geometrische Verteilung]] | Die geometrische Verteilung beschreibt die Wartezeit bis zum ersten Erfolg. |
| [[Poisson-Verteilung]] | Die Poisson-Verteilung beschreibt seltene Ereignisse in einem festen Zeit- oder Raumintervall. |
| [[Gleichverteilung]] | Die Gleichverteilung gibt jedem Wert eines Intervalls dieselbe Dichte. |
| [[Normalverteilung]] | Die Normalverteilung ist die Glockenkurve mit Parametern $\mu$ und $\sigma^2$. |
| [[Exponentialverteilung]] | Die Exponentialverteilung beschreibt Wartezeiten ohne Gedächtnis. |
| [[Gesetz der großen Zahlen]] | Das Gesetz der großen Zahlen besagt, dass der Mittelwert vieler unabhängiger Versuche gegen den Erwartungswert strebt. |
| [[Zentraler Grenzwertsatz]] | Der zentrale Grenzwertsatz besagt, dass Summen unabhängiger Zufallsvariablen approximativ normalverteilt sind. |
| [[Deskriptive Statistik]] | Deskriptive Statistik fasst Daten durch Lage- und Streuungsmaße zusammen. |
| [[Schätzer]] | Ein Schätzer ist eine Statistik, die einen unbekannten Parameter aus Stichprobendaten schätzt. |
| [[Konfidenzintervall]] | Ein Konfidenzintervall ist ein Bereich, der den wahren Parameter mit vorgegebener Wahrscheinlichkeit überdeckt. |
| [[Hypothesentest]] | Ein Hypothesentest entscheidet anhand von Stichprobendaten zwischen Null- und Alternativhypothese. |
| [[p-Wert]] | Der p-Wert ist die Wahrscheinlichkeit, unter der Nullhypothese ein mindestens so extremes Ergebnis zu beobachten. |

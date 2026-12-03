---
title: "MafI1 UE05"
aliases: ["Übungsblatt 05", "MafI1 UE05", "Blatt 5"]
tags: [math/linalg, uebung]
status: draft
source: "MafI1 Übungsblatt 05 (WS26/27)"
sisyphus: "ws26/MafI1/Uebungen/UE05.pdf"
requires: ["[[Gruppe]]", "[[Körper]]", "[[Bijektiv]]", "[[Komplexe Zahlen]]", "[[Beweisformen]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 Übungsblatt 05 (WS26/27). Lösungen sind eigene Rechnungen, keine offizielle Musterlösung. Jede Zeile nennt ihre Berechtigung; das Schema steht in [[Beweisformen]].

# Übungsblatt 05 — Gruppen und Körper

**Worum es geht.** Die Gruppen- und Körperaxiome nicht nur kennen, sondern **benutzen**: Eindeutigkeit, Verknüpfungstafel, Translation, Vorzeichenregeln, Einheitskreis. Das Blatt ist die Brücke von [[Gruppe]] und [[Körper]] zu den Vektorraum-Axiomen.

## Aufgabe 1 — Neutrales und Inverses sind eindeutig

> [!question] Aufgabe 1
> Sei $(M,+)$ eine abelsche Gruppe.
> **(a)** Zeigen Sie, dass das neutrale Element $0\in M$ eindeutig ist.
> **(b)** Zeigen Sie, dass für jedes Element $a\in M$ das inverse Element $-a\in M$ eindeutig ist.
> Hinweis: Nehmen Sie zwei Elemente, die die Eigenschaft erfüllen, und zeigen Sie deren Gleichheit.

### Notation

> [!info] Additiv, wie in der Aufgabe
> Die Aufgabe schreibt $(M,+)$: Verknüpfung $+$, neutral $0$, invers $-a$. Dieselbe Rechnung in multiplikativer Notation benutzt $\circ$, $e$, $a^{-1}$ — die Struktur ist identisch, nur die Symbole wechseln. Innerhalb eines Beweises wird nicht gemischt.

### Zu zeigen

**„Eindeutig“ heißt „höchstens ein“.** Die Existenz ist Axiom, nicht Behauptung.

- (a) Für alle $0,0'\in M$: sind $0$ und $0'$ neutral, so ist $0=0'$.
- (b) Für alle $a,b,c\in M$: sind $b$ und $c$ invers zu $a$, so ist $b=c$.

### Vorwissen

- **(G3) Neutrales Element:** $x+0=0+x=x$ für **alle** $x\in M$.
- **(G4) Inverses Element** zu $a$: $a+b=b+a=0$.
- **(G1) Assoziativität:** $(x+y)+z=x+(y+z)$.
- Die Aufgabe sagt „abelsch“, also steht auch **(G2) Kommutativität** zur Verfügung; hier wird sie nicht gebraucht.
- → [[Gruppe]] · [[Notation]]

### Beweisform

Eindeutigkeit ⇒ **zwei Kandidaten annehmen, Gleichheit zeigen**. Das ist kein Zirkelschluss: „höchstens ein“ *ist* die Allaussage über zwei Kandidaten. Der einzige Weg, zwei Elemente zu vergleichen, ist, sie mit dem neutralen Element zu verbinden und die Inverseigenschaft einzusetzen.

> [!example]- Lösung (a)
> Seien $0,0'$ neutral. Dann
> $$
> \begin{aligned}
> 0 &= 0+0' && 0' \text{ neutral (G3), angewandt auf } x=0\\
>   &= 0' && 0 \text{ neutral (G3), angewandt auf } x=0'.
> \end{aligned}
> $$
> Also $0=0'$. $\square$

> [!info]- Warum darf ich das?
> - $0=0+0'$: Die Neutralität von $0'$ gilt für **jedes** $x$, also auch für $x=0$. Das ist keine Annahme über $0$, sondern eine Einsetzung in eine Allaussage.
> - $0+0'=0'$: dasselbe mit $0$ und $x=0'$.
> - Es wird **nicht** benutzt, dass $0$ oder $0'$ „das“ neutrale Element ist — genau das soll ja gezeigt werden.
> - Das Symbol $0$ ist Konvention, kein Beweis. Man könnte genauso $e$ schreiben.

> [!example]- Lösung (b)
> Seien $b,c$ invers zu $a$, also
> $$ b+a=a+b=0 \quad\text{und}\quad c+a=a+c=0. $$
> Dann
> $$
> \begin{aligned}
> b &= b+0 && \text{neutral (G3)}\\
>   &= b+(a+c) && a+c=0 \text{ einsetzen}\\
>   &= (b+a)+c && \text{Assoziativität (G1)}\\
>   &= 0+c && b+a=0 \text{ einsetzen}\\
>   &= c && \text{neutral (G3)}.
> \end{aligned}
> $$
> Also $b=c$. $\square$
>
> **Multiplikativ** ist es dieselbe Kette: $b=b\circ e=b\circ(a\circ c)=(b\circ a)\circ c=e\circ c=c$.

> [!info]- Warum darf ich das?
> - **Warum $b,c$ annehmen?** Die Behauptung ist „für alle $b,c$: wenn beide invers sind, dann gleich“. Genau das schreibt man hin.
> - **Warum $b+0$?** $0$ ist neutral, also $b+0=b$ für jedes $b$ (G3).
> - **Warum $b+(a+c)$?** Weil $a+c=0$ nach Voraussetzung; Einsetzen in eine Summe ist erlaubt, weil $+$ eine Funktion ist.
> - **Warum Klammern verschieben?** Genau das ist Assoziativität (G1).
> - **Warum reicht $b=c$?** $b,c$ waren **beliebige** Inverse. Also kann es nicht zwei verschiedene geben.

> [!failure] Typischer Fehler
> Nur $a+b=0$ benutzen und $b+a=0$ vergessen. In einer nicht-abelschen Gruppe braucht man beide Seiten; hier ist die Gruppe abelsch, aber sauber ist die vollständige Inverseigenschaft. Zweiter Fehler: „Es gibt nur ein neutrales Element, weil es 0 heißt“ — das ist die Behauptung, nicht der Beweis.

**Prüfer-Checkliste:** Kandidaten benannt · beide Inverseigenschaften verwendet · Assoziativität zitiert · neutral zitiert · Schluss „also eindeutig“ formuliert.

**Vertiefung:** [[Gruppe]] · [[Beweisformen]]

## Aufgabe 2 — Verknüpfungstafel

> [!question] Aufgabe 2
> $M=\{a,b,c,x,y,z\}$. Die Tafel lässt sich auf genau eine Weise vervollständigen. Ergänze sie und begründe die Eindeutigkeit.

### Zu zeigen

1. Es gibt genau eine vollständige Tafel, die die Vorgaben enthält und die Gruppenaxiome erfüllt.
2. Die Einträge sind **erzwungen**, nicht geraten.

### Vorwissen

- **Kürzen** (G1, G3, G4): Aus $g\circ x=g\circ y$ folgt $x=y$ (von links mit $g^{-1}$ multiplizieren). Also ist jede Zeile/Spalte eine **Permutation** der Elemente: kein Element doppelt, bei endlich vielen jedes genau einmal.
- **Idempotenz** (G4): $g^2=g\Rightarrow g=e$ (von links mit $g^{-1}$ multiplizieren).
- **(G2) ist nicht gegeben:** Ohne Kommutativität dürfen $b\circ y$ und $y\circ b$ nicht vertauscht werden.
- → [[Gruppe]]

### Beweisform

Strukturelles Puzzle: Aus den Vorgaben die Gruppenstruktur **erzwingen**, dann die restlichen Zellen über das Lateinische Quadrat füllen.

> [!tip] So liest man eine Verknüpfungstafel
> Zeile = **linker** Faktor, Spalte = **rechter** Faktor. In Zeile $b$, Spalte $y$ steht also $b\circ y$ — nicht $y\circ b$. Die Reihenfolge zählt: Diese Gruppe ist nicht abelsch, $b\circ z$ und $z\circ b$ sind verschiedene Zellen.

> [!example]- Lösung — Schritt 1: neutrales Element
> Es ist $a\circ a=a$. Multipliziere von links mit $a^{-1}$; von $a$ aus geschrieben:
> $$ a = e\circ a = (a^{-1}\circ a)\circ a = a^{-1}\circ(a\circ a) = a^{-1}\circ a = e. $$
> Also ist $a$ neutral, und Zeile/Spalte $a$ sind die Kopfzeile.

> [!info]- Warum darf ich das?
> - Von links multiplizieren ist erlaubt, weil jedes Element ein Inverses hat (G4).
> - Die Klammerung ändert sich nur per Assoziativität (G1).
> - $a^{-1}\circ a=e$ ist die Definition des Inversen; $e\circ a=a$ die des neutralen Elements.
>
> Das ist der Standardtrick: **Idempotenz ⇒ neutral**. Er funktioniert in jeder Gruppe.

> [!example]- Lösung — Schritt 2: Struktur erzwingen
> - $b\circ b=c$, also $c=b^2$.
> - $z\circ z=a=e$, also $z^2=e$; ebenso $x^2=e$.
> - $b\circ y=z$ liefert $y=b^{-1}z$.
> - $c\circ z=y$ liefert $b^2z=b^{-1}z$. Rechts mit $z^{-1}$ kürzen: $b^2=b^{-1}$, also $b^3=e$.
> - Damit ist $b^{-1}=b^2=c$ und $y=cz$.
>
> Die Untergruppe $\{e,b,b^2\}$ steht fest; $z$ und $x$ haben Ordnung 2. Die restlichen Zellen sind durch das Lateinische Quadrat eindeutig: In jeder Zeile/Spalte bleibt für eine leere Zelle genau ein Kandidat.

> [!tip]- ELI5 — Schritt 2 in Alltagssprache
> **Die Idee: eine Gruppe ist eine Sammlung von Zügen mit Rückgängig-Taste.**
>
> Stell dir ein Dreieck aus Papier auf dem Tisch vor. Du darfst es drehen und umdrehen. Sechs Züge: $a$ = nichts tun, $b$ = einmal drehen (120°), $c$ = zweimal drehen (240°), $x,y,z$ = die drei Umdrehungen. $b\circ y$ heißt: mach $b$, dann $y$. Die Tabelle ist das Einmaleins dieser Züge.
>
> | Symbol | Auf Deutsch |
> |---|---|
> | $a$ (oder $e$) | nichts tun |
> | $b^2$ | $b$ zweimal machen |
> | $b^{-1}$ | $b$ rückgängig machen |
> | $b\circ y$ | $b$ machen, dann $y$ |
> | $z^2=a$ | $z$ zweimal = nichts, also ist $z$ seine eigene Rückgängig-Taste |
>
> **Die Vorgaben sind Sätze, keine Tabellenzellen.**
> - $b\circ b=c$: „zweimal drehen ist dasselbe wie $c$“ → $c$ ist ein Spitzname für „$b$ zweimal“.
> - $z\circ z=a$: „zweimal umdrehen = nichts“ → ein $z$ hebt ein anderes $z$ auf.
> - $b\circ y=z$: „$b$, dann $y$ — landet bei $z$“.
> - $c\circ z=y$: ein weiterer Satz der Aufgabe.
> - $x\circ x=a$: auch $x$ hebt sich selbst auf.
>
> **Die einzige Umform-Regel.** Du darfst *vorne oder hinten* an die Zug-Schlange etwas anhängen — nicht in der Mitte, nicht die Reihenfolge tauschen. Wie Socken und Schuhe: „Schuhe aus, dann Socken aus“ macht es rückgängig; andersrum nicht. Deshalb „von links“ und „von rechts“.
>
> **Die fünf Folgerungen:**
> 1. $b\circ b=c$ → „$c$ = zweimal $b$“. Merken, fertig.
> 2. $z\circ z=a$ → „zweimal $z$ = nichts“. Also ist ein zweites $z$ genau das Rückgängig von $z$.
> 3. $b\circ y=z$ → „$b$, dann $y$, ergibt $z$“. $y$ allein bekommst du, indem du **vorne** das $b$ rückgängig machst: $y$ = „$b$ rückgängig, dann $z$“.
> 4. $c\circ z=y$ → einsetzen: „$b$ zweimal, dann $z$“ = „$b$ rückgängig, dann $z$“. Beide Schlangen **enden** mit demselben $z$, also das letzte $z$ auf beiden Seiten wegstreichen: „$b$ zweimal“ = „$b$ rückgängig“.
> 5. „$b$ zweimal = $b$ rückgängig“ → an beide Seiten noch ein $b$ hinten dran: „$b$ dreimal“ = nichts. Also ist $b$ eine 120°-Drehung.
>
> Und weil „$b$ rückgängig“ dasselbe ist wie „$b$ zweimal“, ist $y$ = „$c$, dann $z$“.
>
> **Was das bringt.** $a,b,c$ sind die drei Drehungen (0°, 120°, 240°); $x$ und $z$ machen sich selbst rückgängig. Das ist der halbe Tisch. Der Rest ist Sudoku: In jeder Zeile und Spalte kommt jedes Zeichen genau einmal vor — also ist jede leere Zelle durch Ausschluss erzwungen.
>
> **Der eine Satz zum Mitnehmen:** In einer Gruppe sind Vorgaben Gleichungen. Man formt sie um, indem man auf *beiden Seiten* dasselbe *vorne oder hinten* anhängt — nie in der Mitte, nie die Reihenfolge tauschen.

> [!info]- Warum darf ich das? — die Regeln hinter Schritt 2
> **Drei Werkzeuge**, mehr braucht es nicht. Unbekannte steht **rechts** von $p$: von links mit $p^{-1}$ multiplizieren. Unbekannte steht **links**: von rechts multiplizieren. Gleicher Faktor auf **derselben Seite**: kürzen. Die Reihenfolge wird nie vertauscht — $b^{-1}z\neq zb^{-1}$.
>
> - **$b\circ b=c$** ist nur die Abkürzung $c:=b^2$, keine Behauptung.
> - **$z^2=e\Rightarrow z^{-1}=z$:** $z^{-1}=z^{-1}\circ e=z^{-1}\circ(z\circ z)=(z^{-1}\circ z)\circ z=e\circ z=z$. Ebenso $x$. Beide sind selbstinvers (und $\neq e$, sonst wäre Spalte $z$ gleich Spalte $a$).
> - **$b\circ y=z\Rightarrow y=b^{-1}z$:** $y$ steht rechts von $b$, also von **links** mit $b^{-1}$ multiplizieren. Das Umklammern ist Assoziativität (G1), $b^{-1}\circ b=e$ ist die Inverseigenschaft (G4).
> - **$c\circ z=y\Rightarrow b^2z=b^{-1}z$:** nur $c=b^2$ und $y=b^{-1}z$ einsetzen.
> - **$b^2z=b^{-1}z\Rightarrow b^2=b^{-1}$:** $z$ steht in beiden Termen rechts, also von **rechts** kürzen. Von links wäre es die andere Aussage $zb^2=zb^{-1}$ — daraus folgt nichts über $b$.
> - **$b^2=b^{-1}\Rightarrow b^3=e$:** von rechts mit $b$ multiplizieren, $b^2\circ b=b^{-1}\circ b=e$. Zugleich $b^{-1}=b^2=c$: $b$ und $c$ sind zueinander invers.
>
> Damit ist $\{a,b,c\}=\{e,b,b^2\}$ eine zyklische Untergruppe der Ordnung 3; $x$ und $z$ sind Involutionen. Mehr geben die Gleichungen nicht her — der Rest ist Kombinatorik (Schritt 3).

> [!example]- Lösung — Schritt 3: Zelle für Zelle
> Nimm $x\circ z$ (Zeile $x$, Spalte $z$). Aus den Vorgaben und der Neutralität von $a$ ist bereits bekannt:
> - Zeile $x$: $x\circ a=x$, $x\circ x=a$, $x\circ y=c$;
> - Spalte $z$: $a\circ z=z$, $c\circ z=y$, $z\circ z=a$.
>
> In Zeile $x$ und Spalte $z$ zusammen kommen also $x,a,c$ und $z,y$ vor — das sind fünf der sechs Elemente. Das einzige, das in beiden noch fehlt, ist $b$. Also muss
> $$ x\circ z=b $$
> sein; jeder andere Eintrag würde ein Element in Zeile oder Spalte doppeln.
>
> Genau so arbeitet man jede leere Zelle ab: Das Element, das in **Zeile und Spalte zugleich** noch fehlt, ist erzwungen. Deshalb ist „nach Gefühl füllen“ nicht nötig (und nicht erlaubt) — die Kürzungsregel entscheidet jede Zelle.

> [!info]- Warum darf ich die Zeile so abzählen?
> Angenommen, in Zeile $b$ käme ein Element zweimal vor: $b\circ u=b\circ v$ mit $u\neq v$. Von links mit $b^{-1}$ multiplizieren ergibt $u=v$, Widerspruch. Also ist jede Zeile injektiv, und bei sechs Elementen in sechs Zellen sogar bijektiv — jedes Element genau einmal. Dasselbe Argument gilt für jede Spalte.

> [!example]- Lösung — vollständige Tafel
> | $\circ$ | $a$ | $b$ | $c$ | $x$ | $y$ | $z$ |
> |---|---|---|---|---|---|---|
> | **$a$** | $a$ | $b$ | $c$ | $x$ | $y$ | $z$ |
> | **$b$** | $b$ | $c$ | $a$ | $y$ | $z$ | $x$ |
> | **$c$** | $c$ | $a$ | $b$ | $z$ | $x$ | $y$ |
> | **$x$** | $x$ | $z$ | $y$ | $a$ | $c$ | $b$ |
> | **$y$** | $y$ | $x$ | $z$ | $b$ | $a$ | $c$ |
> | **$z$** | $z$ | $y$ | $x$ | $c$ | $b$ | $a$ |
>
> Probe an allen Vorgaben: $a\circ a=a$, $b\circ b=c$, $b\circ y=z$, $c\circ z=y$, $x\circ x=a$, $x\circ y=c$, $y\circ x=b$, $z\circ b=y$, $z\circ z=a$. ✓
>
> Die Tafel ist die von $S_3$ mit $a=e$, $b=(123)$, $c=(132)$, $z=(12)$, $y=(23)$, $x=(13)$. **(Ergänzung)** — Permutationsgruppen kommen in VL01–15 nicht vor; für die Lösung nicht nötig.

> [!info]- Warum ist das eindeutig?
> Jede Zeile ist eine Permutation (Kürzungsregel). Sobald $a=e$, $b^3=e$ und $y=cz$ erzwungen sind, hat jede leere Zelle höchstens einen Kandidaten. Es gibt also keinen Freiheitsgrad — die Tafel ist nicht „eine mögliche“, sondern die einzige.

> [!failure] Typischer Fehler
> Zellen nach Gefühl füllen, ohne die Kürzungsregel zu benutzen. Dann ist die Tafel vielleicht konsistent, aber die Eindeutigkeit ist nicht begründet — und genau die gibt Punkte.

**Prüfer-Checkliste:** neutrales Element begründet · $b^3=e$ hergeleitet · Permutationseigenschaft zitiert · eine Zelle exemplarisch abgeleitet · alle Vorgaben geprüft · Eindeutigkeit ausgesprochen.

**Vertiefung:** [[Gruppe]] · [[Beweisformen]]

## Aufgabe 3 — Rechtstranslation ist bijektiv

> [!question] Aufgabe 3
> Sei $(M,\circ)$ abelsch, $a\in M$, $\lambda_a(x)=x\circ a$. Zeige: $\lambda_a$ ist bijektiv.

### Zu zeigen

$\lambda_a$ ist **injektiv** und **surjektiv** — zwei getrennte Behauptungen.

### Beweisform

„Bijektiv“ zerlegt man in die zwei Definitionen. Injektiv: Gleichheit der Bilder annehmen und kürzen. Surjektiv: ein Urbild **konstruieren**.

> [!example]- Lösung
> **Injektiv.** Seien $x,y\in M$ mit $\lambda_a(x)=\lambda_a(y)$, also $x\circ a=y\circ a$. Multipliziere von **rechts** mit $a^{-1}$:
> $$
> \begin{aligned}
> x &= x\circ e && \text{neutral}\\
>   &= x\circ(a\circ a^{-1}) && a\circ a^{-1}=e\\
>   &= (x\circ a)\circ a^{-1} && \text{Assoziativität}\\
>   &= (y\circ a)\circ a^{-1} && \lambda_a(x)=\lambda_a(y)\\
>   &= y\circ(a\circ a^{-1}) && \text{Assoziativität}\\
>   &= y\circ e && a\circ a^{-1}=e\\
>   &= y && \text{neutral}.
> \end{aligned}
> $$
>
> **Surjektiv.** Sei $y\in M$. Setze $x:=y\circ a^{-1}$. Dann
> $$
> \lambda_a(x)=(y\circ a^{-1})\circ a=y\circ(a^{-1}\circ a)=y\circ e=y.
> $$
> Also ist jedes $y$ im Bild. $\square$

> [!info]- Was ist eine Rechtstranslation?
> $\lambda_a(x)=x\circ a$ heißt: **an jedes Element von rechts ein $a$ anhängen**. Das verschiebt die ganze Gruppe um $a$ — wie wenn man auf einer Uhr alle Zeiten gleichzeitig um $a$ weiterdreht.
>
> - **Rechts vs. links:** $\lambda_a(x)=x\circ a$ ist die Rechtstranslation, $\rho_a(x)=a\circ x$ die Linkstranslation. In einer abelschen Gruppe sind beide dieselbe Abbildung — der Zusatz „rechts“ ist dann nur noch eine Konvention.
> - **Umkehrung:** $\lambda_a^{-1}=\lambda_{a^{-1}}$, also „rückwärts drehen“.
> - **Brücke zu Aufgabe 2:** Jede **Spalte** $h$ ist die Rechtstranslation $\lambda_h$ (Einträge $x\circ h$), jede **Zeile** $g$ die Linkstranslation $\rho_g$ (Einträge $g\circ x$). Dass in jeder Zeile und Spalte jedes Element genau einmal steht, ist die Bijektivität dieser Translationen. In A2 ist die Gruppe nicht abelsch — dort braucht man wirklich beide.

> [!info]- Warum darf ich das?
> - **Rechts** multiplizieren: Aus $x\circ a=y\circ a$ folgt $x=y$, weil man von rechts mit $a^{-1}$ erweitert. Das $a$ steht rechts, also kürzt man rechts — das funktioniert in **jeder** Gruppe. Von links kommt man hier in **einem** Schritt ans Ziel, weil $a^{-1}$ wegen (G2) mit $a$ vertauscht; in einer beliebigen Gruppe braucht derselbe Weg zwei weitere Kürzungen.
> - Das Urbild $x=y\circ a^{-1}$ ist geraten, aber die Rechnung zeigt, dass es funktioniert — Konstruktion ist ein gültiger Existenzbeweis.
> - Die Kommutativität wird **nirgends** benutzt. Die Aussage gilt in jeder Gruppe; die Aufgabe sagt „abelsch“, aber der Beweis braucht es nicht.

> [!failure] Typischer Fehler
> Bei der Injektivität die Seite verwechseln: Hier steht $x\circ a$, also wird **rechts** mit $a^{-1}$ multipliziert. Wer von links multipliziert, kommt in dieser abelschen Aufgabe zwar auch ans Ziel, benutzt dabei aber (G2) — und verdeckt, dass der Satz in jeder Gruppe gilt. In einer nicht-abelschen Gruppe braucht der Links-Weg zwei zusätzliche Kürzungsschritte.

**Prüfer-Checkliste:** injektiv und surjektiv getrennt · richtige Seite gekürzt · Urbild explizit · beide Male $e$ eingesetzt.

**Vertiefung:** [[Bijektiv]] · [[Gruppe]] · [[Umkehrabbildung]]

## Aufgabe 4 — Körperidentitäten

> [!question] Aufgabe 4
> Sei $(K,+,\cdot)$ ein Körper. Beweise:
> (a) $-a=(-1)a$, 
> (b) $a(-b)=(-a)b=-(ab)$, 
> (c) $-(-a)=a$, 
> (d) $(-a)(-b)=ab$.
> Nenne alle benutzten Axiome; benutze für (a) nicht Satz 2.24(5).

### Zu zeigen

Jede Gleichheit ist eine Aussage über das **additive Inverse**. Der rote Faden: „$x$ ist das Inverse von $y$“ ist nach **Satz 2.24(3)** eindeutig (folgt aus K1–K4), also genügt es, $x+y=0$ zu zeigen.

### Vorwissen

- K2: $a+b=b+a$; K3: $a+0=a$; K4: $a+(-a)=0$.
- K6: $a\cdot b=b\cdot a$; K7: $a\cdot 1=a$; K9: $a(b+c)=ab+ac$.
- $0\cdot a=0$ ist **kein Axiom**, sondern herleitbar.
- Eindeutigkeit des Inversen: **Satz 2.24(3)**, nicht K4.
- **Satz 2.24(5) ist genau die Behauptung (a)** — deshalb ist sie dort verboten.
- → [[Körper#Sätze|Satz 2.24]] · [[Körper]]

> [!example]- Lösung (a)
> **1. Zuerst $0\cdot a=0$.** Mit K3 rückwärts ($0=0+0$):
> $$
> \begin{aligned}
> 0\cdot a &= (0+0)\cdot a && \text{(K3 rückwärts)}\\
>   &= a\cdot(0+0) && \text{(K6)}\\
>   &= a\cdot0+a\cdot0 && \text{(K9)}.
> \end{aligned}
> $$
> Addiere auf beiden Seiten $c:=-(a\cdot0)$:
> $$0\cdot a+c=(a\cdot0+a\cdot0)+c.$$
> Links: $0\cdot a+c\overset{K6}{=}a\cdot0+c\overset{K4}{=}0$.
> Rechts: $(a\cdot0+a\cdot0)+c\overset{K1}{=}a\cdot0+(a\cdot0+c)\overset{K4}{=}a\cdot0+0\overset{K3}{=}a\cdot0$.
> Also $0=a\cdot0$, und mit K6 ist $0\cdot a=a\cdot0=0$.
>
> **2. Dann $(-1)\cdot a=-a$.** Es gilt
> $$
> \begin{aligned}
> a+(-1)\cdot a &= (-1)\cdot a+a && \text{(K2)}\\
>   &= (-1)\cdot a+1\cdot a && \text{(K6, K7)}\\
>   &= a\cdot(-1)+a\cdot1 && \text{(K6)}\\
>   &= a\cdot\bigl((-1)+1\bigr) && \text{(K9)}\\
>   &= a\cdot\bigl(1+(-1)\bigr) && \text{(K2)}\\
>   &= a\cdot0 && \text{(K4)}\\
>   &= 0 && \text{(oben)}.
> \end{aligned}
> $$
> Also ist $a+(-1)\cdot a=0$; die andere Seite $(-1)\cdot a+a=0$ liefert K2. Damit ist $(-1)\cdot a$ ein additives Inverses zu $a$, und **Satz 2.24(3)** liefert $(-1)\cdot a=-a$.

> [!info]- K3-Trick: warum $0=0+0$?
> K3 sagt $x+0=x$. Mit $x=0$: $0+0=0$, rückwärts gelesen also $0=0+0$. Deshalb darf die **ganze** $0$ in $0\cdot a$ durch $0+0$ ersetzt werden.
>
> Der Effekt ist keine Vereinfachung, sondern eine **Verdopplung**: Aus dem einen Faktor wird eine Summe, auf die K9 passt.
> $$0\cdot a=(0+0)\cdot a \overset{K6}{=} a\cdot(0+0) \overset{K9}{=} a\cdot0+a\cdot0.$$
> Wegen $0\cdot a=a\cdot0$ (K6) steht dann $a\cdot0=a\cdot0+a\cdot0$. Aus $x=x+x$ folgt $x=0$, indem man auf beiden Seiten $x$ abzieht. Also $a\cdot0=0$.
>
> Zahlenbeispiel: $0\cdot5=(0+0)\cdot5=0\cdot5+0\cdot5$; mit $x=0\cdot5$ folgt $x=x+x$, also $x=0$.
>
> K4 würde $0=0+(-0)$ liefern und damit $0\cdot a+(-0)\cdot a$ — zwei **verschiedene** Summanden. K3 liefert zweimal denselben; nur der lässt sich wegkürzen.

> [!info]- „Auf beiden Seiten“ — was heißt das?
> „Seite“ ist links bzw. rechts vom Gleichheitszeichen. Aus $L=R$ folgt $L+c=R+c$ — das ist Einsetzen in eine Gleichung, keine neue Regel. Dass $c:=-(a\cdot0)$ existiert, ist K4. Die ausgeschriebene Rechnung steht in Schritt 1.

> [!info]- Warum darf ich das?
> - $0\cdot a=0$ **darf** ich nicht einfach zitieren, wenn es nicht bewiesen ist — deshalb der erste Block. Das ist der eigentliche Inhalt der Aufgabe.
> - Auf beiden Seiten addieren ist erlaubt, weil $+$ eine Verknüpfung ist und jedes Element ein Inverses hat (K4).
> - K9 liefert nur $a(b+c)$; für $(b+c)a$ wird erst K6 gebraucht — deshalb stehen beide.
> - „Eindeutigkeit des Inversen“ ist kein Axiom, sondern **Satz 2.24(3)** (folgt aus K1–K4).

> [!tip]- Schubser für (b)
> Nach (a) kennst du das Muster: $x=-y$ zeigst du über $x+y=0$ und **Satz 2.24(3)**.
>
> **Erste Hälfte.** Setze $x=a(-b)$, $y=ab$. Zeige $a(-b)+ab=0$. Der einzige Trick: $ab$ addieren, dann $a$ ausklammern:
> $$a(-b)+ab=a\cdot(-b)+a\cdot b\overset{K9}{=}a\bigl((-b)+b\bigr).$$
> Was ist $(-b)+b$? Was ist $a\cdot0$?
>
> **Zweite Hälfte.** Dasselbe für $(-a)b+ab=0$. Achtung: $b$ steht rechts, K9 ist nur $a(b+c)=ab+ac$ — deshalb zuerst K6:
> $$(-a)b+ab\overset{K6}{=}b(-a)+ba\overset{K9}{=}b\bigl((-a)+a\bigr).$$
>
> **Typischer Hänger:** $a(-b)$ nicht direkt umformen. Der Weg ist indirekt: Zeige, dass $a(-b)$ dasselbe Inverse von $ab$ ist wie $-(ab)$ — und Inverse sind eindeutig.

> [!example]- Lösung (b)
> $$ a(-b)+ab \overset{K9}{=} a\bigl((-b)+b\bigr) \overset{K2,K4}{=} a\cdot 0 \overset{(a)}{=} 0, $$
> also $a(-b)=-(ab)$ nach **Satz 2.24(3)** (andere Seite: K2). Analog
> $$ (-a)b+ab \overset{K6,K9}{=} \bigl((-a)+a\bigr)b \overset{K2,K4}{=} 0\cdot b \overset{(a)}{=} 0, $$
> also $(-a)b=-(ab)$ (andere Seite: K2).

> [!example]- Lösung (c)
> $(-a)+a \overset{K2}{=} a+(-a) \overset{K4}{=} 0$. Also ist $a$ invers zu $-a$; **Satz 2.24(3)** liefert $a=-(-a)$.

> [!example]- Lösung (d)
> Mit (b) (zweite Identität, $x\to a$, $y\to(-b)$) und (c):
> $$ (-a)(-b) \overset{(b)}{=} -\bigl(a(-b)\bigr) \overset{(b)}{=} -\bigl(-(ab)\bigr) \overset{(c)}{=} ab. $$

> [!failure] Typischer Fehler
> „Minus mal minus ist plus“ als Regel zitieren. Das ist genau das, was gezeigt werden soll. Jede Zeile braucht ein Axiom: K9 fürs Ausmultiplizieren, K2/K4 fürs Inverse, K6 für die Reihenfolge, K7 für die 1. Und: $0\cdot a=0$ nicht als bekannt voraussetzen, wenn es nicht im Skript steht. Die Eindeutigkeit des Inversen ist Satz 2.24(3), kein Axiom.

**Prüfer-Checkliste:** $0\cdot a=0$ hergeleitet · K1/K2/K3/K4/K6/K7/K9 zitiert · Eindeutigkeit über Satz 2.24(3) · beide Gleichungen in (b) · (d) auf (b) und (c) zurückgeführt.

**Vertiefung:** [[Körper]] · [[Gruppe]]

## Aufgabe 5 — Der Einheitskreis als Gruppe

> [!question] Aufgabe 5
> $S^1=\{a+bi\in\mathbb{C}\mid a^2+b^2=1\}$. (a) Das Produkt zweier Elemente liegt in $S^1$. (b) $(S^1,\cdot)$ ist eine abelsche Gruppe.

### Zu zeigen

(a) Abgeschlossenheit. (b) Gruppenaxiome **für die Teilmenge** — Assoziativität/Kommutativität werden von $\mathbb{C}$ geerbt, Abgeschlossenheit, neutrales Element und Inverse müssen geprüft werden.

### Beweisform

Untergruppe nachweisen: erst Abgeschlossenheit, dann die drei Gruppenbedingungen. Die Erbung von $\mathbb{C}$ ist erlaubt, weil $S^1\subseteq\mathbb{C}$ und die Operation dieselbe ist.

> [!example]- Lösung (a)
> Sei $z_k=r_ke^{i\theta_k}\in S^1$, also $r_k=1$. Dann
> $$ z_1z_2=(r_1r_2)e^{i(\theta_1+\theta_2)}=1\cdot e^{i(\theta_1+\theta_2)}\in S^1. $$

> [!example]- Lösung (b)
> - **Abgeschlossen:** (a).
> - **Assoziativ:** Die Multiplikation in $\mathbb{C}$ ist assoziativ; für Elemente aus $S^1$ gilt dieselbe Rechnung.
> - **Neutral:** $1=1+0i$ hat $1^2+0^2=1$, liegt also in $S^1$.
> - **Invers:** Für $z\in S^1$ ist $|z|=1\neq0$, also $z^{-1}=\bar z/|z|^2=\bar z$. Wegen $|\bar z|=1$ ist $z^{-1}\in S^1$.
> - **Kommutativ:** Die Multiplikation in $\mathbb{C}$ ist kommutativ.
>
> Also ist $(S^1,\cdot)$ eine abelsche Gruppe.

> [!info]- Warum darf ich das?
> - Assoziativität und Kommutativität **erben** sich, weil $S^1$ eine Teilmenge von $\mathbb{C}$ ist und dieselbe Verknüpfung benutzt. Man muss sie nicht neu nachrechnen — aber sagen, dass man es tut.
> - Abgeschlossenheit muss geprüft werden, sonst ist $\cdot$ keine Verknüpfung **auf** $S^1$.
> - $z^{-1}$ existiert, weil $z\neq0$: $|z|=1$. Das ist der Grund, warum $0$ nicht in $S^1$ liegt.

> [!failure] Typischer Fehler
> „$S^1$ ist eine Teilmenge von $\mathbb{C}$, also automatisch eine Gruppe.“ Falsch: Die Teilmenge muss unter der Operation abgeschlossen sein und die Inverse müssen drin liegen. Genau das sind (a) und der Inversen-Teil.

**Prüfer-Checkliste:** Abgeschlossenheit über $|z_1z_2|$ oder Polarform · $1\in S^1$ · $z^{-1}=\bar z$ mit $|z|=1$ · Erbung von $\mathbb{C}$ ausdrücklich genannt · Kommutativität.

**Vertiefung:** [[Komplexe Zahlen]] · [[Gruppe]] · [[Körper]]

## Was man aus dem Blatt mitnimmt

- **Eindeutigkeit** ist immer dieselbe Figur: zwei Kandidaten, neutral einschieben, Assoziativität, kürzen.
- Eine **Verknüpfungstafel** ist kein Ratespiel: Kürzungsregel ⇒ Permutationen; die Vorgaben erzwingen den Rest.
- **Bijektiv** heißt zwei Aufgaben: injektiv (kürzen) und surjektiv (Urbild konstruieren) — und die Seite des Kürzens ist entscheidend.
- **Körperidentitäten** beweist man über $0\cdot a=0$ und die Eindeutigkeit des Inversen, nicht über Vorzeichenregeln.
- **$S^1$** ist der Prototyp einer Untergruppe: Abgeschlossenheit prüfen, den Rest erben.

## Verknüpfungen

- Braucht: [[Gruppe]], [[Körper]], [[Bijektiv]], [[Komplexe Zahlen]], [[Beweisformen]]
- Testat: [[Testat03]] · Vorher: [[MafI1 UE04]] · Nächstes: [[MafI1 UE06]]
- In Sisyphus: `ws26/MafI1/Uebungen/UE05.pdf`

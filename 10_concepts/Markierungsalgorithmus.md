---
title: "Markierungsalgorithmus"
aliases: ["marking algorithm", "Markierungsverfahren", "Unit Propagation"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.3 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_A3_Erfuellbarkeit-aussagenlogischer-Formeln.pdf"
requires: ["[[Hornformel]]", "[[Erfüllbarkeit]]"]
leads_to: ["[[Resolution]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.3 (WS26/27)

# Markierungsalgorithmus

**In einem Satz.** Der Markierungsalgorithmus testet Erfüllbarkeit von Hornformeln, indem er aus Fakten schrittweise alle erzwingbaren Variablen markiert.

## Lesen & Schreiben

- Liest man: „markiere $X$“, „$X$ ist erzwungen“, „$\varphi$ ist unter der Markierung unerfüllbar“
- Symbole: $\top \Rightarrow X$ (Faktum), $(X_1 \land \dots \land X_k) \Rightarrow X$ (Regel), $(X_1 \land \dots \land X_k) \Rightarrow \bot$ (Widerspruchsregel)
- Englisch: marking algorithm; die Markierungsregel entspricht der **Unit Propagation** in SAT-Solvern (Ergänzung)
- Nicht verwechseln mit: [[Resolution]] — der Markierungsalgorithmus ist auf Horn-Formeln beschränkt, Resolution nicht

## Definition

> [!abstract] Markierungsalgorithmus
> Eingabe: eine Horn-Formel $\varphi$ in Implikationsform.
> 1. Markiere jede Variable $X$, für die es in $\varphi$ eine Klausel $\top \Rightarrow X$ gibt.
> 2. Solange es eine Klausel $(X_1 \land \dots \land X_k) \Rightarrow X$ gibt, deren Prämissen $X_1, \dots, X_k$ alle markiert sind und deren Konsequenz $X$ noch nicht markiert ist: markiere $X$.
> 3. Gibt es eine Klausel $(X_1 \land \dots \land X_k) \Rightarrow \bot$, deren Prämissen alle markiert sind, so lautet die Ausgabe „unerfüllbar“, sonst „erfüllbar“.
>
> **Satz A.3.1.** Der Markierungsalgorithmus löst das Erfüllbarkeitsproblem für Horn-Formeln in Zeit $O(|\varphi|)$ bei geeigneter Implementierung.

> [!info] Warum die Ausgabe stimmt
> Gibt der Algorithmus „erfüllbar“ aus, setzt man markierte Variablen auf $1$ und alle übrigen auf $0$. Jede Regel ist dann erfüllt: Ist die Konsequenz markiert, ist sie wahr; ist sie unmarkiert, war mindestens eine Prämisse unmarkiert. Die zweite Richtung zeigt man per Induktion über die Schleifendurchläufe: Jede markierte Variable ist in jedem Modell wahr.

## Bild

Der Algorithmus belegt nur, was er belegen muss. Zuerst stehen Fakten fest, dann ziehen Regeln weitere Variablen mit. Alles, was am Ende nicht markiert ist, darf $0$ bleiben — das ist die sparsamste Belegung, die überhaupt möglich ist. Kollidiert diese sparsamste Belegung mit einer Widerspruchsregel, kann keine andere Belegung helfen.

## Beispiele

> [!example] Unerfüllbar
> $$\varphi = (\neg A_2 \lor A_4) \land (\neg A_4 \lor \neg A_2 \lor A_5) \land (\neg A_2 \lor \neg A_3 \lor A_4 \lor \neg A_1) \land (\neg A_5 \lor \neg A_4) \land A_2$$
> In Implikationsform: $(A_2 \Rightarrow A_4) \land ((A_4 \land A_2) \Rightarrow A_5) \land ((A_1 \land A_2 \land A_3) \Rightarrow A_4) \land ((A_5 \land A_4) \Rightarrow \bot) \land (\top \Rightarrow A_2)$.
> Markiert werden $A_2$, dann $A_4$, dann $A_5$. Damit sind die Prämissen von $(A_5 \land A_4) \Rightarrow \bot$ markiert — Ausgabe „unerfüllbar“.

> [!example] Erfüllbar
> $\varphi = (A \Rightarrow B) \land A$. Zuerst wird $A$ markiert (Faktum), dann $B$ (Regel). Es gibt keine Widerspruchsregel, also „erfüllbar“. Die zugehörige Belegung ist $A = 1$, $B = 1$; alle nicht vorkommenden Variablen erhalten $0$.

> [!example] Widerspruchsregel ohne Faktum
> $\varphi = (A \Rightarrow B) \land (A \Rightarrow \bot)$. Ohne Faktum wird nichts markiert, also ist $\varphi$ erfüllbar — etwa mit $A = 0$, $B = 0$. Die Widerspruchsregel greift erst, wenn $A$ erzwungen wäre.

> [!failure] Kein allgemeiner SAT-Test
> Auf $\varphi = (A \lor B) \land (\neg A \lor \neg B) \land (A \lor \neg B) \land (\neg A \lor B)$ ist der Algorithmus nicht anwendbar: Die Klauseln mit zwei positiven Literalen haben keine zulässige Implikationsform. Er findet kein Faktum und keine Widerspruchsregel und meldet „erfüllbar“, obwohl $\varphi$ unerfüllbar ist.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** Horn-Formel in Implikationsform bringen, markieren, Markierungsmenge angeben und daraus die Belegung ablesen.
- **Falle:** Nach dem Markieren die Widerspruchsregeln vergessen. Ohne Schritt 3 wird jede Horn-Formel als erfüllbar gemeldet.
- **Falle:** Unmarkierte Variablen auf $1$ setzen. Die kanonische Belegung setzt sie auf $0$; nur so ist die Belegung garantiert erfüllend.
- **Falle:** Den Algorithmus auf Nicht-Horn-Formeln anwenden. Für $(A \lor B)$ existiert keine Implikationsform mit höchstens einer Konsequenz.
- **Falle:** Die Reihenfolge der Markierungen für wesentlich halten. Das Endergebnis ist unabhängig von der Reihenfolge, solange alle anwendbaren Regeln abgearbeitet werden.

## Selbsttest

> [!question]- Warum kann der Algorithmus höchstens $n$ Schleifendurchläufe brauchen?
> In jedem Durchlauf wird eine bisher unmarkierte Variable markiert. Bei $n$ Variablen sind das höchstens $n$ Durchläufe.

> [!question]- Welche Belegung liefert der Algorithmus im Fall „erfüllbar“?
> Markierte Variablen erhalten $1$, alle übrigen $0$. Diese Belegung erfüllt jede Klausel der Horn-Formel.

> [!question]- Wo genau scheitert der Algorithmus bei $(A \lor B)$?
> Die Klausel hat zwei positive Literale und damit keine Implikationsform mit einer Konsequenz. Der Algorithmus setzt Horn-Formeln voraus; die Erfüllbarkeit von $(A \lor B)$ muss anders geprüft werden.

## Verknüpfungen

- Braucht: [[Hornformel]], [[Erfüllbarkeit]]
- Führt zu: [[Resolution]], [[Erfüllbarkeitsäquivalente Umformung]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_A3_Erfuellbarkeit-aussagenlogischer-Formeln.pdf`

---
title: "LaTeX für Logik-Abgaben"
aliases: ["LaTeX Guide", "LaTeX Logik", "Abgabe in LaTeX"]
tags: [math/discrete, uebung, latex]
status: draft
source: "Erfahrung aus den Logik-Abgaben (WS26/27)"
sisyphus: "ws26/Logik/Abgaben/_latex/logik-abgabe.tex"
requires: []
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Kein Vorlesungsstoff: eine praktische Sammlung der Konstrukte, die in den Logik-Abgaben tatsächlich vorkommen.

# LaTeX für Logik-Abgaben

**Wozu.** Die Logik-Abgaben dürfen handschriftlich sein, aber mit LaTeX sehen Tableaus, Umformungsketten und Formeln deutlich besser aus — und man macht weniger Klammerfehler. Das Blatt liefert genau die Bausteine, die in den Aufgaben gebraucht werden.

## 1. Grundgerüst

Die Übungsleitung stellt eine Vorlage bereit (`logik-abgabe.tex` mit `exercss.cls`). Wer ohne Vorlage arbeitet:

```latex
\documentclass[11pt]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[ngerman]{babel}
\usepackage{amsmath,amssymb}
\usepackage{booktabs}
\begin{document}
...
\end{document}
```

## 2. Mathe-Modus

```latex
Inline: $A \land B$ · Display: \[ A \land B \]
```

Regel: Jedes Formelzeichen gehört in den Mathe-Modus, auch einzelne Variablen im Text — `$A$`, nicht `A`.

## 3. Junktoren und Quantoren

| Bedeutung | Befehl | Ergebnis |
|---|---|---|
| und | `\land` | $A \land B$ |
| oder | `\lor` | $A \lor B$ |
| nicht | `\neg` | $\neg A$ |
| Implikation | `\to` | $A \to B$ |
| Äquivalenz | `\leftrightarrow` | $A \leftrightarrow B$ |
| metasprachlich äquivalent | `\equiv` | $\varphi \equiv \psi$ |
| wahr / falsch | `\top` / `\bot` | $\top$, $\bot$ |
| für alle | `\forall x` | $\forall x$ |
| es existiert | `\exists x` | $\exists x$ |
| Modallogik | `\Box` / `\Diamond` | $\Box A$, $\Diamond A$ |

## 4. Große Operatoren

```latex
\bigwedge_{z,s \in P} \bigvee_{w \in P} X_{z,s,w}
\quad
\bigwedge_{\substack{s,s' \in P\\ s<s'}}
```

`\substack` erlaubt zwei Zeilen unter dem Operator. `\quad` ist ein Abstand, kein Zeilenumbruch.

## 5. Umformungsketten

Das wichtigste Konstrukt für Aufgabe 1.2: `align*` mit Begründung in der dritten Spalte.

```latex
\begin{align*}
  \varphi
  &\equiv \neg\bigl((\neg A \lor C) \to (\neg C \land (B \lor D))\bigr)
    && \text{Implikation auflösen}\\
  &\equiv \neg\bigl(\neg(\neg A \lor C) \lor (\neg C \land (B \lor D))\bigr)
    && \text{Implikation auflösen}\\
  &\equiv \neg\bigl((A \land \neg C) \lor (\neg C \land (B \lor D))\bigr)
    && \text{De Morgan}
\end{align*}
```

- `&` richtet aus, `&&` trennt die Begründungsspalte.
- `\\` beendet die Zeile; kein `\\` vor `\end{align*}`.
- `\bigl(` / `\bigr)` wachsen mit dem Inhalt.

## 6. Fallunterscheidung

```latex
f(n) = \begin{cases}
  2n+1, & n \ge 0,\\
  -2n,  & n < 0.
\end{cases}
```

## 7. Tabellen

```latex
\begin{tabular}{lcc}
  \toprule
  & frei & gebunden \\
  \midrule
  $\varphi_1$ & $\varnothing$ & $\{x,y,z\}$ \\
  \bottomrule
\end{tabular}
```

`booktabs` (`\toprule`, `\midrule`, `\bottomrule`) sieht besser aus als `\hline`.

## 8. Typische Fehler

- **Klammern:** `\mathbb{R}^n` — die geschweiften Klammern sind Pflicht, sonst wird nur `R` hochgestellt.
- **Umlaute in Mathe:** `\text{ für alle }` statt `für alle` mitten in der Formel.
- **`\\` überall:** Zeilenumbrüche funktionieren nur in `align`, `cases`, `tabular` — nicht im Fließtext.
- **Operatoren:** In der Logik `\to`, `\land`, `\lor`; in MafI1 oft `\Rightarrow`. Nicht mischen.
- **Leerzeichen:** `\forall x` ist nicht `\forall x,` — das Komma gehört zur Formel, nicht zum Quantor.
- **`\varnothing`** braucht `amssymb`.
- **`\Box`/`\Diamond`** brauchen `amssymb`; `\square` ist etwas anderes (Beweisende).

## 9. Kompilieren

```bash
latexmk -pdf logik-abgabe.tex     # empfohlen, räumt Hilfsdateien auf
pdflatex logik-abgabe.tex         # zweimal laufen für Verweise
```

Bei der Abgabe: PDF **und** `.tex` hochladen, wenn die Aufgabe es verlangt. Die Dateinamen-Regel des Kurses gilt auch hier.

## Verknüpfungen

- Anwendung: [[Logik UE01]] (KNF-Kette), [[Logik UE03]] (Tableaus), [[Logik UE04]] (Strukturen)
- In Sisyphus: `ws26/Logik/Abgaben/_latex/logik-abgabe.tex`

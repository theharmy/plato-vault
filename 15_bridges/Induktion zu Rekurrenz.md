---
title: Induktion zu Rekurrenz
aliases: ["induction to recurrence", "proving closed forms"]
tags: [fundament]
status: draft
source: "MafI1 VL03b / DAP1"
sisyphus: ""
requires: ["[[Vollständige Induktion]]", "[[Rekurrenz]]"]
leads_to: ["[[Starke Induktion]]", "[[Master-Theorem]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: MafI1 VL03b / DAP1

# Induktion → Rekurrenz

**In einem Satz.** Eine geschlossene Form einer Rekurrenz beweist man per Induktion, weil die Rekurrenz selbst schon induktiv definiert ist.

## Was du schon kennst

[[Vollständige Induktion]]: Gilt $A(1)$ und für alle $n$ die Implikation $A(n) \Rightarrow A(n+1)$, dann gilt $A(n)$ für alle $n \in \mathbb{N}$. Der Schritt beweist nie $A(n+1)$ allein, sondern immer nur „falls $A(n)$, dann $A(n+1)$“.

[[Rekurrenz]]: eine Folge durch frühere Glieder, plus Basisfall, etwa

$$
T(1) = 1, \qquad T(n) = T(n-1) + n \quad (n \ge 2).
$$

## Was daraus wird

Die Rekurrenz ist bereits eine induktive Definition: $T(n)$ wird aus $T(n-1)$ gebaut, der Basisfall startet die Folge. Genau diese Form hat der Induktionsbeweis. Behauptung:

$$
T(n) = \frac{n(n+1)}{2}.
$$

- **Anfang:** $T(1) = 1 = \frac{1 \cdot 2}{2}$.
- **Schritt:** Gilt $T(n) = \frac{n(n+1)}{2}$, so folgt aus der Rekurrenz
  $$
  T(n+1) = T(n) + (n+1) = \frac{n(n+1)}{2} + (n+1) = \frac{(n+1)(n+2)}{2}.
  $$

Der Beweis setzt die Rekurrenz genau dort ein, wo die Induktionsvoraussetzung steht. Entfalten oder Raten liefert den Kandidaten; die Induktion macht daraus eine Aussage für alle $n$.

## Was genau übernommen wird

| Induktion | Rekurrenz | Was es bedeutet |
|---|---|---|
| Aussage $A(n)$ | geschlossene Form $T(n) = \frac{n(n+1)}{2}$ | die zu beweisende Behauptung |
| Induktionsanfang $A(1)$ | Basisfall $T(1)=1$ | der Anker der Folge |
| Induktionsvoraussetzung $A(n)$ | $T(n) = T(n-1)+n$ für festes $n$ | die Rekurrenz wird zur Annahme |
| Induktionsschritt $A(n) \Rightarrow A(n+1)$ | $T(n+1) = T(n)+(n+1)$ | Einsetzen in die Rekurrenz |
| starke Induktion | mehrere Vorgänger, z. B. $T(n-1)+T(n-2)$ | der Schritt greift weiter zurück |
| „für alle $n$“ | Gültigkeit der Form für alle $n$ | der Schluss bleibt derselbe |

## Wo es ohne die Voraussetzung schiefgeht

Ohne Basisfall definiert die Rekurrenz keine Folge. $T(n) = 2T(n-1)$ hat für jedes $T(0)=c$ die Lösung $T(n) = c\,2^n$; die geschlossene Form ist nicht eindeutig, weil der Anker fehlt. Der Induktionsbeweis hätte ebenfalls keinen Anfang.

Endlich viele geprüfte Werte ersetzen den Schritt nicht. Der Kandidat

$$
T(n) = \frac{n(n+1)}{2} + (n-1)(n-2)(n-3)
$$

stimmt für $n=1,2,3$ mit der Folge überein, bei $n=4$ liefert er $16$ statt $10$. Im Induktionsschritt weicht der Kandidat um $3(n-1)(n-2)$ ab; die Behauptung ist falsch, obwohl drei Stichproben passen.

## Vorkommen

- **MafI1 VL03b:** vollständige Induktion als Beweisschema.
- **DAP1:** Rekurrenzen lösen durch Entfalten, Raten und Induktion.
- **DAP1, Master-Theorem:** liefert die $\Theta$-Klasse; die Induktion begründet sie.
- **Übungen:** Summenformeln wie $\sum_{k=1}^{n} k = \frac{n(n+1)}{2}$.

## Selbsttest

> [!question]- Warum reicht es nicht, die ersten Werte zu prüfen?
> Weil eine Rekurrenz unendlich viele Glieder hat. Ein Kandidat kann an $n=1,2,3$ passen und ab $n=4$ scheitern; erst der Induktionsschritt zeigt, dass der Übergang von $n$ zu $n+1$ überall trägt.

> [!question]- Warum braucht die Rekurrenz einen Basisfall?
> Ohne ihn ist nur eine Beziehung zwischen Gliedern gegeben, keine konkrete Folge. $T(n)=2T(n-1)$ erlaubt jedes $T(0)=c$, also auch jede Form $c\,2^n$.

> [!question]- Wann braucht man starke Induktion?
> Wenn der Schritt nicht nur $T(n)$, sondern mehrere frühere Glieder benutzt, etwa bei $T(n) = T(n-1)+T(n-2)$. Dann ist die Voraussetzung „für alle $k<n$“ statt nur „für $n$“.

## Verknüpfungen

- Braucht: [[Vollständige Induktion]], [[Rekurrenz]]
- Führt zu: [[Starke Induktion]], [[Master-Theorem]]
- In Sisyphus: —

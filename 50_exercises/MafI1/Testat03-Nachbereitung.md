---
title: "Testat03 — Nachbereitung"
aliases: ["Testat 3 Aufgaben", "Testat03 Lösungen", "Testat Nachbereitung"]
tags: [math/linalg, uebung]
status: draft
source: "eigene Rekonstruktion der Testat-Aufgaben (04.12.2026)"
sisyphus: ""
requires: ["[[Körper]]", "[[MafI1 UE05]]", "[[Testat03]]"]
leads_to: []
---

> [!warning]- Ungeprüft · draft
> Rekonstruktion aus dem Gedächtnis — Aufgabenstellung, Nummerierung und Notation können abweichen. **K1–K9 und Satz 2.24 waren als Spickzettel gegeben.**

# Testat03 — Nachbereitung

**Die beiden Aufgaben.** Beide spielen in derselben Struktur mit $+$ und $\cdot$ (Ring/Körper), mit $\lambda,\mu$ als Elementen.

1. Zeige: $(-\lambda)(-\mu)=\lambda\mu$.
2. Zeige: $(\lambda+\mu)+\bigl((-\lambda)+(-\mu)\bigr)=0$.

## Aufgabe 1 — $(-\lambda)(-\mu)=\lambda\mu$

### Kurzfassung (mit dem Spickzettel)

> [!example]- Lösung
> Mit Satz 2.24(5) — $(-1)\lambda=-\lambda$ — und Satz 2.24(6) — $(-1)(-1)=1$:
> $$(-\lambda)(-\mu)=\bigl((-1)\lambda\bigr)\bigl((-1)\mu\bigr)
> =\bigl((-1)(-1)\bigr)(\lambda\mu)=1\cdot(\lambda\mu)=\lambda\mu.$$
> Zitiert: 2.24(5), 2.24(6), K5/K6 (Assoziativität/Kommutativität von $\cdot$), K7 (neutrale $1$). $\square$

Das ist die Zwei-Zeilen-Lösung, die der Spickzettel ermöglicht.

### Allgemeine Fassung (ohne 2.24(5)/(6))

> [!info]- Warum die Regel überhaupt gilt
> **Schritt 1: $(-a)b=-(ab)$.** Mit K2, K4, K9/K6:
> $$(-a)b+ab=\bigl((-a)+a\bigr)b=0\cdot b=0.$$
> Nach **Satz 2.24(3)** (Eindeutigkeit des additiven Inversen) ist $(-a)b$ das Inverse von $ab$, also $(-a)b=-(ab)$.
>
> **Schritt 2: $a(-b)=-(ab)$.** Genauso:
> $$a(-b)+ab=a\bigl((-b)+b\bigr)=a\cdot0=0,$$
> also $a(-b)=-(ab)$ nach 2.24(3).
>
> **Schritt 3: zusammen.**
> $$(-a)(-b)=-\bigl(a(-b)\bigr)=-\bigl(-(ab)\bigr)=ab.$$
> Die erste Gleichheit ist Schritt 1 mit $a$ und $-b$, die zweite Schritt 2, die dritte $-(-x)=x$.
>
> Für $0\cdot b=0$: $0\cdot b=(0+0)b=0\cdot b+0\cdot b$; addiere $-(0\cdot b)$ auf beiden Seiten (K1, K3, K4), dann $0=0\cdot b$.
>
> Das gilt in jedem **Ring**, nicht nur im Körper.

## Aufgabe 2 — die Summe ist null

> [!example]- Lösung
> $$(\lambda+\mu)+\bigl((-\lambda)+(-\mu)\bigr)
> =(\lambda+(-\lambda))+(\mu+(-\mu))
> =0+0=0.$$
> Begründung: K1 (Klammern verschieben), K2 (Summanden tauschen), K4 ($\lambda+(-\lambda)=0$), K3 ($0+0=0$). $\square$

**Folgerung.** $(-\lambda)+(-\mu)$ ist ein additives Inverses von $\lambda+\mu$. Nach **Satz 2.24(3)** ist das Inverse eindeutig, also

$$(-\lambda)+(-\mu)=-(\lambda+\mu).$$

## Was die Aufgaben prüfen

- **2.24(5)/(6)** anwenden können: $(-1)\lambda=-\lambda$, $(-1)(-1)=1$.
- **Distributivität und Klammern:** $(-a)b+ab=\bigl((-a)+a\bigr)b$.
- **Eindeutigkeit des Inversen:** „Summe $=0$“ ⇒ „ist das Inverse“.
- **Additive Gruppe:** K1, K2, K3, K4 sauber zitieren.

## Notation

- $(G,+,\cdot)$ mit **zwei** Verknüpfungen ist keine Gruppe, sondern ein **Ring** (oder Körper). Gruppe ist $(G,+)$ allein.
- Statt „Skalar“ schreib $\lambda,\mu\in\mathbb{K}$ (bzw. $R$).
- Klammern setzen:
$$(\lambda+\mu)+\bigl((-\lambda)+(-\mu)\bigr)=0.$$
Ohne Klammern ist nicht klar, ob $\lambda+\bigl(\mu+((-\lambda)+(-\mu))\bigr)$ gemeint ist — dieselbe Summe, aber schwer lesbar.

## Verknüpfungen

- Axiome und Sätze: [[Körper#Sätze|Körper → Sätze]] (Satz 2.24, Satz 2.32)
- Die gleichen Identitäten ausführlich: [[MafI1 UE05]] A4
- Testat-Hub: [[Testat03]]

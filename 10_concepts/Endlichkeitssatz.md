---
title: "Endlichkeitssatz"
aliases: ["compactness theorem", "Kompaktheitssatz", "compactness"]
tags: [math/discrete]
status: draft
source: "Logik, Kap. A.4 (WS26/27)"
sisyphus: "ws26/Logik/Vorlesungen/VL_A4_Vollstaendigkeitssatz-und-Endlichkeitssatz.pdf"
requires: ["[[Erfüllbarkeit]]", "[[Vollständigkeitssatz]]"]
leads_to: ["[[Folgerung]]"]
---

> [!warning]- Ungeprüft · draft
> Quelle: Logik, Kap. A.4 (WS26/27)

# Endlichkeitssatz

**In einem Satz.** Der Endlichkeitssatz besagt, dass eine Formelmenge genau dann erfüllbar ist, wenn jede endliche Teilmenge erfüllbar ist.

## Lesen & Schreiben

- Liest man: „$\Phi$ ist kompakt“, „Erfüllbarkeit überträgt sich von allen endlichen Teilmengen auf die ganze Menge“
- Symbole: $\Phi$ erfüllbar $\iff$ jede endliche Teilmenge $\Phi_0 \subseteq \Phi$ ist erfüllbar
- Auch **Kompaktheitssatz** genannt
- Englisch: compactness theorem
- Nicht verwechseln mit: [[Vollständigkeitssatz]] — der Endlichkeitssatz vergrößert die Formelmenge, der Vollständigkeitssatz verbindet $\models$ und $\vdash$

## Definition

> [!abstract] Endlichkeitssatz (A.4.3)
> Sei $V$ eine abzählbare Menge aussagenlogischer Variablen und $\Phi$ eine unendliche Menge aussagenlogischer Formeln über $V$. Dann sind äquivalent:
> - (i) $\Phi$ ist erfüllbar.
> - (ii) Jede endliche Teilmenge von $\Phi$ ist erfüllbar.

> [!info] Beweisidee
> (i) $\Rightarrow$ (ii) ist klar: Ein Modell von $\Phi$ erfüllt jede Teilmenge. Für (ii) $\Rightarrow$ (i) sei $\Phi_n$ die Menge der Formeln aus $\Phi$, die nur die Variablen $A_1, \dots, A_n$ verwenden. Nach Entfernen äquivalenter Doppelungen ist $\Phi_n$ endlich und erfüllbar; man wählt Modelle $\alpha_n$ und konstruiert daraus induktiv eine Belegung $\alpha$ aller Variablen, die mit unendlich vielen $\alpha_n$ übereinstimmt. Dann gilt $\alpha \models \Phi$.

## Bild

Der Endlichkeitssatz sagt: Eine unendliche Formelmenge kann nur an endlich vielen Stellen gleichzeitig scheitern. Ein Widerspruch ist immer ein endliches Objekt — endlich viele Formeln, endlich viele Variablen. Deshalb genügt es, alle endlichen Ausschnitte zu prüfen, um die ganze, möglicherweise unendliche Menge zu beurteilen. Das ist die aussagenlogische Form der Kompaktheit.

## Beispiele

> [!example] Unendliche Kette
> $$\Phi = \{A_i \Rightarrow A_{i+1} \mid i \in \mathbb{N}\} \cup \{A_1\}.$$
> Jede endliche Teilmenge betrifft nur endlich viele Indizes und ist erfüllbar, indem man alle betroffenen Variablen auf $1$ setzt. Nach dem Endlichkeitssatz ist auch $\Phi$ erfüllbar — die Belegung $A_i = 1$ für alle $i$ ist ein Modell.

> [!example] Drei Färbungen
> Sei $G$ ein ungerichteter Graph mit abzählbarer Knotenmenge. Ist jeder endliche Teilgraph von $G$ zulässig 3-färbbar, so ist auch $G$ zulässig 3-färbbar (Satz A.4.4). Man kodiert „Knoten $v_i$ hat Farbe $c_j$“ durch Variablen $A_{i,j}$; die endlichen Teilmengen der Kodierung sprechen über endliche Teilgraphen, und der Endlichkeitssatz hebt die Erfüllbarkeit auf ganz $G$.

> [!example] Endliche unerfüllbare Teilmenge
> $\Phi = \{A_1, \neg A_1, A_2, A_3, \dots\}$ ist unerfüllbar. Die endliche Teilmenge $\{A_1, \neg A_1\}$ ist bereits unerfüllbar — genau das verlangt die Kontraposition des Satzes.

> [!failure] Kein endliches Modell
> Die Menge $\Phi = \{A_i \Rightarrow A_{i+1} \mid i \in \mathbb{N}\} \cup \{A_1\}$ ist erfüllbar, hat aber kein endliches Modell: $A_1 = 1$ erzwingt induktiv $A_i = 1$ für alle $i$. Der Endlichkeitssatz garantiert nur ein Modell, nicht ein Modell mit endlich vielen wahren Variablen.

## Typische Aufgaben & Fallen

- **Aufgabentyp:** „Zeige, dass eine unendliche Formelmenge erfüllbar ist.“ — jede endliche Teilmenge prüfen und den Endlichkeitssatz anwenden.
- **Aufgabentyp:** „Zeige, dass $\Phi$ unerfüllbar ist.“ — eine endliche unerfüllbare Teilmenge angeben; das ist die Kontraposition.
- **Falle:** „jede endliche Teilmenge“ mit „eine endliche Teilmenge“ verwechseln. Für Erfüllbarkeit müssen **alle** endlichen Teilmengen erfüllbar sein.
- **Falle:** Aus der Erfüllbarkeit auf ein endliches Modell schließen. Der Satz liefert ein Modell über allen Variablen, nicht über endlich vielen.
- **Falle:** Die Abzählbarkeit der Variablenmenge übersehen. Die Formulierung A.4.3 setzt sie voraus; für beliebige Mengen wird das Auswahlaxiom benötigt.
- **Falle:** Den Endlichkeitssatz auf syntaktische Beweisbarkeit statt auf semantische Erfüllbarkeit anwenden. Er spricht über Modelle, nicht über Herleitungen.

## Selbsttest

> [!question]- Warum ist die Richtung (i) $\Rightarrow$ (ii) trivial?
> Ein Modell von $\Phi$ erfüllt jede Formel aus $\Phi$, also auch jede endliche Teilmenge. Die eigentliche Aussage ist die Umkehrung.

> [!question]- Was besagt die Kontraposition des Endlichkeitssatzes?
> Ist $\Phi$ unerfüllbar, so gibt es eine endliche unerfüllbare Teilmenge $\Phi_0 \subseteq \Phi$. Jeder Widerspruch lässt sich also durch endlich viele Formeln belegen.

> [!question]- Warum folgt der Vollständigkeitssatz für unendliche $\Gamma$ aus dem Endlichkeitssatz?
> Aus $\Gamma \models \varphi$ folgt die Unerfüllbarkeit von $\Gamma \cup \{\neg\varphi\}$. Der Endlichkeitssatz liefert eine endliche unerfüllbare Teilmenge; für diese greift die endliche Version A.4.2 und damit $\Gamma \vdash \varphi$.

## Verknüpfungen

- Braucht: [[Erfüllbarkeit]], [[Vollständigkeitssatz]]
- Führt zu: [[Folgerung]]
- In Sisyphus: `ws26/Logik/Vorlesungen/VL_A4_Vollstaendigkeitssatz-und-Endlichkeitssatz.pdf`

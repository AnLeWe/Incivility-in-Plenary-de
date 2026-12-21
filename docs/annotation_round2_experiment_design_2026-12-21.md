# Runde 2 der Annotation: das Experiment pro Paar

Dieses Dokument beschreibt das Experiment der Runde 2. Die Ziehung der Welle 2, die Gewichte und die Auswertung der Prävalenz stehen in `annotation_round2_pooling_design_2026-12-21.md` (hier "Sampling-Dokument"). Das Experiment setzt auf die dort beschriebene Liste auf und ändert an der Ziehung nichts (Abschnitt 2 unten), was es für die Ziehung bedeutet, steht dort in Abschnitt 6.

Entschieden (2026-12-21): das Treatment (Partei des Redners oder der Rednerin sichtbar oder verborgen), die Einheit der Zuteilung (das Paar), die Zielgröße der Prävalenz (unter sichtbarem Label), und dass die Prävalenz die Nebenrolle hat, das Hauptergebnis ist der Unterschied zwischen den Bedingungen. Offen (Abschnitt 5): die Zuteilungsregel, und ob jeder TOP in einer oder in beiden Bedingungen annotiert wird.


Runde 2 soll ein Experiment tragen. Das Treatment ist die Sichtbarkeit der Partei des Redners oder der Rednerin: Ein Teil der Paare sieht die Parteilabels (wie in Runde 1, wo das Label überall sichtbar war), der andere Teil nicht. Die Ziehung und das Experiment sind zwei getrennte Zufallsschritte.

## 1. Zuteilung zu Treatment- und Kontrollgruppe

Entschieden ist, was das Treatment ist. Offen ist, wie die Paare den beiden Bedingungen zugeteilt werden. Was unten steht, ist ein Vorschlag und die Bedingungen, die jede Regel erfüllen muss.

Die Einheit der Randomisierung ist das Paar, also der Block der App (Sampling-Dokument 2.4). Beide Mitglieder eines Paares sehen dieselbe Bedingung, sonst wäre ihre Übereinstimmung nicht mehr interpretierbar.

Vorschlag: Zugeteilt wird nach der Reihenfolge, in der die Paare beginnen, abwechselnd: Paar 0 die eine Bedingung, Paar 1 die andere, Paar 2 wieder die erste. Dafür braucht die App einen Paarzähler über alle Sessions hinweg. Der vorhandene Zähler `chain_slot` taugt nicht direkt: Er zählt Teilnehmende, nicht Paare (das Paar ist `chain_slot // 2`, ein Abwechseln nach `chain_slot` würde die beiden Mitglieder eines Paares trennen), und er beginnt in jeder Session und für jede Sprache bei 0, so dass Paar 0 jeder Session dieselbe Bedingung bekäme und die Bedingung mit der Session verwechselt wäre. Richtig ist ein globaler Paarindex (die Zahl der bisher vergebenen Blöcke, die die App über `handed_counts` kennt) modulo 2, oder eine pro Paar gespeicherte Zufallszuteilung mit festem Seed. Das Abwechseln ist eine Blockrandomisierung nach Ankunft: Die Zahl der Paare in Treatment und Kontrolle unterscheidet sich höchstens um eins, auch bei frühem Ende. Testerinnen und Tester zählen nicht mit, englische Paare ebenfalls nicht: Sie laufen über die eigene Kette mit eigenem Zähler (`next_chain_slot_en`) und werden nicht ausgewertet (Sampling-Dokument 2.4), der Paarzähler des Experiments zählt nur deutsche Paare der Welle-2-Liste.

Bedingung, als Schwester der Stopp-Bedingung aus Sampling-Dokument 2.4: Welche Bedingung ein Paar bekommt, hängt nicht davon ab, welche TOPs in seinem Block liegen. Dazu gehört eine Prüfung der Liste: Wiederholt sich das Verschränkungsmuster aus Sampling-Dokument 2.3 mit einer Periode, die 8 TOPs (zwei Blöcke) teilt, landet eine Schicht immer in derselben Bedingung. Darum werden die Schichtpositionen ausgelost und nicht nach einem festen Muster gesetzt.

## 2. Was an der Ziehung unverändert bleibt

Alles aus den Abschnitten 2 und 3 des Sampling-Dokuments. Die Liste wird unabhängig vom Experiment vergeben, die Einschlusswahrscheinlichkeit eines TOPs bleibt $k_h / N_h'$, der offene Stopp bleibt erlaubt. Weil Treatment und Kontrolle den Paaren und damit den Blöcken in Ankunftsreihenfolge zugeteilt werden, ist die Menge der TOPs jeder der beiden Gruppen eine Zufallsteilmenge der vergebenen TOPs, in jeder Schicht. Treatment- und Kontrollgruppe sind darum jede für sich eine geschichtete Zufallsstichprobe des Rahmens mit den Gewichten

$$w_i = \frac{N_h'}{n_{h, \text{T}}^{\ast}} \quad \text{bzw.} \quad w_i = \frac{N_h'}{n_{h, \text{K}}^{\ast}},$$

mit $n_{h, \text{T}}^{\ast}$ und $n_{h, \text{K}}^{\ast}$ den fertigen TOPs der Schicht $h$ in der Treatment- bzw. Kontrollgruppe. Damit gibt es eine Prävalenz pro Bedingung, auf die Population hochgerechnet, und der Unterschied der beiden gewichteten Mittel ist der Treatment-Effekt auf Populationsebene.

Mit etwa 175 TOPs pro Gruppe auf 64 Schichten liegen im Mittel 2,7 TOPs pro Schicht und Gruppe, viele Schichten haben in einer Gruppe 0 oder 1. Dort geht die Varianzformel nicht, und eine Schicht, die in einer Gruppe fehlt, lässt die beiden gewichteten Mittel verschiedene Populationen beschreiben. Für die Gruppenmittel sind darum Schichten zusammenzulegen (die beiden Toxizitätsgruppen einer Kombination, oder Kombinationen benachbarter Länder) oder ein Regressionsschätzer zu nehmen, der Land, Periode, Score-Klasse und Politikfeld als Kovariaten führt. Das ist kein optionaler Feinschliff, sondern nötig.

## 3. Was sich ändert

$y$ ist nicht mehr eine Größe. Jeder TOP wird unter einer Bedingung annotiert, und wenn das Label die Bewertung ändert, misst die Gruppe mit verborgenem Label etwas anderes als die mit sichtbarem. Die Prävalenz der Population ist als Prävalenz unter sichtbarem Label definiert (Entscheidung 2026-12-21): so wurde Runde 1 annotiert, und so erlebt das Parlament die Rede. Die Prävalenz hat dabei die Nebenrolle, das Hauptergebnis ist der Unterschied zwischen den Bedingungen (unten, Standardfehler des Treatment-Effekts). Die 360 aus Runde 1 wurden mit sichtbarem Label annotiert. Das Pooling aus Abschnitt 4 des Sampling-Dokuments ist darum nur mit der Gruppe mit sichtbarem Label zulässig, denn nur dort gilt die Annahme gleicher Messung in beiden Wellen (Sampling-Dokument, Abschnitt 7). Die Gruppe mit verborgenem Label bleibt eine eigene Stichprobe und wird nicht mit den 360 gepoolt.

Halbe Stichprobe pro Gruppe. Von etwa 350 fertigen TOPs liegen etwa 175 in der Treatment- und 175 in der Kontrollgruppe. Der Standardfehler einer Prävalenz aus einer der beiden ist nach der Simulation 0,129 statt 0,092 Prozentpunkte (Score, volle Fertigstellung, ohne Rater-Clusterung, also die günstige Seite). Gepoolt mit den 360 hat die Gruppe mit sichtbarem Label etwa 535 TOPs statt 710.

Ausfall nach Bedingung. Dass Paare in beiden Bedingungen gleich zahlreich sind, heißt nicht, dass gleich viele TOPs fertig werden. Wenn eine Bedingung anstrengender ist, fallen dort mehr Blöcke aus, und die Nonresponse-Anpassung aus Abschnitt 3 des Sampling-Dokuments ist pro Bedingung zu rechnen. Der Vergleich der Fertigstellungsraten zwischen den Bedingungen gehört in die Auswertung.

Standardfehler des Treatment-Effekts. Die Messeinheit ist der TOP, die Randomisierungseinheit das Paar. Paare unterscheiden sich in ihrer Strenge, das ist die Rater-Varianz, und sie ist innerhalb eines Blocks von 4 TOPs gemeinsam. Der Standardfehler des Unterschieds zwischen Treatment- und Kontrollgruppe muss deshalb nach Paaren geclustert werden (R: `survey::svydesign` mit `ids = ~pair` oder ein gemischtes Modell mit Paar als Zufallseffekt). Bei 350 fertigen TOPs in Blöcken von 4 sind das 88 Paare, 44 je Bedingung (Runde 1: 178 deutsche Teilnehmende, 89 Paare, für 360 TOPs). Die Zahl der Paare ist die bindende Stichprobengröße des Experiments, nicht die 350 TOPs. Runde 1 liefert dazu nur die Streuung zwischen Paaren bei sichtbarem Label, keinen Hinweis auf die Größe des Effekts, weil dort alle das Label sahen.

Balance der TOPs. Treatment- und Kontrollgruppe bekommen im Erwartungswert gleiche TOPs, bei 175 pro Gruppe aber mit Zufallsstreuung in Toxizität, Land und Länge. Da Score, Land, Periode, Politikfeld und Länge für jeden TOP bekannt sind, lässt sich das in der Analyse ausgleichen (Regression auf diese Merkmale oder Raking pro Gruppe auf dieselben Ränder wie in Sampling-Dokument 4.3).

## 4. Eine stärkere Variante

Jeder TOP von zwei Paaren annotieren lassen, eines in der Treatment-, eines in der Kontrollgruppe: Dann wird der Treatment-Effekt innerhalb des TOPs gemessen und die TOP-Streuung fällt aus dem Vergleich heraus. Kostet die doppelte Annotation pro TOP, also halb so viele verschiedene TOPs für die Prävalenz. Welche Variante, ist eine Abwägung zwischen dem Experiment und der Prävalenzschätzung, und hängt davon ab, wie viele Paare kommen.

## 5. Offene Punkte

Die Zuteilung der Paare zu Treatment- und Kontrollgruppe (Abschnitt 1, Vorschlag: abwechselnd nach einem globalen Paarzähler). Ob jeder TOP in einer der beiden Gruppen oder in beiden annotiert wird (Abschnitt 4). Das geplante $n$ der Welle 2 unter dem Experiment (Sampling-Dokument, Abschnitt 6). Die Umsetzung in der App (Stand des Codes 2026-12-21): `show_party` ist eine Session-Einstellung, `speaker_role()` in `survey/annotation/__init__.py` liest nur sie und wird für jede Stufe aufgerufen. Eine Session mit `show_party=False` zeigt darum auch in Quiz und Übungen "Name (Abgeordnete:r)" statt der Partei. Zwei Änderungen sind nötig: (1) ein Feld pro Spieler, gesetzt beim ersten Mitglied des Paares in `assigned_tops` und vom zweiten übernommen wie `top_ids`, das `speaker_role()` statt der Session-Einstellung liest, und das der Export schreibt. (2) `speaker_role()` bekommt die Stufe mit und zeigt in Quiz und Übungen immer die Partei, so dass beide Bedingungen dasselbe Training sehen wie Runde 1 und der Unterschied erst bei den vier echten TOPs beginnt.

Zu entscheiden: der Name des Redners oder der Rednerin bleibt in beiden Bedingungen sichtbar. Bei bekannten Personen trägt er die Partei mit, so dass "Label verborgen" dort nur halb verborgen ist und der gemessene Treatment-Effekt kleiner ausfällt als der Effekt des Parteiwissens. Drei Wege: (a) den Namen lassen und die Abschwächung im Dokument benennen, (b) den Namen in der verborgenen Bedingung durch "Redner:in 1, 2, ..." pro TOP ersetzen (Anreden und Zwischenrufe im Text nennen Namen trotzdem), (c) in der Analyse nach Prominenz unterscheiden (Regierungsmitglieder und Fraktionsvorsitzende gegen übrige). Offen.

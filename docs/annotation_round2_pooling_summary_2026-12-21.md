# Runde 2 der Annotation: Kurzfassung des Verfahrens

Stand 2026-12-21. Diese Kurzfassung folgt den acht Punkten des Vorschlags vom 2026-12-21 (Wellen zusammenführen und auswerten) und nennt zu jedem die Entscheidung, die Formel und die Zahl. Herleitungen, Simulationen und Prüfungen stehen in `annotation_round2_pooling_design_2026-12-21.md`, das Experiment in `annotation_round2_experiment_design_2026-12-21.md`.

Begriffe: Zelle = Land x Periode x Politikfeld (671, Schichten der Runde 1). Schicht (Index $h$) = Land x Periode x Toxizitätsgruppe (64, Schichten der Welle 2). Score = Anteil der ersten 100 Absätze eines TOPs mit toxicBERT-Wahrscheinlichkeit über 0,5 (Version v2, Parteinamen maskiert). Er steht in allen Simulationen stellvertretend für die Annotation, weil er für jeden TOP vorliegt.

## 1. Unabhängige Ziehung für Welle 2

Population: alle 56.884 Tagesordnungspunkte (TOPs) der 16 Landtage seit 2009-09-29 mit mindestens 30 Absätzen (Segment 0 ausgeschlossen, Fragestunden und die im November ausgeschlossenen Kategorien eingeschlossen). Rahmen der Welle 2: die 56.528 TOPs ohne die 356 in Runde 1 an deutsche Paare vergebenen (Punkt 2). Annotiert werden je TOP die ersten bis zu 100 Absätze.

Schichten: Land x Periode (vor oder nach dem AfD-Einzug, Jahre nach einem Austritt zählen als post) x Toxizitätsgruppe (Score über 3 % oder nicht), 64 Schichten. Die obere Toxizitätsgruppe umfasst 23 % der Population und 41 % der 360. Die Grenze 3 % ist das 75. Perzentil des Scores. Simuliert mit Grenzen 2 / 2,5 / 3 / 4 %: zwischen 2 und 3 % gleiches Ergebnis (Wurzel MQF des gerakten Schätzers 0,063 bis 0,065), darüber kleine Schichten (13 TOPs bei 4 %). Erwartetes Score-Mittel der Welle 2 bei 3 : 1: 3,16 % (Runde 1: 3,38 %, Population 2,21 %).

Zuteilung von $n = 350$ neuen TOPs (Entscheidung 2026-12-21): mindestens 2 pro Schicht, der Rest auffüllend. Eine Kombination Land x Periode bekommt einen Anteil proportional zu ihrem Fehlbetrag gegenüber dem Ziel $(356 + n) / 32$ TOPs über beide Runden, innerhalb der Kombination im Verhältnis 3 : 1 zugunsten der oberen Toxizitätsgruppe. Bei $n = 350$ liegen die Summen pro Kombination über beide Runden zwischen 18 und 26.

Liste: innerhalb jeder Schicht eine zufällige Permutation des Rahmens. Zuerst die 128 Minimum-TOPs (zwei je Schicht), danach die Schichten verschränkt im Verhältnis ihrer Restquoten. Die Liste wird einmal mit festem Seed (898394) erzeugt. Die App vergibt sie von vorn in Blöcken von 4 TOPs pro Paar, so dass jedes Anfangsstück eine geschichtete einfache Zufallsstichprobe ist und die Runde an jeder Stelle enden darf.

Rahmen der Welle 2 ist die ganze Population, die 356 Runde-1-TOPs eingeschlossen (Entscheidung 2026-12-22, zuvor ohne sie): ein Runde-1-TOP kann erneut gezogen werden, erwartet 3 bei $n = 350$, bekommt dann ein zweites Paar und zählt im gepoolten Schätzer einmal. So ist Welle 2 für sich eine Zufallsstichprobe der Population und schätzt deren Mittel ohne Annahme über Runde 1. Designgewicht eines fertigen Welle-2-TOPs, aus den realisierten Zahlen der Schicht ($N_h$ TOPs in der Population, $k_h$ vergeben, $n_h^{\ast}$ fertig):

$$w_i = \frac{N_h}{k_h} \cdot \frac{k_h}{n_h^{\ast}} = \frac{N_h}{n_h^{\ast}}.$$

Der zweite Faktor ist die Nonresponse-Anpassung unter der Annahme, dass innerhalb der Schicht der Inhalt nicht bestimmt, welcher vergebene TOP fertig wird. Ob eine feinere Gewichtungsklasse nötig ist (Fensterlänge, Position im Block, Score-Klasse), wird nach der Runde am Vergleich fertig gegen vergeben entschieden.

## 2. Die 360 mit den Gewichten, die sie in Welle 2 gehabt hätten

Im gepoolten Schätzer zählen die $m_h$ Runde-1-TOPs einer Schicht wie zusätzliche Welle-2-Ziehungen. Runde 1 hat 356 TOPs an deutsche Paare vergeben und 4 an ein englisches Paar. Die 4 englischen zählen wie nie bearbeitete TOPs, englische Bearbeitungen werden nicht analysiert. 324 der 356 haben zwei vollständige deutsche Bearbeitungen und zählen in $m_h$ (Export vom 2026-12-08: 322 und 34; am 2026-12-22 schloss eine weitere Person ihren Block ab, dazu kamen he_20_75_4 und rp_16_37_16; aus dem nächsten Export zu bestätigen). Offen: die 32 mit einer Bearbeitung auffüllen ($m_h$ = 356) oder als Nonresponse der Runde 1 behandeln (gezogen 356, geantwortet 324, Nonresponse-Faktor in der Schicht, sie behalten ihre Ziehungswahrscheinlichkeit aus Runde 1). Simuliert auf dem Export vom 2026-12-08 mit 356 und mit 322: Wurzel MQF 0,067 gegen 0,072 bei $n = 350$, kein Unterschied von Belang. Formel:

$$w_i = \frac{N_h}{m_h + n_h^{\ast}} \quad \text{für alle } m_h + n_h^{\ast} \text{ TOPs der Schicht } h,$$

ein in beiden Runden gezogener TOP einmal gezählt (Nenner dann die Zahl verschiedener TOPs, sein $y$ das Mittel aller seiner Urteile).

Das ist eine Annahme, kein Design: Innerhalb der Schicht sehen die Runde-1-TOPs im Mittel aus wie zufällig gezogene. Runde 1 hat innerhalb ihrer Zellen nach Toxizität ausgewählt (die 1.125 toxischsten von 2.281 Kandidaten), deshalb muss die Toxizität in der Pooling-Gruppe stehen. Prüfgröße mit dem Score:

$$\delta_h = \bar y_h^{360} - \bar y_h^{\text{Pop}}, \qquad \delta = \frac{\sum_h m_h \delta_h}{\sum_h m_h}.$$

| Einteilung | $\delta$ in Prozentpunkten |
| --- | --- |
| keine | +1,18 |
| 671 Zellen Land x Periode x Politikfeld | +1,07 |
| 64 Schichten Land x Periode x Toxizitätsgruppe | +0,31 |
| 4 Score-Klassen | +0,06 (zirkulär, Klassen aus dem Score gebaut) |

## 3. Die im November ausgeschlossenen TOPs doppelt zählen

7.553 TOPs (13,3 % der Population) hatten in Runde 1 Wahrscheinlichkeit 0, unter den 360 ist keiner. Mit den Gewichten aus Punkt 2 sind sie im gepoolten Schätzer nur mit $0{,}133 \cdot n_h^{\ast} / (m_h + n_h^{\ast})$ vertreten, in der Simulation 6,7 % statt 13,3 %. Ein Ausschluss-Flag (ausgeschlossen ja oder nein) als Rand des Rakings (Punkt 6) hebt den Anteil auf 13,3 %, der Faktor auf die ausgeschlossenen Welle-2-TOPs ist in der Simulation 1,89 bei $n = 350$ und 2,77 bei $n = 175$. Die Verdopplung ist bei gleich großen Wellen die richtige Größenordnung, das Raking liefert den Faktor aus den realisierten Zahlen.

## 4. Das Beispielstratum

Der Vorschlag nennt als Stratum eine Zelle (Baden-Württemberg, pre, ein Politikfeld). Dieses Verfahren schichtet Welle 2 nach Land x Periode x Toxizitätsgruppe, nicht nach Zellen, aus drei Gründen: 350 TOPs auf 671 Zellen lassen 586 Zellen weniger als einen TOP erwarten, die Varianz und der Nonresponse-Faktor brauchen mindestens 2 fertige TOPs pro Schicht. Die Zelle fängt die Toxizitätsauswahl der Runde 1 nicht auf ($\delta$ 1,07 gegen 0,31). Die 360 füllen nur 287 der 671 Zellen, 225 Zellen haben einen einzigen Runde-1-TOP. Das Politikfeld bleibt als Rand des Rakings (21 Kategorien) und als Analysevariable, und die Zellabdeckung nach beiden Runden wird berichtet (ohne Vorrang für leere Zellen etwa 430 von 671 Zellen besetzt, mit absolutem Vorrang etwa 490). Dieser Punkt ist zur Abstimmung offen.

## 5. Vergleichbarkeit innerhalb der Strata

Die Annahme aus Punkt 2 lässt sich mit dem Score prüfen (Tabelle oben) und nach Welle 2 mit der Annotation selbst: pro Score-Klasse das Mittel der 360 gegen das designgewichtete Mittel der Welle-2-TOPs derselben Klasse. Ihre Verletzung verzerrt den gepoolten Schätzer um

$$\text{Bias}(\hat{\bar y}_{\text{pool}}) = \sum_h \frac{N_h}{N} \cdot \frac{m_h}{m_h + n_h^{\ast}} \cdot \delta_h,$$

mit dem Score bei $n = 350$: +0,22 Prozentpunkte vor dem Raking, +0,05 danach, bei einer Standardabweichung des gepoolten Schätzers von 0,039. Für die Ausgeschlossenen ist die Annahme per Konstruktion verletzt und wird durch das Flag umgangen (Punkt 3). Was innerhalb einer Score-Klasse mit dem Inhalt zusammenhängt, kann kein Gewicht sehen. Darum wird der mittlere quadratische Fehler berichtet, nicht allein der Standardfehler.

## 6. Designgewichte und Post-hoc-Gewichte

Designgewichte: Punkt 1 (Welle 2) und Punkt 2 (gepoolt). Post-hoc: Raking (iteratives proportionales Anpassen) der gepoolten Gewichte auf vier Ränder der Population, Land x Periode (32), Score-Klasse (4: 0, bis 2 %, bis 3 %, über 3 %), Politikfeld (21), Ausschluss-Flag (2). Das Raking setzt auf den Schichtgewichten auf und erhält die Ziehungsraten der Welle 2. Kish-Designeffekt der gerakten Gewichte 1,61.

## 7. Auswertung

Welle 2 allein: geschichtete einfache Zufallsstichprobe der Population,

$$\hat{\bar y}_{W2} = \frac{1}{N} \sum_{i \in \text{Welle 2}} \frac{N_h}{n_h^{\ast}} \, y_i, \qquad \hat V = \frac{1}{N^2} \sum_h N_h^2 \left(1 - \frac{n_h^{\ast}}{N_h}\right) \frac{s_h^2}{n_h^{\ast}},$$

Standardfehler nach Paaren geclustert (`survey::svydesign(ids = ~pair, strata = ~h)`). Gepoolt: Startgewichte aus Punkt 2, Raking (Punkt 6), `svymean` auf dem gerakten Design, dazu die Verzerrung aus Punkt 5 und der mittlere quadratische Fehler. Als zweiter Schritt ein gemeinsames Modell beider Wellen mit Welleneffekt und Paar als Zufallseffekt, das die Annahme aus Punkt 2 misst statt sie vorauszusetzen.

Simulation mit dem Score als $y$, 1.000 Ziehungen, volle Fertigstellung, ohne Rater-Effekte (die günstige Seite):

| Schätzer, $n = 350$ | Bias | SD | Wurzel MSE |
| --- | --- | --- | --- |
| Welle 2 allein | 0,00 | 0,092 | 0,092 |
| gepoolt, ohne Raking | +0,22 | 0,044 | 0,224 |
| gepoolt, Raking 4 Ränder | +0,05 | 0,039 | 0,065 |

Bei $n = 175$ (eine Bedingung des Experiments): Welle 2 allein 0,129, gepoolt und gerakt Wurzel MSE 0,087.

Experiment: Partei des Redners oder der Rednerin sichtbar oder verborgen, zugeteilt pro Paar. Die Prävalenz ist als Prävalenz unter sichtbarem Label definiert (wie Runde 1), gepoolt wird nur die Bedingung mit sichtbarem Label. Der Unterschied zwischen den Bedingungen ist das Hauptergebnis, die Prävalenz hat die Nebenrolle.

## 8. Änderungen gegenüber Runde 1

Rahmen: alle TOPs ab 30 Absätzen statt 1.125 Kandidaten nach Toxizitäts-Cut. Score: v2 (Parteinamen maskiert) statt v0 (Beifall-Artefakt). Schichten: Land x Periode x Toxizitätsgruppe statt Zellen. Auswahl: Zufall innerhalb der Schichten mit 3 : 1 statt Rang des Scores. Label: pro Paar sichtbar oder verborgen statt überall sichtbar. App: eingefrorene Nachprüfung, Scroll-Protokoll, Zu-schnell-Warnung, Übungen Version 10, Blockgröße 4 wie bisher. Englische Kette: Liste der Runde 1 weiter, nicht ausgewertet.

## Offen

Schichten gegenüber Zellen (Punkt 4). Zuteilungsregel des Experiments. Die Liste ist gezogen (2026-12-22, Seed 898394, `round2_wave2_list_handed_n350_seed898394.csv` in DATA_ROOT, 56.884 Positionen, 3 Runde-1-TOPs unter den ersten 350). Die App-Datei mit den Absatztexten liegt vor (652 Positionen = 163 Blöcke zu 4, 2026-12-23, neu geordnet 2026-12-30): innerhalb eines Blocks stehen die TOPs so, dass die Debatten 1 bis 2 und 3 bis 4 kein Land teilen. Die App zeigt die Partei auf einer der beiden Hälften (Design X, Entscheidung 2026-12-30), und so kann niemand dieselben Sprecher einmal mit und einmal ohne Partei sehen. Die Menge der gezogenen TOPs ändert das nicht, nur ihre Reihenfolge innerhalb der Blöcke (38 Blöcke umsortiert, 3 Nachbartauschs). Auffüllen der 32 mit einer Bearbeitung oder nicht.

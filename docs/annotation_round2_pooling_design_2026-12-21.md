# Runde 2 der Annotation: Welle 2 als unabhängige geschichtete Ziehung, die 360 per Gewichtung dazu

Dieses Dokument beschreibt das Verfahren für Runde 2 (Stand 2026-12-21) so, dass jeder Schritt nachgerechnet werden kann: Welle 2 wird unabhängig von der Novemberziehung als geschichtete Stichprobe aus allen TOPs ab 30 Absätzen gezogen, erst allein ausgewertet, dann mit den 360 TOPs aus Runde 1 zusammengelegt, wobei die 360 das Gewicht bekommen, das sie in Welle 2 gehabt hätten, und Post-hoc-Gewichte die Verteilung über Land, Periode, Toxizität, Politikfeld und den Novemberausschluss an die Population angleichen.

Es ersetzt die zweiphasige Buchführung der Note `docs/_archive/annotation_round2_design_note_2026-12-20.md` (Optionen A und B, am 2026-12-21 archiviert, mit `annotation_round2_verfahren_vollstaendig_2026-12-21.md` und `annotation_sampling_procedure_report_2026-12-18.md`) (Schritt 1 mit den Münzen, Option A, der Take-all der 360 in Phase 2). Was von der Note bleibt, ist die Ziehungsmechanik der Option B (Schichten, auffüllende Zuteilung, Liste in zufälliger Reihenfolge, offener Stopp), nur aus der ganzen Population statt aus der Kandidatenliste. Die ausführliche Fassung der Begriffe steht in `docs/_archive/annotation_round2_verfahren_vollstaendig_2026-12-21.md`, Abschnitt 0.

Alle Zahlen stammen aus `DATA_ROOT/labelling/annotation_sample/simulation/population_p30-inf_v2share.parquet` (Stand 2026-12-21) und aus einer Simulation dieses Verfahrens mit dem Score als Zielgröße (1.000 Wiederholungen, Seed 20261221, Skript `sim_pooling.py` eines unabhängigen Prüflaufs vom 2026-12-21, noch nicht ins Repo übernommen). Eine erste Fassung dieses Dokuments wurde am 2026-12-21 von einem unabhängigen Prüfer gegengelesen, die Fassung hier arbeitet dessen Befunde ein (Abschnitt 11).

Begriffe, in diesem Dokument fest: **Zelle** = Land x Periode x Politikfeld (671 Zellen, die Schichten der Novemberziehung für Runde 1). **Schicht** (Index $h$) = Land x Periode x Toxizitätsgruppe (64 Schichten, die Schichten der Ziehung für Welle 2 und zugleich die Pooling-Gruppen). **Kombination** (Index $c$) = Land x Periode (32 Kombinationen). **Toxizitätsgruppe** = obere (Score über 3 %) oder untere. **Score-Klasse** = eines der vier Fächer des Scores (Abschnitt 1). **Pooling-Gruppe** = Gruppe, innerhalb derer die 360 wie Welle-2-Ziehungen behandelt werden (Abschnitt 4, hier die Schicht). **Gewichtungsklasse** = Gruppe, innerhalb derer die Fertigstellung als zufällig gilt (Abschnitt 3, im einfachsten Fall die Schicht). **Rand** = eine Randverteilung des Rakings (4.3). **Bedingung** = Label sichtbar oder verborgen (Experiment, Abschnitt 6).

**Entscheidungen vom 2026-12-21 und 2026-12-22** (nach der Simulation in 4.5): Toxizitätsgrenze 3 % (Sensitivität in 2.1). Verhältnis 3 : 1. Geplantes $n = 350$. Runde 1 hat 356 TOPs an deutsche Paare vergeben und 4 an ein englisches Paar. Die 4 englischen zählen wie nie bearbeitete TOPs und liegen im Rahmen der Welle 2, englische Bearbeitungen werden nicht analysiert (Entscheidung 2026-12-21, auch 2 und 11). Rahmen der Welle 2 ist die ganze Population, die 356 eingeschlossen (Entscheidung 2026-12-22, Gründe in 2.1): ein Runde-1-TOP kann erneut gezogen werden und bekommt dann ein zweites Paar, erwartet 3 bei $n = 350$, im gepoolten Schätzer zählt er einmal. Bis 2026-12-21 lagen die 356 außerhalb des Rahmens, die Ausgaben dieser Fassung tragen `_framenew`. Ziel der Zuteilung $(356 + n) / 32$. Von den 356 haben 324 zwei vollständige deutsche Bearbeitungen und zählen in $m_h$, 32 haben eine (Export vom 2026-12-08: 322 und 34; am 2026-12-22 schloss eine weitere Person ihren Block ab, dazu kamen he_20_75_4 und rp_16_37_16; aus dem nächsten Export zu bestätigen). Für die 32 mit einer Bearbeitung ist offen, ob sie am Anfang der Welle 2 aufgefüllt werden (je eine weitere Person, Label sichtbar, eigener Vergabemodus) und dann mitzählen ($m_h$ = 356), oder ob sie als Nonresponse der Runde 1 behandelt werden. Im zweiten Fall bleibt $m_h$ die Zahl der gezogenen TOPs (356), geantwortet haben 324: Designgewicht $N_h / (m_h + n_h^*)$ mit den 356, dann Nonresponse-Faktor $(m_h + n_h^*) / (r_h + n_h^*)$ mit $r_h$ = fertige Runde-1-TOPs der Schicht. Das Produkt ist $N_h / (r_h + n_h^*)$, die Simulation schreibt das als "$m_h$ = 322" (Stand des Exports vom 2026-12-08). Die 32 behalten ihre Ziehungswahrscheinlichkeit aus Runde 1, die fertigen TOPs ihrer Schicht tragen ihr Gewicht mit. Annahme: das Abbrechen hängt innerhalb der Schicht nicht mit der Unzivilität zusammen. Auf den Runde-1-Daten (Score v2): Median 3,0 in beiden Gruppen, Anteil obere Toxizitätsgruppe 41 % gegen 41 %, Mittel 2,94 (34) gegen 3,44 (322), gerechnet auf dem Export vom 2026-12-08, kein Hinweis auf einen Zusammenhang bei schwacher Evidenz (n = 34). Ob ihre eine Bearbeitung in die Schätzung eingeht, ist eine eigene Frage (6). Die Rechenbeispiele und Zahlen in den Abschnitten 1 bis 4 sind mit den 360 in Runde 1 bearbeiteten TOPs (356 deutsch, 4 englisch) als $m_h$ geschrieben, wo nichts anderes steht, die Simulation in 4.5 (zweite Tabelle) hat beide Fassungen, die Unterschiede sind klein. Seed der Ziehung 898394, zufällige Reihenfolge innerhalb der Schicht. Die Liste wurde am 2026-12-22 gezogen (`simulate_round2_pooling.py --draw --versions handed`, die Ziehungen vom 2026-12-21 ohne die 356 liegen in `_archive/`): `DATA_ROOT/labelling/annotation_sample/round2_wave2_list_handed_n350_seed898394.csv`, alle 56.884 TOPs der Population (Spalte `in_round1`, 3 Runde-1-TOPs unter den ersten 350 an den Positionen 40, 168 und 328), die ersten 128 Positionen je zwei pro Schicht, die ersten 350 genau die Zuteilung, jedes längere Anfangsstück hält die Anteile der Zuteilung (Prüfungen im .json daneben).

## 1. Grundgesamtheit und bekannte Merkmale

Grundgesamtheit: alle Tagesordnungspunkte (TOPs) ab 2009-09-29 mit mindestens 30 Absätzen, ohne das Segment vor dem ersten TOP eines Protokolls. $N = 56.884$ TOPs. Die Frage "alter November-Pool oder alle TOPs ab 30 Absätzen" stellt sich hier nicht mehr: Welle 2 zieht aus allen TOPs ab 30 Absätzen, die im November ausgeschlossenen TOPs sind Teil der Population.

Für jeden dieser TOPs sind vor jeder Annotation bekannt:

Land und Periode (vor oder nach dem Einzug der AfD in diesen Landtag), zusammen 32 Kombinationen. Das Politikfeld aus dem Topic-Modell (21 Felder). Die Zahl der Absätze. Der Score: der Anteil der ersten 100 Absätze, die der maskierte toxicBERT (Version v2) mit Wahrscheinlichkeit über 0,5 als toxisch bewertet. Der alte Score v0 (ohne Maskierung, mit dem Beifall-Artefakt), nach dem Runde 1 ausgewählt hat. Das Ausschluss-Flag: ob der TOP im November aus dem Pool ausgeschlossen war (Fragestunden-Flag, $r_d$-Schwelle oder Jahre nach einem AfD-Austritt), 7.553 TOPs, 13,3 %. Ob der TOP zu den 360 in Runde 1 annotierten gehört.

In allen Rechnungen dieses Dokuments steht $y_i$ für den Score v2, weil er als einzige Größe für alle 56.884 TOPs vorliegt und die Wahrheit damit bekannt ist. In der Auswertung ist $y_i$ der annotierte Wert eines TOPs. Die Formeln gelten für beide, die Zahlen hier nur für den Score, und sie sind für den Score günstig, weil die Schichten und Score-Klassen aus eben diesem Score gebaut sind.

Verteilung des Scores über die 56.884 TOPs: 30 % haben den Wert 0 (kein toxischer Absatz im Fenster), der Median liegt bei 1,4 %, das 75. Perzentil bei 3,0 %, das 90. bei 5 %, das 95. bei 7 %. Anteile der TOPs je Bereich: 0 % der Absätze 30,2 %, über 0 bis 1,4 % 19,6 %, über 1,4 bis 3 % 27,4 %, über 3 bis 5 % 13,0 %, über 5 bis 7 % 3,8 %, über 7 % 6,2 %. Die Bereiche zwischen den Perzentilen sind nicht gleich groß, weil der Score auf dem Raster von Hundertsteln liegt und viele TOPs genau auf einem Perzentilwert sitzen.

Die Score-Klassen, die unten als Merkmal dienen, sind vier Fächer dieses Wertes: Klasse 0 (Score gleich 0, 30,2 % der TOPs), Klasse 1 (über 0 bis 2 %, 34,2 %), Klasse 2 (über 2 bis 3 %, 12,7 %), Klasse 3 (über 3 %, 22,9 %). Von den 360 aus Runde 1 liegen 11,7 / 31,4 / 16,1 / 40,8 % in den vier Klassen. Jeder TOP liegt in genau einem Fach, und die Zahl der TOPs pro Fach ist bekannt. Klasse 3 ist zugleich die obere Toxizitätsgruppe der Ziehung. Weil der Score auf dem Raster von Hundertsteln liegt, umfasst "über 3 %" die oberen 23 % der Population, nicht ein Viertel. Alle Zahlen in diesem Dokument benutzen diese eine Grenze.

## 2. Welle 2: die Ziehung

### 2.1 Schichten und Rahmen

Die Schichten der Ziehung sind Land x Periode x Toxizitätsgruppe, mit oberer Toxizitätsgruppe = Score über 3 % (Score-Klasse 3) oder nicht. Das sind 64 Schichten.

Die Grenze 3 % ist das 75. Perzentil des Scores über die Population, festgelegt am 2026-12-18 als Regel "obere Gruppe = oberes Viertel", eine Konvention aus den Daten. Sensitivität (Simulation mit `--boundary`, $m_h$ = 360, $n$ = 350, 500 Wiederholungen, Score-Klassen des Rakings fest bei 0 / 2 / 3 %):

| Grenze | Population über | 360 über | $\delta$ (64 Schichten) | kleinste Schicht $N_h$ | obere Gruppe in Welle 2 | Welle 2 allein SD | gerakt: Bias, SD, Wurzel MQF |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2,0 % | 36 % | 57 % | 0,31 | 54 | 55 % | 0,094 | +0,053, 0,038, 0,065 |
| 2,5 % | 33 % | 55 % | 0,27 | 51 | 53 % | 0,097 | +0,051, 0,038, 0,064 |
| 3,0 % | 23 % | 41 % | 0,31 | 23 | 44 % | 0,089 | +0,051, 0,038, 0,063 |
| 4,0 % | 15 % | 26 % | 0,51 | 13 | 36 % | 0,093 | -0,009, 0,036, 0,037 |

Zwischen 2 und 3 % ist das Ergebnis gleich. Die Zeile 4 % sieht besser aus, ist aber ein Artefakt des Scores als $y$: die Ziehungsgrenze liegt dann innerhalb der Raking-Klasse 3, zusammen ergeben sich fünf Score-Fächer statt vier, und jedes weitere Score-Fach senkt bei $y$ = Score die Verzerrung zwangsläufig (die Zirkularität aus 4.2). Über 3 % wird die obere Gruppe zudem klein (kleinste Schicht 13 TOPs). Erwartetes Mittel des Scores in Welle 2 bei 3 % und 3 : 1: 3,16 % (Runde 1: 3,38 %, Population 2,21 %), bei 4 : 1 wären es 3,34 %. Das Niveau ist kein Schätzziel (die Gewichte bringen beide Wellen auf die Population), darum bleibt es bei 3 : 1.

Der Rahmen, aus dem gezogen wird, ist die ganze Population, alle $56.884$ TOPs ab 30 Absätzen, die 356 in Runde 1 vergebenen eingeschlossen (Entscheidung 2026-12-22). Ein Runde-1-TOP kann so erneut gezogen werden, bei $n = 350$ erwartet die Zuteilung 3 solche Fälle (mehr als die naive Rechnung $356 \cdot 350 / 56.884 = 2{,}2$, weil die 356 in der oberen Toxizitätsgruppe und in kleinen Ländern liegen, die die Zuteilung überproportional zieht). Ein solcher TOP bekommt ein zweites Paar und geht mit allen seinen Urteilen einmal in die Schätzung ein. Dafür: Welle 2 ist für sich eine geschichtete Zufallsstichprobe der Population mit Gewicht $N_h / n_h^{\ast}$, schätzt das Populationsmittel ohne jede Annahme über die 356, und Runde 1 und Welle 2 sind zwei unabhängige Stichproben derselben Grundgesamtheit, der Lehrbuchfall. Dagegen: etwa 3 von 350 Paar-Bearbeitungen gehen an Texte, die schon zwei Urteile haben, und der gepoolte Schätzer muss den Doppelfall nennen (4.1). Bis 2026-12-21 lagen die 356 außerhalb des Rahmens (56.528 TOPs), damit kein TOP doppelt gezogen wird. Dann schätzt Welle 2 allein das Rahmenmittel, nicht das Populationsmittel (Unterschied 0,6 % der Population), und der Rahmen braucht einen Satz Begründung. Die Simulation zeigt für beide Rahmen dieselben Zahlen (4.5). $N_h$ ist die Zahl der TOPs der Population in Schicht $h$, $m_h$ die Zahl der Runde-1-TOPs darunter. $N_h'$ bezeichnet in den Formeln die Zahl im Rahmen, jetzt $N_h' = N_h$, in der Fassung bis 2026-12-21 $N_h - m_h$.

Die Toxizitätsgruppe steht in der Ziehung und nicht erst im Post-Weighting, weil nur eine Schicht eine höhere Ziehungswahrscheinlichkeit bekommen kann: Das 3 : 1 der Zuteilung (2.2) zieht toxische TOPs häufiger. Post-Weighting kann Anteile nachträglich angleichen, aber keine zusätzlichen toxischen TOPs in die Stichprobe bringen. Die Gewichte in Abschnitt 3 sind darum Designgewichte, auch wenn "toxisch" im Schichtnamen steht. Die feineren vier Score-Klassen aus Abschnitt 1 kommen erst beim Pooling als Rand dazu (4.3).

Schichten der Ziehung gegen Gruppen des Poolings. Das Wort Schicht hat in diesem Dokument zwei Rollen, die auseinanderzuhalten sind. Die Schichten der Ziehung legen fest, wie viele TOPs pro Schicht gezogen werden und was das Designgewicht ist (Abschnitt 3). Die Gruppen des Poolings legen fest, innerhalb welcher Pooling-Gruppe die 360 Runde-1-TOPs wie zufällig gezogene behandelt werden (Abschnitt 4). Die beiden müssen nicht gleich sein, und die Gründe für ihre Wahl sind verschieden: Die Schichten der Ziehung brauchen mindestens 2 fertige TOPs pro Schicht (Varianz, Nonresponse-Faktor), die Gruppen des Poolings sollen die Richtung treffen, in der die 360 von der Population abweichen (4.2). Die Bedingung dafür, dass beide auseinanderfallen dürfen, steht in 4.1: Die Designgewichte der Welle 2 bleiben beim Pooling erhalten. In diesem Plan fallen beide zusammen (die 64 Schichten Land x Periode x Toxizitätsgruppe), aus den Gründen unten.

### 2.1a Warum die Schichten nicht die Zellen der Runde 1 sind

Runde 1 war in der Novemberziehung nach Land x Periode x Politikfeld geschichtet, 671 Zellen, 4 pro Zelle. Ein Beispiel für eine solche Zelle: Baden-Württemberg, pre, ein Politikfeld. Dieses Dokument nimmt für Welle 2 und für das Pooling stattdessen die 64 Schichten Land x Periode x Toxizitätsgruppe. Das ist unsere Abweichung von seinem Beispiel, sie ist ihm vorzulegen (Abschnitt 9), und sie hat die folgenden Gründe. Alle Zahlen sind auf der Population der 56.884 TOPs ab 30 Absätzen gerechnet (Skripte in Abschnitt 11).

1. Zu wenige TOPs für die Zellen als Schichten der Ziehung. Etwa 350 neue TOPs auf 671 Zellen: Bei proportionaler Zuteilung erwarten 586 Zellen weniger als einen TOP, der Median liegt bei 0,41. Ein Minimum von 2 pro Schicht, das die Varianzschätzung und der Nonresponse-Faktor brauchen (Cochran 1977, Abschnitt zu Schichten mit einer Einheit, und Särndal, Swensson und Wretman 1992, geschichtete Ziehung, beide Seiten noch nachzuschlagen), ist nicht erreichbar. Eine Schicht mit fester Zuteilung 0 gäbe allen ihren TOPs die Wahrscheinlichkeit 0, der Schätzer wäre verzerrt. Das verletzt die Anforderung, dass kein TOP die Wahrscheinlichkeit 0 hat.

2. Die Toxizität muss in der Schicht stehen, wenn toxische TOPs häufiger gezogen werden sollen. Nur eine Schicht kann eine höhere Ziehungswahrscheinlichkeit bekommen (das 3 : 1 in 2.2). Post-Weighting gleicht Anteile nachträglich an, bringt aber keine zusätzlichen toxischen TOPs in die Stichprobe. Mit Land x Periode x Politikfeld x Toxizitätsgruppe wären es 1.313 Schichten, Grund 1 verschärft.

3. Die Zelle kann die Schieflage der 360 beim Pooling nicht auffangen, die Toxizitätsgruppe kann es. Die 360 wurden innerhalb ihrer Zellen nach Toxizität ausgewählt (die 1.125 toxischsten der 2.281 Kandidaten nach v0). Ein Runde-1-TOP, der beim Pooling das Gewicht seiner Zelle bekommt, stünde auch für die wenig toxischen TOPs der Zelle ein, die in Runde 1 praktisch keine Chance hatten und denen er nicht gleicht. Mit der Toxizitätsgruppe steht er nur für die TOPs seiner Schicht (Land x Periode x Toxizitätsgruppe) ein, die wenig toxische Hälfte der Schicht wird allein von Welle 2 vertreten. Die Auswahlvariable der Runde 1 wird zur Gruppenvariable. Gemessen mit $\delta$ (4.2): 1,18 ohne Gruppierung, 1,07 mit den 671 Zellen, 0,31 mit den 64 Schichten.

4. Die 360 füllen nur 287 der 671 Zellen. In 384 Zellen gäbe es keinen Runde-1-TOP, der ein Zellgewicht bekommen könnte, und mit 225 Zellen, die einen einzigen Runde-1-TOP haben, hinge das Pooling dort an einem TOP.

5. Das Politikfeld erklärt von der Toxizität wenig. Land x Periode erklärt 2,9 % der Varianz des Scores, Land x Periode x Politikfeld 11,5 %, Land x Periode x Toxizitätsgruppe 60 % (die letzte Zahl ist zirkulär, weil die Toxizitätsgruppe aus dem Score gebaut ist, die ersten beiden nicht). Als Schichtmerkmal gewinnt das Politikfeld darum wenig Präzision für die Prävalenz.

Was vom Politikfeld bleibt: Es geht als Rand mit 21 Kategorien (den Politikfeldern) ins Post-Weighting (4.3), es ist Analysevariable, die 671 Zellen bleiben die Einheit der Abdeckungsprüfung (welche Zellen nach beiden Runden leer sind). Eine Sortierung der Liste nach Politikfeld innerhalb der Schicht (implizite Schichtung) wurde geprüft und verworfen (Entscheidung 2026-12-21): Sie hebt die Zahl der nach beiden Runden besetzten Zellen bei $n = 350$ von 430 auf 449 (300 Ziehungen), macht die Liste aber zu einer systematischen Stichprobe ohne erwartungstreuen Varianzschätzer und ist schwerer zu erklären.

Was es kostet: Es gibt kein Versprechen von einem TOP pro Zelle. Simuliert mit 350 fertigen TOPs und der Zuteilung aus 2.2 (300 Wiederholungen, Spanne in Klammern):

| Regel innerhalb der Schicht | Zellen mit mindestens einem TOP nach beiden Runden (von 671) |
|---|---|
| reine Zufallsauswahl | 430 (410 bis 452) |
| leere Zellen mit Faktor 2 bevorzugt | 454 (431 bis 475) |
| leere Zellen mit Faktor 4 bevorzugt | 470 (454 bis 492) |
| leere Zellen absolut zuerst | 492 (479 bis 509) |

Selbst mit absolutem Vorrang für leere Zellen bleiben etwa 180 Zellen leer. Zwei Gründe: Die Zuteilung legt pro Schicht fest, wie viele TOPs gezogen werden, und in allen 64 Schichten gibt es mehr leere Zellen als Quote (Fehlbetrag zusammen 393). Und eine Zelle liegt oft in beiden Toxizitätsgruppen, so dass sie zweimal getroffen werden kann, während eine andere leer bleibt. Die Bevorzugung leerer Zellen macht zudem die Ziehungswahrscheinlichkeiten innerhalb der Schicht ungleich, die dann als Gewichte mitzuführen sind. Ein TOP in jeder Zelle bräuchte mindestens 384 fertige TOPs, die gezielt auf die leeren Zellen gehen, mit Wahrscheinlichkeit 0 für die TOPs gefüllter Zellen in diesem Schritt und ungleicheren Gewichten (Bericht vom 2026-12-18). Für die Schätzung der Prävalenz pro Land x Periode oder Population kostet eine leere Zelle nichts, weil die Zelle Domäne und nicht Schicht ist. Sie kostet den Satz "jede Kombination mindestens einmal gesehen".

Wie Welle 2 zu beschreiben ist: Welle 2 ist kein "stratified sampling nach Land x Periode x Politikfeld" und soll so nicht genannt werden. Runde 1 war in Stufe 1 nach Land x Periode x Politikfeld geschichtet (4 pro Zelle), danach nach Toxizität beschnitten. Welle 2 ist nach Land x Periode x Toxizitätsgruppe geschichtet. Beide sind Wahrscheinlichkeitsstichproben derselben Grundgesamtheit, mit verschiedenen Schichten, zusammengeführt über Gewichte (Abschnitt 4). Gleiche Schichten in beiden Wellen braucht das Pooling nicht, es braucht die Annahme aus 4.1 innerhalb der Pooling-Gruppen.

### 2.2 Zuteilung

Vor der Runde wird für ein geplantes $n$ (etwa 350) festgelegt, wie viele neue TOPs jede Schicht bekommen soll, $n_h$. Die Regel füllt die Kombinationen Land x Periode auf, die nach Runde 1 dünn sind:

Ziel pro Kombination: $\text{target} = (360 + n) / 32$, bei $n = 350$ also 22,2. Defizit der Kombination $c$: $d_c = \max(\text{target} - m_c, 1)$, mit $m_c$ der Zahl der 360, die in $c$ liegen. Sachsen-Anhalt vor dem Einzug hat $m_c = 1$ und Defizit 21,2, eine Kombination mit 22 hat Defizit 1.

Jede Schicht bekommt zuerst $\min(2, N_h')$. Der Rest wird proportional zu

$$a_h = N_h' \, w_h \, \frac{d_{c(h)}}{\sum_{h' \in c(h)} N_{h'}' \, w_{h'}}$$

verteilt, mit $w_h = 3$ für die obere Toxizitätsgruppe und 1 sonst, nach dem Verfahren des größten Restes, und keine Schicht bekommt mehr als $N_h'$. In Worten: Eine Kombination bekommt einen Anteil proportional zu ihrem Defizit, innerhalb der Kombination wird er 3 : 1 nach toxizitätsgewichteter Größe auf die beiden Toxizitätsgruppen verteilt. Bei $n = 350$ ergibt das 18 bis 26 TOPs pro Kombination nach dem Pooling, vier Schichten beim Minimum 2, und ein toxischer TOP wird je nach Kombination 2,2- bis 4,6-mal so wahrscheinlich gezogen wie ein anderer derselben Kombination (Median 3,3).

Die Zuteilung bestimmt nur, wie viele TOPs die Liste pro Schicht vorsieht. Die Gewichte in Abschnitt 3 hängen nicht von ihr ab, sondern von dem, was fertig wird.

### 2.3 Die Liste

Innerhalb jeder Schicht werden alle $N_h'$ TOPs des Rahmens in zufällige Reihenfolge gebracht. Daraus wird eine Liste in zwei Teilen gebaut:

Zuerst die 128 Minimum-TOPs, zwei aus jeder Schicht (die ersten beiden ihrer zufälligen Reihenfolge), in zufälliger Schichtfolge. Danach der Rest, verschränkt: die Schichten wechseln sich im Verhältnis ihrer restlichen Quoten $n_h - 2$ ab, so dass an jeder Stelle der Liste die Schichten etwa im Verhältnis der Zuteilung vertreten sind. Die Positionen, an denen eine Schicht an der Reihe ist, werden vor der Runde ausgelost und festgehalten, unabhängig von den Permutationen innerhalb der Schichten.

Beide Teile sind nötig. Rein proportional verschränkt bekämen die kleinen Schichten (Quote 2 bis 4) bei einem Stopp nach 150 TOPs im Mittel weniger als 2, ein Fünftel von ihnen weniger als 1. Rein blockweise (erst alle Minimum-TOPs, dann Schicht für Schicht nach Defizit) blieben bei frühem Stopp die hinteren Schichten auf dem Minimum. Mit dem Aufbau oben ist nach 128 fertigen TOPs keine Schicht leer, und danach füllen sich alle anteilig.

Die Liste wird einmal erzeugt, mit festem Seed (898394, festgelegt 2026-12-21) gespeichert und nicht mehr verändert. Sie umfasst entweder den ganzen Rahmen (56.884 TOPs mit ihren ersten 100 Absätzen in der App) oder einen Anfang, der länger ist als jede denkbare Runde (etwa 2.000 TOPs). Welches von beiden, ist eine Entscheidung für die App (Abschnitt 9).

### 2.4 Wie die App vergibt

Die App (`survey/annotation/__init__.py`, `assigned_tops`) vergibt keine einzelnen TOPs, sondern Blöcke. Wenn der erste Teilnehmer eines Paares die Debatten erreicht, bekommt er die `tops_per_student` TOPs (in Runde 1: 4), die bisher am seltensten vergeben wurden, bei Gleichstand in Listenreihenfolge, also den nächsten unvergebenen Block der Liste. Der zweite des Paares bekommt denselben Block. Paare beginnen zu verschiedenen Zeiten und arbeiten parallel über mehrere Tage. Ein Block, den ein Paar nicht beendet, bleibt unbeendet, ein Weiterreichen an ein anderes Paar gibt es nicht. Erst wenn alle TOPs der Liste vergeben sind, beginnt die Vergabe wieder bei den am seltensten vergebenen, dann nicht mehr in Listenreihenfolge. Mit einer Liste, die länger ist als die Runde, tritt dieser Fall nicht ein.

Zwei Besonderheiten der App: Englischsprachige Teilnehmende bekommen eine eigene Kette aus den übersetzten TOPs mit eigenem Zähler. Entscheidung: Die englische Kette benutzt in Runde 2 die Liste der Runde 1 weiter, und die englischen Annotationen gehen nicht in die Auswertung ein. Sie berühren die Welle-2-Liste nicht, weil sie aus einer anderen Liste vergeben werden, und zählen weder als vergebene noch als fertige TOPs einer Schicht. Die Menge der vergebenen deutschen TOPs einer Schicht bleibt so ein Anfangsstück ihrer Permutation. Englische Paare nehmen auch am Experiment (Abschnitt 6) nicht teil. Testerinnen und Tester bekommen Blöcke, ohne dass die Vergabe zählt, sie stören die Ziehung nicht.

Für die Ziehung heißt das: Die vergebenen TOPs sind die ersten $4K$ der Liste, wenn $K$ Paare begonnen haben. Weil die Liste pro Schicht eine zufällige Permutation ist, die Schichtpositionen unabhängig davon festliegen und die Blöcke in Listenreihenfolge vergeben werden, ist die Menge der vergebenen TOPs einer Schicht $h$ ein Anfangsstück ihrer Permutation, und die ersten $k$ einer zufälligen Permutation sind für jedes $k$ eine einfache Zufallsstichprobe (SRS) vom Umfang $k$ (Ohlsson 1998, Remark 2.1). Die vergebenen TOPs der Schicht $h$, $k_h$ an der Zahl, sind also eine SRS aus den $N_h'$. Bedingung: Wie viele Paare beginnen, hängt nicht von den Texten ab.

### 2.5 Fertig gegen vergeben

Nicht jeder vergebene TOP wird fertig. Das ist dieselbe Struktur wie Nonresponse in einer Umfrage: Die Ziehung (vergeben) ist designbasiert, die Teilnahme (fertig) ist ein zweiter Zufallsschritt, über den eine Annahme nötig ist (Abschnitt 3): im einfachsten Fall, dass innerhalb der Schicht der Inhalt nicht bestimmt, welcher TOP fertig wird. Dann reicht das Gewicht $N_h' / n_h^{\ast}$, ein Modell kommt erst, wenn fertige und vergebene TOPs sich nach der Runde in einem bekannten Merkmal unterscheiden.

"Fertig" ist festzulegen: ein TOP zählt als fertig, wenn beide Mitglieder des Paares ihn abgeschlossen haben (dann liegt die Paarübereinstimmung vor, aus der $y_i$ gebildet wird), oder schon, wenn eines es hat. Die Festlegung ändert $n_h^{\ast}$, die Messung und die Reliabilitätsanalyse. Empfehlung: beide (in Runde 1 trifft das auf 324 der 356 an deutsche Paare vergebenen TOPs zu, Zahlen unten).

Welche vergebenen TOPs fertig werden, hängt zuerst vom Paar ab (ob es durchhält). Hört ein Paar nach zwei TOPs auf, bleiben die letzten zwei seines Blocks liegen, also ganze Teile von Blöcken, die unter der Verschränkung aus 2.3 bis zu vier Schichten berühren. Der Ausfall ist damit nach Paaren geclustert. Ob er auch vom TOP selbst abhängt, ist nicht bekannt, sondern nach der Runde zu prüfen: Verglichen werden fertige und vergebene TOPs in den Merkmalen, die vor der Runde bekannt sind, der Fensterlänge (30 bis 100 gezeigte Absätze, die Absätze jenseits von 100 werden nicht gezeigt), der Position im Block (1 bis 4) und dem Score. Unterscheiden sie sich nicht, bleibt es beim Gewicht $N_h' / n_h^{\ast}$ (Abschnitt 3). Die Position im Block lässt sich vorab entschärfen, indem die Reihenfolge der vier TOPs innerhalb des Blocks pro Paar zufällig ist.

Die Größe des Problems aus Runde 1 (`done_tops` im Export vom 2026-12-08, ohne Testpersonen): 1.125 TOPs standen auf der Liste, 356 wurden an deutsche Paare vergeben und mindestens einmal bearbeitet, 4 weitere an ein englisches Paar. Von den 356 haben 324 zwei vollständige deutsche Bearbeitungen, 32 nur eine (Export vom 2026-12-08: 322 und 34; am 2026-12-22 schloss eine weitere Person ihren Block ab, dazu kamen he_20_75_4 und rp_16_37_16; aus dem nächsten Export zu bestätigen) (Testpersonen: Demo-Sitzungen und das eigene Testkonto, aus `annotation_2026-12-08.csv`, Zählcode in `incivility_annotation/data/simulate_round2_pooling.py`, `build_population`). Ob die 32 TOPs mit einer deutschen Bearbeitung am Anfang der Welle 2 von je einer weiteren Person aufgefüllt werden oder ob $m_h$ nur die 324 zählt, ist offen (Entscheidungsblock am Anfang). Seit 2026-12-22 liegt die ganze Population im Rahmen der Welle 2, also auch diese TOPs und die 4 englischen (2.1; bis 2026-12-21 lagen nur die 4 englischen im Rahmen). Die Simulation (4.5, zweite Tabelle) rechnet beide Fassungen. Beim Vergleich zählt der Aufwand: ein aufgefüllter TOP kostet eine Bearbeitung, ein neuer TOP zwei. Bei gleichem Bearbeitungsbudget (2 x 350 = 700 Bearbeitungen) lassen 32 Auffüllungen noch 334 neue TOPs zu, also steht "356 und n = 334" gegen "324 und n = 350" (in 4.5, gerechnet mit 322 / 34: Zeile 356 / 325 gegen 322 / 350, Wurzel MQF 0,071 gegen 0,071, besetzte Zellen 423 gegen 418). Wie viele Blöcke vergeben und nicht beendet wurden, zeigt die Datenbank (`done_tops` kürzer als 4), die Zahl ist noch zu erheben.

Die Blockgröße bleibt bei 4 (`tops_per_student` 4, Entscheidung 2026-12-21, wie in Runde 1). Ein Hebel bleibt, um den Schritt zu verkleinern: eine Regel in der App, die einen vor mehr als $x$ Tagen vergebenen Block ohne Fortschritt wieder freigibt. Das ist eine Entscheidung für die App, nicht für die Ziehung.

## 3. Designgewichte der Welle 2

Die Gewichte werden nach der Runde aus zwei Zählungen pro Schicht berechnet, egal wo die Runde aufhört: $k_h$ vergebene und $n_h^{\ast}$ fertige TOPs. Das geplante $n_h$ aus 2.2 spielt dabei keine Rolle. Für die vergebenen TOPs ist die Einschlusswahrscheinlichkeit in Schicht $h$ gleich $k_h / N_h'$, weil die vergebenen TOPs ein Anfangsstück der Permutation und damit eine einfache Zufallsstichprobe der Größe $k_h$ sind, welchen Wert $k_h$ auch erreicht hat (2.3). Werden alle vergebenen TOPs fertig, ist $n_h^{\ast} = k_h$, und das Gewicht eines fertigen TOPs ist

$$w_i = \frac{N_h'}{n_h^{\ast}}.$$

Zahlenbeispiel (runde Zahlen, nicht die echte Schicht): $N_h' = 900$. Werden dort 8 TOPs fertig, wiegt jeder $900 / 8 = 112{,}5$, werden 24 fertig, wiegt jeder 37,5. Die Summe der Gewichte einer Schicht ist immer $N_h'$.

Bleiben vergebene TOPs unbeendet, kommt gegebenenfalls ein Korrekturfaktor dazu, nach dem Muster einer Nonresponse-Anpassung mit Gewichtungsklassen: Innerhalb einer Gewichtungsklasse, in der die Fertigstellung als zufällig gelten kann, wird das Gewicht mit "vergeben durch fertig" multipliziert. Die einfachste Gewichtungsklasse ist die Schicht selbst, $w_i = N_h' / k_h \cdot k_h / n_h^{\ast} = N_h' / n_h^{\ast}$, also dieselbe Formel wie oben. Die Annahme dahinter: Innerhalb der Schicht hängt es nicht vom Inhalt ab, welcher vergebene TOP fertig wird. Nur falls sich nach der Runde zeigt, dass fertige und vergebene TOPs sich in einem bekannten Merkmal unterscheiden (Fensterlänge, Position im Block, Score-Klasse), würde dieses Merkmal zur Gewichtungsklasse $\ell$: $w_i = N_h' / k_h \cdot k_{h,\ell} / n_{h,\ell}^{\ast}$. Ob und wie das dann umgesetzt wird (Gewichtungsklassen, oder ein Modell der Fertigstellungswahrscheinlichkeit, weil 64 Schichten mal Gewichtungsklassen schnell Felder (Schicht x Gewichtungsklasse) mit 0 oder 1 fertigen TOP geben), ist erst dann zu entscheiden. Standardreferenz für Gewichtungsklassen und Response-Modelle ist Särndal und Lundström (2005). Welches Kapitel die Gewichtungsklassen behandelt, ist nachzuschlagen, die Angabe stammt bisher aus dem Gedächtnis.

Das geplante $n_h$ aus der Zuteilung kommt in keiner dieser Formeln vor. Es beeinflusst, wie viele TOPs die Schicht bekommt, nicht, wie sie gewichtet werden.

## 4. Auswertung 1: gepoolt mit den 360

### 4.1 Gewicht der 360

In Schicht $h$ liegen $m_h$ der 360 Runde-1-TOPs (gezählt, nicht angenommen, die 360 sind fest) und $n_h^{\ast}$ neue. Zusammengelegt vertreten $m_h + n_h^{\ast}$ annotierte TOPs die $N_h$ der Schicht, jeder mit dem Gewicht

$$w_i = \frac{N_h}{m_h + n_h^{\ast}}.$$

Zahlenbeispiel: $N_h = 900$, $m_h = 12$, $n_h^{\ast} = 8$. Allein hätte ein Runde-1-TOP, als Vertreter seiner Schicht, $900 / 12 = 75$ gewogen, allein ein Welle-2-TOP 112,5. Gepoolt wiegen alle 20 je 45. Je mehr Welle 2 in einer Schicht schafft, desto kleiner das Gewicht jedes Runde-1-TOPs: bei $n_h^{\ast} = 24$ wiegt jeder der 36 TOPs 25. Die Information der Welle 1 wird beim Pooling damit reduziert gewichtet.

Die Formel gilt für Gruppen des Poolings, die mit den Schichten der Ziehung zusammenfallen. Für andere Pooling-Gruppen (Score-Klassen, Politikfeld, Flag) wäre $N_G / (m_G + n_G^{\ast})$ falsch: In einer solchen Pooling-Gruppe $G$ liegen Welle-2-TOPs aus Schichten mit verschiedenen Ziehungsraten, und sie gleich zu gewichten verzerrt den Schätzer. Richtig ist dann der Weg aus 4.3: Startgewicht ist für jeden TOP das Schichtgewicht $N_h / (m_h + n_h^{\ast})$ aus der Formel oben, also das Designgewicht der Welle 2, in dem die 360 wie zusätzliche Ziehungen ihrer Schicht mitzählen. Dann wird die so gewichtete Gesamtstichprobe auf die Populationsränder der weiteren Pooling-Gruppen gerakt. Raking verschiebt Gewicht zwischen den Randgruppen, lässt aber innerhalb einer Randgruppe die Verhältnisse zwischen den Schichten stehen, so dass die Ziehungsraten der Welle 2 erhalten bleiben. Die Pooling-Gruppen sind also frei wählbar, nach $\delta$ (4.2), unter zwei Bedingungen: Ihre Populationszahlen sind bekannt (für alle vier Ränder der Fall), und das Raking setzt auf den Schichtgewichten auf, statt sie durch Gruppenzahlen $N_G / (m_G + n_G^{\ast})$ zu ersetzen. Zur Abgrenzung: Gibt man den 360 stattdessen das Gewicht 1 und den Welle-2-TOPs $N_h' / n_h^{\ast}$, summieren die Gewichte jeder Schicht schon zu $N_h$, ein Raking auf die Schicht ändert nichts, und man hat die Auswertung aus Abschnitt 5, ohne Pooling und ohne dessen Annahme.

Die 360 werden damit so behandelt, als wären sie weitere Welle-2-Ziehungen aus ihrer Schicht (eine Art Imputation). Das ist eine Annahme, kein Design. Sie heißt: Innerhalb einer Schicht sehen die Runde-1-TOPs im Mittel so aus wie zufällig aus der Schicht gezogene. Die 360 wurden aber nach Toxizität ausgewählt (die 1.125 toxischsten Kandidaten nach dem v0-Score). Den Teil dieser Schieflage, der zwischen den Score-Klassen liegt, repariert das Post-Weighting in 4.3. Was innerhalb einer Score-Klasse übrig bleibt, kann kein Gewicht reparieren, und das misst $\delta$ in 4.2. Dazu kommt, dass die 360 keinen einzigen der 7.553 im November ausgeschlossenen TOPs enthalten (4.4).

### 4.2 Die Prüfgröße $\delta$

Für Schicht oder Score-Klasse $h$ sei $\bar y_h^{\text{Pop}}$ das Mittel des Scores über alle $N_h$ TOPs der Population und $\bar y_h^{360}$ das Mittel über die $m_h$ Runde-1-TOPs. Dann ist

$$\delta_h = \bar y_h^{360} - \bar y_h^{\text{Pop}}$$

der Betrag, um den die 360 in dieser Gruppe (Schicht oder Score-Klasse) von "wie zufällig gezogen" abweichen. Wäre die Auswahl zufällig, läge $\delta_h$ um 0.

Für die Welle-2-TOPs gibt es kein $\delta$. Auch sie werden nach Toxizität häufiger gezogen, aber über die Schicht: Die toxische Schicht hat eine höhere Quote, innerhalb der Schicht ist jeder TOP gleich wahrscheinlich. Das Mittel der Welle-2-TOPs einer Schicht trifft darum $\bar y_h^{\text{Pop}}$ im Erwartungswert, und die ungleiche Wahrscheinlichkeit steht bekannt im Gewicht. Runde 1 hat dagegen über den Wert selbst ausgewählt (die höchsten v0-Scores quer über alle Schichten), so dass innerhalb einer Schicht die toxischeren TOPs die höhere Chance hatten. Diese Wahrscheinlichkeit wäre aus der Novemberziehung rekonstruierbar (die archivierte Note vom 2026-12-20 tut das), dieses Verfahren nutzt sie nicht. Ungleiche Wahrscheinlichkeiten sind unschädlich, solange sie bekannt sind und im Gewicht stehen. Schädlich ist Auswahl nach dem Wert, deren Wahrscheinlichkeit nicht im Gewicht steht.

Gemittelt über die Gruppen der jeweiligen Einteilung (Spalte 1 der Tabelle) mit Gewicht $m_h$, $\delta = \sum_h m_h \delta_h / \sum_h m_h$, in Prozentpunkten:

| Einteilung | $\delta$ | Zahl der Gruppen | Gruppen mit nur einem der 360 |
| --- | --- | --- | --- |
| keine (alle 360 gegen alle TOPs) | +1,18 | 1 | |
| Zellen Land x Periode x Politikfeld | +1,07 | 671 | 225 |
| die 64 Ziehungsschichten (Toxizitätsgruppe, Grenze 3 %) x Land x Periode | +0,31 | 64 | 3 |
| 4 Score-Klassen allein | +0,06 | 4 | 0 |
| 4 Score-Klassen x Land x Periode | +0,07 | 128 | 18 |
| 6 Score-Klassen (0 / 1 / 2 / 3 / 4,8 %) x Land x Periode | +0,05 | 192 | 41 |

Zum Vergleich: Das Mittel der 360 ist 3,38 %, das Mittel ihrer Zellen Land x Periode x Politikfeld (jede Zelle mit der Zahl ihrer Runde-1-TOPs gewichtet) 2,32 %, das Mittel ihrer Ziehungsschichten Land x Periode x Toxizitätsgruppe 3,07 %, das der Population 2,21 %, das des alten Pools 2,32 % (gleicher Wert wie die Zellen, Zufall), das der 7.553 Ausgeschlossenen 1,46 %. 41 % der 360 liegen in der oberen Toxizitätsgruppe, in der Population 23 %.

Lesart: Ohne Toxizitätsmerkmal sind die 360 um einen Prozentpunkt toxischer als ihre Zellen. Die 64 Ziehungsschichten nehmen davon drei Viertel weg, das verbleibende $\delta$ von 0,31 ist das, was die Gewichte aus 4.1 nicht sehen (4.5). Der Sprung auf 0,06 mit vier Score-Klassen kommt vor allem von der Score-Klasse 0: 30 % der TOPs ab 30 Absätzen haben keinen toxischen Absatz im Fenster, unter den 360 sind solche TOPs selten, und die Toxizitätsgruppe sieht diesen Unterschied nicht, weil die Null in der unteren Toxizitätsgruppe mit allem bis 3 % zusammenfällt.

Vorbehalt, und er ist der entscheidende: $\delta$ ist hier mit dem Score als $y$ gerechnet, und die Score-Klassen sind aus demselben Score gebaut. Ein kleines $\delta$ für feine Score-Klassen ist dann Arithmetik, kein Befund. In der echten Auswertung ist $y$ die Annotation, und die Score-Klasse ist eine Kovariate. Die relevante Restabweichung ist der Zusammenhang zwischen der Auswahl in Runde 1 und dem Annotationsergebnis innerhalb einer Score-Klasse. Zwei Dinge daran sind heute schon sichtbar. Erstens wurden die 360 nach v0 ausgewählt, nicht nach v2, also enthalten sie innerhalb einer v2-Klasse bevorzugt TOPs mit viel Beifall für zwei Parteien, was ein Raking auf v2-Klassen nicht sieht. Da v0 für jeden TOP vorliegt, lässt sich ein $\delta$ auf v0 innerhalb der v2-Klassen jetzt rechnen (offen, Abschnitt 9). Zweitens sind die Ausschlusskriterien Textmerkmale (Fragestunde, prozeduraler Inhalt), die bei gleichem Score mit dem Inhalt zusammenhängen, so dass ein Score-$\delta$ den Unterschied dieser TOPs in der Annotation nicht messen kann (4.4). Den Rest kann man erst mit Welle-2-Daten messen (Abschnitt 8). Die 0,06 sind das günstige Szenario.

### 4.3 Post-hoc-Gewichtung

Nach dem Pooling werden die Gewichte so angepasst, dass die gewichtete Stichprobe die bekannten Populationszahlen auf vier Rändern trifft:

Land x Periode (32 Zahlen), Score-Klasse (4 Zahlen), Politikfeld (21 Zahlen) und Ausschluss-Flag (2 Zahlen).

Das Politikfeld ist dabei, weil die 360 schief über die Themen liegen: Ein Fünftel von ihnen müsste in andere Politikfelder wandern, damit die Verteilung der Population stimmt (Total-Variation-Abstand 21,3 Prozentpunkte). Überbesetzt sind Gleichstellung (+3,6 Punkte), Europa und Bund (+2,7) und Recht und Justiz (+2,5), unterbesetzt Verfassung und Parlament (-5,3), Verkehr, Bau und Wohnen (-4,6) und Umwelt, Klima und Energie (-4,0). Für den Score ändert dieser Rand nichts, weil der Score innerhalb einer Score-Klasse kaum nach Thema variiert. Für die Annotation kann er etwas ändern, wenn moralische Unzivilität vom Thema abhängt, und die Schiefe ist bekannt und korrigierbar. Das Ausschluss-Flag ist dabei aus dem Grund in 4.4.

Nicht voll gekreuzt (32 x 4 x 21 x 2 wären 5.376 Felder der vollen Kreuztabelle, allein Score x Land x Periode hat 128, davon 18 mit einem einzigen Runde-1-TOP), sondern als Ränder per Raking. Raking (iteratives proportionales Anpassen, Deming und Stephan 1940) geht so: Man startet mit den Gewichten aus 4.1. Für den ersten Rand bildet man pro Kombination Land x Periode die gewichtete Summe und multipliziert jedes Gewicht der Kombination mit $N_c / \sum_{i \in c} w_i$, danach stimmt dieser Rand. Dann dasselbe für die Score-Klassen, die Politikfelder und das Flag, wodurch die vorigen Ränder leicht verrutschen. Man wiederholt die Schritte, bis alle Ränder zugleich stimmen, in der Simulation nach etwa 13 Runden auf $10^{-8}$ (R: `survey::rake` mit den Randverteilungen, oder `survey::calibrate`). Der Name kommt vom Harken: Die Gewichte werden abwechselnd entlang der Zeilen und Spalten glatt gezogen.

Unterschied zur Poststratifikation: Die braucht die Populationszahl jedes Feldes der vollen Kreuztabelle und in jedem Feld Stichproben-TOPs. Raking braucht nur die Randsummen (32 + 4 + 21 + 2 = 59 Zahlen) und kommt mit leeren Feldern zurecht. Der Preis: Raking trifft nur die Ränder. Ein Ungleichgewicht, das erst in der Kreuzung sichtbar wird (die 360 in einem Land toxischer als in einem anderen, obwohl jede Score-Klasse insgesamt stimmt), bleibt stehen.

Was das Raking mit den Gewichten tut: Land x Periode und Toxizitätsgruppe stimmen nach 4.1 schon, Arbeit leisten die Score-Klassen innerhalb der unteren Toxizitätsgruppe, das Politikfeld und das Flag. Raking kennt keine Welle, es multipliziert jedes Gewicht einer Randkategorie mit demselben Faktor, die Welle-2-TOPs eingeschlossen. In der Simulation liegen die Faktoren für Welle-2-TOPs zwischen 0,61 und 1,63 (10. und 90. Perzentil, Median 1,02), für Runde-1-TOPs zwischen 0,52 und 1,40 (Median 0,86). Die Welle-2-Gewichte bleiben also nicht unverändert. Der Kish-Designeffekt steigt dabei kaum (1,61 gegen 1,59 für die reinen Designgewichte). Wer die Welle-2-Gewichte festhalten will, rakt nur die 360 auf die Restränder oder nimmt die Welle als zusätzlichen Rand.

Was Post-hoc leistet: Es korrigiert die Verteilung über die Randkategorien vollständig. Nach dem Raking hat die Score-Klasse 3 in der gewichteten Stichprobe denselben Anteil wie in der Population, obwohl 41 % der 360 dort liegen. Was es nicht leistet: die Abweichung innerhalb einer Score-Klasse ($\delta$ bei gegebener Einteilung). Dafür gibt es nur feinere Score-Klassen oder die Annahme.

### 4.4 Die im November ausgeschlossenen TOPs

Die 7.553 im November ausgeschlossenen TOPs (13,3 % der Population) hatten in Runde 1 Wahrscheinlichkeit 0, unter den 360 ist keiner. In Welle 2 werden sie wie alle anderen TOPs ihrer Schicht gezogen, für die Ziehung und für die Auswertung der Welle 2 allein (Abschnitt 5) spielt das Flag keine Rolle.

Beim Pooling vertreten nur Welle-2-TOPs diese 13 %, denn die 360 steuern nichts zu ihnen bei. Mit den Gewichten aus 4.1 sind sie im gepoolten Schätzer nur mit dem Anteil $0{,}133 \cdot n_h^{\ast} / (m_h + n_h^{\ast})$ vertreten, in der Simulation 6,7 % statt 13,3 %, also etwa die Hälfte. Die drei Ränder Land x Periode, Score-Klasse und Politikfeld heben den Anteil nur auf 8,0 %. Die Welle-2-Fälle aus den ausgeschlossenen Kategorien müssen beim Pooling etwa doppelt zählen, damit diese Information nicht halbiert wird. Mit dem Flag als viertem Rand bekommen die ausgeschlossenen Welle-2-TOPs in der Simulation den Faktor 1,89 (bei $n = 175$: 2,77), und ihr gewichteter Anteil ist 13,3 %. Seine Verdopplung ist bei etwa gleich großen Wellen die richtige Größenordnung, das Raking liefert den Faktor aus den realisierten Zahlen.

Dass das nötig ist, zeigt der Score: Die Ausgeschlossenen sind weniger toxisch (1,46 gegen 2,32 % im alten Pool). Ein Teil davon sind die Score-Klassen 0 und 1, den fängt der Score-Rand ab. Der Rest ist Inhalt bei gleichem Score, denn die Ausschlussregeln wurden gebaut, um prozedurale Debatten und Fragestunden zu treffen, und genau diesen Rest kann weder der Score-Rand noch $\delta$ sehen. Der Vorbehalt dazu: Die Ergänzung setzt Vergleichbarkeit innerhalb der Strata voraus, und wenn die Ausschlusskriterien mit den Annotationsergebnissen zusammenhängen, ist diese Annahme anspruchsvoll. Die 360 können die 7.553 per Konstruktion nicht vertreten, weil keiner von ihnen dazugehört. Das Flag als Rand sorgt dafür, dass sie es auch nicht müssen: Nach dem Raking vertreten die ausgeschlossenen TOPs sich selbst, mit den Welle-2-Fällen ihrer Kategorie, und die 360 vertreten den alten Pool.

### 4.5 Verzerrung des gepoolten Schätzers

Innerhalb einer Schicht ist das gepoolte Mittel ein gewogenes Mittel der beiden Teile, $(m_h \bar y_h^{360} + n_h^{\ast} \bar y_h^{\text{neu}}) / (m_h + n_h^{\ast})$. Die neuen TOPs treffen $\bar y_h^{\text{Pop}}$ im Erwartungswert, die 360 verfehlen es um $\delta_h$. Also

$$\text{Bias}(\hat{\bar y}_{\text{pool}}) = \sum_h \frac{N_h}{N} \cdot \frac{m_h}{m_h + n_h^{\ast}} \cdot \delta_h,$$

mit $\delta_h$ auf denselben Gruppen wie die Gewichte, also den 64 Ziehungsschichten.

Zahlenbeispiel: $N_h = 100$, wahres Mittel 2,0 %, drei Runde-1-TOPs mit Mittel 2,3 ($\delta_h = 0{,}3$), drei neue mit Erwartungswert 2,0. Gepoolt $(3 \cdot 2{,}3 + 3 \cdot 2{,}0) / 6 = 2{,}15$, Verzerrung $0{,}15 = \frac{3}{6} \cdot 0{,}3$. Mit neun neuen statt drei: $\frac{3}{12} \cdot 0{,}3 = 0{,}075$. Je mehr Welle 2 bringt, desto weniger zählt die Abweichung der 360.

Mit den echten Zahlen (64 Schichten, $\delta$ 0,31, Zuteilung für $n = 350$) ist die Verzerrung der Gewichte aus 4.1 vor dem Raking $+0{,}22$ Prozentpunkte, die Simulation bestätigt das ($+0{,}220$). Der Gewichtsanteil der 360 im gepoolten Schätzer ist 51 %. Die auffüllende Zuteilung verstärkt den Effekt, weil sie neue TOPs dorthin legt, wo wenige der 360 sind, und $m_h / (m_h + n_h^{\ast})$ gerade in den Schichten groß lässt, die die meisten der 360 halten.

Nach dem Raking auf die vier Ränder bleibt in der Simulation eine Verzerrung von $+0{,}05$ Prozentpunkten bei $n = 350$ und $+0{,}07$ bei $n = 175$ (drei Ränder ohne Flag: $+0{,}06$ und $+0{,}09$). Das ist das 1,3-fache bis 1,5-fache der Streuung des gepoolten Schätzers.

Das Pooling ist damit eine Abwägung zwischen Verzerrung und Streuung, kein freier Gewinn:

| Schätzer, $n = 350$, Score als $y$ | Bias | Streuung (SD) | Wurzel aus dem mittleren quadratischen Fehler |
| --- | --- | --- | --- |
| Welle 2 allein (Abschnitt 5) | 0,00 | 0,092 | 0,092 |
| gepoolt, Gewichte aus 4.1 | +0,22 | 0,044 | 0,224 |
| gepoolt und gerakt, 3 Ränder | +0,06 | 0,037 | 0,070 |
| gepoolt und gerakt, 4 Ränder (mit Flag) | +0,05 | 0,039 | 0,065 |

Bei $n = 175$: Welle 2 allein 0,129, gepoolt und gerakt mit vier Rändern Bias $+0{,}07$, SD 0,049, Wurzel aus dem mittleren quadratischen Fehler 0,087.

Nachgerechnet mit dem eigenständigen Skript (`incivility_annotation/data/simulate_round2_pooling.py`, 2026-12-22, Seed 898394, 1.000 Wiederholungen, Score als $y$, volle Fertigstellung, Rahmen die ganze Population, ein in beiden Runden gezogener TOP zählt einmal), für beide Fassungen von $m_h$ (die 356 an deutsche Paare vergebenen TOPs gegen die 322 von beiden fertigen) und $n$ = 300, 325, 350. Der Lauf vom 2026-12-21 mit dem Rahmen ohne die Runde-1-TOPs (in `simulation/_archive/framenew_2026-12-21/`) gab dieselben Zahlen bis auf 0,001 bis 0,004:

| $m_h$ zählt | $n$ | Welle 2 allein: SD | gepoolt (4.1): Bias, SD | gepoolt und gerakt, 4 Ränder: Bias, SD, Wurzel MQF |
| --- | --- | --- | --- | --- |
| 356 | 300 | 0,100 | +0,24, 0,045 | +0,058, 0,041, 0,070 |
| 356 | 325 | 0,095 | +0,23, 0,045 | +0,057, 0,039, 0,069 |
| 356 | 350 | 0,092 | +0,22, 0,044 | +0,056, 0,038, 0,067 |
| 322 | 300 | 0,099 | +0,24, 0,045 | +0,059, 0,040, 0,072 |
| 322 | 325 | 0,096 | +0,24, 0,047 | +0,063, 0,041, 0,075 |
| 322 | 350 | 0,093 | +0,23, 0,046 | +0,060, 0,039, 0,072 |

Beide Tabellen und die Zahlen dieses Absatzes sind auf dem Export vom 2026-12-08 gerechnet (322 fertig, 34 mit einer Bearbeitung); seit 2026-12-22 sind es 324 und 32, was die Ergebnisse um weniger als das Simulationsrauschen bewegt. Die Zahlen der Tabelle oben halten (0,092 gegen 0,092, 0,224 gegen 0,224, 0,067 gegen 0,065 bei $n = 350$, Unterschiede im Bereich des Simulationsrauschens, das bei 1.000 Wiederholungen und dem schiefen Score etwa 0,003 bis 0,005 auf die SD beträgt). Die beiden Fassungen von $m_h$ liegen nah beieinander: mit den 322 ist die Verzerrung um 0,002 bis 0,005 Prozentpunkte größer. Nachgerechnet mit der Formel aus 4.2 (ungerakt, $n = 350$): $+0{,}229$ gegen $+0{,}225$. Die 34 nicht fertigen TOPs sind im Mittel weniger toxisch als die fertigen (Mittel der 356: 3,39 %, der 322: 3,44 %), also wächst $\delta$ (mit $N_h$ gewichtet 0,52 statt 0,48 Prozentpunkte), während der Anteil der Runde 1 am Pool nur wenig sinkt (0,45 statt 0,47). Für die Entscheidung in 2.5 heißt das: statistisch macht das Auffüllen der 34 kaum einen Unterschied (Wurzel MQF 0,067 gegen 0,072), die Entscheidung kann nach dem Aufwand in der App fallen. In beiden Runden gezogene TOPs pro Lauf bei $n = 350$: im Mittel 2,9 (356) bzw. 2,6 (322), einmal gezählt. Zellen mit mindestens einem TOP nach beiden Runden (erwartet, von 671): 414 / 422 / 429 bei 356 und $n$ = 300 / 325 / 350, 402 / 409 / 417 bei 322 (Runde 1 allein: 286 bzw. 267). TOPs je Land x Periode nach beiden Runden bei $n = 350$: 18 bis 26 (356) bzw. 18 bis 24 (322). Die Zahl der Welle-2-TOPs je Schicht reicht von 2 bis 13, der Anteil der oberen Toxizitätsgruppe an Welle 2 liegt bei 44 bis 45 %.

Für den Score lohnt sich das Pooling (0,065 gegen 0,092), um den Preis einer Verzerrung, die etwa so groß ist wie die Streuung. Für die Annotation gilt das nur, wenn das reale $\delta$ (Abschnitt 8) nicht größer ausfällt als das des Scores, und dafür gibt es keine Sicherheit, siehe den Vorbehalt in 4.2.

### 4.6 Rechenweg mit den echten Daten

Nach Welle 2 wird der gepoolte Schätzer so gerechnet (R, Paket `survey`):

1. Daten: die 360 und die fertigen Welle-2-TOPs der Bedingung mit sichtbarem Label (Abschnitt 6), je mit $y_i$ (Annotation), Schicht $h$, Score-Klasse, Politikfeld, Ausschluss-Flag und Paar-ID.
2. Startgewichte: $w_i = N_h / (m_h + n_h^{\ast})$ für jeden TOP der Schicht $h$, aus den realisierten Zahlen (4.1), ein in beiden Runden gezogener TOP einmal gezählt (Nenner dann die Zahl verschiedener TOPs), mit dem Mittel aller seiner Urteile als $y_i$. Die 360 werden damit wie Ziehungen ihrer Schicht behandelt. Das ist die Pooling-Annahme, und so wird gerechnet.
3. Design-Objekt: `d <- svydesign(ids = ~pair, strata = ~h, weights = ~w, fpc = ~N_h, data = pool)`. Das Paar ist der Cluster für den Rater-Effekt, für die 360 ihre Paare aus Runde 1.
4. Raking: `r <- rake(d, sample.margins = list(~sp, ~score_class, ~policy, ~flag), population.margins = list(N_sp, N_class, N_policy, N_flag))`, die Ränder aus der Population (Abschnitt 1, 4.3). Ergebnis sind die kalibrierten Gewichte.
5. Punktschätzer und Standardfehler: `svymean(~y, r)`. Der Standardfehler kommt per Linearisierung und berücksichtigt, dass die gerakten Gewichte von der Stichprobe abhängen (Kalibrierungsresiduen), und die Clusterung nach Paaren. Mittel pro Land x Periode: `svyby(~y, ~sp, r, svymean)`.
6. Verzerrungsprüfung (Abschnitt 8): pro Score-Klasse das Mittel der 360 gegen das designgewichtete Mittel der Welle-2-TOPs derselben Score-Klasse. Daraus $\delta$ mit der Annotation als $y$ und mit der Formel aus 4.5 die Verzerrung. Berichtet wird der mittlere quadratische Fehler (Standardfehler zum Quadrat plus Verzerrung zum Quadrat) oder ein Intervall, das um die geschätzte Verzerrung verbreitert ist, nicht allein der Standardfehler aus Schritt 5.

Was die Simulation dazu sagt: Unter dem Design sind die 360 fest, die Zufallsstreuung des gepoolten Schätzers kommt allein aus Welle 2 (in der Simulation SD 0,044 ungerakt, 0,039 gerakt). Der Standardfehler aus Schritt 5 ist eine Modellvarianz unter der Annahme aus 4.1 und fällt eher zu groß aus (im Mittel 0,062), und die Verzerrung nach dem Raking ($+0{,}05$) steckt nicht in ihm. Ein 95-%-Intervall aus Schritt 5 allein überdeckt in der Simulation zu 93 bis 96 %, aber nur, weil es zu breit ist und die Verzerrung so gerade noch abdeckt, zwei Fehler, die sich aufheben. Darum Schritt 6.

## 5. Auswertung 2: Welle 2 allein

Welle 2 ist für sich eine geschichtete Zufallsstichprobe der Population (Rahmen seit 2026-12-22 die ganze Population, 2.1). Der Schätzer des Populationsmittels ist

$$\hat{\bar y}_{W2} = \frac{1}{N} \sum_{i \in \text{Welle 2}} \frac{N_h}{n_h^{\ast}} \, y_i,$$

der Horvitz-Thompson-Schätzer der geschichteten SRS, erwartungstreu für das Populationsmittel, ohne Annahme über die 356: ein Runde-1-TOP, der in Welle 2 gezogen wird, ist darin ein TOP wie jeder andere, mit den Urteilen seines Welle-2-Paares. (Fassung bis 2026-12-21, Rahmen ohne die Runde-1-TOPs: derselbe Schätzer mit $N_h' = N_h - m_h$ und $N - 360$ im Nenner schätzt das Rahmenmittel, das sich vom Populationsmittel um 0,6 % der Population unterscheidet, mit dem Score 2,200 gegen 2,208 Prozentpunkte. Die Variante mit den 360 als festen Einheiten plus Welle 2 geteilt durch $N$ schätzt dann das Populationsmittel, in der Simulation 0,0075 Prozentpunkte über der ersten Fassung, Streuung 0,0006.)

Varianz: die geschichtete SRS-Varianz der Welle 2,

$$\hat V(\hat{\bar y}_{W2}) = \frac{1}{N^2} \sum_h N_h^2 \left(1 - \frac{n_h^{\ast}}{N_h}\right) \frac{s_h^2}{n_h^{\ast}},$$

mit $s_h^2$ der Stichprobenvarianz in Schicht $h$. Schichten mit weniger als 2 fertigen TOPs liefern keinen Varianzterm, deshalb die 2 pro Schicht in der Zuteilung. Mittel pro Land x Periode entstehen genauso mit $N_c$ im Nenner.

Zwei Dinge, die diese Formel noch nicht enthält: Das $y_i$ eines TOPs stammt von einem Paar, und Paare unterscheiden sich in ihrer Strenge, so dass die vier TOPs eines Blocks einen gemeinsamen Rater-Effekt tragen. Der Standardfehler soll darum nach Paaren geclustert werden (R: `survey::svydesign(ids = ~pair, strata = ~h, fpc = ~N_h, weights = ~w)`), was ihn gegenüber der Formel vergrößert. Und die Nonresponse-Anpassung aus Abschnitt 3 setzt voraus, dass die Fertigstellung innerhalb der Gewichtungsklasse (im einfachsten Fall der Schicht) vom Inhalt unabhängig ist. Das ist die einzige Annahme dieser Auswertung, und sie betrifft nicht die 356.

Simuliert mit dem Score (volle Fertigstellung, keine Rater-Effekte, also die günstige Seite, `simulate_round2_pooling.py`, Rahmen Population, 2026-12-22): bei $n = 350$ Bias unter 0,001 Prozentpunkte, Standardfehler 0,092, Überdeckung des 95-%-Intervalls 0,939 bis 0,950 (Tabelle in 4.5, Zeile Welle 2 allein). Bei $n = 175$ Standardfehler 0,129, Überdeckung 0,935 (`wave2_variants.py`, 2026-12-21, Rahmen ohne die 360, was an diesen Zahlen nichts Sichtbares ändert).

## 6. Was das Experiment für die Ziehung bedeutet

Runde 2 soll ein Experiment tragen: Partei des Redners oder der Rednerin sichtbar oder verborgen, zugeteilt pro Paar. Für die Ziehung braucht es keine Entscheidung darüber: Schichten, Zuteilung, Liste und Designgewichte (Abschnitte 2 und 3) sind vom Experiment unabhängig, die Zuteilung zu den Bedingungen passiert nach der Vergabe, pro Paar. Drei Dinge hängen trotzdem daran:

1. Das geplante $n$. Mit Experiment schätzt jede Bedingung aus etwa der Hälfte der fertigen TOPs, und gepoolt wird nur die Bedingung mit sichtbarem Label (etwa 175 plus 360 statt 350 plus 360). Dieselbe Präzision braucht mehr TOPs (Standardfehler 0,129 statt 0,092 bei 175 statt 350 TOPs, Abschnitt 5).
2. Welche TOPs gepoolt werden. Die Prävalenz der Population ist als Prävalenz unter sichtbarem Label definiert (Entscheidung 2026-12-21), so wurden die 360 annotiert. In Abschnitt 4 ist $n_h^{\ast}$ darum die Zahl der fertigen Welle-2-TOPs der Bedingung mit sichtbarem Label, und die Nonresponse-Faktoren aus Abschnitt 3 werden pro Bedingung gerechnet, weil der Ausfall von der Bedingung abhängen kann.
3. Die Vergaberegel der App, falls jeder TOP in beiden Bedingungen annotiert wird: Dann geht jeder TOP an zwei Paare. Das ändert die Vergabe, nicht die Ziehung.

## 7. Was dieser Weg annimmt und was er lässt

Gleiche Messung in beiden Wellen: $y_i$ bedeutet in Runde 1 dasselbe wie in Welle 2 (in der Bedingung mit sichtbarem Label, Abschnitt 6). Das ist eine Annahme über das Feld, nicht über die Ziehung. Was sich zwischen den Runden geändert hat, steht in Abschnitt 10, und darunter sind Karten und Übungen. Die Annahme wird auch von der zweiphasigen Konstruktion der Note gebraucht.

Austauschbarkeit der 360 innerhalb der Poststrata: die Annahme aus 4.1, mit dem Score geprüft in 4.2, mit der Annotation nachprüfbar nach Welle 2 (Abschnitt 8). Für die 7.553 Ausgeschlossenen ist sie per Konstruktion verletzt und wird durch das Flag als Rand umgangen (4.4).

Fertigstellung unabhängig vom Inhalt innerhalb der Gewichtungsklasse (Abschnitt 3): die einzige Annahme der Auswertung der Welle 2 allein, und sie betrifft nicht die 360.

Was gegenüber der Note entfällt: Schritt 1 (Münzen), Option A, die zweiphasige Buchführung mit $\pi^{(1)} \pi^{(2)}$ und der Take-all der 360. Was die Note dafür hatte: einen gepoolten Schätzer, der ohne die Austauschbarkeitsannahme erwartungstreu ist, weil die 360 ihr Novembergewicht $N_h / 4$ behalten und die Toxizitätsauswahl als $\pi^{(2)} = 1$ im Design steht. Der Preis dort war eine Konstruktion, die erklärt werden muss. Der Preis hier ist die Verzerrung aus 4.5.

## 8. Prüfung nach Welle 2

Sobald Welle 2 Daten liefert, lässt sich die Annahme aus 4.1 am Annotationsergebnis selbst prüfen: Pro Score-Klasse (und, soweit die Zahlen reichen, pro Land x Periode) das annotierte Mittel der 360 gegen das designgewichtete Mittel der Welle-2-TOPs derselben Score-Klasse in der Bedingung mit sichtbarem Label. Eine Differenz, die über die Score-Klassen hinweg in eine Richtung zeigt, ist die reale Version von $\delta$, und mit ihr lässt sich die Verzerrung des gepoolten Schätzers nach der Formel in 4.5 beziffern und der mittlere quadratische Fehler berichten (4.6). Ist sie klein gegen die Streuung, trägt das Pooling. Ist sie es nicht, bleibt die Auswertung aus Abschnitt 5, oder das Pooling bekommt ein Modell mit einem Welleneffekt (Abschnitt 9).

## 9. Offene Punkte und Alternativen

Länge der Liste in der App (ganzer Rahmen oder langer Anfang, 2.4). Definition von "fertig" (2.5, Empfehlung: beide Mitglieder des Paares). Zufällige Reihenfolge innerhalb des Blocks. Die Schichten der Ziehung (64, Land x Periode x Toxizitätsgruppe) gegenüber den Zellen der Runde 1 (Land x Periode x Politikfeld): zur Abstimmung vorlegen (2.1). Das Experiment: eigenes Dokument. Die Zahl der in Runde 1 vergebenen, aber nicht beendeten Blöcke (2.5). Entschieden: $n = 350$ (2026-12-21), Rahmen der Welle 2 die ganze Population einschließlich der 356 (2026-12-22, bis dahin ohne sie). Offen: die 32 mit einer Bearbeitung auffüllen ($m_h$ = 356) oder als Nonresponse der Runde 1 behandeln ($m_h$ = 324, in der Simulation 322 nach dem Export vom 2026-12-08). Ein $\delta$ auf dem v0-Score innerhalb der v2-Klassen (4.2).

Zwei Alternativen für das Zusammenführen der Wellen, hier noch nicht ausgearbeitet:

Ein designbasierter Composite-Schätzer. Die Novemberziehung ist mit dem alten Pool als Grundgesamtheit eine Wahrscheinlichkeitsstichprobe. Dann liegen für den alten Pool zwei Wahrscheinlichkeitsstichproben vor, Runde 1 mit den Novembergewichten (und dem Toxizitäts-Cut als Phase 2, wie in der Note) und Welle 2 mit ihren Designgewichten, die sich als gewogenes Mittel zweier erwartungstreuer Schätzer zusammenführen lassen (Hartley 1962 für zwei Rahmen). Die 13 % Ausgeschlossenen kämen aus Welle 2 allein. Keine Austauschbarkeitsannahme, dafür die Buchführung der Note für die 360.

Ein gemeinsames Modell beider Wellen als zweiter Schritt nach der designbasierten Auswertung: $y$ als Funktion von Schicht, Score-Klasse, Politikfeld und einem Welleneffekt, mit Paar als Zufallseffekt. Der Welleneffekt misst dann, was 4.1 annimmt, statt es vorauszusetzen. Das Pooling mit Raking aus Abschnitt 4 ist die einfachste Form eines solchen Modells (Welleneffekt 0 gesetzt).

## 10. Änderungen gegenüber Runde 1

Änderungen gegenüber Welle 1 und die Schritte der Modellwahl sollen transparent begründet werden. Stand der Liste, zu ergänzen:

Der Rahmen: Runde 1 zog aus 1.125 Kandidaten der Novemberziehung (alter Pool, Toxizitäts-Cut), Welle 2 aus allen 56.884 TOPs ab 30 Absätzen, die 356 eingeschlossen (seit 2026-12-22, zuvor ohne sie). Der Score: Runde 1 ordnete nach v0 (Beifall-Artefakt), Welle 2 schichtet nach v2 (maskiert). Die Schichten: Runde 1 in Stufe 1 Land x Periode x Politikfeld (4 pro Zelle), Welle 2 Land x Periode x Toxizitätsgruppe (2.1). Die Auswahl: Runde 1 nach Rang des Scores, Welle 2 per Zufall innerhalb von Schichten mit 3 : 1 für die obere Toxizitätsgruppe. Das Experiment: Runde 1 Label überall sichtbar, Welle 2 pro Paar sichtbar oder verborgen (eigenes Dokument, Abschnitt 6 hier). Die englische Kette: schon in Runde 1 ohne Berührung mit der deutschen Vergabe (`handed_counts(lang)` in `survey/annotation/__init__.py` zählt nur Vergaben derselben Kettensprache, eigene Liste CHAIN_EN, eigener Zähler, nachgesehen 2026-12-21), die 4 englisch bearbeiteten TOPs sind darum keine gezogenen TOPs der deutschen Runde 1. In Runde 2 wird die Liste der Runde 1 weiterbenutzt, und die englischen Annotationen werden nicht ausgewertet. Die App: eingefrorene Nachprüfung, Scroll-Protokoll und Zu-schnell-Warnung (seit 2026-12-10), Übungen in Version 10 (zwei Referenzlabels geändert), Blockgröße 4 wie in Runde 1, Blockreihenfolge offen. Karten: zu prüfen, welche Fassung Runde 1 im Verlauf gesehen hat und ob Welle 2 dieselbe bekommt. Annotierende: zum Teil dieselben (Rückkehrer), zum Teil neue, mit welchem Anteil ist offen.

## 11. Prüfung dieses Dokuments

Eine erste Fassung wurde am 2026-12-21 von einem unabhängigen Prüfer (Survey-Statistik, adversarial) gegengelesen, mit Nachrechnung aller Zahlen und einer Simulation des Verfahrens. Die wichtigsten Korrekturen in dieser Fassung: Die Verzerrung in 4.5 war mit einem $\delta$ aus einer anderen Gruppeneinteilung gerechnet (0,03 statt 0,22 vor und 0,05 bis 0,06 nach dem Raking). Das Ausschluss-Flag war als optional eingestuft, die Verdopplung ist nötig (4.4). Die Standardfehler waren aus der Simulation der Option B entliehen (0,13 statt 0,092). Die Grenze der Toxizitätsgruppen war inkonsistent (2,86 und 3 %). Die Behauptung, Raking lasse die Welle-2-Gewichte fast unverändert, war falsch. Die Zuteilung zu Treatment und Kontrolle nach `chain_slot` hätte Paare getrennt. Die 360 lagen im Welle-2-Rahmen. Die verschränkte Liste ließ bei frühem Stopp kleine Schichten leer. Bericht und Simulationsskripte liegen in `DATA_ROOT/labelling/annotation_sample/simulation/` (`review_report.md`, `sim_pooling.py`, `check_numbers.py`, dazu `cell_coverage.py` für die Zellabdeckung und den Schichtvergleich in 2.1a und `afd_expect.py` für die erwarteten AfD-Absätze, `wave2_variants.py` für die drei Fassungen des Welle-2-Schätzers in Abschnitt 5) und werden ins Repo übernommen, sobald der Plan steht. Am 2026-12-21 kam das eigenständige Skript `incivility_annotation/data/simulate_round2_pooling.py` dazu, das die Grundgesamtheit selbst aus den Pipeline-Dateien und dem Export vom 2026-12-08 baut, die Zuteilung, die Ziehung, die drei Schätzer und die Zellprojektion rechnet und nach `DATA_ROOT/labelling/annotation_sample/simulation/round2_*` schreibt (Ergebnisse in 4.5, Abbildungen `figures/sampling/round2_cells_<Fassung>_n<N>` und `round2_states_<Fassung>_n<N>` aus `analysis/plot_round2_pooling_cells.py`). Es bestätigt die Zahlen der Prüfskripte.

## 12. Quellen

Ohlsson, E. (1998). Sequential Poisson Sampling. Journal of Official Statistics 14(2), 149 bis 162. Remark 2.1, S. 153: die ersten $k$ einer zufälligen Permutation sind eine SRS, Grundlage des offenen Stopps.

Särndal, C.-E., Swensson, B. und Wretman, J. (1992). Model Assisted Survey Sampling. Springer. Kap. 7 (Poststratifikation, Raking, kalibrierte Gewichte) und Kap. 3 (geschichtete SRS, Varianzformel in Abschnitt 5).

Särndal, C.-E. und Lundström, S. (2005). Estimation in Surveys with Nonresponse. Wiley. Gewichtungsklassen und Response-Modelle, Kapitel noch nachzuschlagen.

Deming, W. E. und Stephan, F. F. (1940). On a Least Squares Adjustment of a Sampled Frequency Table When the Expected Marginal Totals are Known. Annals of Mathematical Statistics 11(4), 427 bis 444. Das Raking-Verfahren.

Hartley, H. O. (1962). Multiple Frame Surveys. Proceedings of the Social Statistics Section, American Statistical Association, 203 bis 206. Composite-Schätzer für zwei Stichproben (Abschnitt 9, noch nicht gelesen, aus der Literatur bekannt).

Lumley, T. (2010). Complex Surveys: A Guide to Analysis Using R. Wiley. Kap. 7 (`rake`, `calibrate`).


# Implementierungsplan für den Python-Benchmark

Stand 28.11.2026 · Schritt 4 · Arbeitsplan für Teil 1 bis 3

## Technischer Entwicklungsplan

**Einstieg für die Implementierung (28.11.2026).** Im Repository liegen die Fachunterlagen und dieser Plan. Das Python-Paket wird neu angelegt. Die folgenden acht Entwicklungsschritte bauen aufeinander auf. Ihr erstes ausführbares Ergebnis ist eine zentrale logistische Regression über den späteren regulären Programmeinstieg. Danach kommen vertikale Merkmalsblöcke, lokale Modelle, HPO, Fusion, VFL und die Verteilung der Läufe hinzu. Abschnitt 8 liefert die fachlichen Abnahmekriterien. Die unten vorgeschlagenen Modulnamen, Datenformate und Bibliotheken sind technische Entwurfsentscheidungen.

### 1 · Paket, Konfiguration und Kommandozeile anlegen

Im Repository `pyproject.toml` mit einem installierbaren Paket unter `src/project_v/` anlegen. Python 3.11 als Ausgangsversion für den Kern vorsehen und vor der Versionsbindung auf den Towern prüfen. Für den ersten Lauf genügen pandas, NumPy, scikit-learn und joblib. Weitere Backends kommen mit ihrer Integration hinzu. Die tatsächlich eingesetzten Versionen je Laufumgebung festschreiben.

| Zuerst anzulegende Datei | Was darin entwickelt wird |
|---|---|
| `src/project_v/__main__.py` | An `cli.main()` delegieren und dessen Exitcode zurückgeben. |
| `cli.py` im Paket | Mit `argparse` die Befehle `plan`, `list`, `run` und später `collect` verarbeiten. Nur Argumentauswertung, Aufruf der zuständigen Funktion und nutzerlesbare Fehlerausgabe gehören hierher. |
| `config.py` | `load_profile(path: Path) -> ExperimentProfile` liest TOML mit `tomllib`. Pflichtfelder, erlaubte Werte und unbekannte Schlüssel prüfen. Relative Pfade vom Profilverzeichnis auflösen. |
| `specs.py` | Unveränderliche Dataclasses für `DatasetSpec`, `SplitSpec`, `PartitionSpec`, `TrainerSpec` und `RunSpec`. Fachliche Einstellungen von lokalen Pfaden, Towerkennung und Ausgabeordner trennen. |
| `planning.py` | `expand(profile) -> list[RunSpec]` baut zunächst genau einen zentralen LR-Auftrag. `write_manifest` und `read_manifest` speichern und prüfen eine versionierte JSON-Darstellung. |
| `profiles/pilot.toml` | Datensatzkennung, Datenstand, Splitregel, Seeds, Auswahl der Arme und Parameter enthalten. Den Pfad zur lokalen Datenkopie beim Start übergeben, damit das Profil auf beiden Towern identisch bleibt. |

**Erste benutzbare Funktion:** Nach Installation mit `python -m pip install -e .` erzeugt `python -m project_v plan --profile profiles/pilot.toml --out pilot.json` ein Manifest. `list` kann dessen Lauf-IDs und Parameter auch in einem neuen Prozess lesen. Für den ersten Durchstich ein kleines Entwicklungsprofil mit einem Seed und festen Parametern verwenden.

### 2 · Daten laden und dieselben Beobachtungen wiederfinden

1. In `datasets.py` den ersten Adapter mit `load_dataset(spec, data_root) -> Dataset` schreiben. Für Wisconsin die vereinbarte lokale Datei per SHA-256 prüfen, mit expliziter Spaltenauswahl und dokumentierter Klassenabbildung lesen. `Dataset` enthält eine Featuretabelle `X` und eine separate Serie `y`, beide eindeutig nach stabiler Sample-ID indiziert. IDs schon beim Einlesen mit festem Typ behandeln. Eine sortierte Zeilennummer nach dem Laden eignet sich nur dann als ID, wenn die Zuordnung im Datensatzvertrag ausdrücklich fixiert ist.
2. In `splits.py` `make_split(dataset, spec, seeds) -> SplitManifest` implementieren. Der Pilot benutzt einen stratifizierten äußeren Split und innere Folds gemäß Abschnitt 4. Gespeichert werden ID-Listen für Fit, Selektion und Test sowie Fit-/Validierungs-IDs pro Fold. Für spätere Gruppen- oder Zeitsplits dieselbe Ausgabeform beibehalten. Die Seedableitung verwendet stabile Namen und einen reproduzierbaren Digest.
3. In `views.py` eine einzige Zugriffsfunktion für Zeilen schreiben. Sie prüft Datenversion, eindeutige IDs und Vollständigkeit und wählt dann explizit in Manifestreihenfolge aus. Die Trainingsfunktion erhält Feature- und Labelobjekte ausschließlich für den angeforderten Fitanteil. Vorhersagefunktionen erhalten nur Features. Erst die Auswertungsfunktion verknüpft Testscores mit Testlabels.

**Übergabe an Schritt 3:** Ein Aufruf mit Datenpfad und Splitmanifest liefert unmittelbar `X_fit, y_fit` sowie eine Featuretabelle für die Vorhersage. Das erneute Laden eines Splits ist von seiner erstmaligen Erzeugung getrennt.

### 3 · Den ersten Trainingslauf vollständig bauen

In `trainers/sklearn.py` eine Fabrik für die zentrale LR schreiben. Sie erzeugt eine scikit-learn-`Pipeline` aus den für den Datensatz festgelegten Transformationen und `LogisticRegression`. Lernbare Transformationen liegen innerhalb der Pipeline. Modellparameter, Klassenreihenfolge und Zufallszustand bei der Erzeugung explizit setzen bzw. nach dem Fit erfassen. In `runner.py` zunächst den kürzesten Datenweg implementieren:

```python
# Vorgesehener Aufrufpfad für die erste zentrale Variante
dataset = load_dataset(run.dataset, data_root)
split = get_or_create_split(dataset, run.split, run.seeds, store)
X_fit, y_fit = training_rows(dataset, split.fit_ids)
model = make_logistic_pipeline(run.trainer)
model.fit(X_fit, y_fit)
scores = predict_scores(model, feature_rows(dataset, split.test_ids))
result = evaluate(scores, labels_for(dataset, split.test_ids))
store.save_result(run, model, scores, result)
```

`predict_scores` liefert Sample-ID und nach Klassenkennung benannte Scores. `evaluation.py` richtet Prognosen und Labels anhand ihrer IDs aus und berechnet die Metriken aus Abschnitt 4. `artifacts.py` schreibt zunächst `run.json`, `split.json`, `metrics.json`, `predictions.csv` und die serialisierte Pipeline samt Klassenabbildung. Das Modellspeichern und -laden liegt beim Adapter, sodass ein späteres XGBoost- oder VFL-Modell sein eigenes Format verwenden kann.

**Erstes lauffähiges Inkrement:** `python -m project_v run --manifest pilot.json --run-id <id> --data-root <pfad> --output <ordner>` trainiert mit festen Parametern. Ein neuer Prozess kann das gespeicherte Modell laden und aus denselben Rohmerkmalen die Scores erneut berechnen. Für diesen Entwicklungsdurchlauf die künstlichen Daten aus Abschnitt 8 verwenden.

### 4 · Merkmalsblöcke und austauschbare Trainer einführen

Jetzt den direkten LR-Aufruf in zwei Erweiterungspunkte aufteilen. Die erste Implementierung jeder Schnittstelle entsteht aus dem vorhandenen zentralen Datenweg.

| Modul und vorgeschlagener Vertrag | Implementierung |
|---|---|
| `partitions.py`: `fit_partition(X_fit, spec, seed, y_fit=None) -> PartitionMap` | Für RANDOM eine stabile Liste freigegebener Rohmerkmale mit dem Partitionsseed permutieren und nach der vereinbarten Größenregel verteilen. `PartitionMap` speichert Partei-ID und geordnete Rohspalten sowie Strategieversion. Nur deklarierte, labelabhängige Strategien erhalten Trainingslabels. |
| `views.py`: `party_blocks(X, mapping) -> dict[PartyId, DataFrame]` | Aus derselben Zuordnung die Blöcke für Fit, Selektion und Inferenz bilden. ID-Index und Spalten je Partei prüfen. Das Preprocessing einer Partei wird auf ihrem Block gefittet und mit ihrem Teilmodell gespeichert. |
| `trainers/base.py`: `fit(inputs, model_params, protocol_params, context) -> ModelBundle` | Für die zentrale Variante enthält `inputs` eine vollständige Trainingssicht, für die lokale Baseline nur den Block des Labelhalters. Für Fusion bekommt jeder lokale Fit seinen Block und die freigegebenen Trainingslabels. Ein VFL-Adapter erhält später rollenspezifische Eingaben. |
| `trainers/base.py`: `predict(bundle, features, context) -> Predictions` | Vorhersage liefert IDs, Klassenentscheidungen und, sofern unterstützt, klassengeordnete Scores. Für Durchschnittsbildung und Gewichtung muss ein Adapter geeignete Wahrscheinlichkeiten oder eine innerhalb der Fitdaten trainierte Kalibrierung liefern. |
| `registry.py` | Kennungen auf Adapterfabriken und Fähigkeiten abbilden. Der Planer prüft Aufgabenart, Parteienzahl, Scoretyp und Labelrollen. Erst der ausführende Prozess lädt optionale Backendpakete. |

Als zweiten Aufrufer der LR-Fabrik die labelhalterlokale Baseline entwickeln. Dann den Fit je Partei ergänzen und alle Teilmodelle samt Pipeline separat adressierbar speichern. Für identische Fitaufträge dieselbe Artefaktreferenz verwenden. Der Vergleichsarm und die Herkunft des Fits bleiben in den Ergebnisdaten sichtbar.

### 5 · Hyperparametersuche und späte Fusion programmieren

1. **Suchschleife in `search.py`.** `search(train_spec, candidate_list, folds, context)` iteriert über Kandidaten und gespeicherte innere Folds. Pro Fold Partitionierung, Transformation und Trainer auf dessen Fit-IDs neu erstellen, auf dessen Validierungs-IDs vorhersagen und den Score protokollieren. Erst nach vollständig bewerteten Kandidaten den Gewinner nach festgelegter Regel auswählen und auf allen äußeren Fit-IDs neu fitten. Kandidatenliste, Einzelwerte, Laufzeiten und Auswahlgrund serialisieren. Für lokale Fusion je Kandidat und Fold die Parteiergebnisse gemäß Abschnitt 4 zusammenfassen.
2. **Gemeinsame Vorhersagetabelle erzeugen.** Pro finalem lokalen Modell die Selektionsscores einmal ermitteln. Jede Tabelle trägt Modell-ID, Partei-ID, Sample-IDs und Klassenordnung. Vor der Aggregation explizit ausrichten. Es entsteht ein Array mit Achsen Beobachtung × Partei × Klasse.
3. **Entscheidungsregeln in `fusion.py`.** `fit_fusion(rule, selection_scores, y_selection) -> FusionState` bestimmt je nach Regel Gewinner-ID, Gleichgewichte oder per SciPy optimierte nichtnegative Gewichte mit Summe eins. `predict_fusion(state, party_scores)` wendet den gespeicherten Zustand auf neue Beobachtungen an. Für die beste Partei nur deren Modell zur Inferenz laden. Bei der optionalen Modellreduktion auch die ausgeschlossenen Partei-IDs und das Selektionskriterium persistieren.
4. **Bündel schreiben.** Ein Fusionsbündel enthält Klassenordnung, Regel, Gewichte bzw. Gewinner und Referenzen auf genau die verwendeten Teilmodelle. Beim Export alle referenzierten Teilmodelle mitsamt Transformationen auflösen. Dadurch lässt sich eine Vorhersage auf einem anderen Tower allein aus dem exportierten Bündel und neuen Merkmalsblöcken erzeugen.

### 6 · Ein modellspezifisches VFL-Backend integrieren

Mit den Backendangaben aus Abschnitt 3 für LR beginnen. Eine ausführbare Version bestimmen und den minimalen Zweiparteienlauf aus ihrer eigenen Umgebung starten. Danach `trainers/sshe_lr.py` an den Vertrag aus Schritt 4 anbinden. Der Adapter ordnet A/B den Backendrollen zu, prüft Labelzugriff, übersetzt Modell- und Protokollparameter, startet die Teilnehmer, wartet auf deren Status und sammelt Modellteile und Messwerte. Bei eigener Backendumgebung Aufruf über `subprocess.run` mit Argumentliste, explizitem Arbeitsverzeichnis und Timeout kapseln. Für mehrere Teilnehmer Fehler und Beendigung aller gestarteten Prozesse behandeln. Modellteile über relative Pfade und Prüfsummen im Bündel referenzieren. Das Laden muss auch die parteiübergreifende Vorhersage wiederherstellen.

Für den Transferarm liest der Runner die Parameter des passenden zentralen Gewinnerartefakts. Der Adapter deklariert die Übersetzung gemeinsamer Parameter und dokumentiert verbleibende Unterschiede. Für die vertikale HPO denselben Suchablauf mit dem vertikalen Adapter aufrufen. Ist das Backend noch nicht ausführbar, liefert der Planer für diesen Arm einen begründeten Status. Die lokale Fusion und die übrigen Arme bleiben auswählbar.

### 7 · Laufsteuerung, Messung und Wiederanlauf towerfähig machen

| Baustein | Technische Umsetzung |
|---|---|
| `planning.py` | Aus den Profilachsen gültige `RunSpec`-Objekte generieren. Pro Auftrag Abhängigkeiten speichern, z. B. Transfer → zentraler HPO-Gewinner oder Fusion → lokale Fits. Die ID aus einer kanonisch serialisierten, versionierten JSON-Spezifikation einschließlich Daten-, Code- und Umgebungsidentität bilden. Zeitstempel und Maschinenpfade bleiben Ausführungsmetadaten. |
| `runner.py` | Für eine gewählte Lauf-ID zuerst Abhängigkeiten auflösen, fertige Eingabeartefakte prüfen und fehlende Voraussetzungen lokal ausführen. Zyklen beim Laden des Manifests melden. Für Shards die sortierten Ziel-IDs deterministisch aufteilen. Abhängigkeiten dürfen auf mehreren Towern entstehen und sind über ihre fachliche ID zusammenführbar. |
| `artifacts.py` | Pro Versuch unter `runs/<run_id>/<attempt_id>/` schreiben. Eindeutige Versuchs-ID beim Start erzeugen. Nach Schließen aller Dateien deren Prüfsummen in einen Abschlussdatensatz schreiben und diesen über eine temporäre Datei im selben Verzeichnis mit `os.replace` veröffentlichen. Resume verwendet einen vollständig geprüften Versuch. Ein Absturz vor Veröffentlichung lässt einen erkennbar unvollständigen Versuch zurück. |
| `telemetry.py` | Einen Phasenkontext für Vorbereitung, Suche, Fit, Fusion, Inferenz und Persistenz einführen. Mit monotoner Uhr Dauern messen, Ereignisse als JSONL schreiben und Prozessbaum-Ressourcen z. B. mit psutil abtasten. Die Kommunikationszählung sitzt am Sendeweg des jeweiligen Backends. Einheit, Messintervall und Messmethode mitspeichern. Bei fehlendem Zugang zum Transport den Wert als fehlend markieren. |
| `collect.py` | Abschlussdatensätze aus beliebig vielen Ausgabewurzeln einlesen. Versuche nach Lauf-ID gruppieren, Artefaktintegrität prüfen und fachliche Resultate von Laufzeitmessungen trennen. Unterschiedliche Prognosen für dieselbe Lauf-ID als Konflikt ausgeben. Fehlende IDs aus dem ursprünglichen Manifest bestimmen. Für die Analyse eine Zeile je fachlichem Lauf und separate Tabellen für Versuche, Kosten und gepaarte Differenzen erzeugen. |

### 8 · Erweiterungen in kleinen, lieferbaren Änderungen entwickeln

| Nächste Erweiterung | Konkrete Änderung am Code |
|---|---|
| Weiterer Datensatz | Datensatzeintrag und passenden Leser ergänzen, Ziel-/Klassenabbildung und Splitregel festlegen. Bestehende Trainer über das Profil aufrufen. Einen spezialisierten Leser erst für ein abweichendes Dateischema oder mehrere verknüpfte Tabellen ergänzen. |
| Weitere Partitionierung | Eine Strategie mit dem Vertrag aus Schritt 4 registrieren. Parameter, benötigte Eingaben und Diagnosen deklarieren. Trainingsabhängige Statistiken über den bestehenden Fold-Aufruf berechnen. |
| Weitere Modellfamilie | Zentrale Fabrik, Scorevertrag, Suchraum und Ladeadapter ergänzen. Bei SVM die Kalibrierung, bei kNN die Referenzdaten und Inferenzkosten, bei Naive Bayes den kleinen Suchraum berücksichtigen. Anschließend den zugehörigen VFL-Adapter nach Schritt 6 entwickeln. |
| Weitere Trainingsmethode derselben Familie | Neue Trainerkennung mit Verweis auf ihre passende zentrale Referenz registrieren. Rollen, Voraussetzungen, Schutzannahmen und Übertragbarkeit von Hyperparametern deklarieren. |
| Weitere Kombination lokaler Modelle | Neue Regel in `fusion.py` registrieren. Vorhandene lokale Modellbündel und Scores wiederverwenden, sofern Daten, Split und Fitkonfiguration übereinstimmen. |

**Erster konkreter Entwicklungsauftrag:** Schritte 1 bis 3 in dieser Reihenfolge umsetzen. Die Lieferung besteht aus einem installierbaren Paket, einem kleinen Entwicklungsprofil und den funktionsfähigen Befehlen `plan`, `list` und `run` für eine zentrale LR. Der Übergabepunkt ist ein aus Rohdaten reproduzierbarer Lauf mit gespeicherten Vorhersagen und wieder ladbarem Modell. Darauf setzt Schritt 4 mit demselben Datenstand und derselben Laufsteuerung auf.

## 1. Welche Frage beantwortet ein Lauf?

Pro Datensatz und Modellfamilie vergleichen wir auf denselben Testbeobachtungen (a) eine zentrale Referenz mit allen Merkmalen, (b) das passende vertikale Verfahren, (c) ein lokales Modell beim Labelhalter und (d) drei Verfahren auf separat trainierten lokalen Modellen. Zwei Fragen getrennt beantworten: Wie verändert sich das Ergebnis bei Übernahme der zentral gewählten Hyperparameter? Wie verändert es sich nach eigener Optimierung unter gleichem Suchbudget? Qualität, Rechenkosten und Kommunikation gehören zum Ergebnis jeder Variante.

| Stand am 28.11.2026 | Festlegung |
|---|---|
| Bestätigt | Python, sieben Modellfamilien, erweiterbare Verfahrensauswahl, selektierbare und mehrfach ausgeführte Versuche, detaillierte Protokolle und ladbare Modelle. |
| Bestätigt für lokale Auswahl und Fusion | Alle Parteien dürfen dieselben Trainingslabels für die ausgerichteten Beobachtungen verwenden. Jede Partei lernt ausschließlich aus ihren eigenen Merkmalen. Eine Auswertungsinstanz verwaltet Validierungs- und Testlabels. |
| Ausgangspunkt für modellspezifisches VFL | Ein Labelhalter. Zusätzliche Rollen, Zugriff auf Labels, unterstützte Parteienzahlen und Schutzannahmen sind pro Protokoll auszuweisen. |
| Vorschlag für den Piloten | Breast Cancer Wisconsin, zwei Parteien, RANDOM/UNCONTROLLED, logistische Regression, fünf Wiederholungen. Erst nach erfolgreichem Wiederanlauf, Modell-Replay und Vergleich der Vorhersagen das Raster erweitern. |
| Offen | Verbindliche Datensatzversionen und Zielspalten, reduzierte Methodenliste, HPO-Budget der Hauptstudie, Ressourcen der Tower und ausführbare VFL-Backends. Die unten angegebenen Einstellungen sind Ausgangswerte. |

## 2. Eingaben und Verträge zwischen den drei Teilen

**Teil 1 liefert Daten und Splitregeln.** Die CSV in `Unterlagen/` ist ein Katalog. Die zehn Kandidaten sind Breast Cancer Wisconsin, Diabetes 130 US Hospitals, Telco Customer Churn, Bank Marketing, Credit Card Fraud, Home Credit Default Risk, Forest Cover Type, Otto Group, Scania APS Failure und UNSW-NB15. Jeder Eintrag bekommt eine stabile Datensatz-ID, Version, Bezugsquelle, Dateiprüfsummen, Zieldefinition, Reihenfolge der Klassen, eindeutige Sample-ID, Rohmerkmalsnamen und Typen. IDs, Zielspalten und zielverratende Felder aus den Prädiktoren ausschließen. Trainierbare und auswertbare Daten müssen gelabelt sein. Teil 1 bestätigt pro Datensatz Gruppen-, Zeit- oder offizielle Splits und den fachlichen Vorhersagezeitpunkt. Beispiel: Wiederaufnahmen nach Patienten gruppieren, sofern eine Patienten-ID verfügbar ist. Bei UNSW-NB15 binäre und mehrklassige Zieldefinition als eigene Aufgaben führen.

**Teil 2 liefert Partei → Rohmerkmale.** Eingabe sind die Trainings-IDs, das Schema, eine Strategiekennung, Anzahl und Rollen der Parteien, Informationsziel, Parameter und Partitionsseed. Eine Strategie deklariert, ob sie Trainingslabels oder parteiübergreifende Statistiken zur Konstruktion braucht. Diesen Zugriff der Benchmarkvorbereitung getrennt vom Labelzugriff im späteren Training dokumentieren. Ausgabe sind geordnete Merkmalslisten je Partei, Soll-/Ist-Verteilung, Diagnosewerte und ein Hash der tatsächlichen Zuordnung. Jede zulässige Spalte genau einmal zuweisen, keine leeren Parteien. Abgeleitete Spalten wie One-Hot-Indikatoren bleiben beim Eigentümer des Rohmerkmals. Transformationen werden pro Trainingsanteil gelernt. Identische IDs, Reihenfolge und Zuordnung auf den zugehörigen Bewertungsanteil anwenden.

Der Katalog aus `selection_of_methodes.md` umfasst RANDOM, SEQUENTIAL, SEMANTIC, Korrelation und Mutual Information (je Grouping/Dispersion), Feature Importance (Balancing/Concentration), Interaktion (Grouping/Dispersion) und Hybridoptimierung. Jede Strategie ist einzeln aktivierbar. Ein Profil wählt daraus die freigegebenen Kombinationen. Teil 2 bestätigt Kompatibilität der Informationsziele, Umgang mit kategorischen Merkmalen, semantische Metadaten und zulässige Parteienzahlen aus 1, 2, 3, 5, 10. RANDOM und SEQUENTIAL verwenden UNCONTROLLED. P=1 ermöglicht eine technische Identitätskontrolle. Die zentrale Referenz wird unabhängig davon geplant. Gewünschte und realisierte Informationsverteilung getrennt speichern.

**Teil 3 konsumiert ausgerichtete Blöcke.** Ein Adapter erhält eine explizite Sicht je Rolle, das Klassenverzeichnis und die Modell- und Protokollkonfiguration. Er liefert ein ladbares Modellbündel, Vorhersagen nach Sample-ID und Messereignisse. Bei fehlenden, doppelten oder abweichenden IDs vor dem Training abbrechen. Vollständige zentrale Daten nur Referenzadaptern bereitstellen. Ein lokaler Simulator beschreibt einen funktionalen Vergleich. Eine Aussage über Vertraulichkeit setzt ein separat ausgewiesenes, tatsächlich ausgeführtes Schutzprotokoll voraus.

## 3. Vergleichsarme

### Paarung für die sieben Modellfamilien

Die Kandidaten und Rechenbeispiele stammen aus Abschnitt 4 der Teil-3-Unterlage. Bei jeder Adapterfreigabe die dort beschriebene Beispielrechnung als kleine Kontrolle gegen die zentrale Rechnung übernehmen. Exakte Gleichheit, numerische Näherung und Unterschiede der Modellarchitektur vorab kennzeichnen. Abweichende Entscheidungen bei identischem Score über dokumentierte Tie-Breaks klären.

| Familie | Zentrale Referenz und abzugleichende Größen | Vertikaler Kandidat und gemeinsamer Rechenschritt |
|---|---|---|
| Logistische Regression | Gleiche Zielfunktion, Regularisierung und ggf. Sigmoid-Näherung | FATE SSHE-LR, lokale Scores vor dem Gradienten zusammenführen. Zunächst Guest und ein Host. |
| Lineare SVM | Squared-Hinge-Verlust, Skalierung, Intercept und C | FedV, gemeinsamen Margin berechnen. Labelzugriff des Aggregators gesondert ausweisen. |
| Random Forest | Gleiche Bootstrap-Stichproben, Splitkandidaten und harte Baumstimmen | Pivot-RF, pro Knoten einen Split über die beteiligten Parteien wählen. |
| XGBoost | Baum-Booster mit gleichen Bins, Gradienten, Regularisierung und Splitregeln | SecureBoost, Splitwahl aus aggregierten Gradienten und Hesse-Werten. |
| Neuronales Netz | Zentral ausgeführtes Netz mit denselben lokalen Zweigen, derselben Fusionsschicht und Initialisierung | FATE Hetero-NN, Repräsentationen zusammenführen und Gradienten an Zweige zurückgeben. |
| Naive Bayes | Gleiche Verteilungsannahme, Priors und Glättung | Vaidya/Clifton, klassenbedingte Statistiken schätzen, lokale Log-Likelihoods mit einmaligem Prior verbinden. |
| kNN | Exakte Suche, identische Skalierung, k, Distanz, Stimmen und Tie-Break | Zhan/Chang/Matwin, Distanzbeiträge je Trainings-ID vor der globalen Nachbarwahl addieren. |

Für jede konkrete Kombination vorab Fähigkeiten erfassen: Aufgabenart und Mehrklassenstrategie, Parteienzahl, Labelrollen, Architektur, Sicherheit, Modellformat, vorhandenes Backend und Stand seiner Prüfung. Eine publizierte Methode ohne verwendbare Implementierung bleibt als Kandidat sichtbar. Eine eigene Klartextnachbildung erhält eine eigene Verfahrens-ID. Weitere Protokolle derselben Familie und spätere allgemeine Verfahren können separate Einträge mit eigener Referenz erhalten.

### Drei familienübergreifende Verfahren

Für eine Familie dieselben lokalen Modelle einmal pro Partei und Wiederholung trainieren. Für jede neue ausgerichtete Beobachtung liefert Partei j einen Vektor p_j mit Wahrscheinlichkeiten in derselben Klassenreihenfolge. Falls das Modell nur Margins liefert (etwa eine lineare SVM), die Kalibrierung ausschließlich innerhalb der Fitdaten lernen, mitspeichern und zeitlich erfassen. Ein eigener Selektionsanteil bewertet fertige lokale Modelle. Gemeinsame Teilmodelle, Fitkosten und Lauf-IDs bei allen drei Varianten referenzieren.

| Variante | Entscheidung auf dem Selektionsanteil | Anwendung auf eine neue Beobachtung |
|---|---|---|
| Beste Partei | Höchstes Macro-F1, bei Gleichstand kleinste stabile Partei-ID. Gewinner und alle Einzelwerte speichern. | Nur das gewählte Modell liefert die Vorhersage. |
| Gleiches Gewicht | Alle geeigneten lokalen Modelle mit Gewicht 1/P. | Klassenwahrscheinlichkeiten komponentenweise mitteln, Klasse mit größtem Wert wählen. |
| Gelerntes Gewicht | Vorschlag: nichtnegative Gewichte mit Summe 1 durch Minimierung des Multiklassen-Log-Loss auf dem Selektionsanteil bestimmen. Solver, Konvergenz und Gewichte speichern. | Gewichtete Summe der Vektoren bilden und per Argmax entscheiden. Zielgröße für die Gewichte und berichtetes Macro-F1 getrennt führen. |

**Rechenbeispiel für alle drei Varianten.** A hält Zellgröße, B Zellform. Beide haben dieselben gelabelten Trainingsfälle. Für denselben neuen Fall kann die zentrale Referenz beide Merkmale gemeinsam verwenden. Die lokalen Modelle liefern für „bösartig“ beispielhaft 0,80 und 0,30. Hat B das höhere Selektions-F1, ergibt Auswahl B die Klasse „gutartig“. Das Mittel beträgt 0,55 und ergibt „bösartig“. Bei auf anderen Beobachtungen bestimmten Gewichten 0,25 und 0,75 ergibt sich 0,425 und damit „gutartig“. Angenommen ist eine Schwelle von 0,5. Die Zahlen illustrieren die Entscheidungen. Die Vorhersage der zentralen Referenz muss am zentral trainierten Modell berechnet werden.

**Optionale Reduktion** als zusätzlicher Arm. Beispielsweise jeweils eine Partei entfernen, verbleibende Gewichte renormieren und die Änderung des vorab definierten Selektionsmaßes erfassen. Toleranz, Reihenfolge, Gleichstandsregel und Mindestzahl eins vorab festlegen. Bei Gewichtssumme null den Kandidaten verwerfen. Auswahl, zusätzliche Suchkosten und Inferenzkosten der übrigen Parteien dokumentieren. Eine Aussage über den Nutzen der Reduktion liefert der gepaarte Testvergleich mit dem vollständigen Ensemble.

## 4. Versuchsablauf und Auswertung

1. **Aufgabe einfrieren.** Datenversion, Ziel, Spliteinheit und Klassen prüfen. Pilotvorschlag für frei teilbare Daten: stratifizierte 60 % Fit, 20 % Selektion, 20 % Test. Bei festem externem Test nur den Entwicklungsanteil in Fit/Selektion aufteilen. Bei Gruppen und Zeit gelten deren Grenzen auch in der inneren Validierung. Klassenhäufigkeiten für jeden Anteil prüfen. Falls eine Klasse fehlt, eine begründete Splitregel vor der Auswertung festlegen.
2. **Wiederholungen materialisieren.** Ausgangsseeds aus Teil 2: 42, 123, 456, 789, 1024. Je Wiederholung deterministisch benannte Teilseeds für Zeilensplit, Spaltenpartition, innere Folds, HPO und Modellinitialisierung ableiten. Die gleiche Aufgabe nutzt je Wiederholung dieselben Zeilen-IDs und Folds für alle Arme. Eine gespeicherte Partition wird pro Vergleich wiederverwendet. Bei festem Test wiederholen sich je nach Verfahren nur Fit/Selektion, Partition oder Modellfit. Konstant gebliebene und variierte Faktoren ausweisen.
3. **Parameter wählen.** Vorschlag für den Piloten: drei innere Folds innerhalb Fit, höchstens acht verschiedene Modellkonfigurationen je Arm, gleiche Folds, Kandidaten und Zielmetrik, soweit Parameter vergleichbar sind. Datenabhängiges Preprocessing, Partitionierung und Kalibrierung innerhalb jedes Folds auf dessen Trainingsanteil fitten. Featuregruppen dürfen sich foldweise ändern. Ungültige Klassen- oder Parteienkonstellationen erkennen. Vollständige Modelle anschließend auf Fit neu trainieren. Der getrennte Selektionsanteil bleibt für Auswahl, Gewichte und optionale Reduktion reserviert.
4. **Transfer und erneute HPO vergleichen.** Zentrale Gewinnerkonfiguration zuerst auf dem vertikalen Gegenstück ausführen. Daneben dort eigene HPO mit demselben Budget; Transferkonfiguration als einen der Kandidaten zählen. Abweichende Parametersemantik ausdrücklich protokollieren. Protokollparameter, etwa Festkommapräzision oder Verschlüsselung, im Hauptvergleich fixieren, getrennte Sensitivitätsstudien kennzeichnen. Für NB einen kleinen sachgerechten Suchraum vollständig prüfen. Für lokale Fusion als Pilotregel eine gemeinsame Familienkonfiguration nach mittlerem innerem Macro-F1 der Parteien wählen. Kosten aller lokalen Fits und der Gewichtsschätzung angeben.
5. **Test einmal je festgelegtem Arm und Wiederholung.** Primär Macro-F1 mit festem Klassenuniversum, ergänzend Accuracy, F1/Recall und Unterstützung je Klasse, Konfusionsmatrix. Bei binärem Betrug zusätzlich Average Precision der positiven Klasse. Klassenreihenfolge, positive Klasse, Umgang mit undefinierten Werten und Entscheidungsschwellen vorab im Profil speichern. Testlabels dienen ausschließlich der Endauswertung.
6. **Gepaart berichten.** Pro Aufgabe, Verfahren, Parteienzahl und Wiederholung die Differenz zum passenden zentralen Lauf berechnen. Einzelwerte, Zahl vollständiger Paare, Mittelwert der Differenzen, Standardabweichung und Spannweite ausgeben. Fehlversuche mit Grund und Nenner berichten. Zentraler Lauf kann mehreren Partitionen als Referenz dienen. Doppelte Partitionen, wiederverwendete zentrale Werte und technische Retries erhöhen die Zahl der Wiederholungen nicht. Überlappende Testsplits und wiederholte Nutzung eines festen Tests bei der Interpretation berücksichtigen. Ein späterer Inferenztest erfordert eine vorab vereinbarte Analyseeinheit.

## 5. Python-Architektur und Laufwahl

| Vorgesehener Bereich | Vertrag und bevorzugtes Werkzeug |
|---|---|
| datasets, splits | Adapter laden lokale, versionierte Rohdaten in Tabellen. pandas für Ein-/Ausgabe, NumPy und scikit-learn für numerische Operationen und geeignete Splitter. Splitmanifest enthält explizite IDs je Anteil/Fold. |
| partitions | Strategie erhält erlaubte Fitdaten und liefert die serialisierbare Zuordnung. Diagnose und Anwendung auf weitere Zeilen sind getrennte Operationen. |
| trainers | Registry nach Familie, Variante und Backend. Adapter für Fit, Klassenscores, Speichern und Laden. scikit-learn als erste Wahl für passende Referenzen, XGBoost für seine eigene Referenz, optional PyTorch oder protokollspezifische Pakete. Versionsgebundene optionale Umgebungen für inkompatible Backends. |
| fusion, evaluation | Auswahl, Mittelung und Gewichtung konsumieren dieselben klassengeordneten Scores. SciPy als Kandidat für die beschränkte Optimierung. Zentrale Metrikfunktionen für alle Arme verwenden. |
| experiments, artifacts | Standardbibliothek für CLI, JSON, Logging, Hashes, Pfade und Zeitmessung. Profile im TOML-Format, explizit aufgelöste Laufkonfiguration als JSON. Eine gesperrte Abhängigkeitsliste je Umgebung, Python-Version und Commit gehören zum Versuch. |

**Vorgesehene CLI** (Schnittstellenspezifikation für die spätere Implementierung):

```sh
python -m project_v plan --profile pilot.toml --out pilot.json
python -m project_v list --manifest pilot.json --family logistic --repeat 42
python -m project_v run --manifest pilot.json --run-id <id> --output tower-a
python -m project_v run --manifest pilot.json --shard 1/3 --resume --output tower-b
python -m project_v collect --manifest pilot.json --inputs tower-a tower-b --out report
```

`plan` prüft die zulässigen Kombinationen und zeigt Anzahl, Ausschlüsse, Gründe und Abhängigkeiten vor dem Start. Filter für Dataset, Split-/Partitionsstrategie, Parteienzahl, Familie, Trainingsvariante, HPO-Modus und Wiederholung sind kombinierbar. Ein Manifest friert die Auswahl ein. Stabile Shards sind disjunkte Teilmengen der geordneten Lauf-IDs; Nummerierung 1 bis N. Einzelne Läufe können jederzeit auf einem anderen Tower gestartet werden. Jeder Auftrag kann benötigte Split-, Partitions-, Referenz- und lokale Modellartefakte aus geprüften Eingaben laden oder reproduzierbar erzeugen. Ein separates Netzlaufwerk oder ein laufender Koordinator ist dafür entbehrlich.

**Identität und Wiederanlauf.** Fachliche Lauf-ID aus kanonischer Konfiguration, Input-/Splitidentität, Algorithmusversion, Seeds, Umgebungsversion und HPO-Modus hashen. Hardware, Startzeit und Versuchszähler gehören zur Ausführung. Für Kostenmessungen Hardwareprofil als Vergleichsbedingung definieren. Zwischenstände pro Versuch in eigenem Verzeichnis schreiben. Erst nach Prüfung aller Pflichtartefakte und Checksummen lokal atomar als vollständig veröffentlichen. Resume überspringt nur verifizierte vollständige IDs. Unterbrochene Läufe starten in einem neuen Versuch; alte Logs bleiben erhalten. Beim Einsammeln gleiche IDs mit identischem Ergebnis ein Mal zählen, abweichende Ergebnisse und Hardwaremessungen separat erhalten und kennzeichnen. Erwartete, fehlende, übersprungene, gescheiterte und vollständige IDs mit dem unveränderten Manifest abgleichen.

## 6. Was ein abgeschlossenes Experiment hinterlässt

| Artefakt je Lauf oder referenziertem gemeinsamen Schritt | Pflichtinhalt |
|---|---|
| Laufmanifest und Ereignisprotokoll | Konfiguration, Datenherkunft und Hashes, Commit, Abhängigkeiten, Betriebssystem, CPU/GPU/RAM, Threadzahl, Rolle/Prozess, UTC-Zeit, Phase, Lauf-/Versuchs-ID, Status, Fehlergrund. |
| Split und Partition | Sample-IDs, innere Folds, alle Seeds, tatsächliche Roh- und transformierte Spalten je Partei, Labelhalter, Parameter und Diagnosen der Partition. Identische Zuordnungen bei gleicher Datenbasis referenzieren. |
| HPO und Ergebnisse | Alle Kandidaten, Foldmetriken, Suchdauer, gewählte Hyperparameter, Protokollparameter, Selektionsscores, Gewichte, Testmetriken, je Test-ID wahres Label, Prognose und verfügbare Klassenscores. |
| Modellbündel | Transformatoren, Merkmalsreihenfolge, Labelkodierung, lokale Modelle, zentrale oder verteilte Modellteile, Kalibrierung, Aggregationsregel und Version des Ladeadapters. Bei kNN zusätzlich Referenzbestand bzw. wiederherstellbarer Index. Replay in passender Umgebung mit gespeicherter Teststichprobe und definierter numerischer Toleranz prüfen. |
| Kosten | Wanduhrzeit für Vorbereitung, Partition, Suche, finalen Fit, Fusion, Speichern/Laden und Inferenz bei festgelegter Batchgröße. kNN-Indexaufbau und Zeit je Anfrage zusätzlich getrennt. CPU-Zeit, Prozessbaum-RSS einschließlich Messintervall, falls verfügbar GPU-Spitzenspeicher, je Partei und Phase. Kommunikationsrunden, Nachrichten und gesendete Bytes je Richtung; Summen über Sender bilden. Gemessenen Transport, simulierte Nutzdatenbytes und fehlende Instrumentierung unterscheiden. |

Bei gemeinsam genutzten Artefakten sowohl die tatsächlich aufgewandte Gesamtrechenzeit als auch die für einen eigenständigen Lauf erforderlichen Phasen ausweisen. Hardwarevergleiche nur bei kontrollierter Auslastung, Parallelität und vergleichbaren Maschinen zusammenfassen. Für eine Modellfamilie ohne speicherbare Teilmodelle oder reproduzierbare Inferenz bleibt die Freigabe offen.

## 7. Implementierungsreihenfolge und Abnahme

| Schritt | Lieferumfang | Abnahme vor Erweiterung |
|---|---|---|
| 1 – Verträge und Laufplanung | Mit Teil 1 den Wisconsin-Snapshot und mit Teil 2 die erste RANDOM-Konfiguration vereinbaren. Profilschema, IDs, Capabilities, Filter, Manifest und Standardverzeichnis definieren. | Gleiche Eingaben ergeben dieselben IDs. Shards decken das Manifest lückenlos und überschneidungsfrei ab. Unzulässige Kombinationen haben einen Grund. |
| 2 – Daten bis zentrale Referenz | Ein Datenadapter, Splitpersistenz, zwei Merkmalsblöcke, Pipeline für LR, zentrale und labelhalterlokale Referenz. | Keine gemeinsamen IDs zwischen Splitanteilen, lückenlose Spaltenzuordnung. Eine absichtlich vertauschte ID wird erkannt. Geladenes Modell reproduziert Vorhersagen. |
| 3 – Auswahl und Fusion | Gleiche lokalen LR-Modelle für alle drei Entscheidungen nutzen; ihre Scores, Selektionsherkunft und Gewichte speichern. | Handrechnung aus Abschnitt 3 reproduzieren. Klassenreihenfolge testen, Gewichte summieren sich zu eins. Änderung allein der Testlabels beeinflusst weder Auswahl noch Gewichte. |
| 4 – Erstes vertikales Paar | Verfügbarkeit, Lizenz, Version und Modellformat für SSHE-LR prüfen. Zentrale Kontrollrechnung und ggf. Klartextadapter für das Zahlenbeispiel. | Funktions- und Protokollmessung getrennt. Score-/Update-Unterschiede zur zentralen Rechnung auf festgelegter Toleranz bzw. dokumentierter Approximation prüfen. |
| 5 – Tower-Pilot | Fünf gepaarte Wiederholungen mit Transfer und eigener HPO, Export, Resume, Sammlung und Kostenbericht. | Einen Lauf unterbrechen und neu starten, einen doppelt einsammeln, einen absichtlich auslassen. Bericht erkennt alle drei Fälle. Ergebnisse bleiben bis zur einzelnen Prognose nachvollziehbar. |
| 6 – Hauptstudie | Gemeinsam Datensätze, Partitionen, HPO- und Rechenbudget freigeben. Weitere Familien einzeln anbinden, dann Parteienzahlen und Protokolle erweitern. | Pro neuem Adapter zentrale Paarung und Beispieltest, Mehrklassenfähigkeit, Labelrollen, Modell-Replay und Kostenmessung nachweisen. Vor dem Vollstart Laufzahl und Ressourcenbedarf aus Pilotwerten schätzen. |

**Nächster Arbeitsschritt:** Datenvertrag und Pilotprofil mit Teil 1 und Teil 2 konkretisieren. Die ersten Programmieraufgaben sind Manifestgenerator und Splitvertrag aus Schritt 1. Es liegen keine eigenen Messungen vor.

## 8. Arbeitsliste für die Umsetzung

Stand 28.11.2026. Alle Aufgaben sind offen. Die sechs Etappen entsprechen der Übersicht in Abschnitt 7. Die Nummern geben die empfohlene Bearbeitungsreihenfolge an. Einen Punkt abhaken, sobald die angegebene Prüfung bestanden und ihr Ergebnis im Projekt nachvollziehbar ist. Dateinamen und Paketstruktur sind Vorschläge. Für technische Prüfungen zunächst kleine künstliche Daten verwenden, damit die Testdaten der Studie bis zur eigentlichen Auswertung zurückgehalten werden können.

### Etappe 1 · Vom Datenkatalog zum auswählbaren Auftrag

- [ ] **01 · Pilotdaten festlegen.** Mit Teil 1 den genauen Wisconsin-Datenstand auswählen. Quelle, Dateiname, Prüfsumme, Sample-ID, Zielspalte, Klassenkodierung, zulässige Rohmerkmale und Spliteinheit in einem Datensatzeintrag erfassen. **Prüfung:** Eine zweite Person kann anhand des Eintrags dieselbe Datei identifizieren und für eine Beispielzeile ID, Ziel und Eingabemerkmale benennen.
- [ ] **02 · Pilotprofil aufschreiben.** Mit Teil 2 festlegen, wie RANDOM die Rohmerkmale bei zwei Parteien verteilt, welche Partei A ist und wie Größenunterschiede behandelt werden. In `pilot.toml` auf den Datensatzeintrag verweisen und die Vorschläge aus Abschnitt 4 für Splits, Seeds und HPO bestätigen oder ersetzen. Für jeden Arm Labelzugriff und Referenz eintragen. **Prüfung:** Aus dem Profil geht hervor, welche Faktoren über fünf Wiederholungen variieren und welche innerhalb jedes zentral-vertikalen Paars gleich sind.
- [ ] **03 · Python-Paket startbar machen.** Paket `project_v`, Einstieg über `python -m project_v`, Versionsdatei für Abhängigkeiten und einen kleinen Testdatensatz mit stabilen IDs anlegen. Den Testdatensatz so wählen, dass jede Klasse in allen vorgesehenen inneren Folds vorkommt. **Prüfung:** In einer neu eingerichteten Umgebung funktionieren der CLI-Hilfeaufruf und das Einlesen der Testdaten.
- [ ] **04 · Profil in Aufträge übersetzen.** Zunächst `plan` und `list` aus Abschnitt 5 bauen. Datensätze, Partitionsstrategien und Trainer über Kennungen auflösen. Aus dem Profil fachliche Aufträge samt Voraussetzungen erzeugen. Gemeinsame zentrale Referenzen nur einmal einplanen. Splitidentität zunächst durch Datenhash, Splitregel, deren Version und Seed bestimmen. Später den Hash der erzeugten ID-Listen beim Laden prüfen. **Prüfung:** Zwei Planungsaufrufe ergeben dieselben Lauf-IDs. Ein Filter auf Seed 42 zeigt alle zugehörigen Arme samt Referenzen. Eine unzulässige Parteienzahl erscheint mit Ausschlussgrund.

### Etappe 2 · Ein vollständiger Datenweg bis zur ersten Referenz

- [ ] **05 · Datensatzadapter implementieren.** Die Datei aus Schritt 01 prüfen und in eine Merkmalstabelle und eine getrennte Zieltabelle mit Sample-ID einlesen. Fehlende IDs, Duplikate, unbekannte Klassen und Schemaabweichungen als konkrete Fehler melden. **Prüfung:** ID und Ziel fehlen in der Modellmatrix. Eine doppelte ID im künstlichen Datensatz löst reproduzierbar den vorgesehenen Fehler aus.
- [ ] **06 · Zeilensplits erzeugen und wieder einlesen.** Pro Wiederholung die Teilseeds ableiten, Fit-, Selektions- und Test-IDs sowie die inneren Folds aus Fit speichern. Beim Wiederaufruf gespeicherte IDs gegen Datenversion und Prüfsumme prüfen. **Prüfung:** Die drei äußeren Mengen sind disjunkt und decken die vorgesehenen Zeilen ab. Jede innere Validierungs-ID liegt im äußeren Fitanteil. Erneutes Laden liefert dieselben IDs und Klassenhäufigkeiten.
- [ ] **07 · Vertikale Partition und Preprocessing anschließen.** Für jeden benötigten Fitanteil die Zuordnung aus Schritt 02 erzeugen. Je Partei die Rohmerkmale auswählen, Transformationen auf den erlaubten Trainingszeilen lernen und anschließend auf die zugehörigen Bewertungszeilen anwenden. Merkmalsreihenfolge und Zuordnung speichern. **Prüfung:** Auf den künstlichen Daten lassen sich die ausgerichteten Blöcke wieder zur erwarteten Featurematrix zusammensetzen. Eine vertauschte ID wird beim Ausrichten erkannt. Ein extremer Wert ausschließlich im Bewertungsanteil ändert die gelernten Skalierungsparameter nicht.
- [ ] **08 · Ereignisse, Messungen und Artefakte erfassen.** Vor dem ersten Modellfit einen Laufkontext mit Lauf-ID, Versuchs-ID und Phasen aus Abschnitt 6 anlegen. Ein- und Ausgaben je Phase referenzieren, Dauer und verfügbare Ressourcen erfassen und Fehler mit der betroffenen Phase speichern. **Prüfung:** Einen künstlichen Lauf einmal erfolgreich und einmal mit fehlender Eingabespalte ausführen. Beide Versuche lassen sich unterscheiden und der Fehler ist dem richtigen Schritt zugeordnet.
- [ ] **09 · Zentrale und labelhalterlokale LR trainieren.** Zunächst feste Hyperparameter verwenden. Für die zentrale Referenz alle Merkmale, für die lokale Referenz allein den Block des Labelhalters verwenden. Beide Adapter mit denselben Fit-IDs aufrufen. Pipeline, Klassenreihenfolge und Vorhersagen speichern. **Prüfung:** Nach Laden in einem frischen Prozess stimmen Klassen und Scores für vorgegebene künstliche Beobachtungen innerhalb der dokumentierten Toleranz überein.
- [ ] **10 · HPO für die Referenzen ergänzen.** Die feste Einstellung durch den Suchablauf aus Abschnitt 4 ergänzen. Pro Kandidat die identischen inneren Folds aus Schritt 06 verwenden, den Gewinner anhand der Foldwerte bestimmen und auf dem gesamten Fitanteil neu trainieren. Die gewählte zentrale Konfiguration als abrufbares Artefakt speichern. **Prüfung:** Der Gewinner lässt sich allein aus der Kandidatentabelle und der festgelegten Gleichstandsregel rekonstruieren. Jeder protokollierte Fit verwendet ausschließlich zulässige IDs.

### Etappe 3 · Ein Satz lokaler Modelle für drei Entscheidungen

- [ ] **11 · Lokale Modelle und Scores erzeugen.** Für jeden Kandidaten je Partei mit den freigegebenen Trainingslabels fitten. Die gemeinsame Familienkonfiguration wie in Abschnitt 4 über die inneren Folds wählen. Anschließend pro Partei genau einen finalen Fit für diese Konfiguration ausführen. Selektionsscores mit Sample-ID, Partei, Modell-ID und benannten Klassen speichern. **Prüfung:** Jede Selektions-ID hat je Partei genau einen vollständigen Wahrscheinlichkeitsvektor. Der Fit jedes Modells lässt sich auf seinen eigenen Merkmalsblock zurückführen.
- [ ] **12 · Auswahl, Mittelung und Gewichtung implementieren.** Zuerst die beste Partei nach Selektions-Macro-F1 auswählen, anschließend Gleichgewichtung, dann die Optimierung der Gewichte ergänzen. Dieselben Scoretabellen aus Schritt 11 verwenden. Gewinner bzw. Gewichte zusammen mit den Modell-IDs speichern. **Prüfung:** Mit den vorgegebenen Scores und Gewichten aus Abschnitt 3 ergeben sich 0,30, 0,55 und 0,425 für „bösartig“. Den Gewichtsoptimierer zusätzlich auf einem künstlichen Selektionssatz prüfen. Seine Gewichte müssen zulässig sein und sein Log-Loss darf den einer zulässigen Gleichgewichtung nur innerhalb der numerischen Toleranz überschreiten.
- [ ] **13 · Fusionsmodelle für neue Fälle laden.** Zu jedem Fusionsarm das Bündel laden und neue, ausgerichtete Rohdaten über die gespeicherten Transformationen und Teilmodelle bis zur Klassenentscheidung führen. **Prüfung:** Alle drei Arme referenzieren dieselben trainierten Teilmodelle. Bei „beste Partei“ genügt zur Inferenz der Gewinnerblock. Eine absichtlich geänderte Klassenspaltenreihenfolge wird korrekt zugeordnet oder ausdrücklich zurückgewiesen. Die optionale Modellreduktion erhält erst bei Aktivierung einen eigenen Arm.

### Etappe 4 · Erster Vergleich mit gemeinsam trainierter vertikaler LR

- [ ] **14 · Backend und zentrale Paarung prüfen.** Für die konkrete SSHE-LR-Version einen kleinen Zweiparteienlauf mit dokumentierten Rollen versuchen. Verlust, Regularisierung, Intercept, Sigmoid-Auswertung, unterstützte Parameter, Installation und Modellpersistenz mit der Referenz aus Schritt 09 abgleichen. **Ergebnis:** Ein ausführbarer Backend-Eintrag mit Beleg oder ein begründeter offener Eintrag. Bei fehlendem Backend die folgenden Funktionsprüfungen mit einer gesondert gekennzeichneten Klartextrechnung ausführen. Der geschützte Vergleich bleibt als fehlend sichtbar.
- [ ] **15 · Gemeinsame Rechnung am Beispiel prüfen.** Das LR-Beispiel aus Abschnitt 4.1 der Teil-3-Unterlage mit gleicher Beobachtung, Startgewichten und Lernrate zentral und auf zwei Featureblöcken rechnen. Erst lokale Scorebeiträge addieren, dann Wahrscheinlichkeit, Fehlerterm und Gewichtsänderung vergleichen. Den Adapter anschließend an Fit, Vorhersage und Persistenz anbinden. **Prüfung:** Zwischenwerte der Kontrollrechnung und Endvorhersage stimmen im vorab festgelegten Toleranzbereich überein. Beim geschützten Backend nur vom Protokoll freigegebene Ausgaben vergleichen. Messwerte als Transportbytes, simulierte Nutzdaten oder nicht verfügbar ausweisen.
- [ ] **16 · Transfer und eigene Suche verdrahten.** Die zentrale Gewinnerkonfiguration aus Schritt 10 für denselben Split laden und auf dem vertikalen Paar ausführen. Anschließend die vertikale Suche mit dem vereinbarten Budget einschließlich Transferkandidat ausführen. Beide Varianten getrennt speichern. **Prüfung:** Aus den Artefakten sind die Herkunft der Transferparameter, dieselben inneren Folds, die Zahl ausgewerteter Kandidaten und die unveränderten Protokollparameter ersichtlich.

### Etappe 5 · Unterbrechbarer Tower-Pilot und Auswertung

- [ ] **17 · Einzelstart und Wiederanlauf prüfen.** `run` für eine einzelne Lauf-ID implementieren. Referenzierte Eingaben laden oder reproduzierbar erzeugen. Pflichtdateien und Prüfsummen vor dem Abschluss kontrollieren. **Prüfung:** Einen künstlichen Lauf während des Schreibens abbrechen. `--resume` erzeugt einen neuen Versuch mit vollständigem Modellbündel. Ein weiterer Aufruf erkennt den vollständigen Lauf und überspringt ihn.
- [ ] **18 · Aufteilen und Einsammeln erproben.** Ein Testmanifest in zwei Shards teilen und in getrennten Ausgabeverzeichnissen abarbeiten. Mit `collect` die Ergebnisse gegen die erwarteten IDs prüfen. Einen Lauf doppelt liefern, einen auslassen und bei einer Kopie ein Artefakt beschädigen. **Prüfung:** Das Duplikat zählt einmal, die fehlende ID wird benannt und die beschädigte Kopie ist erkennbar. Nach Nachlieferung stimmt die Menge gültiger IDs mit dem Manifest überein.
- [ ] **19 · Pilot einfrieren und ausführen.** Auf den vorgesehenen Towern Datenhash, Umgebung, Threadzahl und verfügbaren Speicher erfassen. Profil, Bewertungsregeln und Manifest fixieren. Alle aktivierten Arme für die fünf Seeds abarbeiten. Je abgeschlossenem Modell die Testvorhersagen erzeugen und erst in der Auswertung über die Sample-ID mit den Testlabels verbinden. **Prüfung:** Zu jeder geplanten Kombination liegt ein überprüftes Bündel oder ein begründeter Status vor. Jeder ausgewertete Vergleich nutzt identische Test-IDs auf beiden Seiten.
- [ ] **20 · Pilotbericht nachrechnen.** Aus den gespeicherten Einzelvorhersagen Macro-F1, Accuracy und Klassenmetriken neu berechnen. Je Seed die Differenz zur passenden Referenz bilden, danach vollständige Paare zusammenfassen. Kosten nach Phase und Hardware ausweisen. **Prüfung:** Eine Tabellenzeile lässt sich vom Bericht über Lauf-ID, Split und Modell bis zu einer einzelnen Prognose zurückverfolgen. Fehlende Paare und technische Wiederholungsversuche sind im Nenner korrekt berücksichtigt.

### Etappe 6 · Kontrolliert auf die Hauptstudie erweitern

- [ ] **21 · Umfang aus Pilotwerten ableiten.** Mit Teil 1 die nächsten Datensätze und mit Teil 2 die reduzierte Methodenliste auswählen. Anhand gemessener Fit-, Such- und Inferenzzeiten sowie Modellgrößen Laufzeit und Speicherbedarf schätzen. **Ergebnis:** Ein versioniertes Hauptstudienprofil mit aktivierten Kombinationen, fünf oder mehr expliziten Wiederholungen gemäß vereinbartem Budget und Begründungen für zurückgestellte Kombinationen.
- [ ] **22 · Jeweils eine Erweiterung abnehmen.** Einen neuen Datensatz über Schritte 05–07 prüfen, eine neue Partitionsstrategie über Schritt 07, eine neue Modellfamilie über Schritte 09–16 mit ihrem Beispiel und ihrer Paarung aus Abschnitt 3. Für weitere Trainingsprotokolle derselben Familie die bestehende zentrale Referenz auf Passung prüfen. **Prüfung:** Pro Erweiterung besteht zuerst ein kleiner vollständiger Lauf einschließlich Modell-Replay. Für kNN Fit/Index und Anfragezeit separat ausweisen, für Naive Bayes den tatsächlich ausgeschöpften Suchraum dokumentieren.
- [ ] **23 · Hauptstudie ausführen und abschließen.** Aus dem freigegebenen Profil das Manifest erzeugen, Aufträge verteilen und nach Schritten 17–20 einsammeln. Bei späteren Änderungen ein neues Profil und Manifest anlegen und die betreffenden Vergleiche kennzeichnen. **Abschluss:** Der Bericht weist pro Forschungsfrage die Zahl vollständiger Paare, Qualitätsdifferenzen, Kosten und Grenzen der Vergleichbarkeit aus. Er verweist auf die ausführbare Umgebung, die Laufmanifeste und die gespeicherten Modellbündel.

## Quellen und Belegstand

- Projektunterlagen, am 28.11.2026 eingesehen: `Unterlagen/VFL_Kaggle_Datensaetze.csv` (Katalog), `Unterlagen/selection_of_methodes.md` (Versuchsfaktoren), `Unterlagen/Teil_3_Vertikales_Modelltraining.docx` und die Arbeitsfassung im übergeordneten Ordner (Verfahrenspaarungen und Rechenbeispiele). Forschungsidee aus `Notizen.docx`. Die dort dokumentierten Literatur- und Codestände gelten für die jeweiligen Kandidaten; eine Backend-Freigabe erfolgt in Schritt 4 bzw. 6.
- Offizielle scikit-learn-Dokumentation am 28.11.2026 eingesehen, Dokumentation geprüft, kein Quellcode- oder Laufzeittest: [Trennung von Fit- und Testdaten](https://scikit-learn.org/stable/common_pitfalls.html), [gewichtetes Soft Voting](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.VotingClassifier.html), [Modellpersistenz](https://scikit-learn.org/stable/model_persistence.html). Die Projektadapter müssen jeder Partei ihren eigenen Merkmalsblock zuordnen.

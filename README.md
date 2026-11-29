# Project V

Project V untersucht, wie sich vertikale Featurepartitionierung auf Modellqualität, Hyperparameter und Rechenaufwand auswirkt. Das Entwicklungsbeispiel trainiert eine zentrale logistische Regression und lokale Vergleichsmodelle für zwei Parteien auf denselben 80 künstlichen Beobachtungen.

**[Entwicklungsbeispiel ausführen](examples/development/README.md)** · **[Implementierungsplan und Abnahmestand](docs/IMPLEMENTIERUNGSPLAN.md)**

## Datensatz und Training auswählen

Die Befehle laufen im Projektverzeichnis. `catalog` zeigt die verfügbaren Datenverträge und Trainingsarme. `--dry-run` zeigt die aufgelösten Einstellungen und Lauf-IDs vor dem Start.

```powershell
python -m project_v catalog
python -m project_v train --dataset breast-cancer-wisconsin
python -m project_v train --dataset breast-cancer-wisconsin --family random_forest
python -m project_v train --dataset telco-customer-churn --arm central --arm vertical_hpo --partition-unit encoded_column --partition-unit raw_feature_group --C 0.1 1 --dry-run
```

Ohne `--dry-run` speichert `train` das Manifest unter dem gewählten Ausgabeordner und führt die Aufträge aus. `--resume` verwendet verifizierte Versuche desselben Manifests erneut. Daten kommen standardmäßig aus `Data/`. Über `--data-root` lässt sich für die Katalogauswahl ein anderes gemeinsames Datenverzeichnis angeben. Mit `--profile` liest derselbe Befehl ein gespeichertes Profil. In diesem Modus bezeichnet `--data-root` den direkten Ordner der CSV-Datei.

```powershell
python -m project_v train --profile profiles/pilot.toml --data-root Data/BreastCancerWisconsin --resume
```

Die Vorverarbeitung kann im Datenvertrag unter `[dataset.preprocessing]` definiert werden. Geeignete Katalogvorgaben lassen sich bei der Auswahl mit `--numeric-imputation`, `--categorical-imputation`, `--scaling` und `--encoding` ändern. Ordinalkodierung setzt für jede kategorische Spalte eine gespeicherte Reihenfolge voraus. Die Voreinstellungen werden je innerem Fold und im finalen Fit neu aus den jeweiligen Fitdaten gelernt. Bei einem Replay mit Rohdaten benötigt jede Partei die Rohmerkmale, aus denen ihre Ausgabespalten abgeleitet werden. Bei `encoded_column` können mehrere lokale Projektionen vom selben Rohmerkmal abhängen. Die Eigentümerschaft im Partitionsmanifest bezieht sich in diesem Fall auf die erzeugten Spalten.

Für partitionierte Läufe wählt `--strategy` das Verfahren und `--information-distribution` das Ziel. `SEMANTIC` benötigt Metadaten wie die Merkmalsgruppen im Telco-Vertrag. `--target-weights 0.7 0.3` setzt für zwei Parteien explizite Zielgewichte.

```powershell
python -m project_v train --dataset telco-customer-churn --arm vertical_plaintext --strategy SEMANTIC
python -m project_v train --dataset telco-customer-churn --arm vertical_hpo --strategy HYBRID_OPTIMIZATION --information-distribution CONCENTRATED --C 0.1 1
```

Die zentralen Familien neben der logistischen Regression nehmen feste Parameter aus `[trainer.parameters]` im gespeicherten Profil an. Für XGBoost wird die optionale Abhängigkeit `project-v[xgboost]` benötigt. Die vom Katalog ausgegebenen Arme geben den implementierten Trainingsumfang der jeweiligen Familie an.

Für XGBoost, lineare SVM, Random Forest, neuronale Netze, Gaussian Naive Bayes und kNN startet `party_local` lokale Fits mit festen Modellparametern und speichert die drei Regeln in `fusion.json`. `label_holder_local` liefert die Referenz des Labelhalters.

```powershell
python -m project_v train --dataset breast-cancer-wisconsin --family xgboost --arm central --arm label_holder_local --arm party_local
```

Mit `--search` sucht jede gewählte Trainingsvariante auf denselben inneren Folds und mit derselben Kandidatenliste nach ihren eigenen Parametern.

```powershell
python -m project_v train --dataset breast-cancer-wisconsin --family xgboost --arm central --arm label_holder_local --arm party_local --search
```

Ein gespeichertes Profil kann eine eigene geordnete Kandidatenliste vorgeben. Jeder Eintrag überschreibt die betreffenden Werte aus `[trainer.parameters]` und den Modellvorgaben.

```toml
[trainer]
family = "xgboost"
arms = ["central", "label_holder_local", "party_local"]
parameters = { n_estimators = 100 }
candidates = [{ max_depth = 3 }, { max_depth = 6 }, { max_depth = 9 }]
```

`candidates.json` dokumentiert die Fold-Ergebnisse. `winner.json` enthält die Parameter des anschließenden Fits. Bei `party_local` zählt der mittlere Macro-F1 der Parteien pro Fold. Nach diesem Fit werden die drei Fusionsregeln auf separaten Selektionsdaten bestimmt.

## Versuche mit mehreren Partitionen planen

Ein gespeichertes Profil kann anstelle von `[partition]` eine `[partition_matrix]` enthalten. Pro Profil legst du einen Datenvertrag und eine Modellfamilie fest. Die Matrix kombiniert ihre Achsen mit den Seeds und den gewählten Trainingsarmen. Pro Seed wird die zentrale Referenz einmal geplant.

```toml
[partition_matrix]
party_counts = [2, 3, 5]
strategies = ["RANDOM", "CORRELATION_GROUPING"]
information_distributions = ["UNCONTROLLED", "BALANCED"]
partition_units = ["encoded_column", "raw_feature_group"]
label_holder = 0
```

`plan` schreibt Ausschlussgründe unter `excluded_partitions` ins Manifest. `train --profile … --dry-run` zeigt sie direkt an. Du kannst mit `list` nach Strategie, Parteienzahl und Informationsziel filtern.

```powershell
python -m project_v plan --profile profiles/study.toml --out outputs/study.json
python -m project_v list --manifest outputs/study.json --strategy CORRELATION_GROUPING --parties 3
```

Läufe mit denselben Ausgabewurzeln können berechnete Fitstatistiken über Prozesse hinweg wiederverwenden. Die Wiederverwendung setzt denselben Datenvertrag, dieselbe Code- und Softwareumgebung, geordnete Fit-IDs, Spalten und Statistikparameter einschließlich Seed voraus. Ein Cache-Treffer wird in den Partitionsmetriken protokolliert.

`collect` fasst verschiedene Partitionskonfigurationen mit derselben tatsächlichen Zuordnung unter `equivalent_partitions` zusammen. Eine Gruppe enthält die zugehörigen Lauf-IDs und einen Repräsentanten für die Partitionsauswertung. Die Zuordnung der Spalten zu Parteien, der Labelhalter, die Datensplits und bei der Suche auch die inneren Fold-Zuordnungen müssen übereinstimmen. Ergebnisse und Kosten bleiben pro Lauf nachvollziehbar.

Bei lokalen Modellen kann die Hyperparametersuche erfolgreiche Kandidatenbewertungen aus demselben Ausgabeordner wiederverwenden. Die Wiederverwendung verlangt denselben Datenvertrag, dieselbe Code- und Softwareumgebung, dieselben geordneten Fit- und Validierungszeilen, dieselben vorbereiteten Spalten und dieselbe Modellkonfiguration einschließlich Seed. `candidates.json` kennzeichnet wiederverwendete Bewertungen. Die finalen lokalen Modelle werden über den vorhandenen Modellcache wiederverwendet. Der Benchmarkbericht zählt neue und wiederverwendete Kandidatenbewertungen getrennt. Für eine Messung mit leerem Cache verwende einen neuen Ausgabeordner.

`partition.json` enthält für die finale Partitionierung die residenten Bytes des Prozesses zu Beginn und die höchste gemessene Belegung während der Phase. `partition_memory_bytes` gibt deren Differenz an. Die Stichproben erfolgen etwa alle 10 ms sowie am Anfang und Ende. Sehr kurze Speicherpeaks können zwischen Stichproben liegen. Die Messung beginnt nach dem Vorverarbeitungsfit und erfasst die Zuordnung samt Diagnostik.

## SecureBoost mit FATE

Der Arm `secureboost` verwendet FATE Hetero SecureBoost im Standalone-Modus für binäre Klassifikation mit zwei Parteien und festen Modellparametern. Er benötigt `pyfate==2.2.0`. Wenn FATE in einer separaten lokalen Python-Umgebung installiert ist, setze `PROJECT_V_FATE_PYTHON` auf den absoluten Pfad ihres Python-Interpreters. Ein Probelauf mit `--dry-run` zeigt die Konfiguration auch ohne FATE.

```powershell
python -m project_v train --dataset breast-cancer-wisconsin --family xgboost --arm central --arm secureboost --n-estimators 3 --max-depth 3
```

Beide Arme verwenden denselben Datensplit. FATE erhält die bereits ausgerichteten und vorverarbeiteten Merkmalsblöcke. Der Labelhalter übernimmt die Gastrolle und bekommt als einziger Worker die Trainingslabels. Der Benchmark startet die Worker auf demselben Rechner. Der übergeordnete Prozess hat Zugriff auf beide Blöcke und das gespeicherte Modellbündel enthält beide Rollenmodelle. Zeiten des FATE-Aufrufs werden im jeweiligen Fit- und Inferenzereignis gemessen. Kommunikationsbytes sind noch offen. XGBoost und FATE verwenden unterschiedliche Voreinstellungen für Baumdetails. Der Vergleich hält die explizit gesetzte Baumzahl, Tiefe und Lernrate gleich.

Die Schnittstelle ist gegen die [FATE-Dokumentation](https://fate.readthedocs.io/en/latest/2.0/fate/ml/hetero_secureboost_tutorial/) implementiert. Die lokale Abnahme prüft bisher Planung, Modellpersistenz, Dateischnittstelle und Fehlerverhalten mit einem Testdouble. Der erste Lauf mit dem tatsächlichen FATE-Backend steht aus.

## Benchmarkbericht erstellen

`benchmark-report` verifiziert die Läufe eines Manifests und vergleicht die Testqualität mit der passenden zentralen Referenz. Für die drei Fusionsregeln lädt der Bericht die gespeicherten Modelle und wertet sie mit `--data-root` auf dem Testsplit aus. Der Datenpfad bezeichnet den direkten Ordner der CSV-Datei. Für Arme mit gespeicherten Testvorhersagen reicht das Laufverzeichnis. Ohne Datenpfad bleibt die Testqualität der Fusionsregeln als ausstehend gekennzeichnet.

```powershell
python -m project_v benchmark-report --manifest outputs/study.json --inputs outputs/study --out outputs/study/summary --data-root Data/BreastCancerWisconsin
```

Die Ausgabe enthält `Benchmarkbericht.md`, `benchmark_report.json` und `collection.json`. Differenzen werden pro Seed und über vollständige Paare hinweg berichtet. `report` bleibt der Befehl für den ursprünglichen LR-Pilotbericht. Fit und Inferenzzeiten stammen aus den Laufartefakten. Die Testinferenz einer Fusion wird auf dem Rechner gemessen, der den Bericht erstellt.

| Bereich | Inhalt |
|---|---|
| [examples/development/](examples/development/) | Anleitung, lauffähiges TOML-Profil und zugehörige CSV |
| [src/project_v/](src/project_v/) | CLI, Laufplanung, Datenzugriff, Training und Auswertung |
| [tests/](tests/) | Automatisierte Prüfungen für Datenvertrag, Splits, CLI und Modell-Replay |
| [docs/unterlagen/](docs/unterlagen/) | Datensatzkatalog, Partitionsverfahren und Beschreibung des vertikalen Modelltrainings |
| `outputs/` | Lokal erzeugte Manifeste, Splits, Modelle und Ergebnisse |

Für Änderungen am Ablauf ist [runner.py](src/project_v/runner.py) der Einstieg. Dort lässt sich ein Lauf vom Laden der Daten bis zum Speichern der Ergebnisse verfolgen. Der [Modelladapter](src/project_v/trainers/sklearn.py) enthält die scikit-learn-Pipeline für das Training und die Vorhersage.

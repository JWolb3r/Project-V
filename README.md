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

| Bereich | Inhalt |
|---|---|
| [examples/development/](examples/development/) | Anleitung, lauffähiges TOML-Profil und zugehörige CSV |
| [src/project_v/](src/project_v/) | CLI, Laufplanung, Datenzugriff, Training und Auswertung |
| [tests/](tests/) | Automatisierte Prüfungen für Datenvertrag, Splits, CLI und Modell-Replay |
| [docs/unterlagen/](docs/unterlagen/) | Datensatzkatalog, Partitionsverfahren und Beschreibung des vertikalen Modelltrainings |
| `outputs/` | Lokal erzeugte Manifeste, Splits, Modelle und Ergebnisse |

Für Änderungen am Ablauf ist [runner.py](src/project_v/runner.py) der Einstieg. Dort lässt sich ein Lauf vom Laden der Daten bis zum Speichern der Ergebnisse verfolgen. Der [Modelladapter](src/project_v/trainers/sklearn.py) enthält die scikit-learn-Pipeline für das Training und die Vorhersage.

# Versuchsplan: 210 Pipelines auf 11 Datensätzen

Die Studie definiert **210 Pipeline-Vorlagen als TOML-Dateien** in
[`templates/`](templates/). Jede Vorlage wird mit jedem der 11 Datenverträge aus
[`profiles/datasets/`](../datasets/) kombiniert: **210 × 11 = 2.310 konkrete
Konfigurationen**. Eine Konfiguration ist ein Datensatz mit einer Pipeline,
keine einzelne Wiederholung oder ein einzelner Modellfit.

Die Vorlagen enthalten die datensatzunabhängigen Projektfelder; sie sind für sich
allein noch keine vollständigen `project_v`-Profile. `study.py materialize`
ergänzt den gewählten `[dataset]`- und `[split]`-Vertrag und erzeugt daraus
vollständige TOML-Profile, die `python -m project_v train --profile` versteht.
Der Datenvertrag bleibt die Quelle für Datenversion, Hash, Merkmale, Klassen,
Vorverarbeitung und Split. Die separaten Wisconsin-Pilotprofile neben diesem
Dokument gehören nicht zu den 210 Studienvorlagen.

## Aufbau der 210 Vorlagen

| Faktor | Werte | Zweck |
|---|---|---|
| Modellfamilie | `logistic`, `naive_bayes`, `random_forest`, `linear_svm`, `xgboost`, `neural_network`, `knn` | Sieben unterschiedliche Modellfamilien vergleichen. |
| Parteienzahl | 2, 3, 5 | Auswirkungen zunehmender Verteilung der Merkmale untersuchen. |
| Partitionierung | `RANDOM`, `CORRELATION_GROUPING`, `CORRELATION_DISPERSION`, `FEATURE_IMPORTANCE_BALANCING`, `FEATURE_IMPORTANCE_CONCENTRATION` | Zufällige Zuordnung, korrelierte Merkmale zusammen oder getrennt und zwei Informationsszenarien vergleichen. |
| Zuordnungseinheit | `encoded_column`, `raw_feature_group` | Einzelne transformierte Spalten gegenüber zusammengehaltenen Rohmerkmalgruppen vergleichen. |

Das vollständige Raster ergibt **7 × 3 × 5 × 2 = 210** Vorlagen. Jede hat drei
Seeds (42, 123, 456), Labelhalter 0 und die Arme `central`,
`label_holder_local` und `party_local`. Die Modellparameter sind festgelegt:
logistische Regression mit `C=1`, `max_iter=500`; Naive Bayes mit
`var_smoothing=1e-9`; Random Forest mit 100 Bäumen und maximaler Tiefe 12;
lineare SVM mit `C=1`, `max_iter=2000`; XGBoost mit 100 Bäumen, Tiefe 6 und
Lernrate 0,1; neuronales Netz mit fünf versteckten ReLU-Schichten
(32 → 16 → 8 → 4 → 2), `max_iter=500`,
`alpha=0.0001`; kNN mit fünf Nachbarn und `p=2`.
Damit entstehen **6.930 Konfiguration-Seed-Kombinationen** und wesentlich mehr
einzelne Modellfits. Ein vollständiger Lauf kann je nach Datensatz und Rechner
sehr viel Zeit und Arbeitsspeicher benötigen.

Die Varianten mit Balancing verwenden `BALANCED`, die mit Concentration
`CONCENTRATED`; alle anderen verwenden `UNCONTROLLED`. Das sind angestrebte,
nicht garantierte Informationsverteilungen. Balancing und Concentration
unterscheiden zugleich Strategie und Ziel: Ihr Vergleich
misst das Gesamtszenario, nicht den isolierten Effekt nur einer Einstellung.
Bei numerischen Datensätzen können die beiden Zuordnungseinheiten dieselben
Eigentümer erzeugen. Das als identische Partition ausweisen.

Bei festem `C` plant die logistische Regression einzelne lokale Fits; die übrigen
Familien planen einen gemeinsamen `party_local`-Lauf mit lokalen
Modellen und Fusionsregeln. Für den familienübergreifenden Vergleich zunächst
die zentralen und Labelhaltermodelle vergleichen; Fusionsregeln separat
berichten. Für lokale Modelle werden ausgerichtete Trainingslabels verwendet.
Die Studie misst somit die Auswirkungen von Featurepartitionierung und stellt
keinen Nachweis kryptografisch geschützten vertikalen Trainings dar.

## Zuordnung zu drei Personen

Die Zuordnung ist für jeden Datensatz identisch und steht auch in der
maschinenlesbaren Liste. Jede Person bearbeitet **70 Vorlagen pro Datensatz**,
also **770 Konfigurationen insgesamt**. Die ID-Folge verteilt alle sieben
Modellfamilien auf jede Person; der tatsächliche Rechenaufwand kann dennoch
unterschiedlich sein.

| Person | Pipeline-IDs pro Datensatz | Zuständigkeit |
|---|---|---|
| 1 | `p001`, `p004`, …, `p208` | Eigene Läufe; Datenverträge und zentrale Referenzen koordinieren. |
| 2 | `p002`, `p005`, …, `p209` | Eigene Läufe; Partitionsdiagnosen und Kosten koordinieren. |
| 3 | `p003`, `p006`, …, `p210` | Eigene Läufe; gepaarte Vergleiche und Zusammenführung koordinieren. |

Die 11 Aufgaben sind Bank Marketing, Breast Cancer Wisconsin, Credit Card Fraud,
Diabetes 130-US Hospitals, Forest Cover Type, Home Credit Default Risk,
Otto Group, Scania APS Failure, Telco Customer Churn und UNSW-NB15 mit zwei
getrennten Zieldefinitionen (binär und mehrklassig). Diabetes nutzt den
gruppierten, Credit Card Fraud den chronologischen Split. Scania und die beiden
UNSW-Aufgaben nutzen die offiziellen Testsplits. Die übrigen Datenverträge
verwenden den stratifizierten Standardsplit.

## Profile erzeugen und ausführen

Voraussetzungen sind Python 3.11+, die installierte Projektumgebung und die
Datendateien gemäß Katalog. Die Liste enthält je Konfiguration Dataset,
Pipeline-ID, verantwortliche Person und alle variierenden Faktoren:

```bash
python profiles/pipelines/study.py list
python profiles/pipelines/study.py list --person 1
python profiles/pipelines/study.py list --dataset breast-cancer-wisconsin
python profiles/pipelines/study.py validate
```

`validate` kombiniert alle ausgewählten Vorlagen mit ihren Datenverträgen und
prüft sie mit dem Projekt-Parser, ohne Daten einzulesen oder Modelle zu fitten.
Einzelne oder alle 2.310 vollständigen Profile materialisieren:

```bash
python profiles/pipelines/study.py materialize --dataset breast-cancer-wisconsin --pipeline p001
python profiles/pipelines/study.py materialize --all
```

Die vollständigen TOMLs liegen danach unter
`outputs/study990/profiles/<datensatz>/<pipeline>.toml`. Der Verzeichnisname
bleibt aus Kompatibilitätsgründen erhalten. Existierende Profile
mit abweichendem Inhalt werden nicht überschrieben; bei geänderten Vorlagen oder
Datenverträgen ein neues `--output`-Verzeichnis wählen. Die Experimentausgaben
unter `outputs/` werden einschließlich materialisierter Profile,
Trainingsartefakte, Modelle, Caches und Batch-Ergebnisse versioniert.
Die Rohdatensätze unter `Data/` bleiben ignoriert. Artefakte vor dem Commit auf
Größe und sensible Inhalte prüfen; insbesondere Modelle und Caches können bei
größeren Studien erheblich wachsen.
Git verändert unter `outputs/` keine Zeilenenden, damit die gespeicherten
Artefakte und ihre Prüfsummen bytegenau erhalten bleiben.

Eine Konfiguration ausführen; `run` erzeugt ihr vollständiges Profil bei Bedarf:

```bash
python profiles/pipelines/study.py command --dataset breast-cancer-wisconsin --pipeline p001
python profiles/pipelines/study.py run --dataset breast-cancer-wisconsin --pipeline p001 --dry-run
python profiles/pipelines/study.py run --dataset breast-cancer-wisconsin --pipeline p001
```

`--data-root` bezeichnet das gemeinsame Verzeichnis der datensatzspezifischen
Unterordner, standardmäßig `Data/`; `--output` bezeichnet das gemeinsame
Ausgabeverzeichnis, standardmäßig `outputs/study990/`. Auch ein `--dry-run`
benötigt die Datendatei. Ergebnisse und Manifest liegen getrennt unter
`outputs/study990/runs/<datensatz>/<pipeline>/`. `--resume` verwendet
verifizierte vorhandene Läufe wieder.

## Paralleler Batch-Lauf

`run --all` startet alle durch Dataset, Person und/oder den inklusiven
Pipeline-Nummernbereich ausgewählten Konfigurationen. Beispiel:

```powershell
python profiles/pipelines/study.py list --from 1 --to 70
python profiles/pipelines/study.py run --from 1 --to 70 --all --workers 4
python profiles/pipelines/study.py run --person 1 --all --workers 4
python profiles/pipelines/study.py run --dataset breast-cancer-wisconsin --from 1 --to 4 --all --workers 2
```

Der Nummernbereich 1–70 ist **nicht** identisch mit der dokumentierten
Person-1-Zuteilung. Filter werden kombiniert. Ohne weitere Filter umfasst
`run --all` alle 2.310 Konfigurationen. Im Batch-Modus gibt `--dry-run`
nur geplante Befehle aus (keine Materialisierung, Datenprüfung oder Fits).
`validate` prüft weiterhin die zusammengesetzten Profile.
Für die sieben Modellfamilien wird auch die optionale XGBoost-Abhängigkeit
benötigt: `python -m pip install -e ".[xgboost]"`.

Jeder Worker überwacht einen separaten Python-Prozess, der eine komplette
Konfiguration inklusive aller Seeds und Arme sequenziell trainiert. Danach
erzeugt er mit dem bestehenden `benchmark-report` einen verifizierten Bericht
einschließlich der Testauswertung der Fusionsregeln. Die Anzahl gleichzeitig
aktiver Kindprozesse ist auf `--workers` begrenzt; BLAS-/OpenMP-Threadvariablen
werden für die Kinder auf 1 gesetzt. Standard ist ein Worker. Keine
verschachtelten Prozesspools, keine Änderung der Modelle, Seeds, Splits oder
Suchräume. RAM- und Datenträgerbedarf können mit der Workerzahl steigen;
zunächst 2–4 Worker anhand der tatsächlichen Last testen. Batch-Laufzeiten
enthalten auch Berichterstellung und sind keine isolierten Fit-Zeiten.

Ergebnisse verbleiben in den bisherigen, nach Datensatz und Pipeline
getrennten Ausgabeverzeichnissen. `--resume` wird automatisch gesetzt; nur
die vorhandene verifizierte Resume-Logik entscheidet über Wiederverwendung.
Neue Batch-Berichte liegen unter `outputs/study990/batches/<batch-id>/`:
`status.csv` (eine Zeile pro bearbeiteter Konfiguration), `summary.csv`
(Mittelwert und Stichprobenstandardabweichung von Macro-F1 und Accuracy
je Datensatz, Pipeline, Arm, Party und Fusionsregel), `logs/` und `reports/`.
Diese Batch-Dateien einschließlich der Logs werden von Git erfasst. Temporäre
`*.tmp`-Dateien nur nach Abschluss des Laufs und bei Bedarf übernehmen.
Die Exporte können ohne lokale Modellartefakte gelesen werden, enthalten aber
auch absolute Pfade und Hostnamen des Messrechners.
Fehlende Seeds einer Regel werden über `completed_seeds`, `expected_seeds`
und `complete` gekennzeichnet. Die Auswahl der Fusionsregel bleibt Sache
des bestehenden Verfahrens; verschiedene Regeln werden nicht gemittelt.
Der Elternprozess aktualisiert die beiden CSVs nach jeder Konfiguration.
Fehlgeschlagene Konfigurationen werden protokolliert, weitere laufen weiter;
der Batch liefert bei mindestens einem Fehler Exitcode 1. Erneuter Aufruf
mit gleichem Ausgabeordner nutzt vorhandene verifizierte Trainingsversuche.
Nicht mehrere Batch-Instanzen mit überlappender Auswahl und demselben
Ausgabeverzeichnis gleichzeitig ausführen.

Der Batch teilt kein neu gefittetes Preprocessing zwischen Konfigurationen.
Fit-only-Imputation, Skalierung und Encoding sowie bestehende Caches bleiben
unverändert. Auch zentrale Referenzen in getrennten Pipeline-Ordnern können
erneut trainiert werden. Ein konfigurationsübergreifender Cache wäre ein
separater Schritt und muss an identischen Trainingssplit, Datenvertrag und
Preprocessing-Einstellungen gebunden sein; niemals auf dem gesamten
Datensatz fitten.

## Auswirkungen auswerten

Pro Datensatz, Seed und Modellfamilie nur einen Faktor gleichzeitig ändern:
Parteienzahlen, Gruppierung gegen Dispersion und `encoded_column` gegen
`raw_feature_group`. Balancing und Concentration als Gesamtszenarien vergleichen.
Für den Modellvergleich Partitionseinstellungen und Test-IDs gleich halten.
Übergreifend sind die Testmengen verschiedener Datensätze nicht gepaart.

Für jeden Lauf das ausgegebene Manifest an `benchmark-report` übergeben; dort
bezeichnet `--data-root` den **direkten CSV-Ordner**. Pro Konfiguration
Macro-F1, Accuracy, Recall je Klasse, Konfusionsmatrix, Fit-, Partitions- und
Inferenzkosten sowie erreichte Informationsverteilung auswerten. Zur zentralen
Referenz erstellt der Benchmarkbericht gepaarte Differenzen; Vergleiche
zwischen verschiedenen Pipeline-IDs müssen anhand der Artefakte pro Seed
zusammengeführt werden. Anzahl vollständiger Paare und gescheiterte Läufe mit
Grund angeben. Offizielle Tests und überlappende Testsplits über Seeds sind
keine unabhängigen Stichproben. Testdaten nur für die Endauswertung verwenden.

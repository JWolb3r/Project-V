# preprocessing_benchmark.py – experimentelle Partitionssuche

[Python-Code](../../src/project_v/preprocessing_benchmark.py) · [Tests](test_preprocessing_benchmark.README.md)

## Ziel

Prototyp zur Optimierung lokaler ANOVA und PCA, bewertet durch einen klassischen Random Forest. Unabhängig vom bestehenden Runner. Zentraler Zugriff auf numerische Daten und Fitlabels ist absichtlich erlaubt; kein geschütztes VFL. Nur endliche numerische Daten, feste ganzzahlige Gesamtbudgets, zunächst gleich große (bzw. um eins unterschiedliche) Featuregruppen. Keine Änderung der Dataset-TOMLs.

## Ablauf und Begründung

1. run_benchmark erstellt einen stratifizierten 75/25-Train/Test-Split und innere stratifizierte CV-Folds. Kandidatenauswahl ausschließlich nach mittlerem Macro-F1 der inneren CV; Gewinner wird mit zwei Baselines auf dem vollständigen äußeren Training neu gefittet und erst dann auf Testdaten bewertet.
2. random_partition permutiert Features und teilt sie möglichst gleichmäßig auf. canonical sortiert Spalten und Gruppen zur Deduplikation gleichwertiger Rollen. swap_partition tauscht zwei Merkmale verschiedener Gruppen bei unveränderten Gruppengrößen. Greedy schlägt zu 80 % einen Tausch am bisherigen Gewinner vor, sonst einen zufälligen Kandidaten. Strikte Verbesserung gewinnt, erster Kandidat bei Gleichstand. Höchstens 50 Vorschlagsversuche pro gewünschtem Kandidaten; tatsächliche Zahl wird berichtet.
3. FoldCache lernt StandardScaler auf Fitdaten; F-Werte werden nur mit Fitlabels berechnet. Cache-Instanzen sind strikt fold-lokal. reduce verwendet allocate_budget und dieselbe Tie-Regel wie VerticalReduction, dann lokale Full-SVD-PCA. PCA-Cache speichert train/validation-Projektionen, Schlüssel = geordnete ausgewählte Spalten und Komponentenanzahl; kein Neufit bei Cachetreffer. LRU verdrängt alte Einträge. Cachebudget wird auf Folds verteilt, begrenzt ausschließlich gespeicherte Projektionsarrays, nicht Gesamt-RAM, Basisarrays oder temporäre Kopien.
4. evaluate trainiert einen RF mit festem Seed, Baumzahl und n_jobs=1. threadpool_limits begrenzt numerische Threads. Fit/Transform gemeinsam, RF-Fit und Evaluation werden getrennt gemessen. Keine parallele Kandidatensuche. Die optionale Zeitgrenze ist weich (Prüfung zwischen Kandidaten), umfasst nicht finale Fits, Datenladen oder Split-Erstellung. Mindestens ein Kandidat wird geprüft.
5. JSON enthält Kandidaten, Folds, Gewinner, Cachezähler, Suchzeit und Testmetriken. Gruppen enthalten nullbasierte Spaltenpositionen. Für Vergleich ohne Cache wird dieselbe Berechnung ohne Wiederverwendung ausgeführt.

## Ausführung

Im installierten Projekt:

```powershell
python -m project_v.preprocessing_benchmark --dataset synthetic --output synthetic.json
python -m project_v.preprocessing_benchmark --dataset wisconsin --candidates 20 --k 15 --components 9 --output cached.json
python -m project_v.preprocessing_benchmark --dataset wisconsin --candidates 20 --k 15 --components 9 --no-cache --output plain.json
python -m project_v.preprocessing_benchmark --dataset wisconsin --strategy greedy --candidates 20 --k 15 --components 9
```

Der integrierte Wisconsin-Datensatz stammt aus scikit-learn, nicht aus dem Project-V-Kaggle-Datenvertrag. Die Python-API erlaubt k=None oder components=None für isolierte Verfahren; die CLI erwartet derzeit ganzzahlige Budgets.

## Erster Pilot (lokal ausgeführt)

Python 3.13, sklearn 1.8.0, pandas 2.2.3, NumPy 2.3.5. Wisconsin: 569 Zeilen, 30 Features, Seed 42, 3 Gruppen, 20 Kandidaten, 3 Folds, 30 Bäume, Top-15 und 9 Komponenten. Random Search.

| Messwert | Ohne Cache | Mit Cache |
|---|---:|---:|
| Suchzeit s | 2.037685 | 1.964235 |
| Skalierungsfits | 60 | 3 |
| ANOVA-Berechnungen | 60 | 3 |
| PCA-Fits | 180 | 180 |
| PCA-Cachetreffer | 0 | 0 |
| CV-Gewinner Macro-F1 | 0.959892 | 0.959892 |
| Test Standard | 0.947330 | 0.947330 |
| Test zentrale Reduktion | 0.947330 | 0.947330 |
| Test vertikale Reduktion | 0.955368 | 0.955368 |

Kandidaten und Scores waren mit/ohne Cache identisch. 11 isolierte Unit-Tests (4 neue, 7 bestehende vertikale) erfolgreich. Kein belastbarer Speedup-Nachweis: je eine Zeitmessung, keine Wiederholungen, keine RAM-Spitzenmessung. Die PCA-Wiederverwendung ist in einem separaten Test nachgewiesen; im Random-Pilot keine Treffer. Die Optimierung kann auch schlechtere Ergebnisse liefern.

## Offen

TOML-/Runner-/Dataset-Integration, echte lokale Rohdatenfits im Benchmark, zusätzliche Partitionsstrategien und Gruppengrößen, mehr Seeds, Messung des Gesamtspeichers, PCA-Kovarianzcache, mehrstufiges Screening und parallele Kandidatenbewertung. Der schnelle Benchmark nutzt bewusst zentrale spaltenunabhängige Vorverarbeitung und zentral berechnete F-Werte; Referenztest prüft Gleichheit zur lokalen Implementierung.

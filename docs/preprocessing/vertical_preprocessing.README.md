# vertical_preprocessing.py – lokale PCA und Feature Selection

[Python-Code](../../src/project_v/vertical_preprocessing.py) · [Tests](test_vertical_preprocessing.README.md)

## Was und warum?

VerticalReduction ergänzt die zentrale Pipeline aus advanced_preprocessing.py durch lokale Dimensionsreduktion auf bereits vorbereiteten, disjunkten und zeilengleich ausgerichteten Featureblöcken. Die zentrale Implementierung bleibt unverändert. Dieses eigenständige Modul dient zunächst dem Vergleich mit klassischem Random Forest; es ist noch nicht mit Runner, TOML oder den verteilten Trainern verbunden. Es ist eine Klartextsimulation und keine Sicherheitsgrenze.

## Wie?

- allocate_budget verteilt ein ganzzahliges Gesamtbudget proportional zur Blockkapazität, mindestens eins je Partei, mit deterministischer Tie-Regel anhand der Eingabereihenfolge. 3/2/5 Eingabespalten und Budget 6 ergeben 2/1/3 Ausgaben. Unmögliche Budgets werden abgelehnt.
- _blocks validiert nichtleere numerisch endliche DataFrames, identische eindeutige Beobachtungs-IDs in derselben Reihenfolge, eindeutige Spalten und disjunkte Featurebesitzrechte.
- _fit_party berechnet optional ANOVA-F-Werte mit f_classif. NaN-Scores gelten als niedrigste Werte; Gleichstände bevorzugen spätere Spalten wie SelectKBest. Anschließend wählt die Funktion die lokalen Top-k-Spalten in ursprünglicher Reihenfolge und fittet optional eine lokale Full-SVD-PCA. PCA bekommt ausschließlich den jeweiligen Block.
- VerticalReduction.fit berechnet Budgets anhand der vorbereiteten Spaltenzahl und der Fitzeilenzahl. Die Auswahl erfolgt vor PCA. Ein ganzzahliges pca_components ist das Gesamtbudget über alle Parteien; ein Float zwischen 0 und 1 ist ein lokaler Varianzanteil je Partei. Letzterer kann zu unterschiedlichen Gesamtbreiten führen.
- execution="sequential" fittet die Parteien nacheinander, execution="parallel" nutzt joblib/loky mit höchstens workers Prozessen (höchstens Zahl der Parteien). BLAS-Threads werden für die lokalen Fits auf eins begrenzt. transform läuft derzeit sequenziell.
- fit speichert ausgewählte Spalten, lokale Scores, PCA-Objekte, Eingabe- und Ausgabeschema, fit_seconds_ (Walltime der lokalen Fits einschließlich paralleler Verwaltung, ohne vorgelagerte Validierung) und fit_seconds_by_party_ (je Partei inklusive lokaler Threadpool-Verwaltung). Die Summe paralleler Zeiten ist nicht Walltime.
- transform verwendet die gelernten Zustände ohne Neufit oder Labels. Die IDs und ihre Reihenfolge bleiben erhalten. PCA-Komponenten heißen party_0__PC1 usw.; die Parteiordinalzahl folgt der Fitreihenfolge.
- concatenate_for_benchmark ist ein expliziter Klartext-Join für die zentrale Referenzbewertung, kein VFL-Trainingsprotokoll.

## Beispiel

```python
from project_v.vertical_preprocessing import VerticalReduction, concatenate_for_benchmark
from sklearn.ensemble import RandomForestClassifier

# fit_blocks und test_blocks: getrennte vorbereitete DataFrames
# je Partei; y_fit: ausgerichtete pandas.Series
reducer = VerticalReduction(
    feature_selection_k=15, pca_components=9,
    execution="sequential", label_access="shared_fit_labels"
)
X_fit = concatenate_for_benchmark(reducer.fit_transform(fit_blocks, y_fit))
X_test = concatenate_for_benchmark(reducer.transform(test_blocks))
model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=1)
model.fit(X_fit, y_fit)
predictions = model.predict(X_test)
```

Die Budgets sind beispielhaft und müssen zur Blockgröße passen. Für PCA ohne Auswahl ist label_access="holder_only" ausreichend; ANOVA benötigt ausdrücklich freigegebene Fitlabels. Kein Testlabel an fit übergeben. Imputation, Encoding und Skalierung müssen vorgelagert ausschließlich auf Fitdaten gelernt worden sein.

## Laufzeit und Grenzen

Lokale PCA ignoriert Kreuzblock-Kovarianzen; sie ist nicht identisch mit globaler PCA. Lokales Top-k reserviert mindestens ein Merkmal je Partei und kann von globaler Auswahl abweichen. Gleich große Gesamtbudgets ermöglichen fairere Vergleiche. Die parallele Ausführung kann durch Prozessstart und Serialisierung langsamer sein. Ein echter Vorteil muss mit wiederholten Benchmarks einschließlich Fit, Transform, RF und Suchaufwand gemessen werden. Noch offen: TOML-/Runner-Integration, Partitionssuche und Caching, globale kooperative Verfahren und geschützte Labelberechnung.

# test_advanced_preprocessing.py – Unit-Tests der neuen Verfahren

[Python-Quellcode](../../tests/test_advanced_preprocessing.py) · [Implementierung](advanced_preprocessing.README.md)

## Zweck und Aufbau

Die Datei verwendet unittest, NumPy, scikit-learn und joblib. setUp erzeugt mit Seed 42 eine künstliche Matrix aus 40 Zeilen und vier Merkmalen, dazu 30 Labels "no" und 10 Labels "yes". Drei Merkmale erhalten gezielt unterschiedlich starke Klassensignale. Dadurch sind Funktionsprüfungen unabhängig von externen Forschungsdaten und reproduzierbar.

## Einzelne Tests

| Testmethode | Was und warum wird geprüft? |
|---|---|
| test_iqr_fit_only_and_zero_iqr | Lernt Grenzen −2/6 aus [0,1,2,3,4]; extreme Testwerte werden begrenzt, die zweite Spalte mit IQR=0 bleibt unverändert. Gespeicherte Grenzen und Zeilenzahl bleiben erhalten. |
| test_selection_pca_and_fit_only_resampling | Kombiniert StandardScaler, Auswahl von 3 Merkmalen, PCA auf 2 Komponenten und Oversampling. Signalmerkmal muss erhalten bleiben; 30:10 wird zu 30:30, alle Originalpositionen sind enthalten. 5 Vorhersagen behalten ihre Form, Wahrscheinlichkeiten summieren sich auf 1. joblib-Replay liefert dieselben Scores. |
| test_multiclass_resampling_reproducible | 8:4:2 wird zu 8:8:8 bzw. 2:2:2; Seed liefert identische Positionsfolgen. Undersampling dupliziert keine Position. |
| test_validation_and_disabled_defaults | Deaktivierte Einstellungen bleiben inaktiv; ungültige Parameter, zu großes k und Resampling mit kalibrierter SVM werden abgelehnt. |
| test_fractional_pca_and_no_resampling | PCA mit Varianzanteil 0,9 erreicht mindestens 90 % erklärte Fitvarianz; die Anzahl der Vorhersagen bleibt erhalten. |

## Durchführung

Im Repository-Root mit installierter Projektumgebung:

    python -m unittest discover -s tests -p "test_advanced_preprocessing.py" -v

Alle fünf Methoden sollen erfolgreich sein. Dies sind erwartete Testbedingungen, kein in dieser Dokumentationsänderung erzeugtes Testergebnis. Die Tests ersetzen keine realen Datenbenchmarks, vollständigen Regressionstests oder Überprüfung sämtlicher Modellfamilien.

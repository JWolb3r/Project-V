# config.py – Einstellungen validieren

[Python-Quellcode](../../src/project_v/config.py) · [Erweiterte Verfahren](advanced_preprocessing.README.md)

## Zweck

Die Datei übersetzt TOML-/Manifestdaten in typisierte Projektspezifikationen, überprüft Datenverträge, Split- und Partitionsoptionen, Modellparameter und Wiederholungs-Seeds. Unsere Änderungen halten neue Preprocessing-Einstellungen optional und verhindern nicht unterstützte Kombinationen vor der Laufplanung.

## Erweiterung

parse_preprocessing erlaubt die vier ADVANCED_KEYS zusätzlich zu den bisherigen Imputations-, Skalierungs- und Encoding-Optionen. validate_advanced prüft Wertebereiche und Methoden. Nicht gesetzte Erweiterungen bleiben nicht gesetzt; bisherige Profile müssen nicht angepasst werden. parse_profile prüft, dass alle gewählten Arme zentral sind, sofern Erweiterungen aktiv sind. Resampling mit linear_svm wird vorab zurückgewiesen.

Beispiel für ein numerisches Profil (bestehende Einstellungen nach Bedarf beibehalten):

    [dataset.preprocessing]
    outlier_iqr_factor = 1.5
    feature_selection_k = 15
    pca_components = 0.95
    class_imbalance = "random_over"

k und PCA-Dimension hängen von der tatsächlichen Fitmatrix ab; zu große Werte sind nicht allein anhand der Konfiguration zuverlässig prüfbar, insbesondere bei One-Hot-Encoding. Die spätere Pipeline übernimmt die datenabhängige Prüfung.

## Merkmalsspezifische Erweiterung

parse_preprocessing akzeptiert jetzt columns und outlier_method und prüft effektive Einstellungen über preprocessing_settings. Bei gemischtem Encoding zählt für die Partitionsplanung jede effektiv One-Hot-kodierte Rohspalte.

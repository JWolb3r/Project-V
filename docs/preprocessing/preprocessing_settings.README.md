# preprocessing_settings.py – merkmalsspezifische Regeln

[Python-Datei](../../src/project_v/preprocessing_settings.py)

column_settings überlagert Datensatzoptionen mit den expliziten Regeln einer Rohspalte, ohne die ursprüngliche Konfiguration zu ändern. NUMERIC_OPTIONS und CATEGORICAL_OPTIONS trennen erlaubte Optionen. validate_column_settings lehnt unbekannte Merkmale, typfremde Einstellungen, widersprüchliche IQR-Regeln, ungültige Kategorienreihenfolgen und Frequenzgrenzen ab. Ordinal-Reihenfolge kann als category_order pro Spalte oder wie bisher unter categories definiert werden; der Spaltenwert hat Vorrang. Ein globaler One-Hot-Frequenzwert wird für ordinal kodierte Spalten ignoriert.

Priorität: Spaltenregel > Datensatzregel > bisherige Standards. outlier_method="none" deaktiviert geerbtes Clipping; "iqr" bzw. ein lokaler Faktor aktiviert es, Standardfaktor 1.5. Numerische Regeln gelten vor der Skalierung, kategorische Regeln vor bzw. beim Encoding. Feature Selection, PCA und Sampling bleiben datensatzweit.

Die Rohmerkmalbindung ermöglicht später dieselbe Konfiguration je Partei. Sie ist noch keine vertikale Ausführungslogik. Aktive IQR-Erweiterungen bleiben wie zuvor auf zentrale Trainingsarme beschränkt. 

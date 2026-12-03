# preprocessing.py – spaltenweise Basisvorverarbeitung

[Python-Quellcode](../../src/project_v/preprocessing.py) · [Neue Verfahren](advanced_preprocessing.README.md)

## Was und warum?

Lars' ColumnPreparation behandelt jede Rohspalte unabhängig. Das macht die Transformation nachvollziehbar und ist eine Grundlage für spätere vertikale lokale Fits. Unsere Änderung fügt optional IQRClipper ausschließlich in den numerischen Zweig ein, ohne die Standardkonfiguration zu ändern.

## Wie?

- fit(frame, y=None) erzeugt je Rohspalte eine Pipeline, speichert gelernte Objekte in transforms_, Ausgabespalten in origins_ und Rohmerkmale in feature_names_in_. Doppelte Ausgabenamen werden abgelehnt.
- column_pipeline: numerisch SimpleImputer (Mittelwert, Median oder Konstante), optional IQRClipper und StandardScaler/MinMaxScaler/RobustScaler bzw. keine Skalierung. Kategorisch SimpleImputer (Modus oder Konstante) und OneHotEncoder bzw. OrdinalEncoder. Vollständig fehlende Spalten verwenden konstante Imputation. Unbekannte Kategorien werden gemäß Encoder-Einstellung behandelt.
- column_values: erzeugt eine zweidimensionale Einzelspaltenmatrix in geeignetem Datentyp.
- transform: führt gelernte Pipelines aus und erzeugt einen DataFrame mit ursprünglichen IDs und stabiler Spaltenfolge.
- select(columns): projiziert bereits gelernte Transformationen auf die gewünschten Ausgabespalten. Das ist kein neuer unabhängiger lokaler Fit.

IQR-Grenzen werden nach Imputation und vor Skalierung gelernt. Kategorische Spalten werden nicht geclippt. Feature Selection und PCA folgen erst nach dieser Klasse, Resampling beim Modellfit. Die bisherige zentrale Partitionierung bleibt unverändert; die erweiterten Optionen sind aktuell nur zentral freigegeben.

## Merkmalsspezifische Erweiterung

ColumnPreparation nutzt jetzt column_settings für jede Rohspalte; dadurch sind unterschiedliche Skalierungen, Imputation, Encoding und IQR-Grenzen konfigurierbar.

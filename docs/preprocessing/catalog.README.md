# catalog.py – Datensatzkatalog und CLI-Overrides

[Python-Quellcode](../../src/project_v/catalog.py) · [CLI](cli.README.md) · [Konfiguration](config.README.md)

## Zweck

select_profile verbindet den ausgewählten Datensatz aus profiles/datasets mit Modellfamilie, Trainingsarmen, Partitionierung und Wiederholungen. describe_catalog gibt die verfügbaren Verträge und Modellfähigkeiten aus.

## Änderung

Die vier neuen CLI-Werte werden wie die bisherigen Preprocessing-Overrides gesammelt. Nur explizit gesetzte Optionen überschreiben die Vorgaben des Datenvertrags. Die zusammengeführte Konfiguration durchläuft parse_profile und dessen Validierung; Katalog und gespeicherte Profile verwenden so dieselbe Semantik. Die ursprüngliche TOML-Datei wird durch einen CLI-Aufruf nicht verändert.

Warum? Experimente sollen ohne manuelle Änderung des Datenkatalogs konfigurierbar und im Manifest nachvollziehbar sein. Bei gespeicherten Profilen werden stattdessen die Einstellungen im Profil selbst gesetzt.

## Merkmalsspezifische Erweiterung

CLI-Outlier-Overrides respektieren Spaltenregeln. Ein Encoding-Override erhält Kategorieordnungen für weiterhin ordinal kodierte Spalten.

# Preprocessing – Entwicklerdokumentation

Die folgenden dateibezogenen READMEs erklären die zentrale und eigenständige vertikale Erweiterung auf Joel/Preprocessing: Was macht die jeweilige Datei, warum wurde die Lösung gewählt und wie funktioniert sie? Die erste Tabelle beschreibt die zentrale Erweiterung; darunter folgen die vertikale Reduktion und die begrenzte Benchmark-Suche. Für die Abgrenzung zur bestehenden Lars-/Team-Pipeline und den Schnellstart siehe [Projekt-README](../../README.md#joels-preprocessing-erweiterung--stand-14122026).

| Datei | Dokumentation |
|---|---|
| advanced_preprocessing.py | [README](advanced_preprocessing.README.md) |
| test_advanced_preprocessing.py | [README](test_advanced_preprocessing.README.md) |
| test_advanced_integration.py | [README](test_advanced_integration.README.md) |
| preprocessing.py | [README](preprocessing.README.md) |
| sklearn.py | [README](sklearn.README.md) |
| config.py | [README](config.README.md) |
| catalog.py | [README](catalog.README.md) |
| cli.py | [README](cli.README.md) |

Die vier Verfahren sind optional. Ohne neue Optionen bleibt die vorhandene Basisvorverarbeitung bestehen. Die eigenständige vertikale Reduktion und der numerische Benchmark sind inzwischen implementiert; Hauptpipeline-Integration, vollständige Regressionstests und die breitere Versuchsreihe bleiben separate nächste Schritte. Testbeschreibungen sind keine ausgeführten Testprotokolle.

## Nächster Entwicklungsschritt (Entwurf)

- [Vertikales Preprocessing: Konfigurations- und Forschungsentwurf](vertical-design.md)
- [TOML-Konfigurationsbeispiel (noch nicht lauffähig)](vertical-preprocessing.example.toml)

## Merkmalsspezifische TOML-Regeln

- [preprocessing_settings.py – Auflösung und Validierung](preprocessing_settings.README.md)
- [test_preprocessing_settings.py – neue Tests](test_preprocessing_settings.README.md)
- [Ausführbares synthetisches Beispiel](../../examples/development/preprocessing-columns.toml)

Spaltenregeln sind implementiert; die neue Tabelle preprocessing_execution bleibt ein Entwurf.

## Lokale vertikale Dimensionsreduktion

- [vertical_preprocessing.py – lokale PCA, ANOVA und Ausführung](vertical_preprocessing.README.md)
- [test_vertical_preprocessing.py – sieben Funktionstests](test_vertical_preprocessing.README.md)

Eigenständige API für vorbereitete Blöcke; zentrale Referenz unverändert. TOML-/Runner-Integration folgt separat.

## Experimentelle Partitionssuche

- [preprocessing_benchmark.py – begrenzte Random-/Greedy-Suche und Caching](preprocessing_benchmark.README.md)
- [test_preprocessing_benchmark.py – Prototyp-Tests](test_preprocessing_benchmark.README.md)

Eigenständiger numerischer Pilot mit zentralem Random Forest bzw. austauschbarem sklearn-Klassifikator (CLI auch logistische Regression). Seit 14.12.2026 gemeinsame begrenzte Suche über Partitionen und ANOVA-/PCA-Budgetpaare nach maximalem innerem CV-Macro-F1; sechs isolierte Benchmarktests laut Testprotokoll bestanden. Keine exhaustive Suche, kein geschütztes VFL und noch keine Hauptpipeline-Integration.

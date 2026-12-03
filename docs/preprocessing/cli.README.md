# cli.py – Bedienung des erweiterten Preprocessings

[Python-Quellcode](../../src/project_v/cli.py) · [Katalog](catalog.README.md) · [Konfiguration](config.README.md)

## Zweck und Umsetzung

Die Kommandozeile verwendet argparse. main definiert die Unterbefehle und Parameter, run_selected lädt ein Profil oder baut über den Katalog eines auf, prüft den Datenpfad und erstellt das Manifest. dry-run zeigt die aufgelöste Konfiguration ohne Modellfit, resume dient der Wiederaufnahme verifizierter Läufe.

Neu sind --outlier-iqr-factor (float), --feature-selection-k (int), --pca-components (int oder float über parse_pca_components) und --class-imbalance (none/random_over/random_under). Die semantische Prüfung übernimmt config.py. 10 bedeutet zehn PCA-Komponenten; 0.95 bedeutet einen Varianzanteil; 10.0 ist kein gültiger Varianzanteil. Bei --profile sind zusätzliche Experiment-Overrides nicht zulässig.

## Beispiel

    python -m project_v train --dataset breast-cancer-wisconsin --arm central --outlier-iqr-factor 1.5 --feature-selection-k 15 --pca-components 0.95 --class-imbalance random_over --dry-run

Der lokale Datensatz muss auch für diesen dry-run am erwarteten Datenpfad liegen. Ohne dry-run startet das Training. Die Optionen gelten in diesem Entwicklungsstand nur für central. Die Ausführung eines solchen Beispiels ist durch diese README nicht belegt.

## Merkmalsspezifische Erweiterung

--outlier-method none|iqr überschreibt den Datensatzstandard; individuelle TOML-Spaltenregeln bleiben vorrangig.

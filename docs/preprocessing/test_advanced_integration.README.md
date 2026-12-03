# test_advanced_integration.py – Integrationstests

[Python-Quellcode](../../tests/test_advanced_integration.py) · [Modelladapter](sklearn.README.md) · [Konfiguration](config.README.md)

## Zweck

Diese Tests überprüfen nicht nur isolierte Algorithmen, sondern deren Anbindung an Project V: geparste Einstellungen, zentrale Trainingspipeline, Modellvorhersagen und Ablehnung noch nicht unterstützter Modi.

## test_adapter_with_all_stages

Erzeugt 40 künstliche Beobachtungen (30:10), ein informatives numerisches Signal, eine Rauschspalte mit fehlendem Wert und eine kategorische Vertragsspalte. Der zentrale LR-Adapter wird mit IQR 1,5, Top-3, PCA auf 2 Dimensionen und Oversampling trainiert.

Geprüft wird: IQRClipper existiert nur im numerischen Zweig; Klassenhäufigkeiten sind 30:30; eine zuvor unbekannte Kategorie und ein extremer numerischer Testwert werden verarbeitet; die Test-IDs bleiben erhalten und die Scores ergeben je Zeile 1. Der zentrale-only-Schutz in fit_preparation lehnt dieselben erweiterten Einstellungen für partitionierte Fits ab.

Warum? Die Erweiterung muss sich mit Lars' ColumnPreparation und predict_scores vertragen, ohne die Zuordnung zwischen Beobachtungen und Vorhersagen zu verlieren.

## test_profile_validation

Lädt examples/development/profile.toml, arbeitet mit Kopien und ergänzt erweiterte Optionen. Prüft die Annahme eines zentralen Profils, Ablehnung einer gemischten zentral/vertikalen Konfiguration und Ablehnung einer ungültigen PCA-Dimension von 0. Es werden keine Originalprofile verändert.

## Ausführung

    python -m unittest discover -s tests -p "test_advanced_integration.py" -v

Beide Methoden sollen erfolgreich sein. Der Test trainiert LR, aber keine anderen Modellfamilien und startet keinen vollständigen CLI-/Manifestlauf. Ein tatsächlich ausgeführtes Ergebnis ist durch diese Dokumentationsänderung nicht belegt.

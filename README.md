# Project V

Project V untersucht, wie sich vertikale Featurepartitionierung auf Modellqualität, Hyperparameter und Rechenaufwand auswirkt. Das Entwicklungsbeispiel trainiert eine zentrale logistische Regression und lokale Vergleichsmodelle für zwei Parteien auf denselben 80 künstlichen Beobachtungen.

**[Entwicklungsbeispiel ausführen](examples/development/README.md)** · **[Implementierungsplan und Abnahmestand](docs/IMPLEMENTIERUNGSPLAN.md)**

| Bereich | Inhalt |
|---|---|
| [examples/development/](examples/development/) | Anleitung, lauffähiges TOML-Profil und zugehörige CSV |
| [src/project_v/](src/project_v/) | CLI, Laufplanung, Datenzugriff, Training und Auswertung |
| [tests/](tests/) | Automatisierte Prüfungen für Datenvertrag, Splits, CLI und Modell-Replay |
| [docs/unterlagen/](docs/unterlagen/) | Datensatzkatalog, Partitionsverfahren und Beschreibung des vertikalen Modelltrainings |
| `outputs/` | Lokal erzeugte Manifeste, Splits, Modelle und Ergebnisse |

Für Änderungen am Ablauf ist [runner.py](src/project_v/runner.py) der Einstieg. Dort lässt sich ein Lauf vom Laden der Daten bis zum Speichern der Ergebnisse verfolgen. Der [Modelladapter](src/project_v/trainers/sklearn.py) enthält die scikit-learn-Pipeline für das Training und die Vorhersage.

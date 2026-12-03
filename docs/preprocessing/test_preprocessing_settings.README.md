# test_preprocessing_settings.py – Tests der TOML-Regeln

[Python-Datei](../../tests/test_preprocessing_settings.py)

Sechs Tests prüfen numerische Vererbung und Überschreibung, Fit-only-Clipping, gemischtes One-Hot/Ordinal-Encoding samt lokaler Projektion, Ablehnung ungültiger Einstellungen, Aktivierung/Standardfaktor und Manifest-Roundtrip mit unterschiedlicher Run-ID bei geänderter Spaltenregel. Künstliche Daten machen die Tests reproduzierbar. Ausführung im Repository: `python -m unittest discover -s tests -p "test_preprocessing_settings.py" -v`. Dies ist eine Testbeschreibung, kein Nachweis ausgeführter Tests.

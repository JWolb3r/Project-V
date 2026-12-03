# test_vertical_preprocessing.py – Prüfungen der lokalen Dimensionsreduktion

[Python-Code](../../tests/test_vertical_preprocessing.py) · [Implementierung](vertical_preprocessing.README.md)

Sieben reproduzierbare unittest-Methoden verwenden 60 synthetische Beobachtungen, zehn Features, drei Blöcke (3/2/5), Seed 42 und getrennte Fit-/Testzeilen:

| Test | Prüfung |
|---|---|
| test_budget | Proportionale Quoten, Mindestgröße und Ablehnung unmöglicher Budgets |
| test_local_selection_matches_sklearn | Lokales Top-k gegen separat gefittete SelectKBest-Referenzen |
| test_local_pca_matches_independent_reference | Lokale PCA gegen separat gefittete PCA-Referenzen |
| test_combined_random_forest_and_persistence | Kombination, Random Forest und identische Vorhersagen nach joblib-Replay |
| test_parallel_matches_sequential | Identische Auswahl und numerisch gleiche Projektionen |
| test_fit_state_unchanged_on_transform | Gelernte Mittelwerte bleiben trotz extremer Testwerte gleich |
| test_reject_bad_blocks_and_labels | Ablehnung falsch ausgerichteter IDs, doppelter Features, NaN, fehlender Label-Freigabe und geänderter Spaltenschemata |

Ausführung:

```powershell
python -m unittest discover -s tests -p "test_vertical_preprocessing.py" -v
```

Die sieben isolierten Tests wurden mit scikit-learn 1.8.0, pandas 2.2.3 und NumPy 2.3.5 lokal erfolgreich ausgeführt. Die vollständige Project-V-Testsuite und reale Datenbenchmarks sind noch offen.

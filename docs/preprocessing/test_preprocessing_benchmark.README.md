# test_preprocessing_benchmark.py – Prototyp-Tests

[Python-Code](../../tests/test_preprocessing_benchmark.py)

Vier Tests auf reproduzierbaren synthetischen Daten:

- test_cache_equivalence_and_reuse: gleiche Projektionen mit und ohne Cache, drei PCA-Treffer bei Wiederholung, einmalige F-Bewertung.
- test_reference_and_fit_only: Vergleich mit VerticalReduction bei stark veränderten Validierungswerten; null Byte Projektionscache.
- test_search_reproducibility_and_final_test: gleiche Suchkandidaten, Scores und finaler Gewinner mit/ohne Cache, gleiche zentrale und lokale Ausgabedimension, JSON-Serialisierung.
- test_greedy_and_budget: Greedy-Kandidatenbudget, Bestwert und Ablehnung unmöglicher Featurebudgets.

Ausführen: `python -m unittest discover -s tests -p "test_preprocessing_benchmark.py" -v`.

Vier neue und sieben vorhandene vertikale Tests lokal erfolgreich (zusammen 2,161 s); vollständiger Project-V-Regressionstest nicht ausgeführt. Beim ersten CLI-Versuch schlug JSON-Serialisierung von NumPy-Integern fehl; canonical konvertiert nun zu Python-int, der erneute CLI-Test und Regressionstest waren erfolgreich.

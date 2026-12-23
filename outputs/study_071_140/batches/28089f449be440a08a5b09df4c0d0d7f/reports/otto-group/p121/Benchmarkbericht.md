# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71410 | 0.78491 |
| 1 | otto-group | xgboost | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67086 | 0.74297 |
| 1 | otto-group | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71410 | 0.78491 |
| 1 | otto-group | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71410 | 0.78491 |
| 1 | otto-group | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69599 | 0.77602 |
| 1 | otto-group | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71410 | 0.78491 |
| 1 | otto-group | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71410 | 0.78491 |
| 1 | otto-group | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71410 | 0.78491 |
| 1 | otto-group | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71299 | 0.78297 |
| 1 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.74326 | 0.79347 |
| 1 | otto-group | xgboost | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71410 | 0.78491 |
| 1 | otto-group | xgboost | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71410 | 0.78491 |
| 2 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 3 | otto-group | xgboost | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67293 | 0.74903 |
| 4 | otto-group | xgboost | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71964 | 0.78725 |
| 4 | otto-group | xgboost | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64987 | 0.73142 |
| 4 | otto-group | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71964 | 0.78725 |
| 4 | otto-group | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71964 | 0.78725 |
| 4 | otto-group | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69883 | 0.77771 |
| 4 | otto-group | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71964 | 0.78725 |
| 4 | otto-group | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71964 | 0.78725 |
| 4 | otto-group | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71964 | 0.78725 |
| 4 | otto-group | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72034 | 0.78782 |
| 4 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.74463 | 0.79169 |
| 4 | otto-group | xgboost | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71964 | 0.78725 |
| 4 | otto-group | xgboost | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71964 | 0.78725 |
| 5 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 6 | otto-group | xgboost | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64987 | 0.73142 |
| 7 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |
| 8 | otto-group | xgboost | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70883 | 0.78095 |
| 8 | otto-group | xgboost | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67293 | 0.74903 |
| 8 | otto-group | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70883 | 0.78095 |
| 8 | otto-group | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70883 | 0.78095 |
| 8 | otto-group | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69244 | 0.77230 |
| 8 | otto-group | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70883 | 0.78095 |
| 8 | otto-group | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70883 | 0.78095 |
| 8 | otto-group | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70883 | 0.78095 |
| 8 | otto-group | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69975 | 0.77481 |
| 8 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.74679 | 0.79307 |
| 8 | otto-group | xgboost | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70883 | 0.78095 |
| 8 | otto-group | xgboost | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70883 | 0.78095 |
| 9 | otto-group | xgboost | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67086 | 0.74297 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.03372 | -0.01535 |
| 1 | best_party | 7 | paired | -0.07696 | -0.05729 |
| 1 | cost_aware | 7 | paired | -0.03372 | -0.01535 |
| 1 | diversity_selection | 7 | paired | -0.03372 | -0.01535 |
| 1 | dynamic_selection | 7 | paired | -0.05183 | -0.02424 |
| 1 | equal_weights | 7 | paired | -0.03372 | -0.01535 |
| 1 | exhaustive_selection | 7 | paired | -0.03372 | -0.01535 |
| 1 | forward_selection | 7 | paired | -0.03372 | -0.01535 |
| 1 | learned_weights | 7 | paired | -0.03483 | -0.01729 |
| 1 | stacking | 7 | paired | -0.00457 | -0.00679 |
| 1 | threshold | 7 | paired | -0.03372 | -0.01535 |
| 1 | top_k | 7 | paired | -0.03372 | -0.01535 |
| 3 | – | 5 | paired | -0.07353 | -0.05002 |
| 4 | backward_elimination | 2 | paired | -0.02635 | -0.01067 |
| 4 | best_party | 2 | paired | -0.09612 | -0.06650 |
| 4 | cost_aware | 2 | paired | -0.02635 | -0.01067 |
| 4 | diversity_selection | 2 | paired | -0.02635 | -0.01067 |
| 4 | dynamic_selection | 2 | paired | -0.04716 | -0.02020 |
| 4 | equal_weights | 2 | paired | -0.02635 | -0.01067 |
| 4 | exhaustive_selection | 2 | paired | -0.02635 | -0.01067 |
| 4 | forward_selection | 2 | paired | -0.02635 | -0.01067 |
| 4 | learned_weights | 2 | paired | -0.02565 | -0.01010 |
| 4 | stacking | 2 | paired | -0.00136 | -0.00622 |
| 4 | threshold | 2 | paired | -0.02635 | -0.01067 |
| 4 | top_k | 2 | paired | -0.02635 | -0.01067 |
| 6 | – | 2 | paired | -0.09612 | -0.06650 |
| 8 | backward_elimination | 5 | paired | -0.03762 | -0.01810 |
| 8 | best_party | 5 | paired | -0.07353 | -0.05002 |
| 8 | cost_aware | 5 | paired | -0.03762 | -0.01810 |
| 8 | diversity_selection | 5 | paired | -0.03762 | -0.01810 |
| 8 | dynamic_selection | 5 | paired | -0.05402 | -0.02675 |
| 8 | equal_weights | 5 | paired | -0.03762 | -0.01810 |
| 8 | exhaustive_selection | 5 | paired | -0.03762 | -0.01810 |
| 8 | forward_selection | 5 | paired | -0.03762 | -0.01810 |
| 8 | learned_weights | 5 | paired | -0.04671 | -0.02424 |
| 8 | stacking | 5 | paired | +0.00034 | -0.00598 |
| 8 | threshold | 5 | paired | -0.03762 | -0.01810 |
| 8 | top_k | 5 | paired | -0.03762 | -0.01810 |
| 9 | – | 7 | paired | -0.07696 | -0.05729 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00186 | -0.00633 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05100 | -0.02373 |
| xgboost | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08220 | -0.05793 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |
| xgboost | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03573 | -0.01721 |
| xgboost | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08220 | -0.05793 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |
| xgboost | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.4745 | – | backward_elimination 0.1777, best_party 0.0908, cost_aware 0.1801, diversity_selection 0.1988, dynamic_selection 0.1858, equal_weights 0.1844, exhaustive_selection 0.1849, forward_selection 0.1832, learned_weights 0.1813, stacking 0.1938, threshold 0.1854, top_k 0.1802 | – | – |
| 2 | – | – | 4.0924 | 0.1152 | – | – | – |
| 3 | – | – | 0.0170 | 0.0987 | – | – | – |
| 4 | – | – | 4.5337 | – | backward_elimination 0.1808, best_party 0.0889, cost_aware 0.1790, diversity_selection 0.1790, dynamic_selection 0.1795, equal_weights 0.1884, exhaustive_selection 0.1785, forward_selection 0.1930, learned_weights 0.1796, stacking 0.1799, threshold 0.1790, top_k 0.1791 | – | – |
| 5 | – | – | 4.1411 | 0.1156 | – | – | – |
| 6 | – | – | 0.0158 | 0.0972 | – | – | – |
| 7 | – | – | 4.1282 | 0.1150 | – | – | – |
| 8 | – | – | 4.6234 | – | backward_elimination 0.1815, best_party 0.0902, cost_aware 0.1807, diversity_selection 0.1811, dynamic_selection 0.1819, equal_weights 0.1793, exhaustive_selection 0.1798, forward_selection 0.1793, learned_weights 0.1870, stacking 0.1805, threshold 0.1929, top_k 0.1801 | – | – |
| 9 | – | – | 0.0154 | 0.0971 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

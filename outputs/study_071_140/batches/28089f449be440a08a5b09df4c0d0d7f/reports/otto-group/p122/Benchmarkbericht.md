# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71410 | 0.78491 |
| 2 | otto-group | xgboost | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67086 | 0.74297 |
| 2 | otto-group | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71410 | 0.78491 |
| 2 | otto-group | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71410 | 0.78491 |
| 2 | otto-group | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69599 | 0.77602 |
| 2 | otto-group | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71410 | 0.78491 |
| 2 | otto-group | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71410 | 0.78491 |
| 2 | otto-group | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71410 | 0.78491 |
| 2 | otto-group | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71299 | 0.78297 |
| 2 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.74326 | 0.79347 |
| 2 | otto-group | xgboost | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71410 | 0.78491 |
| 2 | otto-group | xgboost | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71410 | 0.78491 |
| 3 | otto-group | xgboost | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70883 | 0.78095 |
| 3 | otto-group | xgboost | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67293 | 0.74903 |
| 3 | otto-group | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70883 | 0.78095 |
| 3 | otto-group | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70883 | 0.78095 |
| 3 | otto-group | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69244 | 0.77230 |
| 3 | otto-group | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70883 | 0.78095 |
| 3 | otto-group | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70883 | 0.78095 |
| 3 | otto-group | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70883 | 0.78095 |
| 3 | otto-group | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69975 | 0.77481 |
| 3 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.74679 | 0.79307 |
| 3 | otto-group | xgboost | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70883 | 0.78095 |
| 3 | otto-group | xgboost | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70883 | 0.78095 |
| 4 | otto-group | xgboost | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67086 | 0.74297 |
| 5 | otto-group | xgboost | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67293 | 0.74903 |
| 6 | otto-group | xgboost | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71964 | 0.78725 |
| 6 | otto-group | xgboost | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.64987 | 0.73142 |
| 6 | otto-group | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71964 | 0.78725 |
| 6 | otto-group | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71964 | 0.78725 |
| 6 | otto-group | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69883 | 0.77771 |
| 6 | otto-group | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71964 | 0.78725 |
| 6 | otto-group | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71964 | 0.78725 |
| 6 | otto-group | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71964 | 0.78725 |
| 6 | otto-group | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72034 | 0.78782 |
| 6 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.74463 | 0.79169 |
| 6 | otto-group | xgboost | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71964 | 0.78725 |
| 6 | otto-group | xgboost | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71964 | 0.78725 |
| 7 | otto-group | xgboost | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.64987 | 0.73142 |
| 8 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.03372 | -0.01535 |
| 2 | best_party | 9 | paired | -0.07696 | -0.05729 |
| 2 | cost_aware | 9 | paired | -0.03372 | -0.01535 |
| 2 | diversity_selection | 9 | paired | -0.03372 | -0.01535 |
| 2 | dynamic_selection | 9 | paired | -0.05183 | -0.02424 |
| 2 | equal_weights | 9 | paired | -0.03372 | -0.01535 |
| 2 | exhaustive_selection | 9 | paired | -0.03372 | -0.01535 |
| 2 | forward_selection | 9 | paired | -0.03372 | -0.01535 |
| 2 | learned_weights | 9 | paired | -0.03483 | -0.01729 |
| 2 | stacking | 9 | paired | -0.00457 | -0.00679 |
| 2 | threshold | 9 | paired | -0.03372 | -0.01535 |
| 2 | top_k | 9 | paired | -0.03372 | -0.01535 |
| 3 | backward_elimination | 8 | paired | -0.03762 | -0.01810 |
| 3 | best_party | 8 | paired | -0.07353 | -0.05002 |
| 3 | cost_aware | 8 | paired | -0.03762 | -0.01810 |
| 3 | diversity_selection | 8 | paired | -0.03762 | -0.01810 |
| 3 | dynamic_selection | 8 | paired | -0.05402 | -0.02675 |
| 3 | equal_weights | 8 | paired | -0.03762 | -0.01810 |
| 3 | exhaustive_selection | 8 | paired | -0.03762 | -0.01810 |
| 3 | forward_selection | 8 | paired | -0.03762 | -0.01810 |
| 3 | learned_weights | 8 | paired | -0.04671 | -0.02424 |
| 3 | stacking | 8 | paired | +0.00034 | -0.00598 |
| 3 | threshold | 8 | paired | -0.03762 | -0.01810 |
| 3 | top_k | 8 | paired | -0.03762 | -0.01810 |
| 4 | – | 9 | paired | -0.07696 | -0.05729 |
| 5 | – | 8 | paired | -0.07353 | -0.05002 |
| 6 | backward_elimination | 1 | paired | -0.02635 | -0.01067 |
| 6 | best_party | 1 | paired | -0.09612 | -0.06650 |
| 6 | cost_aware | 1 | paired | -0.02635 | -0.01067 |
| 6 | diversity_selection | 1 | paired | -0.02635 | -0.01067 |
| 6 | dynamic_selection | 1 | paired | -0.04716 | -0.02020 |
| 6 | equal_weights | 1 | paired | -0.02635 | -0.01067 |
| 6 | exhaustive_selection | 1 | paired | -0.02635 | -0.01067 |
| 6 | forward_selection | 1 | paired | -0.02635 | -0.01067 |
| 6 | learned_weights | 1 | paired | -0.02565 | -0.01010 |
| 6 | stacking | 1 | paired | -0.00136 | -0.00622 |
| 6 | threshold | 1 | paired | -0.02635 | -0.01067 |
| 6 | top_k | 1 | paired | -0.02635 | -0.01067 |
| 7 | – | 1 | paired | -0.09612 | -0.06650 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03573 | -0.01721 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |
| xgboost | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08220 | -0.05793 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05100 | -0.02373 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |
| xgboost | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |
| xgboost | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08220 | -0.05793 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |
| xgboost | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |
| xgboost | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00186 | -0.00633 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03256 | -0.01471 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.1226 | 0.1111 | – | – | – |
| 2 | – | – | 4.4813 | – | backward_elimination 0.1853, best_party 0.0936, cost_aware 0.1844, diversity_selection 0.1841, dynamic_selection 0.2010, equal_weights 0.1828, exhaustive_selection 0.1814, forward_selection 0.1904, learned_weights 0.1853, stacking 0.1816, threshold 0.1769, top_k 0.1800 | – | – |
| 3 | – | – | 4.6342 | – | backward_elimination 0.1794, best_party 0.0895, cost_aware 0.1803, diversity_selection 0.1800, dynamic_selection 0.1859, equal_weights 0.1792, exhaustive_selection 0.1794, forward_selection 0.1805, learned_weights 0.1800, stacking 0.1804, threshold 0.1804, top_k 0.1777 | – | – |
| 4 | – | – | 0.0161 | 0.1005 | – | – | – |
| 5 | – | – | 0.0172 | 0.1016 | – | – | – |
| 6 | – | – | 4.5599 | – | backward_elimination 0.1792, best_party 0.0919, cost_aware 0.1809, diversity_selection 0.1798, dynamic_selection 0.1819, equal_weights 0.1797, exhaustive_selection 0.1796, forward_selection 0.1870, learned_weights 0.1793, stacking 0.1792, threshold 0.1800, top_k 0.1779 | – | – |
| 7 | – | – | 0.0149 | 0.0954 | – | – | – |
| 8 | – | – | 4.1547 | 0.1140 | – | – | – |
| 9 | – | – | 4.1498 | 0.1149 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

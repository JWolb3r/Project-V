# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35839 | 0.56873 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31334 | 0.55200 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36537 | 0.57599 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36537 | 0.57599 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36537 | 0.57599 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36537 | 0.57599 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30320 | 0.56579 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32076 | 0.57185 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36537 | 0.57599 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36537 | 0.57599 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33770 | 0.57752 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39710 | 0.58973 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36537 | 0.57599 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36537 | 0.57599 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 6 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37004 | 0.57501 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37004 | 0.57501 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37004 | 0.57501 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37004 | 0.57501 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37004 | 0.57501 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30532 | 0.56410 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31916 | 0.56983 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37004 | 0.57501 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37004 | 0.57501 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34115 | 0.57609 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39834 | 0.58842 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37004 | 0.57501 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37004 | 0.57501 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35839 | 0.56873 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35839 | 0.56873 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35839 | 0.56873 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35839 | 0.56873 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30532 | 0.56680 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32633 | 0.57470 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35839 | 0.56873 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35839 | 0.56873 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33877 | 0.57835 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40050 | 0.59148 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32633 | 0.57470 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35839 | 0.56873 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.03763 | -0.02147 |
| 2 | – | 5 | paired | -0.08042 | -0.04030 |
| 3 | backward_elimination | 5 | paired | -0.02838 | -0.01631 |
| 3 | best_party | 5 | paired | -0.02838 | -0.01631 |
| 3 | cost_aware | 5 | paired | -0.02838 | -0.01631 |
| 3 | diversity_selection | 5 | paired | -0.02838 | -0.01631 |
| 3 | dynamic_selection | 5 | paired | -0.09055 | -0.02650 |
| 3 | equal_weights | 5 | paired | -0.07299 | -0.02044 |
| 3 | exhaustive_selection | 5 | paired | -0.02838 | -0.01631 |
| 3 | forward_selection | 5 | paired | -0.02838 | -0.01631 |
| 3 | learned_weights | 5 | paired | -0.05605 | -0.01478 |
| 3 | stacking | 5 | paired | +0.00334 | -0.00256 |
| 3 | threshold | 5 | paired | -0.02838 | -0.01631 |
| 3 | top_k | 5 | paired | -0.02838 | -0.01631 |
| 6 | – | 4 | paired | -0.02548 | -0.01375 |
| 8 | backward_elimination | 4 | paired | -0.02548 | -0.01375 |
| 8 | best_party | 4 | paired | -0.02548 | -0.01375 |
| 8 | cost_aware | 4 | paired | -0.02548 | -0.01375 |
| 8 | diversity_selection | 4 | paired | -0.02548 | -0.01375 |
| 8 | dynamic_selection | 4 | paired | -0.09020 | -0.02466 |
| 8 | equal_weights | 4 | paired | -0.07637 | -0.01894 |
| 8 | exhaustive_selection | 4 | paired | -0.02548 | -0.01375 |
| 8 | forward_selection | 4 | paired | -0.02548 | -0.01375 |
| 8 | learned_weights | 4 | paired | -0.05438 | -0.01267 |
| 8 | stacking | 4 | paired | +0.00281 | -0.00034 |
| 8 | threshold | 4 | paired | -0.02548 | -0.01375 |
| 8 | top_k | 4 | paired | -0.02548 | -0.01375 |
| 9 | backward_elimination | 7 | paired | -0.03763 | -0.02147 |
| 9 | best_party | 7 | paired | -0.03763 | -0.02147 |
| 9 | cost_aware | 7 | paired | -0.03763 | -0.02147 |
| 9 | diversity_selection | 7 | paired | -0.03763 | -0.02147 |
| 9 | dynamic_selection | 7 | paired | -0.09069 | -0.02339 |
| 9 | equal_weights | 7 | paired | -0.06969 | -0.01550 |
| 9 | exhaustive_selection | 7 | paired | -0.03763 | -0.02147 |
| 9 | forward_selection | 7 | paired | -0.03763 | -0.02147 |
| 9 | learned_weights | 7 | paired | -0.05724 | -0.01185 |
| 9 | stacking | 7 | paired | +0.00449 | +0.00128 |
| 9 | threshold | 7 | paired | -0.06969 | -0.01550 |
| 9 | top_k | 7 | paired | -0.03763 | -0.02147 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00355 | -0.00054 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07302 | -0.01829 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03050 | -0.01718 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03050 | -0.01718 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04118 | -0.01518 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03050 | -0.01718 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05589 | -0.01310 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03050 | -0.01718 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.09048 | -0.02485 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03050 | -0.01718 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03050 | -0.01718 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03050 | -0.01718 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04784 | -0.02517 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0490 | 0.2215 | – | – | – |
| 2 | – | – | 0.0143 | 0.2314 | – | – | – |
| 3 | – | – | 12.1574 | – | backward_elimination 0.2444, best_party 0.2311, cost_aware 0.2124, diversity_selection 0.2314, dynamic_selection 0.5877, equal_weights 0.5997, exhaustive_selection 0.1810, forward_selection 0.1815, learned_weights 0.5416, stacking 0.5397, threshold 0.1813, top_k 0.1898 | – | – |
| 4 | – | – | 12.7506 | 0.2572 | – | – | – |
| 5 | – | – | 13.1655 | 0.2971 | – | – | – |
| 6 | – | – | 0.0169 | 0.2153 | – | – | – |
| 7 | – | – | 12.8807 | 0.2678 | – | – | – |
| 8 | – | – | 11.7821 | – | backward_elimination 0.1999, best_party 0.2050, cost_aware 0.2027, diversity_selection 0.1979, dynamic_selection 0.5764, equal_weights 0.5655, exhaustive_selection 0.2155, forward_selection 0.2039, learned_weights 0.5332, stacking 0.5391, threshold 0.1863, top_k 0.1855 | – | – |
| 9 | – | – | 12.0548 | – | backward_elimination 0.1717, best_party 0.1770, cost_aware 0.1760, diversity_selection 0.1825, dynamic_selection 0.5248, equal_weights 0.5210, exhaustive_selection 0.1748, forward_selection 0.1676, learned_weights 0.4487, stacking 0.4339, threshold 0.4372, top_k 0.1484 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

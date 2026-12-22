# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 2 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52565 | 0.99872 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52565 | 0.99872 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81801 | 0.99930 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83317 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83897 | 0.99935 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.03292 | -0.00011 |
| 1 | best_party | 9 | paired | -0.03292 | -0.00011 |
| 1 | cost_aware | 9 | paired | -0.03292 | -0.00011 |
| 1 | diversity_selection | 9 | paired | -0.03292 | -0.00011 |
| 1 | dynamic_selection | 9 | paired | -0.37520 | -0.00079 |
| 1 | equal_weights | 9 | paired | -0.37520 | -0.00079 |
| 1 | exhaustive_selection | 9 | paired | -0.03292 | -0.00011 |
| 1 | forward_selection | 9 | paired | -0.03292 | -0.00011 |
| 1 | learned_weights | 9 | paired | -0.03292 | -0.00011 |
| 1 | stacking | 9 | paired | -0.03875 | -0.00012 |
| 1 | threshold | 9 | paired | -0.03292 | -0.00011 |
| 1 | top_k | 9 | paired | -0.03292 | -0.00011 |
| 3 | – | 2 | paired | -0.03590 | -0.00012 |
| 5 | backward_elimination | 4 | paired | -0.03292 | -0.00011 |
| 5 | best_party | 4 | paired | -0.03292 | -0.00011 |
| 5 | cost_aware | 4 | paired | -0.03292 | -0.00011 |
| 5 | diversity_selection | 4 | paired | -0.03292 | -0.00011 |
| 5 | dynamic_selection | 4 | paired | -0.34921 | -0.00075 |
| 5 | equal_weights | 4 | paired | -0.34921 | -0.00075 |
| 5 | exhaustive_selection | 4 | paired | -0.03292 | -0.00011 |
| 5 | forward_selection | 4 | paired | -0.03292 | -0.00011 |
| 5 | learned_weights | 4 | paired | -0.03292 | -0.00011 |
| 5 | stacking | 4 | paired | -0.05686 | -0.00018 |
| 5 | threshold | 4 | paired | -0.03292 | -0.00011 |
| 5 | top_k | 4 | paired | -0.03292 | -0.00011 |
| 6 | – | 9 | paired | -0.03292 | -0.00011 |
| 7 | – | 4 | paired | -0.03292 | -0.00011 |
| 8 | backward_elimination | 2 | paired | -0.03590 | -0.00012 |
| 8 | best_party | 2 | paired | -0.03590 | -0.00012 |
| 8 | cost_aware | 2 | paired | -0.03590 | -0.00012 |
| 8 | diversity_selection | 2 | paired | -0.03590 | -0.00012 |
| 8 | dynamic_selection | 2 | paired | -0.37520 | -0.00079 |
| 8 | equal_weights | 2 | paired | -0.37520 | -0.00079 |
| 8 | exhaustive_selection | 2 | paired | -0.03590 | -0.00012 |
| 8 | forward_selection | 2 | paired | -0.03590 | -0.00012 |
| 8 | learned_weights | 2 | paired | -0.03590 | -0.00012 |
| 8 | stacking | 2 | paired | -0.04170 | -0.00014 |
| 8 | threshold | 2 | paired | -0.03590 | -0.00012 |
| 8 | top_k | 2 | paired | -0.03590 | -0.00012 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04577 | -0.00015 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.36654 | -0.00078 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.36654 | -0.00078 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.0472 | – | backward_elimination 0.0369, best_party 0.0332, cost_aware 0.0317, diversity_selection 0.0331, dynamic_selection 0.0979, equal_weights 0.0886, exhaustive_selection 0.0303, forward_selection 0.0304, learned_weights 0.0905, stacking 0.0893, threshold 0.0306, top_k 0.0339 | – | – |
| 2 | – | – | 1.5988 | 0.0928 | – | – | – |
| 3 | – | – | 0.0122 | 0.0790 | – | – | – |
| 4 | – | – | 1.2185 | 0.0867 | – | – | – |
| 5 | – | – | 2.0600 | – | backward_elimination 0.0355, best_party 0.0322, cost_aware 0.0325, diversity_selection 0.0331, dynamic_selection 0.1042, equal_weights 0.0956, exhaustive_selection 0.0324, forward_selection 0.0312, learned_weights 0.0915, stacking 0.0909, threshold 0.0333, top_k 0.0332 | – | – |
| 6 | – | – | 0.0130 | 0.0862 | – | – | – |
| 7 | – | – | 0.0143 | 0.0839 | – | – | – |
| 8 | – | – | 2.2817 | – | backward_elimination 0.0339, best_party 0.0340, cost_aware 0.0349, diversity_selection 0.0322, dynamic_selection 0.0986, equal_weights 0.0936, exhaustive_selection 0.0324, forward_selection 0.0325, learned_weights 0.0926, stacking 0.0894, threshold 0.0327, top_k 0.0335 | – | – |
| 9 | – | – | 1.1871 | 0.0884 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

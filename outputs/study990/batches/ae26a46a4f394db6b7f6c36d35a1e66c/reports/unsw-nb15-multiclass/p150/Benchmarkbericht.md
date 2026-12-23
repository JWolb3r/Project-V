# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48563 | 0.75977 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48563 | 0.75977 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48563 | 0.75977 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48563 | 0.75977 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33592 | 0.68829 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34121 | 0.70144 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48563 | 0.75977 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48563 | 0.75977 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48563 | 0.75977 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.45388 | 0.77103 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48563 | 0.75977 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48563 | 0.75977 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48923 | 0.75937 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48923 | 0.75937 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48923 | 0.75937 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48923 | 0.75937 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48923 | 0.75937 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.36442 | 0.70029 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.36747 | 0.72023 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48923 | 0.75937 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48923 | 0.75937 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48876 | 0.75986 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.44920 | 0.77285 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48923 | 0.75937 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48923 | 0.75937 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50000 | 0.75317 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43540 | 0.73946 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50000 | 0.75317 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50000 | 0.75317 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43540 | 0.73946 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33130 | 0.68415 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34030 | 0.69344 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43540 | 0.73946 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43540 | 0.73946 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49512 | 0.75379 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.45424 | 0.76278 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50000 | 0.75317 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43540 | 0.73946 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48563 | 0.75977 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.03490 | -0.00113 |
| 1 | best_party | 2 | paired | -0.03490 | -0.00113 |
| 1 | cost_aware | 2 | paired | -0.03490 | -0.00113 |
| 1 | diversity_selection | 2 | paired | -0.03490 | -0.00113 |
| 1 | dynamic_selection | 2 | paired | -0.18460 | -0.07261 |
| 1 | equal_weights | 2 | paired | -0.17931 | -0.05946 |
| 1 | exhaustive_selection | 2 | paired | -0.03490 | -0.00113 |
| 1 | forward_selection | 2 | paired | -0.03490 | -0.00113 |
| 1 | learned_weights | 2 | paired | -0.03490 | -0.00113 |
| 1 | stacking | 2 | paired | -0.06665 | +0.01013 |
| 1 | threshold | 2 | paired | -0.03490 | -0.00113 |
| 1 | top_k | 2 | paired | -0.03490 | -0.00113 |
| 3 | – | 6 | paired | -0.03213 | -0.00189 |
| 4 | backward_elimination | 6 | paired | -0.03213 | -0.00189 |
| 4 | best_party | 6 | paired | -0.03213 | -0.00189 |
| 4 | cost_aware | 6 | paired | -0.03213 | -0.00189 |
| 4 | diversity_selection | 6 | paired | -0.03213 | -0.00189 |
| 4 | dynamic_selection | 6 | paired | -0.15693 | -0.06097 |
| 4 | equal_weights | 6 | paired | -0.15389 | -0.04103 |
| 4 | exhaustive_selection | 6 | paired | -0.03213 | -0.00189 |
| 4 | forward_selection | 6 | paired | -0.03213 | -0.00189 |
| 4 | learned_weights | 6 | paired | -0.03260 | -0.00140 |
| 4 | stacking | 6 | paired | -0.07216 | +0.01159 |
| 4 | threshold | 6 | paired | -0.03213 | -0.00189 |
| 4 | top_k | 6 | paired | -0.03213 | -0.00189 |
| 5 | – | 8 | paired | -0.01517 | -0.00889 |
| 7 | backward_elimination | 8 | paired | -0.07977 | -0.02260 |
| 7 | best_party | 8 | paired | -0.01517 | -0.00889 |
| 7 | cost_aware | 8 | paired | -0.01517 | -0.00889 |
| 7 | diversity_selection | 8 | paired | -0.07977 | -0.02260 |
| 7 | dynamic_selection | 8 | paired | -0.18387 | -0.07791 |
| 7 | equal_weights | 8 | paired | -0.17487 | -0.06863 |
| 7 | exhaustive_selection | 8 | paired | -0.07977 | -0.02260 |
| 7 | forward_selection | 8 | paired | -0.07977 | -0.02260 |
| 7 | learned_weights | 8 | paired | -0.02005 | -0.00828 |
| 7 | stacking | 8 | paired | -0.06093 | +0.00072 |
| 7 | threshold | 8 | paired | -0.01517 | -0.00889 |
| 7 | top_k | 8 | paired | -0.07977 | -0.02260 |
| 9 | – | 2 | paired | -0.03490 | -0.00113 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02740 | -0.00397 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04893 | -0.00854 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.06658 | +0.00748 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04893 | -0.00854 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02918 | -0.00360 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.17514 | -0.07050 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04893 | -0.00854 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02740 | -0.00397 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02740 | -0.00397 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02740 | -0.00397 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.16936 | -0.05637 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04893 | -0.00854 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04893 | -0.00854 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 64.3960 | – | backward_elimination 5.7642, best_party 4.3164, cost_aware 5.9806, diversity_selection 4.6606, dynamic_selection 18.9128, equal_weights 17.3958, exhaustive_selection 6.8024, forward_selection 3.7670, learned_weights 18.3725, stacking 20.2552, threshold 4.5045, top_k 5.5454 | 25079808 | – |
| 2 | – | – | 37.1828 | 5.3354 | – | – | – |
| 3 | – | – | 0.2021 | 5.1291 | – | 4534272 | – |
| 4 | – | – | 57.3038 | – | backward_elimination 4.3171, best_party 4.7690, cost_aware 4.5882, diversity_selection 4.7835, dynamic_selection 18.8553, equal_weights 20.1494, exhaustive_selection 7.8288, forward_selection 4.8879, learned_weights 17.3343, stacking 19.8766, threshold 6.5573, top_k 4.2417 | 26513408 | – |
| 5 | – | – | 0.2216 | 7.0806 | – | 5419008 | – |
| 6 | – | – | 38.3547 | 5.2576 | – | – | – |
| 7 | – | – | 60.9093 | – | backward_elimination 10.2641, best_party 4.8879, cost_aware 5.1408, diversity_selection 9.4292, dynamic_selection 18.7410, equal_weights 17.0021, exhaustive_selection 6.7831, forward_selection 7.6262, learned_weights 17.0740, stacking 15.9317, threshold 4.4329, top_k 6.9511 | 24883200 | – |
| 8 | – | – | 38.8775 | 6.9930 | – | – | – |
| 9 | – | – | 0.0826 | 5.0708 | – | 3383296 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

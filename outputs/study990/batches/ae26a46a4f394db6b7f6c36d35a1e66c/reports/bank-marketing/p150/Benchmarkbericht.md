# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62651 | 0.89052 |
| 2 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 3 | bank-marketing | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62629 | 0.89185 |
| 3 | bank-marketing | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62629 | 0.89185 |
| 3 | bank-marketing | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62629 | 0.89185 |
| 3 | bank-marketing | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62629 | 0.89185 |
| 3 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47181 | 0.88322 |
| 3 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62629 | 0.89185 |
| 3 | bank-marketing | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62629 | 0.89185 |
| 3 | bank-marketing | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59428 | 0.89097 |
| 3 | bank-marketing | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61690 | 0.89063 |
| 3 | bank-marketing | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62629 | 0.89185 |
| 3 | bank-marketing | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62629 | 0.89185 |
| 4 | bank-marketing | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61440 | 0.89108 |
| 5 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 6 | bank-marketing | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61440 | 0.89108 |
| 6 | bank-marketing | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61440 | 0.89108 |
| 6 | bank-marketing | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61440 | 0.89108 |
| 6 | bank-marketing | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61440 | 0.89108 |
| 6 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46893 | 0.88300 |
| 6 | bank-marketing | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46987 | 0.88300 |
| 6 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61440 | 0.89108 |
| 6 | bank-marketing | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61440 | 0.89108 |
| 6 | bank-marketing | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59059 | 0.89285 |
| 6 | bank-marketing | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61478 | 0.89097 |
| 6 | bank-marketing | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.57150 | 0.88997 |
| 6 | bank-marketing | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61440 | 0.89108 |
| 7 | bank-marketing | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62651 | 0.89052 |
| 7 | bank-marketing | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62651 | 0.89052 |
| 7 | bank-marketing | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62651 | 0.89052 |
| 7 | bank-marketing | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62651 | 0.89052 |
| 7 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46987 | 0.88300 |
| 7 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62651 | 0.89052 |
| 7 | bank-marketing | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62651 | 0.89052 |
| 7 | bank-marketing | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59642 | 0.89085 |
| 7 | bank-marketing | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62105 | 0.89196 |
| 7 | bank-marketing | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58407 | 0.89130 |
| 7 | bank-marketing | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62651 | 0.89052 |
| 8 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 9 | bank-marketing | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62629 | 0.89185 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.01793 | -0.00387 |
| 3 | backward_elimination | 2 | paired | -0.01887 | -0.00177 |
| 3 | best_party | 2 | paired | -0.01887 | -0.00177 |
| 3 | cost_aware | 2 | paired | -0.01887 | -0.00177 |
| 3 | diversity_selection | 2 | paired | -0.01887 | -0.00177 |
| 3 | dynamic_selection | 2 | paired | -0.17623 | -0.01062 |
| 3 | equal_weights | 2 | paired | -0.17335 | -0.01039 |
| 3 | exhaustive_selection | 2 | paired | -0.01887 | -0.00177 |
| 3 | forward_selection | 2 | paired | -0.01887 | -0.00177 |
| 3 | learned_weights | 2 | paired | -0.05088 | -0.00265 |
| 3 | stacking | 2 | paired | -0.02826 | -0.00299 |
| 3 | threshold | 2 | paired | -0.01887 | -0.00177 |
| 3 | top_k | 2 | paired | -0.01887 | -0.00177 |
| 4 | – | 5 | paired | -0.01348 | +0.00022 |
| 6 | backward_elimination | 5 | paired | -0.01348 | +0.00022 |
| 6 | best_party | 5 | paired | -0.01348 | +0.00022 |
| 6 | cost_aware | 5 | paired | -0.01348 | +0.00022 |
| 6 | diversity_selection | 5 | paired | -0.01348 | +0.00022 |
| 6 | dynamic_selection | 5 | paired | -0.15895 | -0.00785 |
| 6 | equal_weights | 5 | paired | -0.15801 | -0.00785 |
| 6 | exhaustive_selection | 5 | paired | -0.01348 | +0.00022 |
| 6 | forward_selection | 5 | paired | -0.01348 | +0.00022 |
| 6 | learned_weights | 5 | paired | -0.03729 | +0.00199 |
| 6 | stacking | 5 | paired | -0.01310 | +0.00011 |
| 6 | threshold | 5 | paired | -0.05638 | -0.00088 |
| 6 | top_k | 5 | paired | -0.01348 | +0.00022 |
| 7 | backward_elimination | 8 | paired | -0.01793 | -0.00387 |
| 7 | best_party | 8 | paired | -0.01793 | -0.00387 |
| 7 | cost_aware | 8 | paired | -0.01793 | -0.00387 |
| 7 | diversity_selection | 8 | paired | -0.01793 | -0.00387 |
| 7 | dynamic_selection | 8 | paired | -0.17551 | -0.01139 |
| 7 | equal_weights | 8 | paired | -0.17457 | -0.01139 |
| 7 | exhaustive_selection | 8 | paired | -0.01793 | -0.00387 |
| 7 | forward_selection | 8 | paired | -0.01793 | -0.00387 |
| 7 | learned_weights | 8 | paired | -0.04803 | -0.00354 |
| 7 | stacking | 8 | paired | -0.02340 | -0.00243 |
| 7 | threshold | 8 | paired | -0.06038 | -0.00310 |
| 7 | top_k | 8 | paired | -0.01793 | -0.00387 |
| 9 | – | 2 | paired | -0.01887 | -0.00177 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01676 | -0.00181 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04540 | -0.00140 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01676 | -0.00181 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01676 | -0.00181 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01676 | -0.00181 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01676 | -0.00181 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01676 | -0.00181 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02159 | -0.00177 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04521 | -0.00192 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.16864 | -0.00988 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01676 | -0.00181 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.17023 | -0.00995 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01676 | -0.00181 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0170 | 0.0408 | – | 425984 | – |
| 2 | – | – | 0.4634 | 0.0629 | – | – | – |
| 3 | – | – | 0.7366 | – | backward_elimination 0.0629, best_party 0.0498, cost_aware 0.0493, diversity_selection 0.0295, dynamic_selection 0.1458, equal_weights 0.1741, exhaustive_selection 0.0404, forward_selection 0.0431, learned_weights 0.1696, stacking 0.2114, threshold 0.0444, top_k 0.0397 | 5550080 | – |
| 4 | – | – | 0.0339 | 0.0370 | – | 65536 | – |
| 5 | – | – | 0.8139 | 0.0568 | – | – | – |
| 6 | – | – | 0.7269 | – | backward_elimination 0.0516, best_party 0.0419, cost_aware 0.0433, diversity_selection 0.0453, dynamic_selection 0.1855, equal_weights 0.1893, exhaustive_selection 0.0414, forward_selection 0.0510, learned_weights 0.1670, stacking 0.1781, threshold 0.0754, top_k 0.0701 | 5967872 | – |
| 7 | – | – | 0.6703 | – | backward_elimination 0.0742, best_party 0.0557, cost_aware 0.0437, diversity_selection 0.0532, dynamic_selection 0.1957, equal_weights 0.2159, exhaustive_selection 0.0362, forward_selection 0.0298, learned_weights 0.1708, stacking 0.1747, threshold 0.1213, top_k 0.0407 | 180224 | – |
| 8 | – | – | 0.4249 | 0.0529 | – | – | – |
| 9 | – | – | 0.0146 | 0.0376 | – | 618496 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

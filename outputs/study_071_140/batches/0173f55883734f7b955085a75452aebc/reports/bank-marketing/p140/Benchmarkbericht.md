# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62268 | 0.89052 |
| 2 | bank-marketing | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62268 | 0.89052 |
| 2 | bank-marketing | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62268 | 0.89052 |
| 2 | bank-marketing | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62268 | 0.89052 |
| 2 | bank-marketing | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62268 | 0.89052 |
| 2 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46987 | 0.88300 |
| 2 | bank-marketing | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48035 | 0.88400 |
| 2 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62268 | 0.89052 |
| 2 | bank-marketing | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62268 | 0.89052 |
| 2 | bank-marketing | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59041 | 0.89008 |
| 2 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62570 | 0.89063 |
| 2 | bank-marketing | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62268 | 0.89052 |
| 2 | bank-marketing | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62268 | 0.89052 |
| 3 | bank-marketing | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61859 | 0.89119 |
| 3 | bank-marketing | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61859 | 0.89119 |
| 3 | bank-marketing | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61859 | 0.89119 |
| 3 | bank-marketing | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61859 | 0.89119 |
| 3 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49602 | 0.88544 |
| 3 | bank-marketing | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51057 | 0.88599 |
| 3 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61859 | 0.89119 |
| 3 | bank-marketing | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61859 | 0.89119 |
| 3 | bank-marketing | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59759 | 0.89041 |
| 3 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62490 | 0.89152 |
| 3 | bank-marketing | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61859 | 0.89119 |
| 3 | bank-marketing | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61859 | 0.89119 |
| 4 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 5 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 6 | bank-marketing | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60962 | 0.89141 |
| 7 | bank-marketing | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60962 | 0.89141 |
| 7 | bank-marketing | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60962 | 0.89141 |
| 7 | bank-marketing | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60962 | 0.89141 |
| 7 | bank-marketing | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60962 | 0.89141 |
| 7 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47278 | 0.88334 |
| 7 | bank-marketing | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48212 | 0.88389 |
| 7 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60962 | 0.89141 |
| 7 | bank-marketing | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60962 | 0.89141 |
| 7 | bank-marketing | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59069 | 0.89085 |
| 7 | bank-marketing | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60893 | 0.88997 |
| 7 | bank-marketing | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60962 | 0.89141 |
| 7 | bank-marketing | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60962 | 0.89141 |
| 8 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 9 | bank-marketing | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61859 | 0.89119 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.02177 | -0.00387 |
| 2 | backward_elimination | 8 | paired | -0.02177 | -0.00387 |
| 2 | best_party | 8 | paired | -0.02177 | -0.00387 |
| 2 | cost_aware | 8 | paired | -0.02177 | -0.00387 |
| 2 | diversity_selection | 8 | paired | -0.02177 | -0.00387 |
| 2 | dynamic_selection | 8 | paired | -0.17457 | -0.01139 |
| 2 | equal_weights | 8 | paired | -0.16409 | -0.01039 |
| 2 | exhaustive_selection | 8 | paired | -0.02177 | -0.00387 |
| 2 | forward_selection | 8 | paired | -0.02177 | -0.00387 |
| 2 | learned_weights | 8 | paired | -0.05404 | -0.00431 |
| 2 | stacking | 8 | paired | -0.01874 | -0.00376 |
| 2 | threshold | 8 | paired | -0.02177 | -0.00387 |
| 2 | top_k | 8 | paired | -0.02177 | -0.00387 |
| 3 | backward_elimination | 4 | paired | -0.02657 | -0.00243 |
| 3 | best_party | 4 | paired | -0.02657 | -0.00243 |
| 3 | cost_aware | 4 | paired | -0.02657 | -0.00243 |
| 3 | diversity_selection | 4 | paired | -0.02657 | -0.00243 |
| 3 | dynamic_selection | 4 | paired | -0.14914 | -0.00818 |
| 3 | equal_weights | 4 | paired | -0.13459 | -0.00763 |
| 3 | exhaustive_selection | 4 | paired | -0.02657 | -0.00243 |
| 3 | forward_selection | 4 | paired | -0.02657 | -0.00243 |
| 3 | learned_weights | 4 | paired | -0.04757 | -0.00321 |
| 3 | stacking | 4 | paired | -0.02026 | -0.00210 |
| 3 | threshold | 4 | paired | -0.02657 | -0.00243 |
| 3 | top_k | 4 | paired | -0.02657 | -0.00243 |
| 6 | – | 5 | paired | -0.01827 | +0.00055 |
| 7 | backward_elimination | 5 | paired | -0.01827 | +0.00055 |
| 7 | best_party | 5 | paired | -0.01827 | +0.00055 |
| 7 | cost_aware | 5 | paired | -0.01827 | +0.00055 |
| 7 | diversity_selection | 5 | paired | -0.01827 | +0.00055 |
| 7 | dynamic_selection | 5 | paired | -0.15511 | -0.00752 |
| 7 | equal_weights | 5 | paired | -0.14576 | -0.00697 |
| 7 | exhaustive_selection | 5 | paired | -0.01827 | +0.00055 |
| 7 | forward_selection | 5 | paired | -0.01827 | +0.00055 |
| 7 | learned_weights | 5 | paired | -0.03719 | +0.00000 |
| 7 | stacking | 5 | paired | -0.01895 | -0.00088 |
| 7 | threshold | 5 | paired | -0.01827 | +0.00055 |
| 7 | top_k | 5 | paired | -0.01827 | +0.00055 |
| 9 | – | 4 | paired | -0.02657 | -0.00243 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.15961 | -0.00903 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02220 | -0.00192 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01932 | -0.00225 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02220 | -0.00192 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02220 | -0.00192 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02220 | -0.00192 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.14815 | -0.00833 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02220 | -0.00192 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02220 | -0.00192 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02220 | -0.00192 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02220 | -0.00192 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04626 | -0.00251 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02220 | -0.00192 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0037 | 0.0208 | – | – | – |
| 2 | – | – | 0.2997 | – | backward_elimination 0.0164, best_party 0.0153, cost_aware 0.0148, diversity_selection 0.0153, dynamic_selection 0.0437, equal_weights 0.0427, exhaustive_selection 0.0157, forward_selection 0.0152, learned_weights 0.0428, stacking 0.0428, threshold 0.0149, top_k 0.0151 | – | – |
| 3 | – | – | 0.2971 | – | backward_elimination 0.0179, best_party 0.0171, cost_aware 0.0174, diversity_selection 0.0175, dynamic_selection 0.0448, equal_weights 0.0428, exhaustive_selection 0.0207, forward_selection 0.0166, learned_weights 0.0430, stacking 0.0417, threshold 0.0169, top_k 0.0168 | – | – |
| 4 | – | – | 0.2925 | 0.0294 | – | – | – |
| 5 | – | – | 0.3043 | 0.0294 | – | – | – |
| 6 | – | – | 0.0041 | 0.0208 | – | – | – |
| 7 | – | – | 0.3031 | – | backward_elimination 0.0157, best_party 0.0154, cost_aware 0.0163, diversity_selection 0.0163, dynamic_selection 0.0446, equal_weights 0.0427, exhaustive_selection 0.0163, forward_selection 0.0162, learned_weights 0.0426, stacking 0.0425, threshold 0.0164, top_k 0.0160 | – | – |
| 8 | – | – | 0.2831 | 0.0297 | – | – | – |
| 9 | – | – | 0.0040 | 0.0226 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

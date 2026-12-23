# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50978 | 0.64851 |
| 3 | otto-group | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66509 | 0.75210 |
| 3 | otto-group | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63849 | 0.71962 |
| 3 | otto-group | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66509 | 0.75210 |
| 3 | otto-group | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66509 | 0.75210 |
| 3 | otto-group | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66004 | 0.75945 |
| 3 | otto-group | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66719 | 0.76374 |
| 3 | otto-group | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66509 | 0.75210 |
| 3 | otto-group | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66509 | 0.75210 |
| 3 | otto-group | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66424 | 0.75113 |
| 3 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.73835 | 0.78499 |
| 3 | otto-group | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63849 | 0.71962 |
| 3 | otto-group | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66509 | 0.75210 |
| 4 | otto-group | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67025 | 0.76535 |
| 4 | otto-group | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60943 | 0.71639 |
| 4 | otto-group | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65682 | 0.75040 |
| 4 | otto-group | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67025 | 0.76535 |
| 4 | otto-group | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67262 | 0.76640 |
| 4 | otto-group | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67025 | 0.76535 |
| 4 | otto-group | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67025 | 0.76535 |
| 4 | otto-group | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67025 | 0.76535 |
| 4 | otto-group | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63716 | 0.74531 |
| 4 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.73360 | 0.78911 |
| 4 | otto-group | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60943 | 0.71639 |
| 4 | otto-group | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67025 | 0.76535 |
| 5 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 6 | otto-group | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67033 | 0.76471 |
| 6 | otto-group | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59964 | 0.69748 |
| 6 | otto-group | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67102 | 0.75832 |
| 6 | otto-group | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67033 | 0.76471 |
| 6 | otto-group | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67303 | 0.76422 |
| 6 | otto-group | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67033 | 0.76471 |
| 6 | otto-group | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67033 | 0.76471 |
| 6 | otto-group | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67033 | 0.76471 |
| 6 | otto-group | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67303 | 0.76325 |
| 6 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72873 | 0.78264 |
| 6 | otto-group | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67102 | 0.75832 |
| 6 | otto-group | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67033 | 0.76471 |
| 7 | otto-group | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50875 | 0.62613 |
| 8 | otto-group | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53649 | 0.66193 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.23668 | -0.15053 |
| 3 | backward_elimination | 5 | paired | -0.08137 | -0.04695 |
| 3 | best_party | 5 | paired | -0.10797 | -0.07943 |
| 3 | cost_aware | 5 | paired | -0.08137 | -0.04695 |
| 3 | diversity_selection | 5 | paired | -0.08137 | -0.04695 |
| 3 | dynamic_selection | 5 | paired | -0.08642 | -0.03959 |
| 3 | equal_weights | 5 | paired | -0.07927 | -0.03531 |
| 3 | exhaustive_selection | 5 | paired | -0.08137 | -0.04695 |
| 3 | forward_selection | 5 | paired | -0.08137 | -0.04695 |
| 3 | learned_weights | 5 | paired | -0.08221 | -0.04792 |
| 3 | stacking | 5 | paired | -0.00811 | -0.01406 |
| 3 | threshold | 5 | paired | -0.10797 | -0.07943 |
| 3 | top_k | 5 | paired | -0.08137 | -0.04695 |
| 4 | backward_elimination | 9 | paired | -0.07757 | -0.03491 |
| 4 | best_party | 9 | paired | -0.13840 | -0.08387 |
| 4 | cost_aware | 9 | paired | -0.09101 | -0.04985 |
| 4 | diversity_selection | 9 | paired | -0.07757 | -0.03491 |
| 4 | dynamic_selection | 9 | paired | -0.07520 | -0.03386 |
| 4 | equal_weights | 9 | paired | -0.07757 | -0.03491 |
| 4 | exhaustive_selection | 9 | paired | -0.07757 | -0.03491 |
| 4 | forward_selection | 9 | paired | -0.07757 | -0.03491 |
| 4 | learned_weights | 9 | paired | -0.11066 | -0.05495 |
| 4 | stacking | 9 | paired | -0.01422 | -0.01115 |
| 4 | threshold | 9 | paired | -0.13840 | -0.08387 |
| 4 | top_k | 9 | paired | -0.07757 | -0.03491 |
| 6 | backward_elimination | 1 | paired | -0.07566 | -0.03321 |
| 6 | best_party | 1 | paired | -0.14635 | -0.10044 |
| 6 | cost_aware | 1 | paired | -0.07496 | -0.03959 |
| 6 | diversity_selection | 1 | paired | -0.07566 | -0.03321 |
| 6 | dynamic_selection | 1 | paired | -0.07296 | -0.03369 |
| 6 | equal_weights | 1 | paired | -0.07566 | -0.03321 |
| 6 | exhaustive_selection | 1 | paired | -0.07566 | -0.03321 |
| 6 | forward_selection | 1 | paired | -0.07566 | -0.03321 |
| 6 | learned_weights | 1 | paired | -0.07295 | -0.03466 |
| 6 | stacking | 1 | paired | -0.01726 | -0.01527 |
| 6 | threshold | 1 | paired | -0.07496 | -0.03959 |
| 6 | top_k | 1 | paired | -0.07566 | -0.03321 |
| 7 | – | 9 | paired | -0.23907 | -0.17413 |
| 8 | – | 1 | paired | -0.20950 | -0.13599 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07820 | -0.03835 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07820 | -0.03835 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07820 | -0.03835 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07750 | -0.03448 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.13090 | -0.08791 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07820 | -0.03835 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07820 | -0.03835 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01320 | -0.01349 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.22842 | -0.15355 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.10711 | -0.06763 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08861 | -0.04584 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08245 | -0.04546 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07819 | -0.03571 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.2576 | 0.1163 | – | – | – |
| 2 | – | – | 0.0155 | 0.1001 | – | – | – |
| 3 | – | – | 5.2093 | – | backward_elimination 0.2140, best_party 0.1115, cost_aware 0.2098, diversity_selection 0.2149, dynamic_selection 0.3125, equal_weights 0.2779, exhaustive_selection 0.1875, forward_selection 0.1871, learned_weights 0.2851, stacking 0.3159, threshold 0.1018, top_k 0.2148 | – | – |
| 4 | – | – | 5.4549 | – | backward_elimination 0.3000, best_party 0.0930, cost_aware 0.1836, diversity_selection 0.2889, dynamic_selection 0.2918, equal_weights 0.3066, exhaustive_selection 0.3021, forward_selection 0.2980, learned_weights 0.2896, stacking 0.3027, threshold 0.1028, top_k 0.2971 | – | – |
| 5 | – | – | 4.7171 | 0.1192 | – | – | – |
| 6 | – | – | 5.4718 | – | backward_elimination 0.2777, best_party 0.0941, cost_aware 0.1863, diversity_selection 0.2761, dynamic_selection 0.2798, equal_weights 0.2743, exhaustive_selection 0.2689, forward_selection 0.2628, learned_weights 0.2727, stacking 0.2834, threshold 0.1958, top_k 0.2747 | – | – |
| 7 | – | – | 0.0166 | 0.1019 | – | – | – |
| 8 | – | – | 0.0152 | 0.1036 | – | – | – |
| 9 | – | – | 4.2212 | 0.1168 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

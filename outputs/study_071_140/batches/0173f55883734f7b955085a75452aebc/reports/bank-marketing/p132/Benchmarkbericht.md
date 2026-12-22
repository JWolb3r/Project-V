# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59939 | 0.89052 |
| 2 | bank-marketing | xgboost | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57035 | 0.88510 |
| 3 | bank-marketing | xgboost | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59939 | 0.89052 |
| 3 | bank-marketing | xgboost | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59939 | 0.89052 |
| 3 | bank-marketing | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59939 | 0.89052 |
| 3 | bank-marketing | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59939 | 0.89052 |
| 3 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47658 | 0.88367 |
| 3 | bank-marketing | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50729 | 0.88599 |
| 3 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59939 | 0.89052 |
| 3 | bank-marketing | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59939 | 0.89052 |
| 3 | bank-marketing | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57939 | 0.88920 |
| 3 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62752 | 0.89318 |
| 3 | bank-marketing | xgboost | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59136 | 0.89196 |
| 3 | bank-marketing | xgboost | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59939 | 0.89052 |
| 4 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 5 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 6 | bank-marketing | xgboost | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59447 | 0.89063 |
| 6 | bank-marketing | xgboost | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59447 | 0.89063 |
| 6 | bank-marketing | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59447 | 0.89063 |
| 6 | bank-marketing | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59447 | 0.89063 |
| 6 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49860 | 0.88544 |
| 6 | bank-marketing | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52363 | 0.88765 |
| 6 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59447 | 0.89063 |
| 6 | bank-marketing | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59447 | 0.89063 |
| 6 | bank-marketing | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53758 | 0.88897 |
| 6 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60987 | 0.89119 |
| 6 | bank-marketing | xgboost | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56689 | 0.89052 |
| 6 | bank-marketing | xgboost | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59447 | 0.89063 |
| 7 | bank-marketing | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60518 | 0.89218 |
| 7 | bank-marketing | xgboost | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60518 | 0.89218 |
| 7 | bank-marketing | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60518 | 0.89218 |
| 7 | bank-marketing | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60518 | 0.89218 |
| 7 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50845 | 0.88654 |
| 7 | bank-marketing | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52033 | 0.88743 |
| 7 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60518 | 0.89218 |
| 7 | bank-marketing | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60518 | 0.89218 |
| 7 | bank-marketing | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57084 | 0.89185 |
| 7 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61094 | 0.89163 |
| 7 | bank-marketing | xgboost | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60518 | 0.89218 |
| 7 | bank-marketing | xgboost | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60518 | 0.89218 |
| 8 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 9 | bank-marketing | xgboost | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50319 | 0.88168 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.04506 | -0.00387 |
| 2 | – | 5 | paired | -0.05753 | -0.00575 |
| 3 | backward_elimination | 8 | paired | -0.04506 | -0.00387 |
| 3 | best_party | 8 | paired | -0.04506 | -0.00387 |
| 3 | cost_aware | 8 | paired | -0.04506 | -0.00387 |
| 3 | diversity_selection | 8 | paired | -0.04506 | -0.00387 |
| 3 | dynamic_selection | 8 | paired | -0.16787 | -0.01073 |
| 3 | equal_weights | 8 | paired | -0.13715 | -0.00840 |
| 3 | exhaustive_selection | 8 | paired | -0.04506 | -0.00387 |
| 3 | forward_selection | 8 | paired | -0.04506 | -0.00387 |
| 3 | learned_weights | 8 | paired | -0.06506 | -0.00520 |
| 3 | stacking | 8 | paired | -0.01693 | -0.00122 |
| 3 | threshold | 8 | paired | -0.05309 | -0.00243 |
| 3 | top_k | 8 | paired | -0.04506 | -0.00387 |
| 6 | backward_elimination | 5 | paired | -0.03341 | -0.00022 |
| 6 | best_party | 5 | paired | -0.03341 | -0.00022 |
| 6 | cost_aware | 5 | paired | -0.03341 | -0.00022 |
| 6 | diversity_selection | 5 | paired | -0.03341 | -0.00022 |
| 6 | dynamic_selection | 5 | paired | -0.12929 | -0.00542 |
| 6 | equal_weights | 5 | paired | -0.10425 | -0.00321 |
| 6 | exhaustive_selection | 5 | paired | -0.03341 | -0.00022 |
| 6 | forward_selection | 5 | paired | -0.03341 | -0.00022 |
| 6 | learned_weights | 5 | paired | -0.09030 | -0.00188 |
| 6 | stacking | 5 | paired | -0.01801 | +0.00033 |
| 6 | threshold | 5 | paired | -0.06099 | -0.00033 |
| 6 | top_k | 5 | paired | -0.03341 | -0.00022 |
| 7 | backward_elimination | 4 | paired | -0.03998 | -0.00144 |
| 7 | best_party | 4 | paired | -0.03998 | -0.00144 |
| 7 | cost_aware | 4 | paired | -0.03998 | -0.00144 |
| 7 | diversity_selection | 4 | paired | -0.03998 | -0.00144 |
| 7 | dynamic_selection | 4 | paired | -0.13671 | -0.00708 |
| 7 | equal_weights | 4 | paired | -0.12483 | -0.00619 |
| 7 | exhaustive_selection | 4 | paired | -0.03998 | -0.00144 |
| 7 | forward_selection | 4 | paired | -0.03998 | -0.00144 |
| 7 | learned_weights | 4 | paired | -0.07432 | -0.00177 |
| 7 | stacking | 4 | paired | -0.03423 | -0.00199 |
| 7 | threshold | 4 | paired | -0.03998 | -0.00144 |
| 7 | top_k | 4 | paired | -0.03998 | -0.00144 |
| 9 | – | 4 | paired | -0.14197 | -0.01194 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05135 | -0.00140 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03948 | -0.00184 |
| xgboost | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08152 | -0.00719 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03948 | -0.00184 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03948 | -0.00184 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14462 | -0.00774 |
| xgboost | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02305 | -0.00096 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07656 | -0.00295 |
| xgboost | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03948 | -0.00184 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03948 | -0.00184 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03948 | -0.00184 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12208 | -0.00593 |
| xgboost | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03948 | -0.00184 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0043 | 0.0206 | – | – | – |
| 2 | – | – | 0.0040 | 0.0189 | – | – | – |
| 3 | – | – | 0.3041 | – | backward_elimination 0.0175, best_party 0.0156, cost_aware 0.0154, diversity_selection 0.0154, dynamic_selection 0.0445, equal_weights 0.0428, exhaustive_selection 0.0148, forward_selection 0.0147, learned_weights 0.0429, stacking 0.0418, threshold 0.0275, top_k 0.0148 | – | – |
| 4 | – | – | 0.2848 | 0.0306 | – | – | – |
| 5 | – | – | 0.3048 | 0.0292 | – | – | – |
| 6 | – | – | 0.2995 | – | backward_elimination 0.0160, best_party 0.0155, cost_aware 0.0155, diversity_selection 0.0160, dynamic_selection 0.0442, equal_weights 0.0428, exhaustive_selection 0.0155, forward_selection 0.0159, learned_weights 0.0427, stacking 0.0454, threshold 0.0291, top_k 0.0159 | – | – |
| 7 | – | – | 0.3093 | – | backward_elimination 0.0163, best_party 0.0154, cost_aware 0.0158, diversity_selection 0.0154, dynamic_selection 0.0430, equal_weights 0.0425, exhaustive_selection 0.0154, forward_selection 0.0161, learned_weights 0.0450, stacking 0.0426, threshold 0.0154, top_k 0.0153 | – | – |
| 8 | – | – | 0.2793 | 0.0302 | – | – | – |
| 9 | – | – | 0.0043 | 0.0206 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

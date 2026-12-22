# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62763 | 0.89251 |
| 1 | bank-marketing | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62763 | 0.89251 |
| 1 | bank-marketing | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62763 | 0.89251 |
| 1 | bank-marketing | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62763 | 0.89251 |
| 1 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55413 | 0.88986 |
| 1 | bank-marketing | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58811 | 0.89063 |
| 1 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62763 | 0.89251 |
| 1 | bank-marketing | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62763 | 0.89251 |
| 1 | bank-marketing | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61256 | 0.89296 |
| 1 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62652 | 0.89240 |
| 1 | bank-marketing | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58811 | 0.89063 |
| 1 | bank-marketing | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62763 | 0.89251 |
| 2 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 3 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 4 | bank-marketing | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63697 | 0.89285 |
| 5 | bank-marketing | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63697 | 0.89285 |
| 5 | bank-marketing | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63697 | 0.89285 |
| 5 | bank-marketing | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63697 | 0.89285 |
| 5 | bank-marketing | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63697 | 0.89285 |
| 5 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55042 | 0.89041 |
| 5 | bank-marketing | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59476 | 0.89340 |
| 5 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63697 | 0.89285 |
| 5 | bank-marketing | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63697 | 0.89285 |
| 5 | bank-marketing | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63055 | 0.89329 |
| 5 | bank-marketing | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64131 | 0.89439 |
| 5 | bank-marketing | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63697 | 0.89285 |
| 5 | bank-marketing | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63697 | 0.89285 |
| 6 | bank-marketing | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62859 | 0.89141 |
| 6 | bank-marketing | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62859 | 0.89141 |
| 6 | bank-marketing | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62859 | 0.89141 |
| 6 | bank-marketing | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62859 | 0.89141 |
| 6 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47559 | 0.88345 |
| 6 | bank-marketing | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54035 | 0.88875 |
| 6 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62859 | 0.89141 |
| 6 | bank-marketing | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62859 | 0.89141 |
| 6 | bank-marketing | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61474 | 0.89218 |
| 6 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63520 | 0.89185 |
| 6 | bank-marketing | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62859 | 0.89141 |
| 6 | bank-marketing | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62859 | 0.89141 |
| 7 | bank-marketing | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62763 | 0.89251 |
| 8 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 9 | bank-marketing | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62859 | 0.89141 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.01754 | -0.00111 |
| 1 | best_party | 2 | paired | -0.01754 | -0.00111 |
| 1 | cost_aware | 2 | paired | -0.01754 | -0.00111 |
| 1 | diversity_selection | 2 | paired | -0.01754 | -0.00111 |
| 1 | dynamic_selection | 2 | paired | -0.09103 | -0.00376 |
| 1 | equal_weights | 2 | paired | -0.05705 | -0.00299 |
| 1 | exhaustive_selection | 2 | paired | -0.01754 | -0.00111 |
| 1 | forward_selection | 2 | paired | -0.01754 | -0.00111 |
| 1 | learned_weights | 2 | paired | -0.03260 | -0.00066 |
| 1 | stacking | 2 | paired | -0.01864 | -0.00122 |
| 1 | threshold | 2 | paired | -0.05705 | -0.00299 |
| 1 | top_k | 2 | paired | -0.01754 | -0.00111 |
| 4 | – | 8 | paired | -0.00748 | -0.00155 |
| 5 | backward_elimination | 8 | paired | -0.00748 | -0.00155 |
| 5 | best_party | 8 | paired | -0.00748 | -0.00155 |
| 5 | cost_aware | 8 | paired | -0.00748 | -0.00155 |
| 5 | diversity_selection | 8 | paired | -0.00748 | -0.00155 |
| 5 | dynamic_selection | 8 | paired | -0.09403 | -0.00398 |
| 5 | equal_weights | 8 | paired | -0.04969 | -0.00100 |
| 5 | exhaustive_selection | 8 | paired | -0.00748 | -0.00155 |
| 5 | forward_selection | 8 | paired | -0.00748 | -0.00155 |
| 5 | learned_weights | 8 | paired | -0.01390 | -0.00111 |
| 5 | stacking | 8 | paired | -0.00314 | +0.00000 |
| 5 | threshold | 8 | paired | -0.00748 | -0.00155 |
| 5 | top_k | 8 | paired | -0.00748 | -0.00155 |
| 6 | backward_elimination | 3 | paired | +0.00071 | +0.00055 |
| 6 | best_party | 3 | paired | +0.00071 | +0.00055 |
| 6 | cost_aware | 3 | paired | +0.00071 | +0.00055 |
| 6 | diversity_selection | 3 | paired | +0.00071 | +0.00055 |
| 6 | dynamic_selection | 3 | paired | -0.15229 | -0.00741 |
| 6 | equal_weights | 3 | paired | -0.08753 | -0.00210 |
| 6 | exhaustive_selection | 3 | paired | +0.00071 | +0.00055 |
| 6 | forward_selection | 3 | paired | +0.00071 | +0.00055 |
| 6 | learned_weights | 3 | paired | -0.01314 | +0.00133 |
| 6 | stacking | 3 | paired | +0.00732 | +0.00100 |
| 6 | threshold | 3 | paired | +0.00071 | +0.00055 |
| 6 | top_k | 3 | paired | +0.00071 | +0.00055 |
| 7 | – | 2 | paired | -0.01754 | -0.00111 |
| 9 | – | 3 | paired | +0.00071 | +0.00055 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00810 | -0.00070 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01988 | -0.00015 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00810 | -0.00070 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00810 | -0.00070 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00810 | -0.00070 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06476 | -0.00203 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.11245 | -0.00505 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02127 | -0.00133 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00810 | -0.00070 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00810 | -0.00070 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00810 | -0.00070 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00482 | -0.00007 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00810 | -0.00070 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2612 | – | backward_elimination 0.0195, best_party 0.0179, cost_aware 0.0178, diversity_selection 0.0175, dynamic_selection 0.0348, equal_weights 0.0333, exhaustive_selection 0.0183, forward_selection 0.0178, learned_weights 0.0324, stacking 0.0334, threshold 0.0339, top_k 0.0179 | – | – |
| 2 | – | – | 0.2775 | 0.0281 | – | – | – |
| 3 | – | – | 0.3225 | 0.0315 | – | – | – |
| 4 | – | – | 0.0043 | 0.0231 | – | – | – |
| 5 | – | – | 0.2531 | – | backward_elimination 0.0182, best_party 0.0176, cost_aware 0.0180, diversity_selection 0.0174, dynamic_selection 0.0344, equal_weights 0.0326, exhaustive_selection 0.0181, forward_selection 0.0176, learned_weights 0.0338, stacking 0.0344, threshold 0.0177, top_k 0.0183 | – | – |
| 6 | – | – | 0.2611 | – | backward_elimination 0.0178, best_party 0.0178, cost_aware 0.0176, diversity_selection 0.0167, dynamic_selection 0.0350, equal_weights 0.0347, exhaustive_selection 0.0170, forward_selection 0.0175, learned_weights 0.0336, stacking 0.0327, threshold 0.0163, top_k 0.0170 | – | – |
| 7 | – | – | 0.0054 | 0.0240 | – | – | – |
| 8 | – | – | 0.2763 | 0.0284 | – | – | – |
| 9 | – | – | 0.0043 | 0.0222 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

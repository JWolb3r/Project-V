# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68556 | 0.76479 |
| 1 | otto-group | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64637 | 0.73303 |
| 1 | otto-group | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68556 | 0.76479 |
| 1 | otto-group | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68556 | 0.76479 |
| 1 | otto-group | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68031 | 0.76398 |
| 1 | otto-group | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66660 | 0.76002 |
| 1 | otto-group | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68556 | 0.76479 |
| 1 | otto-group | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68556 | 0.76479 |
| 1 | otto-group | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65141 | 0.73675 |
| 1 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72973 | 0.78434 |
| 1 | otto-group | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64637 | 0.73303 |
| 1 | otto-group | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68556 | 0.76479 |
| 2 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 3 | otto-group | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64159 | 0.73222 |
| 4 | otto-group | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63725 | 0.73198 |
| 5 | otto-group | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67414 | 0.76147 |
| 5 | otto-group | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63725 | 0.73198 |
| 5 | otto-group | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67414 | 0.76147 |
| 5 | otto-group | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67414 | 0.76147 |
| 5 | otto-group | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66922 | 0.75889 |
| 5 | otto-group | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67084 | 0.76164 |
| 5 | otto-group | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67414 | 0.76147 |
| 5 | otto-group | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67414 | 0.76147 |
| 5 | otto-group | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64807 | 0.74055 |
| 5 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.74253 | 0.79137 |
| 5 | otto-group | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63725 | 0.73198 |
| 5 | otto-group | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67414 | 0.76147 |
| 6 | otto-group | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68326 | 0.76325 |
| 6 | otto-group | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64159 | 0.73222 |
| 6 | otto-group | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68326 | 0.76325 |
| 6 | otto-group | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68326 | 0.76325 |
| 6 | otto-group | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67973 | 0.76753 |
| 6 | otto-group | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66596 | 0.76463 |
| 6 | otto-group | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68326 | 0.76325 |
| 6 | otto-group | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68326 | 0.76325 |
| 6 | otto-group | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64821 | 0.73748 |
| 6 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.73246 | 0.78854 |
| 6 | otto-group | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64159 | 0.73222 |
| 6 | otto-group | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68326 | 0.76325 |
| 7 | otto-group | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64637 | 0.73303 |
| 8 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.06043 | -0.03313 |
| 1 | best_party | 2 | paired | -0.09962 | -0.06488 |
| 1 | cost_aware | 2 | paired | -0.06043 | -0.03313 |
| 1 | diversity_selection | 2 | paired | -0.06043 | -0.03313 |
| 1 | dynamic_selection | 2 | paired | -0.06568 | -0.03394 |
| 1 | equal_weights | 2 | paired | -0.07939 | -0.03790 |
| 1 | exhaustive_selection | 2 | paired | -0.06043 | -0.03313 |
| 1 | forward_selection | 2 | paired | -0.06043 | -0.03313 |
| 1 | learned_weights | 2 | paired | -0.09458 | -0.06117 |
| 1 | stacking | 2 | paired | -0.01626 | -0.01357 |
| 1 | threshold | 2 | paired | -0.09962 | -0.06488 |
| 1 | top_k | 2 | paired | -0.06043 | -0.03313 |
| 3 | – | 9 | paired | -0.10623 | -0.06803 |
| 4 | – | 8 | paired | -0.10921 | -0.06707 |
| 5 | backward_elimination | 8 | paired | -0.07231 | -0.03757 |
| 5 | best_party | 8 | paired | -0.10921 | -0.06707 |
| 5 | cost_aware | 8 | paired | -0.07231 | -0.03757 |
| 5 | diversity_selection | 8 | paired | -0.07231 | -0.03757 |
| 5 | dynamic_selection | 8 | paired | -0.07724 | -0.04016 |
| 5 | equal_weights | 8 | paired | -0.07562 | -0.03741 |
| 5 | exhaustive_selection | 8 | paired | -0.07231 | -0.03757 |
| 5 | forward_selection | 8 | paired | -0.07231 | -0.03757 |
| 5 | learned_weights | 8 | paired | -0.09839 | -0.05850 |
| 5 | stacking | 8 | paired | -0.00393 | -0.00768 |
| 5 | threshold | 8 | paired | -0.10921 | -0.06707 |
| 5 | top_k | 8 | paired | -0.07231 | -0.03757 |
| 6 | backward_elimination | 9 | paired | -0.06456 | -0.03701 |
| 6 | best_party | 9 | paired | -0.10623 | -0.06803 |
| 6 | cost_aware | 9 | paired | -0.06456 | -0.03701 |
| 6 | diversity_selection | 9 | paired | -0.06456 | -0.03701 |
| 6 | dynamic_selection | 9 | paired | -0.06809 | -0.03272 |
| 6 | equal_weights | 9 | paired | -0.08186 | -0.03563 |
| 6 | exhaustive_selection | 9 | paired | -0.06456 | -0.03701 |
| 6 | forward_selection | 9 | paired | -0.06456 | -0.03701 |
| 6 | learned_weights | 9 | paired | -0.09961 | -0.06278 |
| 6 | stacking | 9 | paired | -0.01536 | -0.01172 |
| 6 | threshold | 9 | paired | -0.10623 | -0.06803 |
| 6 | top_k | 9 | paired | -0.06456 | -0.03701 |
| 7 | – | 2 | paired | -0.09962 | -0.06488 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.10502 | -0.06666 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.09753 | -0.06082 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06577 | -0.03590 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06577 | -0.03590 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06577 | -0.03590 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.07033 | -0.03561 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.10502 | -0.06666 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.07896 | -0.03698 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06577 | -0.03590 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06577 | -0.03590 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.10502 | -0.06666 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01185 | -0.01099 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06577 | -0.03590 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.4159 | – | backward_elimination 0.2627, best_party 0.1262, cost_aware 0.2447, diversity_selection 0.2363, dynamic_selection 0.3109, equal_weights 0.3061, exhaustive_selection 0.1840, forward_selection 0.1843, learned_weights 0.3274, stacking 0.3323, threshold 0.1107, top_k 0.2014 | – | – |
| 2 | – | – | 4.1909 | 0.1267 | – | – | – |
| 3 | – | – | 0.0162 | 0.1017 | – | – | – |
| 4 | – | – | 0.0160 | 0.1048 | – | – | – |
| 5 | – | – | 5.3390 | – | backward_elimination 0.1989, best_party 0.1025, cost_aware 0.1851, diversity_selection 0.2428, dynamic_selection 0.3013, equal_weights 0.2852, exhaustive_selection 0.1822, forward_selection 0.1818, learned_weights 0.2734, stacking 0.2716, threshold 0.0944, top_k 0.1901 | – | – |
| 6 | – | – | 5.4738 | – | backward_elimination 0.2577, best_party 0.1226, cost_aware 0.2003, diversity_selection 0.1994, dynamic_selection 0.2782, equal_weights 0.2720, exhaustive_selection 0.1874, forward_selection 0.1825, learned_weights 0.2844, stacking 0.2734, threshold 0.0916, top_k 0.1820 | – | – |
| 7 | – | – | 0.0160 | 0.1006 | – | – | – |
| 8 | – | – | 4.2975 | 0.1151 | – | – | – |
| 9 | – | – | 4.8648 | 0.1148 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

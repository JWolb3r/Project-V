# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71308 | 0.78200 |
| 2 | otto-group | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69038 | 0.76099 |
| 2 | otto-group | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69038 | 0.76099 |
| 2 | otto-group | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71308 | 0.78200 |
| 2 | otto-group | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69647 | 0.77440 |
| 2 | otto-group | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71308 | 0.78200 |
| 2 | otto-group | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71308 | 0.78200 |
| 2 | otto-group | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71308 | 0.78200 |
| 2 | otto-group | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69506 | 0.76511 |
| 2 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.74630 | 0.79129 |
| 2 | otto-group | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69038 | 0.76099 |
| 2 | otto-group | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71308 | 0.78200 |
| 3 | otto-group | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69634 | 0.76705 |
| 4 | otto-group | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69810 | 0.76834 |
| 5 | otto-group | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71277 | 0.78305 |
| 5 | otto-group | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69634 | 0.76705 |
| 5 | otto-group | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69634 | 0.76705 |
| 5 | otto-group | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71277 | 0.78305 |
| 5 | otto-group | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70946 | 0.78127 |
| 5 | otto-group | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71277 | 0.78305 |
| 5 | otto-group | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71277 | 0.78305 |
| 5 | otto-group | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71277 | 0.78305 |
| 5 | otto-group | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70330 | 0.77271 |
| 5 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.74738 | 0.79759 |
| 5 | otto-group | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69634 | 0.76705 |
| 5 | otto-group | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71277 | 0.78305 |
| 6 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 7 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |
| 8 | otto-group | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71063 | 0.77925 |
| 8 | otto-group | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69810 | 0.76834 |
| 8 | otto-group | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69810 | 0.76834 |
| 8 | otto-group | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71063 | 0.77925 |
| 8 | otto-group | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71131 | 0.78184 |
| 8 | otto-group | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71063 | 0.77925 |
| 8 | otto-group | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71063 | 0.77925 |
| 8 | otto-group | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71063 | 0.77925 |
| 8 | otto-group | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70142 | 0.77165 |
| 8 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.74841 | 0.79598 |
| 8 | otto-group | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69810 | 0.76834 |
| 8 | otto-group | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71063 | 0.77925 |
| 9 | otto-group | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69038 | 0.76099 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.03291 | -0.01592 |
| 2 | best_party | 1 | paired | -0.05561 | -0.03693 |
| 2 | cost_aware | 1 | paired | -0.05561 | -0.03693 |
| 2 | diversity_selection | 1 | paired | -0.03291 | -0.01592 |
| 2 | dynamic_selection | 1 | paired | -0.04952 | -0.02351 |
| 2 | equal_weights | 1 | paired | -0.03291 | -0.01592 |
| 2 | exhaustive_selection | 1 | paired | -0.03291 | -0.01592 |
| 2 | forward_selection | 1 | paired | -0.03291 | -0.01592 |
| 2 | learned_weights | 1 | paired | -0.05093 | -0.03281 |
| 2 | stacking | 1 | paired | +0.00031 | -0.00663 |
| 2 | threshold | 1 | paired | -0.05561 | -0.03693 |
| 2 | top_k | 1 | paired | -0.03291 | -0.01592 |
| 3 | – | 7 | paired | -0.05148 | -0.03321 |
| 4 | – | 6 | paired | -0.04835 | -0.03070 |
| 5 | backward_elimination | 7 | paired | -0.03505 | -0.01721 |
| 5 | best_party | 7 | paired | -0.05148 | -0.03321 |
| 5 | cost_aware | 7 | paired | -0.05148 | -0.03321 |
| 5 | diversity_selection | 7 | paired | -0.03505 | -0.01721 |
| 5 | dynamic_selection | 7 | paired | -0.03837 | -0.01899 |
| 5 | equal_weights | 7 | paired | -0.03505 | -0.01721 |
| 5 | exhaustive_selection | 7 | paired | -0.03505 | -0.01721 |
| 5 | forward_selection | 7 | paired | -0.03505 | -0.01721 |
| 5 | learned_weights | 7 | paired | -0.04452 | -0.02755 |
| 5 | stacking | 7 | paired | -0.00044 | -0.00267 |
| 5 | threshold | 7 | paired | -0.05148 | -0.03321 |
| 5 | top_k | 7 | paired | -0.03505 | -0.01721 |
| 8 | backward_elimination | 6 | paired | -0.03583 | -0.01980 |
| 8 | best_party | 6 | paired | -0.04835 | -0.03070 |
| 8 | cost_aware | 6 | paired | -0.04835 | -0.03070 |
| 8 | diversity_selection | 6 | paired | -0.03583 | -0.01980 |
| 8 | dynamic_selection | 6 | paired | -0.03515 | -0.01721 |
| 8 | equal_weights | 6 | paired | -0.03583 | -0.01980 |
| 8 | exhaustive_selection | 6 | paired | -0.03583 | -0.01980 |
| 8 | forward_selection | 6 | paired | -0.03583 | -0.01980 |
| 8 | learned_weights | 6 | paired | -0.04504 | -0.02739 |
| 8 | stacking | 6 | paired | +0.00196 | -0.00307 |
| 8 | threshold | 6 | paired | -0.04835 | -0.03070 |
| 8 | top_k | 6 | paired | -0.03583 | -0.01980 |
| 9 | – | 1 | paired | -0.05561 | -0.03693 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03460 | -0.01764 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03460 | -0.01764 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03460 | -0.01764 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.05181 | -0.03361 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03460 | -0.01764 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03460 | -0.01764 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03460 | -0.01764 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.05181 | -0.03361 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04683 | -0.02925 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04101 | -0.01990 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.05181 | -0.03361 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.05181 | -0.03361 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00061 | -0.00412 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.6620 | 0.1307 | – | – | – |
| 2 | – | – | 4.9185 | – | backward_elimination 0.2103, best_party 0.1039, cost_aware 0.1059, diversity_selection 0.2063, dynamic_selection 0.2144, equal_weights 0.2307, exhaustive_selection 0.2128, forward_selection 0.2079, learned_weights 0.2016, stacking 0.2095, threshold 0.1061, top_k 0.1935 | – | – |
| 3 | – | – | 0.0175 | 0.1187 | – | – | – |
| 4 | – | – | 0.0273 | 0.2468 | – | – | – |
| 5 | – | – | 5.0212 | – | backward_elimination 0.1918, best_party 0.0976, cost_aware 0.0971, diversity_selection 0.1942, dynamic_selection 0.2023, equal_weights 0.1916, exhaustive_selection 0.2237, forward_selection 0.2015, learned_weights 0.2237, stacking 0.1953, threshold 0.0984, top_k 0.1960 | – | – |
| 6 | – | – | 5.3075 | 0.1472 | – | – | – |
| 7 | – | – | 5.1517 | 0.1421 | – | – | – |
| 8 | – | – | 5.9446 | – | backward_elimination 0.1977, best_party 0.1254, cost_aware 0.1063, diversity_selection 0.2078, dynamic_selection 0.2124, equal_weights 0.2139, exhaustive_selection 0.2115, forward_selection 0.2099, learned_weights 0.2369, stacking 0.2052, threshold 0.0977, top_k 0.1952 | – | – |
| 9 | – | – | 0.0181 | 0.1119 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

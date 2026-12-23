# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37300 | 0.57629 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37300 | 0.57629 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37300 | 0.57629 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37300 | 0.57629 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30492 | 0.56303 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34718 | 0.57839 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37300 | 0.57629 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37300 | 0.57629 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34969 | 0.57966 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.40016 | 0.58769 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34718 | 0.57839 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37300 | 0.57629 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36770 | 0.57628 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36770 | 0.57628 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36770 | 0.57628 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36770 | 0.57628 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.31456 | 0.56988 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35605 | 0.58367 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36770 | 0.57628 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36770 | 0.57628 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35138 | 0.57988 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39722 | 0.58540 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35605 | 0.58367 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36770 | 0.57628 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35494 | 0.56550 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33693 | 0.56288 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37994 | 0.58289 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37994 | 0.58289 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37994 | 0.58289 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37994 | 0.58289 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.31363 | 0.56991 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35620 | 0.58423 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37994 | 0.58289 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37994 | 0.58289 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37433 | 0.58605 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39581 | 0.58961 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35620 | 0.58423 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37994 | 0.58289 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34397 | 0.56350 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 8 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.02253 | -0.01248 |
| 1 | best_party | 7 | paired | -0.02253 | -0.01248 |
| 1 | cost_aware | 7 | paired | -0.02253 | -0.01248 |
| 1 | diversity_selection | 7 | paired | -0.02253 | -0.01248 |
| 1 | dynamic_selection | 7 | paired | -0.09060 | -0.02574 |
| 1 | equal_weights | 7 | paired | -0.04835 | -0.01037 |
| 1 | exhaustive_selection | 7 | paired | -0.02253 | -0.01248 |
| 1 | forward_selection | 7 | paired | -0.02253 | -0.01248 |
| 1 | learned_weights | 7 | paired | -0.04584 | -0.00910 |
| 1 | stacking | 7 | paired | +0.00463 | -0.00108 |
| 1 | threshold | 7 | paired | -0.04835 | -0.01037 |
| 1 | top_k | 7 | paired | -0.02253 | -0.01248 |
| 2 | backward_elimination | 8 | paired | -0.02605 | -0.01601 |
| 2 | best_party | 8 | paired | -0.02605 | -0.01601 |
| 2 | cost_aware | 8 | paired | -0.02605 | -0.01601 |
| 2 | diversity_selection | 8 | paired | -0.02605 | -0.01601 |
| 2 | dynamic_selection | 8 | paired | -0.07919 | -0.02241 |
| 2 | equal_weights | 8 | paired | -0.03770 | -0.00862 |
| 2 | exhaustive_selection | 8 | paired | -0.02605 | -0.01601 |
| 2 | forward_selection | 8 | paired | -0.02605 | -0.01601 |
| 2 | learned_weights | 8 | paired | -0.04237 | -0.01241 |
| 2 | stacking | 8 | paired | +0.00347 | -0.00690 |
| 2 | threshold | 8 | paired | -0.03770 | -0.00862 |
| 2 | top_k | 8 | paired | -0.02605 | -0.01601 |
| 3 | – | 8 | paired | -0.03882 | -0.02680 |
| 4 | – | 7 | paired | -0.05860 | -0.02589 |
| 5 | backward_elimination | 9 | paired | -0.01607 | -0.00730 |
| 5 | best_party | 9 | paired | -0.01607 | -0.00730 |
| 5 | cost_aware | 9 | paired | -0.01607 | -0.00730 |
| 5 | diversity_selection | 9 | paired | -0.01607 | -0.00730 |
| 5 | dynamic_selection | 9 | paired | -0.08238 | -0.02029 |
| 5 | equal_weights | 9 | paired | -0.03981 | -0.00597 |
| 5 | exhaustive_selection | 9 | paired | -0.01607 | -0.00730 |
| 5 | forward_selection | 9 | paired | -0.01607 | -0.00730 |
| 5 | learned_weights | 9 | paired | -0.02168 | -0.00415 |
| 5 | stacking | 9 | paired | -0.00020 | -0.00059 |
| 5 | threshold | 9 | paired | -0.03981 | -0.00597 |
| 5 | top_k | 9 | paired | -0.01607 | -0.00730 |
| 6 | – | 9 | paired | -0.05204 | -0.02670 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02155 | -0.01193 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02155 | -0.01193 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02155 | -0.01193 |
| xgboost | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04982 | -0.02646 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02155 | -0.01193 |
| xgboost | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04196 | -0.00832 |
| xgboost | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02155 | -0.01193 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02155 | -0.01193 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03663 | -0.00855 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08406 | -0.02281 |
| xgboost | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02155 | -0.01193 |
| xgboost | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00263 | -0.00286 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04196 | -0.00832 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.9863 | – | backward_elimination 0.1634, best_party 0.1425, cost_aware 0.1329, diversity_selection 0.1384, dynamic_selection 0.2894, equal_weights 0.2911, exhaustive_selection 0.1458, forward_selection 0.1342, learned_weights 0.2929, stacking 0.2791, threshold 0.3059, top_k 0.1671 | – | – |
| 2 | – | – | 11.6481 | – | backward_elimination 0.1539, best_party 0.1554, cost_aware 0.1439, diversity_selection 0.1415, dynamic_selection 0.2893, equal_weights 0.2832, exhaustive_selection 0.1318, forward_selection 0.1359, learned_weights 0.2857, stacking 0.2961, threshold 0.2828, top_k 0.1309 | – | – |
| 3 | – | – | 0.0155 | 0.1689 | – | – | – |
| 4 | – | – | 0.0148 | 0.1983 | – | – | – |
| 5 | – | – | 11.1601 | – | backward_elimination 0.1263, best_party 0.1292, cost_aware 0.1346, diversity_selection 0.1304, dynamic_selection 0.2805, equal_weights 0.2855, exhaustive_selection 0.1287, forward_selection 0.1314, learned_weights 0.2906, stacking 0.2912, threshold 0.2816, top_k 0.1364 | – | – |
| 6 | – | – | 0.0251 | 0.1816 | – | – | – |
| 7 | – | – | 11.0561 | 0.3015 | – | – | – |
| 8 | – | – | 11.7431 | 0.2762 | – | – | – |
| 9 | – | – | 15.6562 | 0.7915 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

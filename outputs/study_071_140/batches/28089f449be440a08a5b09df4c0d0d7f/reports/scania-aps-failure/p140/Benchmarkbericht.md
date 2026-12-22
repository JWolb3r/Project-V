# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90277 | 0.99206 |
| 2 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90099 | 0.99200 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90277 | 0.99206 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90277 | 0.99206 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90099 | 0.99200 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89477 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90099 | 0.99200 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90099 | 0.99200 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90099 | 0.99200 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90872 | 0.99262 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90220 | 0.99206 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90099 | 0.99200 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90099 | 0.99200 |
| 4 | scania-aps-failure | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88363 | 0.99062 |
| 5 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89266 | 0.99125 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89266 | 0.99125 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89266 | 0.99125 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89266 | 0.99125 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88736 | 0.99125 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89541 | 0.99175 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89266 | 0.99125 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89266 | 0.99125 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90220 | 0.99206 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90728 | 0.99238 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89541 | 0.99175 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89266 | 0.99125 |
| 7 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |
| 8 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90073 | 0.99206 |
| 8 | scania-aps-failure | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87594 | 0.99013 |
| 8 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87594 | 0.99013 |
| 8 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90073 | 0.99206 |
| 8 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88834 | 0.99131 |
| 8 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90073 | 0.99206 |
| 8 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90073 | 0.99206 |
| 8 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90073 | 0.99206 |
| 8 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90229 | 0.99219 |
| 8 | scania-aps-failure | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91016 | 0.99269 |
| 8 | scania-aps-failure | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90073 | 0.99206 |
| 8 | scania-aps-failure | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90073 | 0.99206 |
| 9 | scania-aps-failure | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89266 | 0.99125 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.01506 | -0.00106 |
| 3 | backward_elimination | 2 | paired | -0.01685 | -0.00113 |
| 3 | best_party | 2 | paired | -0.01506 | -0.00106 |
| 3 | cost_aware | 2 | paired | -0.01506 | -0.00106 |
| 3 | diversity_selection | 2 | paired | -0.01685 | -0.00113 |
| 3 | dynamic_selection | 2 | paired | -0.02306 | -0.00138 |
| 3 | equal_weights | 2 | paired | -0.01685 | -0.00113 |
| 3 | exhaustive_selection | 2 | paired | -0.01685 | -0.00113 |
| 3 | forward_selection | 2 | paired | -0.01685 | -0.00113 |
| 3 | learned_weights | 2 | paired | -0.00911 | -0.00050 |
| 3 | stacking | 2 | paired | -0.01564 | -0.00106 |
| 3 | threshold | 2 | paired | -0.01685 | -0.00113 |
| 3 | top_k | 2 | paired | -0.01685 | -0.00113 |
| 4 | – | 5 | paired | -0.03253 | -0.00250 |
| 6 | backward_elimination | 7 | paired | -0.01713 | -0.00138 |
| 6 | best_party | 7 | paired | -0.01713 | -0.00138 |
| 6 | cost_aware | 7 | paired | -0.01713 | -0.00138 |
| 6 | diversity_selection | 7 | paired | -0.01713 | -0.00138 |
| 6 | dynamic_selection | 7 | paired | -0.02244 | -0.00138 |
| 6 | equal_weights | 7 | paired | -0.01438 | -0.00087 |
| 6 | exhaustive_selection | 7 | paired | -0.01713 | -0.00138 |
| 6 | forward_selection | 7 | paired | -0.01713 | -0.00138 |
| 6 | learned_weights | 7 | paired | -0.00760 | -0.00056 |
| 6 | stacking | 7 | paired | -0.00251 | -0.00025 |
| 6 | threshold | 7 | paired | -0.01438 | -0.00087 |
| 6 | top_k | 7 | paired | -0.01713 | -0.00138 |
| 8 | backward_elimination | 5 | paired | -0.01542 | -0.00106 |
| 8 | best_party | 5 | paired | -0.04021 | -0.00300 |
| 8 | cost_aware | 5 | paired | -0.04021 | -0.00300 |
| 8 | diversity_selection | 5 | paired | -0.01542 | -0.00106 |
| 8 | dynamic_selection | 5 | paired | -0.02782 | -0.00181 |
| 8 | equal_weights | 5 | paired | -0.01542 | -0.00106 |
| 8 | exhaustive_selection | 5 | paired | -0.01542 | -0.00106 |
| 8 | forward_selection | 5 | paired | -0.01542 | -0.00106 |
| 8 | learned_weights | 5 | paired | -0.01386 | -0.00094 |
| 8 | stacking | 5 | paired | -0.00599 | -0.00044 |
| 8 | threshold | 5 | paired | -0.01542 | -0.00106 |
| 8 | top_k | 5 | paired | -0.01542 | -0.00106 |
| 9 | – | 7 | paired | -0.01713 | -0.00138 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01647 | -0.00119 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02414 | -0.00181 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02414 | -0.00181 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00805 | -0.00058 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02158 | -0.00165 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01647 | -0.00119 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02444 | -0.00152 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01555 | -0.00102 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01555 | -0.00102 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01647 | -0.00119 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01019 | -0.00067 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01647 | -0.00119 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01647 | -0.00119 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0089 | 0.0447 | – | – | – |
| 2 | – | – | 3.5831 | 0.1182 | – | – | – |
| 3 | – | – | 2.9302 | – | backward_elimination 0.1294, best_party 0.0336, cost_aware 0.0373, diversity_selection 0.1080, dynamic_selection 0.1081, equal_weights 0.1013, exhaustive_selection 0.1002, forward_selection 0.0998, learned_weights 0.0999, stacking 0.1001, threshold 0.1012, top_k 0.1063 | – | – |
| 4 | – | – | 0.0102 | 0.0477 | – | – | – |
| 5 | – | – | 3.4733 | 0.0942 | – | – | – |
| 6 | – | – | 3.0647 | – | backward_elimination 0.0367, best_party 0.0362, cost_aware 0.0333, diversity_selection 0.0332, dynamic_selection 0.1193, equal_weights 0.1050, exhaustive_selection 0.0329, forward_selection 0.0334, learned_weights 0.0989, stacking 0.1008, threshold 0.1027, top_k 0.0329 | – | – |
| 7 | – | – | 3.6471 | 0.1068 | – | – | – |
| 8 | – | – | 2.9458 | – | backward_elimination 0.1140, best_party 0.0348, cost_aware 0.0347, diversity_selection 0.0982, dynamic_selection 0.0985, equal_weights 0.0969, exhaustive_selection 0.0983, forward_selection 0.0985, learned_weights 0.1012, stacking 0.1020, threshold 0.0971, top_k 0.1091 | – | – |
| 9 | – | – | 0.0089 | 0.0437 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

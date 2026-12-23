# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48323 | 0.76016 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48323 | 0.76016 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48323 | 0.76016 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48323 | 0.76016 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33510 | 0.69625 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39313 | 0.73631 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48323 | 0.76016 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48323 | 0.76016 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50246 | 0.76354 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47394 | 0.76367 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49575 | 0.76437 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48323 | 0.76016 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31694 | 0.67720 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.44902 | 0.74734 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48040 | 0.75197 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.44902 | 0.74734 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48040 | 0.75197 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48040 | 0.75197 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35040 | 0.70793 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40202 | 0.75069 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48040 | 0.75197 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48040 | 0.75197 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46123 | 0.74911 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45423 | 0.77109 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48040 | 0.75197 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48040 | 0.75197 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45208 | 0.74469 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50308 | 0.75535 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50308 | 0.75535 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50308 | 0.75535 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33822 | 0.69364 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.38588 | 0.73480 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45208 | 0.74469 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50308 | 0.75535 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49256 | 0.76158 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.44938 | 0.75773 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49554 | 0.76173 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45208 | 0.74469 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32623 | 0.67615 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.03194 | -0.00190 |
| 1 | best_party | 9 | paired | -0.03194 | -0.00190 |
| 1 | cost_aware | 9 | paired | -0.03194 | -0.00190 |
| 1 | diversity_selection | 9 | paired | -0.03194 | -0.00190 |
| 1 | dynamic_selection | 9 | paired | -0.18007 | -0.06581 |
| 1 | equal_weights | 9 | paired | -0.12204 | -0.02575 |
| 1 | exhaustive_selection | 9 | paired | -0.03194 | -0.00190 |
| 1 | forward_selection | 9 | paired | -0.03194 | -0.00190 |
| 1 | learned_weights | 9 | paired | -0.01271 | +0.00147 |
| 1 | stacking | 9 | paired | -0.04123 | +0.00160 |
| 1 | threshold | 9 | paired | -0.01942 | +0.00231 |
| 1 | top_k | 9 | paired | -0.03194 | -0.00190 |
| 2 | – | 5 | paired | -0.20359 | -0.08370 |
| 3 | – | 8 | paired | -0.07233 | -0.01392 |
| 4 | backward_elimination | 8 | paired | -0.04095 | -0.00928 |
| 4 | best_party | 8 | paired | -0.07233 | -0.01392 |
| 4 | cost_aware | 8 | paired | -0.04095 | -0.00928 |
| 4 | diversity_selection | 8 | paired | -0.04095 | -0.00928 |
| 4 | dynamic_selection | 8 | paired | -0.17096 | -0.05333 |
| 4 | equal_weights | 8 | paired | -0.11933 | -0.01057 |
| 4 | exhaustive_selection | 8 | paired | -0.04095 | -0.00928 |
| 4 | forward_selection | 8 | paired | -0.04095 | -0.00928 |
| 4 | learned_weights | 8 | paired | -0.06012 | -0.01215 |
| 4 | stacking | 8 | paired | -0.06713 | +0.00983 |
| 4 | threshold | 8 | paired | -0.04095 | -0.00928 |
| 4 | top_k | 8 | paired | -0.04095 | -0.00928 |
| 6 | backward_elimination | 5 | paired | -0.06845 | -0.01621 |
| 6 | best_party | 5 | paired | -0.01745 | -0.00555 |
| 6 | cost_aware | 5 | paired | -0.01745 | -0.00555 |
| 6 | diversity_selection | 5 | paired | -0.01745 | -0.00555 |
| 6 | dynamic_selection | 5 | paired | -0.18231 | -0.06726 |
| 6 | equal_weights | 5 | paired | -0.13464 | -0.02610 |
| 6 | exhaustive_selection | 5 | paired | -0.06845 | -0.01621 |
| 6 | forward_selection | 5 | paired | -0.01745 | -0.00555 |
| 6 | learned_weights | 5 | paired | -0.02796 | +0.00068 |
| 6 | stacking | 5 | paired | -0.07114 | -0.00317 |
| 6 | threshold | 5 | paired | -0.02498 | +0.00083 |
| 6 | top_k | 5 | paired | -0.06845 | -0.01621 |
| 7 | – | 9 | paired | -0.18894 | -0.08591 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12534 | -0.02081 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03360 | -0.00333 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03011 | -0.00558 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04711 | -0.00913 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17778 | -0.06213 |
| xgboost | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04057 | -0.00712 |
| xgboost | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05983 | +0.00275 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04711 | -0.00913 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03011 | -0.00558 |
| xgboost | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02845 | -0.00205 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03011 | -0.00558 |
| xgboost | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15495 | -0.06118 |
| xgboost | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04711 | -0.00913 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 68.0117 | – | backward_elimination 3.2170, best_party 2.8515, cost_aware 2.9807, diversity_selection 2.9759, dynamic_selection 13.3204, equal_weights 13.2605, exhaustive_selection 2.8796, forward_selection 3.0294, learned_weights 14.9696, stacking 14.8793, threshold 6.5189, top_k 2.9705 | 24637440 | – |
| 2 | – | – | 0.1282 | 4.4137 | – | 4145152 | – |
| 3 | – | – | 0.1434 | 3.8023 | – | 4329472 | – |
| 4 | – | – | 53.7295 | – | backward_elimination 5.7206, best_party 2.6426, cost_aware 5.8149, diversity_selection 4.7643, dynamic_selection 14.8285, equal_weights 15.1321, exhaustive_selection 5.7115, forward_selection 5.1452, learned_weights 14.3759, stacking 15.7409, threshold 5.2739, top_k 5.7667 | 26365952 | – |
| 5 | – | – | 37.8615 | 4.8439 | – | – | – |
| 6 | – | – | 60.3531 | – | backward_elimination 8.9589, best_party 3.6456, cost_aware 4.6393, diversity_selection 4.2506, dynamic_selection 22.1288, equal_weights 19.6159, exhaustive_selection 13.1294, forward_selection 5.4471, learned_weights 21.4069, stacking 19.9680, threshold 9.9421, top_k 11.8971 | 25956352 | – |
| 7 | – | – | 0.1477 | 3.5856 | – | 3600384 | – |
| 8 | – | – | 38.4435 | 5.7921 | – | – | – |
| 9 | – | – | 40.3263 | 4.7983 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

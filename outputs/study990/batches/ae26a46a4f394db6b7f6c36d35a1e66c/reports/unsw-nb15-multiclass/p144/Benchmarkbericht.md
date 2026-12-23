# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36664 | 0.72312 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45585 | 0.75470 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45585 | 0.75470 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36664 | 0.72312 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33974 | 0.69487 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35414 | 0.72167 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36664 | 0.72312 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36664 | 0.72312 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42996 | 0.74693 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43272 | 0.76022 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45585 | 0.75470 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36664 | 0.72312 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45106 | 0.76727 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45072 | 0.74048 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45106 | 0.76727 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45106 | 0.76727 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33195 | 0.68911 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36253 | 0.73241 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45106 | 0.76727 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45106 | 0.76727 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42011 | 0.75828 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.44586 | 0.75787 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40089 | 0.73850 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45106 | 0.76727 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30684 | 0.67609 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30710 | 0.67524 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45948 | 0.74659 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37780 | 0.71725 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45948 | 0.74659 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45948 | 0.74659 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37780 | 0.71725 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.29904 | 0.67319 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33115 | 0.69785 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37780 | 0.71725 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37780 | 0.71725 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43505 | 0.74088 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42392 | 0.75272 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45948 | 0.74659 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37780 | 0.71725 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.15472 | -0.03814 |
| 1 | best_party | 6 | paired | -0.06551 | -0.00656 |
| 1 | cost_aware | 6 | paired | -0.06551 | -0.00656 |
| 1 | diversity_selection | 6 | paired | -0.15472 | -0.03814 |
| 1 | dynamic_selection | 6 | paired | -0.18161 | -0.06639 |
| 1 | equal_weights | 6 | paired | -0.16721 | -0.03959 |
| 1 | exhaustive_selection | 6 | paired | -0.15472 | -0.03814 |
| 1 | forward_selection | 6 | paired | -0.15472 | -0.03814 |
| 1 | learned_weights | 6 | paired | -0.09140 | -0.01433 |
| 1 | stacking | 6 | paired | -0.08863 | -0.00104 |
| 1 | threshold | 6 | paired | -0.06551 | -0.00656 |
| 1 | top_k | 6 | paired | -0.15472 | -0.03814 |
| 2 | backward_elimination | 3 | paired | -0.06946 | +0.00637 |
| 2 | best_party | 3 | paired | -0.06981 | -0.02042 |
| 2 | cost_aware | 3 | paired | -0.06946 | +0.00637 |
| 2 | diversity_selection | 3 | paired | -0.06946 | +0.00637 |
| 2 | dynamic_selection | 3 | paired | -0.18857 | -0.07179 |
| 2 | equal_weights | 3 | paired | -0.15799 | -0.02849 |
| 2 | exhaustive_selection | 3 | paired | -0.06946 | +0.00637 |
| 2 | forward_selection | 3 | paired | -0.06946 | +0.00637 |
| 2 | learned_weights | 3 | paired | -0.10041 | -0.00262 |
| 2 | stacking | 3 | paired | -0.07467 | -0.00303 |
| 2 | threshold | 3 | paired | -0.11963 | -0.02240 |
| 2 | top_k | 3 | paired | -0.06946 | +0.00637 |
| 4 | – | 6 | paired | -0.21452 | -0.08517 |
| 5 | – | 3 | paired | -0.21342 | -0.08566 |
| 7 | – | 8 | paired | -0.05569 | -0.01547 |
| 9 | backward_elimination | 8 | paired | -0.13737 | -0.04482 |
| 9 | best_party | 8 | paired | -0.05569 | -0.01547 |
| 9 | cost_aware | 8 | paired | -0.05569 | -0.01547 |
| 9 | diversity_selection | 8 | paired | -0.13737 | -0.04482 |
| 9 | dynamic_selection | 8 | paired | -0.21613 | -0.08888 |
| 9 | equal_weights | 8 | paired | -0.18402 | -0.06422 |
| 9 | exhaustive_selection | 8 | paired | -0.13737 | -0.04482 |
| 9 | forward_selection | 8 | paired | -0.13737 | -0.04482 |
| 9 | learned_weights | 8 | paired | -0.08012 | -0.02119 |
| 9 | stacking | 8 | paired | -0.09125 | -0.00934 |
| 9 | threshold | 8 | paired | -0.05569 | -0.01547 |
| 9 | top_k | 8 | paired | -0.13737 | -0.04482 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08028 | -0.01481 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12051 | -0.02553 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16974 | -0.04410 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09064 | -0.01271 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16121 | -0.06210 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08485 | -0.00447 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12051 | -0.02553 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12051 | -0.02553 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06367 | -0.01415 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06355 | -0.00522 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19544 | -0.07568 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12051 | -0.02553 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12051 | -0.02553 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 49.6082 | – | backward_elimination 6.0964, best_party 3.0783, cost_aware 2.7332, diversity_selection 5.6079, dynamic_selection 13.0046, equal_weights 12.6840, exhaustive_selection 5.4170, forward_selection 5.3137, learned_weights 15.1379, stacking 14.5837, threshold 2.9931, top_k 5.7507 | 26927104 | – |
| 2 | – | – | 55.1210 | – | backward_elimination 5.4817, best_party 2.6660, cost_aware 5.5344, diversity_selection 5.5320, dynamic_selection 15.0718, equal_weights 13.1366, exhaustive_selection 6.1186, forward_selection 5.0514, learned_weights 14.5779, stacking 14.2065, threshold 8.0854, top_k 5.5673 | 25227264 | – |
| 3 | – | – | 38.2743 | 6.0481 | – | – | – |
| 4 | – | – | 0.2110 | 3.9685 | – | 4120576 | – |
| 5 | – | – | 0.1343 | 3.4396 | – | 3891200 | – |
| 6 | – | – | 39.4924 | 4.8569 | – | – | – |
| 7 | – | – | 0.1325 | 3.5182 | – | 3428352 | – |
| 8 | – | – | 40.5752 | 5.3018 | – | – | – |
| 9 | – | – | 61.9020 | – | backward_elimination 5.9876, best_party 2.9215, cost_aware 3.3046, diversity_selection 7.4127, dynamic_selection 22.9463, equal_weights 21.3951, exhaustive_selection 7.2944, forward_selection 7.2223, learned_weights 19.4274, stacking 19.7225, threshold 3.5002, top_k 7.3532 | 24981504 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36198 | 0.57047 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36198 | 0.57047 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36198 | 0.57047 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36198 | 0.57047 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28852 | 0.55845 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30886 | 0.56658 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36198 | 0.57047 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36198 | 0.57047 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32862 | 0.57284 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39775 | 0.58752 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33895 | 0.57747 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36198 | 0.57047 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35723 | 0.57017 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35723 | 0.57017 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35723 | 0.57017 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35723 | 0.57017 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28711 | 0.55735 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30184 | 0.56312 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35723 | 0.57017 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35723 | 0.57017 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33009 | 0.57306 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40016 | 0.58715 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33594 | 0.57497 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35723 | 0.57017 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.25866 | 0.54091 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35726 | 0.57001 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35726 | 0.57001 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35726 | 0.57001 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35726 | 0.57001 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29033 | 0.56009 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30810 | 0.56641 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35726 | 0.57001 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35726 | 0.57001 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33430 | 0.57445 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39298 | 0.58985 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33974 | 0.57682 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35726 | 0.57001 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33209 | 0.56027 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35726 | 0.57001 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.03177 | -0.02182 |
| 1 | best_party | 5 | paired | -0.03177 | -0.02182 |
| 1 | cost_aware | 5 | paired | -0.03177 | -0.02182 |
| 1 | diversity_selection | 5 | paired | -0.03177 | -0.02182 |
| 1 | dynamic_selection | 5 | paired | -0.10523 | -0.03384 |
| 1 | equal_weights | 5 | paired | -0.08490 | -0.02572 |
| 1 | exhaustive_selection | 5 | paired | -0.03177 | -0.02182 |
| 1 | forward_selection | 5 | paired | -0.03177 | -0.02182 |
| 1 | learned_weights | 5 | paired | -0.06513 | -0.01946 |
| 1 | stacking | 5 | paired | +0.00400 | -0.00478 |
| 1 | threshold | 5 | paired | -0.05480 | -0.01483 |
| 1 | top_k | 5 | paired | -0.03177 | -0.02182 |
| 2 | backward_elimination | 4 | paired | -0.03830 | -0.01859 |
| 2 | best_party | 4 | paired | -0.03830 | -0.01859 |
| 2 | cost_aware | 4 | paired | -0.03830 | -0.01859 |
| 2 | diversity_selection | 4 | paired | -0.03830 | -0.01859 |
| 2 | dynamic_selection | 4 | paired | -0.10842 | -0.03142 |
| 2 | equal_weights | 4 | paired | -0.09369 | -0.02564 |
| 2 | exhaustive_selection | 4 | paired | -0.03830 | -0.01859 |
| 2 | forward_selection | 4 | paired | -0.03830 | -0.01859 |
| 2 | learned_weights | 4 | paired | -0.06544 | -0.01571 |
| 2 | stacking | 4 | paired | +0.00463 | -0.00161 |
| 2 | threshold | 4 | paired | -0.05959 | -0.01380 |
| 2 | top_k | 4 | paired | -0.03830 | -0.01859 |
| 3 | – | 4 | paired | -0.13686 | -0.04786 |
| 6 | backward_elimination | 8 | paired | -0.03876 | -0.02019 |
| 6 | best_party | 8 | paired | -0.03876 | -0.02019 |
| 6 | cost_aware | 8 | paired | -0.03876 | -0.02019 |
| 6 | diversity_selection | 8 | paired | -0.03876 | -0.02019 |
| 6 | dynamic_selection | 8 | paired | -0.10569 | -0.03011 |
| 6 | equal_weights | 8 | paired | -0.08791 | -0.02379 |
| 6 | exhaustive_selection | 8 | paired | -0.03876 | -0.02019 |
| 6 | forward_selection | 8 | paired | -0.03876 | -0.02019 |
| 6 | learned_weights | 8 | paired | -0.06172 | -0.01574 |
| 6 | stacking | 8 | paired | -0.00303 | -0.00035 |
| 6 | threshold | 8 | paired | -0.05628 | -0.01338 |
| 6 | top_k | 8 | paired | -0.03876 | -0.02019 |
| 7 | – | 5 | paired | -0.06167 | -0.03202 |
| 9 | – | 8 | paired | -0.03876 | -0.02019 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07910 | -0.03335 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08883 | -0.02505 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03628 | -0.02020 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03628 | -0.02020 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03628 | -0.02020 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06410 | -0.01697 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03628 | -0.02020 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03628 | -0.02020 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05689 | -0.01400 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00186 | -0.00225 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03628 | -0.02020 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10645 | -0.03179 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03628 | -0.02020 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.1417 | – | backward_elimination 0.1041, best_party 0.1003, cost_aware 0.0966, diversity_selection 0.0974, dynamic_selection 0.4279, equal_weights 0.3851, exhaustive_selection 0.0940, forward_selection 0.0942, learned_weights 0.3675, stacking 0.3832, threshold 0.2919, top_k 0.0991 | – | – |
| 2 | – | – | 10.9347 | – | backward_elimination 0.1192, best_party 0.1537, cost_aware 0.1006, diversity_selection 0.1018, dynamic_selection 0.4090, equal_weights 0.4033, exhaustive_selection 0.0954, forward_selection 0.0919, learned_weights 0.3702, stacking 0.4108, threshold 0.2761, top_k 0.0895 | – | – |
| 3 | – | – | 0.0110 | 0.1176 | – | – | – |
| 4 | – | – | 12.7094 | 0.3106 | – | – | – |
| 5 | – | – | 13.0179 | 0.3373 | – | – | – |
| 6 | – | – | 10.9182 | – | backward_elimination 0.1125, best_party 0.1212, cost_aware 0.1203, diversity_selection 0.1412, dynamic_selection 0.4807, equal_weights 0.3982, exhaustive_selection 0.1042, forward_selection 0.1009, learned_weights 0.3725, stacking 0.3731, threshold 0.2814, top_k 0.0899 | – | – |
| 7 | – | – | 0.0144 | 0.2221 | – | – | – |
| 8 | – | – | 12.9193 | 0.2937 | – | – | – |
| 9 | – | – | 0.0105 | 0.1213 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90969 | 0.99256 |
| 2 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91513 | 0.99300 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90969 | 0.99256 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91513 | 0.99300 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91513 | 0.99300 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87562 | 0.99056 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90016 | 0.99213 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91513 | 0.99300 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91513 | 0.99300 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91208 | 0.99287 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91655 | 0.99319 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90016 | 0.99213 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91513 | 0.99300 |
| 4 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89636 | 0.99175 |
| 4 | scania-aps-failure | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89048 | 0.99113 |
| 4 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89048 | 0.99113 |
| 4 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89636 | 0.99175 |
| 4 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87756 | 0.99056 |
| 4 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89636 | 0.99175 |
| 4 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89636 | 0.99175 |
| 4 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89636 | 0.99175 |
| 4 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90195 | 0.99213 |
| 4 | scania-aps-failure | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90486 | 0.99219 |
| 4 | scania-aps-failure | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89636 | 0.99175 |
| 4 | scania-aps-failure | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89636 | 0.99175 |
| 5 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 6 | scania-aps-failure | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82675 | 0.98719 |
| 7 | scania-aps-failure | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89048 | 0.99113 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88941 | 0.99125 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87459 | 0.99006 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87459 | 0.99006 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88941 | 0.99125 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87712 | 0.99075 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88787 | 0.99144 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88941 | 0.99125 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88941 | 0.99125 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89161 | 0.99144 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90995 | 0.99256 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88787 | 0.99144 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88941 | 0.99125 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00646 | -0.00056 |
| 3 | backward_elimination | 5 | paired | -0.00103 | -0.00013 |
| 3 | best_party | 5 | paired | -0.00646 | -0.00056 |
| 3 | cost_aware | 5 | paired | -0.00103 | -0.00013 |
| 3 | diversity_selection | 5 | paired | -0.00103 | -0.00013 |
| 3 | dynamic_selection | 5 | paired | -0.04053 | -0.00256 |
| 3 | equal_weights | 5 | paired | -0.01599 | -0.00100 |
| 3 | exhaustive_selection | 5 | paired | -0.00103 | -0.00013 |
| 3 | forward_selection | 5 | paired | -0.00103 | -0.00013 |
| 3 | learned_weights | 5 | paired | -0.00408 | -0.00025 |
| 3 | stacking | 5 | paired | +0.00040 | +0.00006 |
| 3 | threshold | 5 | paired | -0.01599 | -0.00100 |
| 3 | top_k | 5 | paired | -0.00103 | -0.00013 |
| 4 | backward_elimination | 2 | paired | -0.02148 | -0.00138 |
| 4 | best_party | 2 | paired | -0.02735 | -0.00200 |
| 4 | cost_aware | 2 | paired | -0.02735 | -0.00200 |
| 4 | diversity_selection | 2 | paired | -0.02148 | -0.00138 |
| 4 | dynamic_selection | 2 | paired | -0.04027 | -0.00256 |
| 4 | equal_weights | 2 | paired | -0.02148 | -0.00138 |
| 4 | exhaustive_selection | 2 | paired | -0.02148 | -0.00138 |
| 4 | forward_selection | 2 | paired | -0.02148 | -0.00138 |
| 4 | learned_weights | 2 | paired | -0.01588 | -0.00100 |
| 4 | stacking | 2 | paired | -0.01297 | -0.00094 |
| 4 | threshold | 2 | paired | -0.02148 | -0.00138 |
| 4 | top_k | 2 | paired | -0.02148 | -0.00138 |
| 6 | – | 9 | paired | -0.08304 | -0.00544 |
| 7 | – | 2 | paired | -0.02735 | -0.00200 |
| 8 | backward_elimination | 9 | paired | -0.02039 | -0.00138 |
| 8 | best_party | 9 | paired | -0.03520 | -0.00256 |
| 8 | cost_aware | 9 | paired | -0.03520 | -0.00256 |
| 8 | diversity_selection | 9 | paired | -0.02039 | -0.00138 |
| 8 | dynamic_selection | 9 | paired | -0.03267 | -0.00187 |
| 8 | equal_weights | 9 | paired | -0.02193 | -0.00119 |
| 8 | exhaustive_selection | 9 | paired | -0.02039 | -0.00138 |
| 8 | forward_selection | 9 | paired | -0.02039 | -0.00138 |
| 8 | learned_weights | 9 | paired | -0.01818 | -0.00119 |
| 8 | stacking | 9 | paired | +0.00016 | -0.00006 |
| 8 | threshold | 9 | paired | -0.02193 | -0.00119 |
| 8 | top_k | 9 | paired | -0.02039 | -0.00138 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01430 | -0.00096 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02119 | -0.00156 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01430 | -0.00096 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00414 | -0.00031 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01980 | -0.00119 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03895 | -0.00267 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01430 | -0.00096 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02301 | -0.00171 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01430 | -0.00096 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01271 | -0.00081 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01980 | -0.00119 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01430 | -0.00096 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03783 | -0.00233 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0092 | 0.0479 | – | – | – |
| 2 | – | – | 3.5062 | 0.0971 | – | – | – |
| 3 | – | – | 3.0958 | – | backward_elimination 0.0894, best_party 0.0387, cost_aware 0.0785, diversity_selection 0.0722, dynamic_selection 0.1115, equal_weights 0.1101, exhaustive_selection 0.0726, forward_selection 0.0713, learned_weights 0.1066, stacking 0.1018, threshold 0.0988, top_k 0.0688 | – | – |
| 4 | – | – | 2.9901 | – | backward_elimination 0.1000, best_party 0.0338, cost_aware 0.0333, diversity_selection 0.0975, dynamic_selection 0.0999, equal_weights 0.0995, exhaustive_selection 0.0978, forward_selection 0.0975, learned_weights 0.0981, stacking 0.1169, threshold 0.1004, top_k 0.0968 | – | – |
| 5 | – | – | 3.8880 | 0.0928 | – | – | – |
| 6 | – | – | 0.0087 | 0.0437 | – | – | – |
| 7 | – | – | 0.0086 | 0.0430 | – | – | – |
| 8 | – | – | 2.9255 | – | backward_elimination 0.0664, best_party 0.0336, cost_aware 0.0334, diversity_selection 0.0662, dynamic_selection 0.1005, equal_weights 0.0999, exhaustive_selection 0.0806, forward_selection 0.0684, learned_weights 0.1008, stacking 0.1069, threshold 0.1249, top_k 0.0810 | – | – |
| 9 | – | – | 3.6731 | 0.0806 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

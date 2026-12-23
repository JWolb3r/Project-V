# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90853 | 0.99250 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87499 | 0.98975 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87499 | 0.98975 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90853 | 0.99250 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85639 | 0.98950 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88342 | 0.99100 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88868 | 0.99131 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90853 | 0.99250 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90853 | 0.99250 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90887 | 0.99238 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89320 | 0.99156 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90853 | 0.99250 |
| 3 | scania-aps-failure | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83342 | 0.98750 |
| 4 | scania-aps-failure | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83488 | 0.98731 |
| 5 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 6 | scania-aps-failure | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70319 | 0.98206 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87448 | 0.99025 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88844 | 0.99081 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88844 | 0.99081 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89383 | 0.99162 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83912 | 0.98862 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87048 | 0.99038 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89383 | 0.99162 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89383 | 0.99162 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88946 | 0.99119 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91311 | 0.99287 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88708 | 0.99119 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88844 | 0.99081 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89762 | 0.99187 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90658 | 0.99225 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90658 | 0.99225 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89762 | 0.99187 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84027 | 0.98869 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86712 | 0.99013 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89762 | 0.99187 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89762 | 0.99187 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90979 | 0.99262 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91348 | 0.99281 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89635 | 0.99169 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89762 | 0.99187 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00930 | -0.00062 |
| 2 | best_party | 1 | paired | -0.04284 | -0.00338 |
| 2 | cost_aware | 1 | paired | -0.04284 | -0.00338 |
| 2 | diversity_selection | 1 | paired | -0.00930 | -0.00062 |
| 2 | dynamic_selection | 1 | paired | -0.06145 | -0.00362 |
| 2 | equal_weights | 1 | paired | -0.03442 | -0.00213 |
| 2 | exhaustive_selection | 1 | paired | -0.02916 | -0.00181 |
| 2 | forward_selection | 1 | paired | -0.00930 | -0.00062 |
| 2 | learned_weights | 1 | paired | -0.00930 | -0.00062 |
| 2 | stacking | 1 | paired | -0.00896 | -0.00075 |
| 2 | threshold | 1 | paired | -0.02464 | -0.00156 |
| 2 | top_k | 1 | paired | -0.00930 | -0.00062 |
| 3 | – | 1 | paired | -0.08442 | -0.00562 |
| 4 | – | 9 | paired | -0.07491 | -0.00531 |
| 6 | – | 5 | paired | -0.21297 | -0.01106 |
| 7 | backward_elimination | 5 | paired | -0.04167 | -0.00288 |
| 7 | best_party | 5 | paired | -0.02771 | -0.00231 |
| 7 | cost_aware | 5 | paired | -0.02771 | -0.00231 |
| 7 | diversity_selection | 5 | paired | -0.02233 | -0.00150 |
| 7 | dynamic_selection | 5 | paired | -0.07704 | -0.00450 |
| 7 | equal_weights | 5 | paired | -0.04567 | -0.00275 |
| 7 | exhaustive_selection | 5 | paired | -0.02233 | -0.00150 |
| 7 | forward_selection | 5 | paired | -0.02233 | -0.00150 |
| 7 | learned_weights | 5 | paired | -0.02670 | -0.00194 |
| 7 | stacking | 5 | paired | -0.00305 | -0.00025 |
| 7 | threshold | 5 | paired | -0.02908 | -0.00194 |
| 7 | top_k | 5 | paired | -0.02771 | -0.00231 |
| 8 | backward_elimination | 9 | paired | -0.01218 | -0.00075 |
| 8 | best_party | 9 | paired | -0.00322 | -0.00038 |
| 8 | cost_aware | 9 | paired | -0.00322 | -0.00038 |
| 8 | diversity_selection | 9 | paired | -0.01218 | -0.00075 |
| 8 | dynamic_selection | 9 | paired | -0.06952 | -0.00394 |
| 8 | equal_weights | 9 | paired | -0.04267 | -0.00250 |
| 8 | exhaustive_selection | 9 | paired | -0.01218 | -0.00075 |
| 8 | forward_selection | 9 | paired | -0.01218 | -0.00075 |
| 8 | learned_weights | 9 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 9 | paired | +0.00369 | +0.00019 |
| 8 | threshold | 9 | paired | -0.01344 | -0.00094 |
| 8 | top_k | 9 | paired | -0.01218 | -0.00075 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00278 | -0.00027 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02459 | -0.00202 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01640 | -0.00123 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02239 | -0.00148 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02459 | -0.00202 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06934 | -0.00402 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04092 | -0.00246 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01460 | -0.00096 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02122 | -0.00135 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01460 | -0.00096 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02105 | -0.00142 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12410 | -0.00733 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01200 | -0.00085 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.6236 | 0.2825 | – | – | – |
| 2 | – | – | 6.7164 | – | backward_elimination 0.3820, best_party 0.0707, cost_aware 0.0749, diversity_selection 0.2057, dynamic_selection 0.2850, equal_weights 0.3214, exhaustive_selection 0.1632, forward_selection 0.1505, learned_weights 0.3158, stacking 0.2727, threshold 0.2606, top_k 0.2254 | 23502848 | – |
| 3 | – | – | 0.0498 | 0.1137 | – | 5066752 | – |
| 4 | – | – | 0.0446 | 0.1428 | – | 2527232 | – |
| 5 | – | – | 8.3238 | 0.2408 | – | – | – |
| 6 | – | – | 0.0406 | 0.1568 | – | 4894720 | – |
| 7 | – | – | 7.1736 | – | backward_elimination 0.1859, best_party 0.0520, cost_aware 0.0746, diversity_selection 0.1154, dynamic_selection 0.2683, equal_weights 0.2606, exhaustive_selection 0.1019, forward_selection 0.0959, learned_weights 0.2575, stacking 0.2631, threshold 0.2042, top_k 0.0538 | 24993792 | – |
| 8 | – | – | 6.6649 | – | backward_elimination 0.1508, best_party 0.0763, cost_aware 0.0790, diversity_selection 0.1459, dynamic_selection 0.4016, equal_weights 0.3680, exhaustive_selection 0.1436, forward_selection 0.1498, learned_weights 0.3737, stacking 0.2649, threshold 0.1775, top_k 0.1491 | 20721664 | – |
| 9 | – | – | 8.3075 | 0.2480 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

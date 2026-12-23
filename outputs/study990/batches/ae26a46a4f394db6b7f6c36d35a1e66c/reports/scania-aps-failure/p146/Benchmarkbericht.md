# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89854 | 0.99187 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89573 | 0.99162 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89573 | 0.99162 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89854 | 0.99187 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89158 | 0.99150 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89698 | 0.99175 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89854 | 0.99187 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89854 | 0.99187 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90408 | 0.99225 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.91198 | 0.99269 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89698 | 0.99175 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89854 | 0.99187 |
| 2 | scania-aps-failure | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86966 | 0.98975 |
| 3 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 4 | scania-aps-failure | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86321 | 0.98906 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90500 | 0.99231 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90458 | 0.99219 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / cost_aware (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90069 | 0.99200 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90069 | 0.99200 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88378 | 0.99100 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90345 | 0.99219 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90069 | 0.99200 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90069 | 0.99200 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90591 | 0.99238 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.91285 | 0.99275 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90345 | 0.99219 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89914 | 0.99187 |
| 6 | scania-aps-failure | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89573 | 0.99162 |
| 7 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90535 | 0.99238 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89542 | 0.99138 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89542 | 0.99138 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90195 | 0.99213 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89219 | 0.99162 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90421 | 0.99238 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90535 | 0.99238 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90195 | 0.99213 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90443 | 0.99231 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90709 | 0.99244 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90421 | 0.99238 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90195 | 0.99213 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.01126 | -0.00075 |
| 1 | best_party | 9 | paired | -0.01407 | -0.00100 |
| 1 | cost_aware | 9 | paired | -0.01407 | -0.00100 |
| 1 | diversity_selection | 9 | paired | -0.01126 | -0.00075 |
| 1 | dynamic_selection | 9 | paired | -0.01821 | -0.00112 |
| 1 | equal_weights | 9 | paired | -0.01282 | -0.00087 |
| 1 | exhaustive_selection | 9 | paired | -0.01126 | -0.00075 |
| 1 | forward_selection | 9 | paired | -0.01126 | -0.00075 |
| 1 | learned_weights | 9 | paired | -0.00571 | -0.00038 |
| 1 | stacking | 9 | paired | +0.00218 | +0.00006 |
| 1 | threshold | 9 | paired | -0.01282 | -0.00087 |
| 1 | top_k | 9 | paired | -0.01126 | -0.00075 |
| 2 | – | 3 | paired | -0.04818 | -0.00338 |
| 4 | – | 7 | paired | -0.05294 | -0.00406 |
| 5 | backward_elimination | 7 | paired | -0.01116 | -0.00081 |
| 5 | best_party | 7 | paired | -0.01157 | -0.00094 |
| 5 | cost_aware | 7 | paired | -0.01546 | -0.00113 |
| 5 | diversity_selection | 7 | paired | -0.01546 | -0.00113 |
| 5 | dynamic_selection | 7 | paired | -0.03237 | -0.00213 |
| 5 | equal_weights | 7 | paired | -0.01270 | -0.00094 |
| 5 | exhaustive_selection | 7 | paired | -0.01546 | -0.00113 |
| 5 | forward_selection | 7 | paired | -0.01546 | -0.00113 |
| 5 | learned_weights | 7 | paired | -0.01025 | -0.00075 |
| 5 | stacking | 7 | paired | -0.00330 | -0.00038 |
| 5 | threshold | 7 | paired | -0.01270 | -0.00094 |
| 5 | top_k | 7 | paired | -0.01701 | -0.00125 |
| 6 | – | 9 | paired | -0.01407 | -0.00100 |
| 8 | backward_elimination | 3 | paired | -0.01249 | -0.00075 |
| 8 | best_party | 3 | paired | -0.02241 | -0.00175 |
| 8 | cost_aware | 3 | paired | -0.02241 | -0.00175 |
| 8 | diversity_selection | 3 | paired | -0.01588 | -0.00100 |
| 8 | dynamic_selection | 3 | paired | -0.02565 | -0.00150 |
| 8 | equal_weights | 3 | paired | -0.01363 | -0.00075 |
| 8 | exhaustive_selection | 3 | paired | -0.01249 | -0.00075 |
| 8 | forward_selection | 3 | paired | -0.01588 | -0.00100 |
| 8 | learned_weights | 3 | paired | -0.01340 | -0.00081 |
| 8 | stacking | 3 | paired | -0.01074 | -0.00069 |
| 8 | threshold | 3 | paired | -0.01363 | -0.00075 |
| 8 | top_k | 3 | paired | -0.01588 | -0.00100 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01602 | -0.00123 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03839 | -0.00281 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01420 | -0.00096 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01307 | -0.00088 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00979 | -0.00065 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01305 | -0.00085 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02541 | -0.00158 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01163 | -0.00077 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01731 | -0.00129 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00395 | -0.00033 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01420 | -0.00096 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01472 | -0.00100 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01305 | -0.00085 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.4556 | – | backward_elimination 0.2520, best_party 0.1458, cost_aware 0.1352, diversity_selection 0.4837, dynamic_selection 0.4343, equal_weights 0.2810, exhaustive_selection 0.3038, forward_selection 0.1202, learned_weights 0.2980, stacking 0.3059, threshold 0.5662, top_k 0.1024 | 22818816 | – |
| 2 | – | – | 0.0322 | 0.0965 | – | 4907008 | – |
| 3 | – | – | 7.2388 | 0.2201 | – | – | – |
| 4 | – | – | 0.0288 | 0.0828 | – | 3756032 | – |
| 5 | – | – | 5.8252 | – | backward_elimination 0.5673, best_party 0.2018, cost_aware 0.3344, diversity_selection 0.3129, dynamic_selection 0.3465, equal_weights 0.5980, exhaustive_selection 0.3553, forward_selection 0.3790, learned_weights 0.4592, stacking 0.5052, threshold 0.8062, top_k 0.3823 | 24309760 | – |
| 6 | – | – | 0.0485 | 0.1083 | – | 1482752 | – |
| 7 | – | – | 8.1564 | 0.2281 | – | – | – |
| 8 | – | – | 5.4632 | – | backward_elimination 0.4844, best_party 0.0842, cost_aware 0.0857, diversity_selection 0.3009, dynamic_selection 0.5214, equal_weights 0.4871, exhaustive_selection 0.3944, forward_selection 0.6021, learned_weights 0.7188, stacking 0.5128, threshold 0.7359, top_k 0.3366 | 22224896 | – |
| 9 | – | – | 6.3383 | 0.2018 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

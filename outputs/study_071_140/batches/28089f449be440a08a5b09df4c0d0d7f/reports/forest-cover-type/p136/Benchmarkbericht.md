# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59463 | 0.75754 |
| 1 | forest-cover-type | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58679 | 0.73919 |
| 1 | forest-cover-type | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58679 | 0.73919 |
| 1 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59463 | 0.75754 |
| 1 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59659 | 0.76217 |
| 1 | forest-cover-type | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.57890 | 0.75322 |
| 1 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59463 | 0.75754 |
| 1 | forest-cover-type | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59463 | 0.75754 |
| 1 | forest-cover-type | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59130 | 0.74194 |
| 1 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70628 | 0.77460 |
| 1 | forest-cover-type | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58679 | 0.73919 |
| 1 | forest-cover-type | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59463 | 0.75754 |
| 2 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 3 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.64655 | 0.77123 |
| 3 | forest-cover-type | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.62188 | 0.76103 |
| 3 | forest-cover-type | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.64655 | 0.77123 |
| 3 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.64655 | 0.77123 |
| 3 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.64444 | 0.77275 |
| 3 | forest-cover-type | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58999 | 0.75473 |
| 3 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.64655 | 0.77123 |
| 3 | forest-cover-type | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.64655 | 0.77123 |
| 3 | forest-cover-type | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.62188 | 0.76103 |
| 3 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71472 | 0.78074 |
| 3 | forest-cover-type | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.62188 | 0.76103 |
| 3 | forest-cover-type | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.64655 | 0.77123 |
| 4 | forest-cover-type | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.38951 | 0.59516 |
| 5 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 6 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61717 | 0.75403 |
| 6 | forest-cover-type | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59520 | 0.74042 |
| 6 | forest-cover-type | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61717 | 0.75403 |
| 6 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61717 | 0.75403 |
| 6 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60472 | 0.76036 |
| 6 | forest-cover-type | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.57838 | 0.75124 |
| 6 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61717 | 0.75403 |
| 6 | forest-cover-type | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61717 | 0.75403 |
| 6 | forest-cover-type | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59698 | 0.74156 |
| 6 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69925 | 0.77082 |
| 6 | forest-cover-type | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59520 | 0.74042 |
| 6 | forest-cover-type | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61717 | 0.75403 |
| 7 | forest-cover-type | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48676 | 0.61019 |
| 8 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 9 | forest-cover-type | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41081 | 0.60374 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.15621 | -0.05354 |
| 1 | best_party | 8 | paired | -0.16405 | -0.07189 |
| 1 | cost_aware | 8 | paired | -0.16405 | -0.07189 |
| 1 | diversity_selection | 8 | paired | -0.15621 | -0.05354 |
| 1 | dynamic_selection | 8 | paired | -0.15425 | -0.04891 |
| 1 | equal_weights | 8 | paired | -0.17194 | -0.05786 |
| 1 | exhaustive_selection | 8 | paired | -0.15621 | -0.05354 |
| 1 | forward_selection | 8 | paired | -0.15621 | -0.05354 |
| 1 | learned_weights | 8 | paired | -0.15954 | -0.06914 |
| 1 | stacking | 8 | paired | -0.04456 | -0.03648 |
| 1 | threshold | 8 | paired | -0.16405 | -0.07189 |
| 1 | top_k | 8 | paired | -0.15621 | -0.05354 |
| 3 | backward_elimination | 5 | paired | -0.10601 | -0.03719 |
| 3 | best_party | 5 | paired | -0.13069 | -0.04739 |
| 3 | cost_aware | 5 | paired | -0.10601 | -0.03719 |
| 3 | diversity_selection | 5 | paired | -0.10601 | -0.03719 |
| 3 | dynamic_selection | 5 | paired | -0.10813 | -0.03567 |
| 3 | equal_weights | 5 | paired | -0.16258 | -0.05369 |
| 3 | exhaustive_selection | 5 | paired | -0.10601 | -0.03719 |
| 3 | forward_selection | 5 | paired | -0.10601 | -0.03719 |
| 3 | learned_weights | 5 | paired | -0.13069 | -0.04739 |
| 3 | stacking | 5 | paired | -0.03785 | -0.02768 |
| 3 | threshold | 5 | paired | -0.13069 | -0.04739 |
| 3 | top_k | 5 | paired | -0.10601 | -0.03719 |
| 4 | – | 8 | paired | -0.36132 | -0.21592 |
| 6 | backward_elimination | 2 | paired | -0.13068 | -0.05870 |
| 6 | best_party | 2 | paired | -0.15266 | -0.07231 |
| 6 | cost_aware | 2 | paired | -0.13068 | -0.05870 |
| 6 | diversity_selection | 2 | paired | -0.13068 | -0.05870 |
| 6 | dynamic_selection | 2 | paired | -0.14314 | -0.05237 |
| 6 | equal_weights | 2 | paired | -0.16948 | -0.06150 |
| 6 | exhaustive_selection | 2 | paired | -0.13068 | -0.05870 |
| 6 | forward_selection | 2 | paired | -0.13068 | -0.05870 |
| 6 | learned_weights | 2 | paired | -0.15088 | -0.07118 |
| 6 | stacking | 2 | paired | -0.04861 | -0.04191 |
| 6 | threshold | 2 | paired | -0.15266 | -0.07231 |
| 6 | top_k | 2 | paired | -0.13068 | -0.05870 |
| 7 | – | 5 | paired | -0.26580 | -0.19823 |
| 9 | – | 2 | paired | -0.33705 | -0.20900 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14704 | -0.06257 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13097 | -0.04981 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13517 | -0.04565 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16800 | -0.05768 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13097 | -0.04981 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04367 | -0.03536 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13097 | -0.04981 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.32139 | -0.20772 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13097 | -0.04981 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13097 | -0.04981 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14913 | -0.06387 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14913 | -0.06387 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13358 | -0.05593 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 18.0427 | – | backward_elimination 1.0291, best_party 0.5251, cost_aware 0.5191, diversity_selection 1.0272, dynamic_selection 1.5206, equal_weights 1.5163, exhaustive_selection 1.0198, forward_selection 1.0162, learned_weights 1.5118, stacking 1.5279, threshold 0.5134, top_k 1.0168 | – | – |
| 2 | – | – | 13.0398 | 0.6241 | – | – | – |
| 3 | – | – | 19.6609 | – | backward_elimination 1.0211, best_party 0.5273, cost_aware 1.0137, diversity_selection 1.0089, dynamic_selection 1.5575, equal_weights 1.4982, exhaustive_selection 1.0438, forward_selection 1.0644, learned_weights 1.5703, stacking 1.5699, threshold 0.5408, top_k 1.0551 | – | – |
| 4 | – | – | 0.0349 | 0.5763 | – | – | – |
| 5 | – | – | 12.9348 | 0.6323 | – | – | – |
| 6 | – | – | 19.8473 | – | backward_elimination 1.0572, best_party 0.5219, cost_aware 1.0196, diversity_selection 1.0089, dynamic_selection 1.5216, equal_weights 1.5815, exhaustive_selection 1.0552, forward_selection 1.0505, learned_weights 1.5865, stacking 1.6091, threshold 0.5389, top_k 1.0691 | – | – |
| 7 | – | – | 0.0431 | 0.5968 | – | – | – |
| 8 | – | – | 13.1608 | 0.6485 | – | – | – |
| 9 | – | – | 0.0439 | 0.6097 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

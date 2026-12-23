# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59531 | 0.72002 |
| 2 | otto-group | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45703 | 0.59777 |
| 2 | otto-group | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59531 | 0.72002 |
| 2 | otto-group | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59531 | 0.72002 |
| 2 | otto-group | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60916 | 0.73465 |
| 2 | otto-group | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57341 | 0.71639 |
| 2 | otto-group | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59531 | 0.72002 |
| 2 | otto-group | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59531 | 0.72002 |
| 2 | otto-group | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52291 | 0.65845 |
| 2 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72577 | 0.78652 |
| 2 | otto-group | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54862 | 0.67469 |
| 2 | otto-group | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59531 | 0.72002 |
| 3 | otto-group | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.44257 | 0.55454 |
| 4 | otto-group | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25814 | 0.49111 |
| 5 | otto-group | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41776 | 0.50921 |
| 6 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 7 | otto-group | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60058 | 0.72738 |
| 7 | otto-group | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48666 | 0.61385 |
| 7 | otto-group | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60058 | 0.72738 |
| 7 | otto-group | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60058 | 0.72738 |
| 7 | otto-group | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62221 | 0.73885 |
| 7 | otto-group | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55854 | 0.70944 |
| 7 | otto-group | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60058 | 0.72738 |
| 7 | otto-group | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60058 | 0.72738 |
| 7 | otto-group | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56653 | 0.70039 |
| 7 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72513 | 0.77949 |
| 7 | otto-group | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48666 | 0.61385 |
| 7 | otto-group | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60058 | 0.72738 |
| 8 | otto-group | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57976 | 0.69611 |
| 8 | otto-group | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43268 | 0.57991 |
| 8 | otto-group | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57976 | 0.69611 |
| 8 | otto-group | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57976 | 0.69611 |
| 8 | otto-group | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61813 | 0.73917 |
| 8 | otto-group | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56352 | 0.71283 |
| 8 | otto-group | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57976 | 0.69611 |
| 8 | otto-group | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57976 | 0.69611 |
| 8 | otto-group | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51496 | 0.66928 |
| 8 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72452 | 0.77909 |
| 8 | otto-group | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55212 | 0.65983 |
| 8 | otto-group | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57135 | 0.71453 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.15252 | -0.08024 |
| 2 | best_party | 9 | paired | -0.29080 | -0.20249 |
| 2 | cost_aware | 9 | paired | -0.15252 | -0.08024 |
| 2 | diversity_selection | 9 | paired | -0.15252 | -0.08024 |
| 2 | dynamic_selection | 9 | paired | -0.13866 | -0.06561 |
| 2 | equal_weights | 9 | paired | -0.17441 | -0.08387 |
| 2 | exhaustive_selection | 9 | paired | -0.15252 | -0.08024 |
| 2 | forward_selection | 9 | paired | -0.15252 | -0.08024 |
| 2 | learned_weights | 9 | paired | -0.22492 | -0.14181 |
| 2 | stacking | 9 | paired | -0.02205 | -0.01374 |
| 2 | threshold | 9 | paired | -0.19920 | -0.12557 |
| 2 | top_k | 9 | paired | -0.15252 | -0.08024 |
| 3 | – | 6 | paired | -0.30389 | -0.24451 |
| 4 | – | 9 | paired | -0.48969 | -0.30915 |
| 5 | – | 1 | paired | -0.32823 | -0.28870 |
| 7 | backward_elimination | 6 | paired | -0.14588 | -0.07167 |
| 7 | best_party | 6 | paired | -0.25980 | -0.18520 |
| 7 | cost_aware | 6 | paired | -0.14588 | -0.07167 |
| 7 | diversity_selection | 6 | paired | -0.14588 | -0.07167 |
| 7 | dynamic_selection | 6 | paired | -0.12425 | -0.06020 |
| 7 | equal_weights | 6 | paired | -0.18792 | -0.08961 |
| 7 | exhaustive_selection | 6 | paired | -0.14588 | -0.07167 |
| 7 | forward_selection | 6 | paired | -0.14588 | -0.07167 |
| 7 | learned_weights | 6 | paired | -0.17993 | -0.09866 |
| 7 | stacking | 6 | paired | -0.02132 | -0.01955 |
| 7 | threshold | 6 | paired | -0.25980 | -0.18520 |
| 7 | top_k | 6 | paired | -0.14588 | -0.07167 |
| 8 | backward_elimination | 1 | paired | -0.16623 | -0.10181 |
| 8 | best_party | 1 | paired | -0.31331 | -0.21800 |
| 8 | cost_aware | 1 | paired | -0.16623 | -0.10181 |
| 8 | diversity_selection | 1 | paired | -0.16623 | -0.10181 |
| 8 | dynamic_selection | 1 | paired | -0.12786 | -0.05874 |
| 8 | equal_weights | 1 | paired | -0.18247 | -0.08508 |
| 8 | exhaustive_selection | 1 | paired | -0.16623 | -0.10181 |
| 8 | forward_selection | 1 | paired | -0.16623 | -0.10181 |
| 8 | learned_weights | 1 | paired | -0.23103 | -0.12864 |
| 8 | stacking | 1 | paired | -0.02147 | -0.01883 |
| 8 | threshold | 1 | paired | -0.19387 | -0.13809 |
| 8 | top_k | 1 | paired | -0.17464 | -0.08339 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15488 | -0.08457 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.37393 | -0.28079 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02162 | -0.01737 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13026 | -0.06152 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21196 | -0.12303 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15488 | -0.08457 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15488 | -0.08457 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18160 | -0.08619 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15768 | -0.07843 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15488 | -0.08457 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.28797 | -0.20190 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15488 | -0.08457 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21762 | -0.14962 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.7134 | 0.2785 | – | – | – |
| 2 | – | – | 25.7327 | – | backward_elimination 1.1308, best_party 0.4528, cost_aware 1.2823, diversity_selection 1.4674, dynamic_selection 1.6410, equal_weights 1.6794, exhaustive_selection 1.3594, forward_selection 1.0847, learned_weights 1.1492, stacking 1.3459, threshold 0.4153, top_k 0.6971 | 10891264 | – |
| 3 | – | – | 0.1000 | 0.2402 | – | 1646592 | – |
| 4 | – | – | 0.0889 | 0.5146 | – | 1744896 | – |
| 5 | – | – | 0.0864 | 0.4025 | – | 1548288 | – |
| 6 | – | – | 14.7600 | 0.3177 | – | – | – |
| 7 | – | – | 24.4904 | – | backward_elimination 0.9067, best_party 0.2560, cost_aware 0.7160, diversity_selection 0.5561, dynamic_selection 1.4640, equal_weights 0.8432, exhaustive_selection 0.4748, forward_selection 1.2600, learned_weights 1.9398, stacking 1.1296, threshold 0.1974, top_k 0.6708 | 11284480 | – |
| 8 | – | – | 24.8937 | – | backward_elimination 0.8454, best_party 0.1815, cost_aware 0.5704, diversity_selection 0.6655, dynamic_selection 1.3544, equal_weights 1.9335, exhaustive_selection 0.9531, forward_selection 0.6863, learned_weights 1.2745, stacking 1.1366, threshold 0.3712, top_k 0.7818 | 11026432 | – |
| 9 | – | – | 11.3192 | 0.7405 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

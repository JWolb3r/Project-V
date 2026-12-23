# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60953 | 0.74119 |
| 2 | otto-group | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49935 | 0.65441 |
| 2 | otto-group | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60758 | 0.73570 |
| 2 | otto-group | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60953 | 0.74119 |
| 2 | otto-group | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61100 | 0.73885 |
| 2 | otto-group | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60953 | 0.74119 |
| 2 | otto-group | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60953 | 0.74119 |
| 2 | otto-group | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60953 | 0.74119 |
| 2 | otto-group | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59547 | 0.72956 |
| 2 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72321 | 0.77844 |
| 2 | otto-group | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60953 | 0.74119 |
| 2 | otto-group | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60953 | 0.74119 |
| 3 | otto-group | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62064 | 0.73432 |
| 3 | otto-group | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53073 | 0.64480 |
| 3 | otto-group | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62064 | 0.73432 |
| 3 | otto-group | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61846 | 0.73861 |
| 3 | otto-group | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61638 | 0.74273 |
| 3 | otto-group | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61361 | 0.74192 |
| 3 | otto-group | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62064 | 0.73432 |
| 3 | otto-group | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62064 | 0.73432 |
| 3 | otto-group | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60378 | 0.72729 |
| 3 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72501 | 0.78281 |
| 3 | otto-group | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58748 | 0.71388 |
| 3 | otto-group | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62064 | 0.73432 |
| 4 | otto-group | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60331 | 0.73675 |
| 4 | otto-group | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52389 | 0.62799 |
| 4 | otto-group | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59225 | 0.69570 |
| 4 | otto-group | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60331 | 0.73675 |
| 4 | otto-group | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61591 | 0.74240 |
| 4 | otto-group | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60331 | 0.73675 |
| 4 | otto-group | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60331 | 0.73675 |
| 4 | otto-group | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60331 | 0.73675 |
| 4 | otto-group | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60511 | 0.73085 |
| 4 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72255 | 0.77868 |
| 4 | otto-group | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58480 | 0.70653 |
| 4 | otto-group | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60331 | 0.73675 |
| 5 | otto-group | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47835 | 0.61361 |
| 6 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 7 | otto-group | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48707 | 0.63017 |
| 8 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |
| 9 | otto-group | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41031 | 0.59413 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.13692 | -0.05785 |
| 2 | best_party | 6 | paired | -0.24711 | -0.14463 |
| 2 | cost_aware | 6 | paired | -0.13888 | -0.06335 |
| 2 | diversity_selection | 6 | paired | -0.13692 | -0.05785 |
| 2 | dynamic_selection | 6 | paired | -0.13546 | -0.06020 |
| 2 | equal_weights | 6 | paired | -0.13692 | -0.05785 |
| 2 | exhaustive_selection | 6 | paired | -0.13692 | -0.05785 |
| 2 | forward_selection | 6 | paired | -0.13692 | -0.05785 |
| 2 | learned_weights | 6 | paired | -0.15099 | -0.06949 |
| 2 | stacking | 6 | paired | -0.02325 | -0.02060 |
| 2 | threshold | 6 | paired | -0.13692 | -0.05785 |
| 2 | top_k | 6 | paired | -0.13692 | -0.05785 |
| 3 | backward_elimination | 8 | paired | -0.12718 | -0.06593 |
| 3 | best_party | 8 | paired | -0.21709 | -0.15546 |
| 3 | cost_aware | 8 | paired | -0.12718 | -0.06593 |
| 3 | diversity_selection | 8 | paired | -0.12936 | -0.06165 |
| 3 | dynamic_selection | 8 | paired | -0.13144 | -0.05753 |
| 3 | equal_weights | 8 | paired | -0.13422 | -0.05834 |
| 3 | exhaustive_selection | 8 | paired | -0.12718 | -0.06593 |
| 3 | forward_selection | 8 | paired | -0.12718 | -0.06593 |
| 3 | learned_weights | 8 | paired | -0.14404 | -0.07296 |
| 3 | stacking | 8 | paired | -0.02281 | -0.01745 |
| 3 | threshold | 8 | paired | -0.16034 | -0.08638 |
| 3 | top_k | 8 | paired | -0.12718 | -0.06593 |
| 4 | backward_elimination | 1 | paired | -0.14268 | -0.06117 |
| 4 | best_party | 1 | paired | -0.22210 | -0.16993 |
| 4 | cost_aware | 1 | paired | -0.15374 | -0.10221 |
| 4 | diversity_selection | 1 | paired | -0.14268 | -0.06117 |
| 4 | dynamic_selection | 1 | paired | -0.13008 | -0.05551 |
| 4 | equal_weights | 1 | paired | -0.14268 | -0.06117 |
| 4 | exhaustive_selection | 1 | paired | -0.14268 | -0.06117 |
| 4 | forward_selection | 1 | paired | -0.14268 | -0.06117 |
| 4 | learned_weights | 1 | paired | -0.14088 | -0.06707 |
| 4 | stacking | 1 | paired | -0.02343 | -0.01923 |
| 4 | threshold | 1 | paired | -0.16119 | -0.09139 |
| 4 | top_k | 1 | paired | -0.14268 | -0.06117 |
| 5 | – | 6 | paired | -0.26811 | -0.18544 |
| 7 | – | 8 | paired | -0.26076 | -0.17009 |
| 9 | – | 1 | paired | -0.33568 | -0.20378 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.28818 | -0.18644 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15282 | -0.07854 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22877 | -0.15667 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02317 | -0.01910 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13993 | -0.07717 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13233 | -0.05775 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13559 | -0.06165 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13632 | -0.06022 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13559 | -0.06165 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13794 | -0.05912 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13559 | -0.06165 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14530 | -0.06984 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13559 | -0.06165 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.3696 | 0.4521 | – | – | – |
| 2 | – | – | 39.8394 | – | backward_elimination 0.9598, best_party 0.2856, cost_aware 0.7091, diversity_selection 1.1912, dynamic_selection 1.1623, equal_weights 1.3112, exhaustive_selection 1.2056, forward_selection 1.1198, learned_weights 1.0645, stacking 1.2134, threshold 1.2268, top_k 0.8559 | 11370496 | – |
| 3 | – | – | 35.4265 | – | backward_elimination 0.9435, best_party 0.1921, cost_aware 2.9056, diversity_selection 1.3260, dynamic_selection 1.7506, equal_weights 1.2870, exhaustive_selection 0.5836, forward_selection 1.4763, learned_weights 1.4252, stacking 1.5391, threshold 0.5658, top_k 1.2865 | 10948608 | – |
| 4 | – | – | 33.1552 | – | backward_elimination 1.8884, best_party 0.4214, cost_aware 0.3733, diversity_selection 2.1967, dynamic_selection 2.3964, equal_weights 1.3199, exhaustive_selection 1.8242, forward_selection 2.2860, learned_weights 1.6795, stacking 1.6453, threshold 0.4943, top_k 1.0399 | 11325440 | – |
| 5 | – | – | 0.0826 | 0.3068 | – | 1388544 | – |
| 6 | – | – | 13.3801 | 0.7256 | – | – | – |
| 7 | – | – | 0.1334 | 0.4405 | – | 1380352 | – |
| 8 | – | – | 16.6795 | 0.4168 | – | – | – |
| 9 | – | – | 0.1679 | 0.3753 | – | 1728512 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

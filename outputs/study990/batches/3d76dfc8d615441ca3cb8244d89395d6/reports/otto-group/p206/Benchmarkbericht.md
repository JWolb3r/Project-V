# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.39901 | 0.53943 |
| 2 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 3 | otto-group | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60154 | 0.72713 |
| 3 | otto-group | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47010 | 0.56561 |
| 3 | otto-group | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59285 | 0.71307 |
| 3 | otto-group | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60154 | 0.72713 |
| 3 | otto-group | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56172 | 0.71477 |
| 3 | otto-group | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60154 | 0.72713 |
| 3 | otto-group | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60154 | 0.72713 |
| 3 | otto-group | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60154 | 0.72713 |
| 3 | otto-group | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59945 | 0.72406 |
| 3 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66951 | 0.74814 |
| 3 | otto-group | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60154 | 0.72713 |
| 3 | otto-group | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60154 | 0.72713 |
| 4 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 5 | otto-group | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59971 | 0.72568 |
| 5 | otto-group | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48961 | 0.58751 |
| 5 | otto-group | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57866 | 0.69942 |
| 5 | otto-group | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59971 | 0.72568 |
| 5 | otto-group | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56363 | 0.71671 |
| 5 | otto-group | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59971 | 0.72568 |
| 5 | otto-group | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59971 | 0.72568 |
| 5 | otto-group | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59971 | 0.72568 |
| 5 | otto-group | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60170 | 0.72390 |
| 5 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67443 | 0.75089 |
| 5 | otto-group | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57866 | 0.69942 |
| 5 | otto-group | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59971 | 0.72568 |
| 6 | otto-group | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60814 | 0.72487 |
| 6 | otto-group | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50789 | 0.60084 |
| 6 | otto-group | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60332 | 0.71340 |
| 6 | otto-group | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60814 | 0.72487 |
| 6 | otto-group | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56523 | 0.71800 |
| 6 | otto-group | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60001 | 0.72689 |
| 6 | otto-group | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60814 | 0.72487 |
| 6 | otto-group | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60814 | 0.72487 |
| 6 | otto-group | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60932 | 0.73037 |
| 6 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67734 | 0.75598 |
| 6 | otto-group | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57920 | 0.68924 |
| 6 | otto-group | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60001 | 0.72689 |
| 7 | otto-group | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46551 | 0.59066 |
| 8 | otto-group | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47010 | 0.56561 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.30912 | -0.22810 |
| 3 | backward_elimination | 9 | paired | -0.10601 | -0.04040 |
| 3 | best_party | 9 | paired | -0.23745 | -0.20192 |
| 3 | cost_aware | 9 | paired | -0.11470 | -0.05446 |
| 3 | diversity_selection | 9 | paired | -0.10601 | -0.04040 |
| 3 | dynamic_selection | 9 | paired | -0.14583 | -0.05276 |
| 3 | equal_weights | 9 | paired | -0.10601 | -0.04040 |
| 3 | exhaustive_selection | 9 | paired | -0.10601 | -0.04040 |
| 3 | forward_selection | 9 | paired | -0.10601 | -0.04040 |
| 3 | learned_weights | 9 | paired | -0.10810 | -0.04347 |
| 3 | stacking | 9 | paired | -0.03804 | -0.01939 |
| 3 | threshold | 9 | paired | -0.10601 | -0.04040 |
| 3 | top_k | 9 | paired | -0.10601 | -0.04040 |
| 5 | backward_elimination | 4 | paired | -0.10842 | -0.04186 |
| 5 | best_party | 4 | paired | -0.21852 | -0.18003 |
| 5 | cost_aware | 4 | paired | -0.12947 | -0.06812 |
| 5 | diversity_selection | 4 | paired | -0.10842 | -0.04186 |
| 5 | dynamic_selection | 4 | paired | -0.14450 | -0.05082 |
| 5 | equal_weights | 4 | paired | -0.10842 | -0.04186 |
| 5 | exhaustive_selection | 4 | paired | -0.10842 | -0.04186 |
| 5 | forward_selection | 4 | paired | -0.10842 | -0.04186 |
| 5 | learned_weights | 4 | paired | -0.10643 | -0.04363 |
| 5 | stacking | 4 | paired | -0.03370 | -0.01665 |
| 5 | threshold | 4 | paired | -0.12947 | -0.06812 |
| 5 | top_k | 4 | paired | -0.10842 | -0.04186 |
| 6 | backward_elimination | 2 | paired | -0.09870 | -0.04242 |
| 6 | best_party | 2 | paired | -0.19895 | -0.16645 |
| 6 | cost_aware | 2 | paired | -0.10352 | -0.05389 |
| 6 | diversity_selection | 2 | paired | -0.09870 | -0.04242 |
| 6 | dynamic_selection | 2 | paired | -0.14162 | -0.04929 |
| 6 | equal_weights | 2 | paired | -0.10683 | -0.04040 |
| 6 | exhaustive_selection | 2 | paired | -0.09870 | -0.04242 |
| 6 | forward_selection | 2 | paired | -0.09870 | -0.04242 |
| 6 | learned_weights | 2 | paired | -0.09753 | -0.03693 |
| 6 | stacking | 2 | paired | -0.02950 | -0.01131 |
| 6 | threshold | 2 | paired | -0.12765 | -0.07805 |
| 6 | top_k | 2 | paired | -0.10683 | -0.04040 |
| 7 | – | 2 | paired | -0.24133 | -0.17663 |
| 8 | – | 9 | paired | -0.23745 | -0.20192 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11590 | -0.05882 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10438 | -0.04156 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10402 | -0.04134 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10709 | -0.04089 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12104 | -0.06219 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03375 | -0.01578 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14398 | -0.05096 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10709 | -0.04089 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10438 | -0.04156 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10438 | -0.04156 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10438 | -0.04156 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21831 | -0.18280 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26263 | -0.20222 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0570 | 2.7042 | – | 1515520 | – |
| 2 | – | – | 0.9018 | 8.9892 | – | – | – |
| 3 | – | – | 0.9537 | – | backward_elimination 14.3191, best_party 2.3847, cost_aware 8.1355, diversity_selection 12.4546, dynamic_selection 13.7309, equal_weights 15.7855, exhaustive_selection 14.8838, forward_selection 17.0377, learned_weights 13.4116, stacking 11.4939, threshold 15.6326, top_k 12.7109 | 12541952 | – |
| 4 | – | – | 0.5049 | 7.7043 | – | – | – |
| 5 | – | – | 1.2632 | – | backward_elimination 16.0706, best_party 3.4320, cost_aware 8.1209, diversity_selection 15.0697, dynamic_selection 11.8656, equal_weights 15.5089, exhaustive_selection 18.2591, forward_selection 17.2195, learned_weights 17.7915, stacking 12.6784, threshold 9.3691, top_k 14.2100 | 11005952 | – |
| 6 | – | – | 1.1530 | – | backward_elimination 12.8992, best_party 2.9208, cost_aware 7.6050, diversity_selection 10.9045, dynamic_selection 9.6032, equal_weights 16.4087, exhaustive_selection 13.4183, forward_selection 10.7185, learned_weights 10.7988, stacking 12.4486, threshold 5.2187, top_k 12.1179 | 11223040 | – |
| 7 | – | – | 0.0498 | 3.9645 | – | 1437696 | – |
| 8 | – | – | 0.0337 | 2.8105 | – | 1892352 | – |
| 9 | – | – | 0.4195 | 5.2531 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

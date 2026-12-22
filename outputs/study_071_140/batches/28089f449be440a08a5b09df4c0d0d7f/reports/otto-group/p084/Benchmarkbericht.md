# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 2 | otto-group | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36058 | 0.49612 |
| 3 | otto-group | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23661 | 0.49006 |
| 4 | otto-group | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50998 | 0.66500 |
| 4 | otto-group | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38858 | 0.57094 |
| 4 | otto-group | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50998 | 0.66500 |
| 4 | otto-group | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50998 | 0.66500 |
| 4 | otto-group | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56176 | 0.72099 |
| 4 | otto-group | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47851 | 0.67809 |
| 4 | otto-group | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50998 | 0.66500 |
| 4 | otto-group | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50998 | 0.66500 |
| 4 | otto-group | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45254 | 0.64076 |
| 4 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71074 | 0.77303 |
| 4 | otto-group | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49723 | 0.64011 |
| 4 | otto-group | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50133 | 0.66920 |
| 5 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 6 | otto-group | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51361 | 0.69497 |
| 6 | otto-group | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.44194 | 0.59769 |
| 6 | otto-group | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51361 | 0.69497 |
| 6 | otto-group | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51361 | 0.69497 |
| 6 | otto-group | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56304 | 0.71194 |
| 6 | otto-group | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45586 | 0.66338 |
| 6 | otto-group | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51361 | 0.69497 |
| 6 | otto-group | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51361 | 0.69497 |
| 6 | otto-group | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48418 | 0.66168 |
| 6 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70788 | 0.77343 |
| 6 | otto-group | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.44194 | 0.59769 |
| 6 | otto-group | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51361 | 0.69497 |
| 7 | otto-group | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52503 | 0.68940 |
| 7 | otto-group | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40011 | 0.52602 |
| 7 | otto-group | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51523 | 0.67469 |
| 7 | otto-group | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52503 | 0.68940 |
| 7 | otto-group | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55850 | 0.71477 |
| 7 | otto-group | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50576 | 0.68633 |
| 7 | otto-group | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52503 | 0.68940 |
| 7 | otto-group | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52503 | 0.68940 |
| 7 | otto-group | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45794 | 0.63486 |
| 7 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71046 | 0.77618 |
| 7 | otto-group | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50525 | 0.67275 |
| 7 | otto-group | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52503 | 0.68940 |
| 8 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |
| 9 | otto-group | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35453 | 0.52691 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.22217 | -0.23756 |
| 3 | – | 1 | paired | -0.33747 | -0.24038 |
| 4 | backward_elimination | 5 | paired | -0.07277 | -0.06868 |
| 4 | best_party | 5 | paired | -0.19417 | -0.16273 |
| 4 | cost_aware | 5 | paired | -0.07277 | -0.06868 |
| 4 | diversity_selection | 5 | paired | -0.07277 | -0.06868 |
| 4 | dynamic_selection | 5 | paired | -0.02099 | -0.01269 |
| 4 | equal_weights | 5 | paired | -0.10424 | -0.05559 |
| 4 | exhaustive_selection | 5 | paired | -0.07277 | -0.06868 |
| 4 | forward_selection | 5 | paired | -0.07277 | -0.06868 |
| 4 | learned_weights | 5 | paired | -0.13021 | -0.09292 |
| 4 | stacking | 5 | paired | +0.12799 | +0.03935 |
| 4 | threshold | 5 | paired | -0.08552 | -0.09357 |
| 4 | top_k | 5 | paired | -0.08142 | -0.06448 |
| 6 | backward_elimination | 8 | paired | -0.06617 | -0.03571 |
| 6 | best_party | 8 | paired | -0.13784 | -0.13300 |
| 6 | cost_aware | 8 | paired | -0.06617 | -0.03571 |
| 6 | diversity_selection | 8 | paired | -0.06617 | -0.03571 |
| 6 | dynamic_selection | 8 | paired | -0.01675 | -0.01875 |
| 6 | equal_weights | 8 | paired | -0.12393 | -0.06731 |
| 6 | exhaustive_selection | 8 | paired | -0.06617 | -0.03571 |
| 6 | forward_selection | 8 | paired | -0.06617 | -0.03571 |
| 6 | learned_weights | 8 | paired | -0.09561 | -0.06900 |
| 6 | stacking | 8 | paired | +0.12810 | +0.04274 |
| 6 | threshold | 8 | paired | -0.13784 | -0.13300 |
| 6 | top_k | 8 | paired | -0.06617 | -0.03571 |
| 7 | backward_elimination | 1 | paired | -0.04905 | -0.04105 |
| 7 | best_party | 1 | paired | -0.17397 | -0.20443 |
| 7 | cost_aware | 1 | paired | -0.05885 | -0.05575 |
| 7 | diversity_selection | 1 | paired | -0.04905 | -0.04105 |
| 7 | dynamic_selection | 1 | paired | -0.01558 | -0.01568 |
| 7 | equal_weights | 1 | paired | -0.06832 | -0.04412 |
| 7 | exhaustive_selection | 1 | paired | -0.04905 | -0.04105 |
| 7 | forward_selection | 1 | paired | -0.04905 | -0.04105 |
| 7 | learned_weights | 1 | paired | -0.11613 | -0.09559 |
| 7 | stacking | 1 | paired | +0.13638 | +0.04573 |
| 7 | threshold | 1 | paired | -0.06883 | -0.05769 |
| 7 | top_k | 1 | paired | -0.04905 | -0.04105 |
| 9 | – | 8 | paired | -0.22525 | -0.20378 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06593 | -0.05338 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.13082 | +0.04261 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09883 | -0.05567 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06266 | -0.04848 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11398 | -0.08584 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26163 | -0.22724 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09740 | -0.09475 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16866 | -0.16672 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06555 | -0.04708 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06266 | -0.04848 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06266 | -0.04848 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06266 | -0.04848 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01777 | -0.01570 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.0758 | 0.1004 | – | – | – |
| 2 | – | – | 0.0595 | 0.0811 | – | – | – |
| 3 | – | – | 0.0410 | 0.0728 | – | – | – |
| 4 | – | – | 6.4163 | – | backward_elimination 0.2164, best_party 0.0756, cost_aware 0.2051, diversity_selection 0.2012, dynamic_selection 0.3205, equal_weights 0.3275, exhaustive_selection 0.1978, forward_selection 0.2016, learned_weights 0.3163, stacking 0.3161, threshold 0.1470, top_k 0.2004 | – | – |
| 5 | – | – | 2.8391 | 0.1014 | – | – | – |
| 6 | – | – | 7.0922 | – | backward_elimination 0.2040, best_party 0.0714, cost_aware 0.2047, diversity_selection 0.2041, dynamic_selection 0.3434, equal_weights 0.3288, exhaustive_selection 0.2055, forward_selection 0.2055, learned_weights 0.3220, stacking 0.3148, threshold 0.0715, top_k 0.2045 | – | – |
| 7 | – | – | 6.9929 | – | backward_elimination 0.2620, best_party 0.0659, cost_aware 0.2145, diversity_selection 0.2644, dynamic_selection 0.3209, equal_weights 0.3282, exhaustive_selection 0.2720, forward_selection 0.2664, learned_weights 0.3186, stacking 0.3419, threshold 0.2143, top_k 0.2611 | – | – |
| 8 | – | – | 2.6470 | 0.1139 | – | – | – |
| 9 | – | – | 0.0483 | 0.0831 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

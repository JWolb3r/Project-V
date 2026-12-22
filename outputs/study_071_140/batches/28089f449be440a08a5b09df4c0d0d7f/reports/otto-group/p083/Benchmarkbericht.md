# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 2 | otto-group | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36058 | 0.49612 |
| 3 | otto-group | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52503 | 0.68940 |
| 3 | otto-group | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40011 | 0.52602 |
| 3 | otto-group | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51523 | 0.67469 |
| 3 | otto-group | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52503 | 0.68940 |
| 3 | otto-group | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55850 | 0.71477 |
| 3 | otto-group | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50576 | 0.68633 |
| 3 | otto-group | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52503 | 0.68940 |
| 3 | otto-group | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52503 | 0.68940 |
| 3 | otto-group | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.45794 | 0.63486 |
| 3 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71046 | 0.77618 |
| 3 | otto-group | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50525 | 0.67275 |
| 3 | otto-group | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52503 | 0.68940 |
| 4 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 5 | otto-group | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35453 | 0.52691 |
| 6 | otto-group | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51361 | 0.69497 |
| 6 | otto-group | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.44194 | 0.59769 |
| 6 | otto-group | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51361 | 0.69497 |
| 6 | otto-group | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51361 | 0.69497 |
| 6 | otto-group | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56304 | 0.71194 |
| 6 | otto-group | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.45586 | 0.66338 |
| 6 | otto-group | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51361 | 0.69497 |
| 6 | otto-group | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51361 | 0.69497 |
| 6 | otto-group | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48418 | 0.66168 |
| 6 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70788 | 0.77343 |
| 6 | otto-group | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.44194 | 0.59769 |
| 6 | otto-group | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51361 | 0.69497 |
| 7 | otto-group | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50998 | 0.66500 |
| 7 | otto-group | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.38858 | 0.57094 |
| 7 | otto-group | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50998 | 0.66500 |
| 7 | otto-group | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50998 | 0.66500 |
| 7 | otto-group | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56176 | 0.72099 |
| 7 | otto-group | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47851 | 0.67809 |
| 7 | otto-group | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50998 | 0.66500 |
| 7 | otto-group | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50998 | 0.66500 |
| 7 | otto-group | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.45254 | 0.64076 |
| 7 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71074 | 0.77303 |
| 7 | otto-group | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49723 | 0.64011 |
| 7 | otto-group | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50133 | 0.66920 |
| 8 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |
| 9 | otto-group | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23661 | 0.49006 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.22217 | -0.23756 |
| 3 | backward_elimination | 1 | paired | -0.04905 | -0.04105 |
| 3 | best_party | 1 | paired | -0.17397 | -0.20443 |
| 3 | cost_aware | 1 | paired | -0.05885 | -0.05575 |
| 3 | diversity_selection | 1 | paired | -0.04905 | -0.04105 |
| 3 | dynamic_selection | 1 | paired | -0.01558 | -0.01568 |
| 3 | equal_weights | 1 | paired | -0.06832 | -0.04412 |
| 3 | exhaustive_selection | 1 | paired | -0.04905 | -0.04105 |
| 3 | forward_selection | 1 | paired | -0.04905 | -0.04105 |
| 3 | learned_weights | 1 | paired | -0.11613 | -0.09559 |
| 3 | stacking | 1 | paired | +0.13638 | +0.04573 |
| 3 | threshold | 1 | paired | -0.06883 | -0.05769 |
| 3 | top_k | 1 | paired | -0.04905 | -0.04105 |
| 5 | – | 8 | paired | -0.22525 | -0.20378 |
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
| 7 | backward_elimination | 4 | paired | -0.07277 | -0.06868 |
| 7 | best_party | 4 | paired | -0.19417 | -0.16273 |
| 7 | cost_aware | 4 | paired | -0.07277 | -0.06868 |
| 7 | diversity_selection | 4 | paired | -0.07277 | -0.06868 |
| 7 | dynamic_selection | 4 | paired | -0.02099 | -0.01269 |
| 7 | equal_weights | 4 | paired | -0.10424 | -0.05559 |
| 7 | exhaustive_selection | 4 | paired | -0.07277 | -0.06868 |
| 7 | forward_selection | 4 | paired | -0.07277 | -0.06868 |
| 7 | learned_weights | 4 | paired | -0.13021 | -0.09292 |
| 7 | stacking | 4 | paired | +0.12799 | +0.03935 |
| 7 | threshold | 4 | paired | -0.08552 | -0.09357 |
| 7 | top_k | 4 | paired | -0.08142 | -0.06448 |
| 9 | – | 1 | paired | -0.33747 | -0.24038 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16866 | -0.16672 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11398 | -0.08584 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09883 | -0.05567 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.13082 | +0.04261 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06266 | -0.04848 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06266 | -0.04848 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06555 | -0.04708 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.26163 | -0.22724 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06593 | -0.05338 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09740 | -0.09475 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01777 | -0.01570 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06266 | -0.04848 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06266 | -0.04848 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.4139 | 0.1125 | – | – | – |
| 2 | – | – | 0.0597 | 0.0770 | – | – | – |
| 3 | – | – | 7.3869 | – | backward_elimination 0.2707, best_party 0.0619, cost_aware 0.2103, diversity_selection 0.2661, dynamic_selection 0.3206, equal_weights 0.3314, exhaustive_selection 0.2781, forward_selection 0.2696, learned_weights 0.3210, stacking 0.3190, threshold 0.2188, top_k 0.2606 | – | – |
| 4 | – | – | 3.0283 | 0.1136 | – | – | – |
| 5 | – | – | 0.0447 | 0.0835 | – | – | – |
| 6 | – | – | 7.2246 | – | backward_elimination 0.2045, best_party 0.0733, cost_aware 0.2044, diversity_selection 0.2180, dynamic_selection 0.3227, equal_weights 0.3147, exhaustive_selection 0.2061, forward_selection 0.2229, learned_weights 0.3398, stacking 0.3304, threshold 0.0706, top_k 0.2048 | – | – |
| 7 | – | – | 6.7751 | – | backward_elimination 0.2050, best_party 0.0732, cost_aware 0.1992, diversity_selection 0.1994, dynamic_selection 0.3194, equal_weights 0.3213, exhaustive_selection 0.2185, forward_selection 0.2003, learned_weights 0.3127, stacking 0.3168, threshold 0.1481, top_k 0.2077 | – | – |
| 8 | – | – | 2.3143 | 0.0945 | – | – | – |
| 9 | – | – | 0.0410 | 0.0724 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

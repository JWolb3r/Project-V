# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29565 | 0.56141 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35093 | 0.57149 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31304 | 0.57001 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35134 | 0.57057 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35134 | 0.57057 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35134 | 0.57057 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35134 | 0.57057 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.24950 | 0.54732 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.30056 | 0.56441 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35134 | 0.57057 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35134 | 0.57057 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33440 | 0.57121 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38513 | 0.58564 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35134 | 0.57057 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35134 | 0.57057 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35134 | 0.57057 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34713 | 0.57066 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34713 | 0.57066 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34713 | 0.57066 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34713 | 0.57066 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.25164 | 0.54521 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29338 | 0.56014 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34713 | 0.57066 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34713 | 0.57066 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32767 | 0.56851 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38712 | 0.58774 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34713 | 0.57066 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34713 | 0.57066 |
| 7 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.24045 | 0.54145 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35093 | 0.57149 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35093 | 0.57149 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35093 | 0.57149 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35093 | 0.57149 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.25417 | 0.54928 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.30086 | 0.56478 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35093 | 0.57149 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35093 | 0.57149 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33404 | 0.57233 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38244 | 0.58738 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35093 | 0.57149 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35093 | 0.57149 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30626 | 0.56435 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | +0.03789 | +0.00148 |
| 4 | backward_elimination | 1 | paired | +0.05569 | +0.00916 |
| 4 | best_party | 1 | paired | +0.05569 | +0.00916 |
| 4 | cost_aware | 1 | paired | +0.05569 | +0.00916 |
| 4 | diversity_selection | 1 | paired | +0.05569 | +0.00916 |
| 4 | dynamic_selection | 1 | paired | -0.04615 | -0.01409 |
| 4 | equal_weights | 1 | paired | +0.00491 | +0.00301 |
| 4 | exhaustive_selection | 1 | paired | +0.05569 | +0.00916 |
| 4 | forward_selection | 1 | paired | +0.05569 | +0.00916 |
| 4 | learned_weights | 1 | paired | +0.03875 | +0.00980 |
| 4 | stacking | 1 | paired | +0.08948 | +0.02424 |
| 4 | threshold | 1 | paired | +0.05569 | +0.00916 |
| 4 | top_k | 1 | paired | +0.05569 | +0.00916 |
| 5 | – | 1 | paired | +0.05569 | +0.00916 |
| 6 | backward_elimination | 9 | paired | +0.04087 | +0.00631 |
| 6 | best_party | 9 | paired | +0.04087 | +0.00631 |
| 6 | cost_aware | 9 | paired | +0.04087 | +0.00631 |
| 6 | diversity_selection | 9 | paired | +0.04087 | +0.00631 |
| 6 | dynamic_selection | 9 | paired | -0.05462 | -0.01913 |
| 6 | equal_weights | 9 | paired | -0.01288 | -0.00421 |
| 6 | exhaustive_selection | 9 | paired | +0.04087 | +0.00631 |
| 6 | forward_selection | 9 | paired | +0.04087 | +0.00631 |
| 6 | learned_weights | 9 | paired | +0.02141 | +0.00416 |
| 6 | stacking | 9 | paired | +0.08086 | +0.02339 |
| 6 | threshold | 9 | paired | +0.04087 | +0.00631 |
| 6 | top_k | 9 | paired | +0.04087 | +0.00631 |
| 7 | – | 9 | paired | -0.06581 | -0.02290 |
| 8 | backward_elimination | 3 | paired | +0.03789 | +0.00148 |
| 8 | best_party | 3 | paired | +0.03789 | +0.00148 |
| 8 | cost_aware | 3 | paired | +0.03789 | +0.00148 |
| 8 | diversity_selection | 3 | paired | +0.03789 | +0.00148 |
| 8 | dynamic_selection | 3 | paired | -0.05887 | -0.02073 |
| 8 | equal_weights | 3 | paired | -0.01218 | -0.00523 |
| 8 | exhaustive_selection | 3 | paired | +0.03789 | +0.00148 |
| 8 | forward_selection | 3 | paired | +0.03789 | +0.00148 |
| 8 | learned_weights | 3 | paired | +0.02100 | +0.00232 |
| 8 | stacking | 3 | paired | +0.06940 | +0.01737 |
| 8 | threshold | 3 | paired | +0.03789 | +0.00148 |
| 8 | top_k | 3 | paired | +0.03789 | +0.00148 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04482 | +0.00565 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04482 | +0.00565 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04482 | +0.00565 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07991 | +0.02167 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05322 | -0.01798 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04482 | +0.00565 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04482 | +0.00565 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04482 | +0.00565 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02705 | +0.00543 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04482 | +0.00565 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00672 | -0.00214 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00925 | -0.00409 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04482 | +0.00565 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.0798 | 0.7711 | – | – | – |
| 2 | – | – | 0.1887 | 0.4013 | – | 12767232 | – |
| 3 | – | – | 15.8202 | 0.9503 | – | – | – |
| 4 | – | – | 13.5285 | – | backward_elimination 0.3506, best_party 0.3148, cost_aware 0.3138, diversity_selection 0.3195, dynamic_selection 0.8855, equal_weights 0.9211, exhaustive_selection 0.3584, forward_selection 0.3011, learned_weights 0.8941, stacking 0.8936, threshold 0.2967, top_k 0.3345 | 92434432 | – |
| 5 | – | – | 0.1554 | 0.4147 | – | 15446016 | – |
| 6 | – | – | 17.0423 | – | backward_elimination 0.3128, best_party 0.3681, cost_aware 0.6235, diversity_selection 0.3691, dynamic_selection 0.9458, equal_weights 1.0528, exhaustive_selection 0.2692, forward_selection 0.2446, learned_weights 0.9007, stacking 1.0023, threshold 0.3658, top_k 0.2844 | 101027840 | – |
| 7 | – | – | 0.2211 | 1.6887 | – | 13697024 | – |
| 8 | – | – | 14.5263 | – | backward_elimination 0.4310, best_party 0.2661, cost_aware 0.4003, diversity_selection 0.4358, dynamic_selection 1.0771, equal_weights 1.0114, exhaustive_selection 0.2750, forward_selection 0.2543, learned_weights 0.9331, stacking 0.9914, threshold 0.2921, top_k 0.2667 | 92893184 | – |
| 9 | – | – | 16.0809 | 0.9901 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40424 | 0.74411 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39385 | 0.73006 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39385 | 0.73006 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39385 | 0.73006 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39385 | 0.73006 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36564 | 0.72783 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36944 | 0.73416 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39385 | 0.73006 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39385 | 0.73006 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39424 | 0.73092 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.42652 | 0.75322 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39385 | 0.73006 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39385 | 0.73006 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30379 | 0.67593 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29306 | 0.69921 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40424 | 0.74411 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40695 | 0.74268 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40695 | 0.74268 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40695 | 0.74268 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36134 | 0.73263 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37060 | 0.74271 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40695 | 0.74268 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40695 | 0.74268 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39529 | 0.74550 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40720 | 0.75055 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39646 | 0.74703 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40695 | 0.74268 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36155 | 0.72457 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41490 | 0.75127 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41490 | 0.75127 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36155 | 0.72457 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.34700 | 0.71044 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35595 | 0.72553 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36155 | 0.72457 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36155 | 0.72457 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40388 | 0.75062 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41651 | 0.75244 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36155 | 0.72457 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36155 | 0.72457 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.02881 | -0.00061 |
| 2 | backward_elimination | 7 | paired | +0.00780 | -0.01368 |
| 2 | best_party | 7 | paired | +0.00780 | -0.01368 |
| 2 | cost_aware | 7 | paired | +0.00780 | -0.01368 |
| 2 | diversity_selection | 7 | paired | +0.00780 | -0.01368 |
| 2 | dynamic_selection | 7 | paired | -0.02042 | -0.01591 |
| 2 | equal_weights | 7 | paired | -0.01662 | -0.00959 |
| 2 | exhaustive_selection | 7 | paired | +0.00780 | -0.01368 |
| 2 | forward_selection | 7 | paired | +0.00780 | -0.01368 |
| 2 | learned_weights | 7 | paired | +0.00819 | -0.01282 |
| 2 | stacking | 7 | paired | +0.04047 | +0.00948 |
| 2 | threshold | 7 | paired | +0.00780 | -0.01368 |
| 2 | top_k | 7 | paired | +0.00780 | -0.01368 |
| 4 | – | 3 | paired | -0.08653 | -0.06966 |
| 6 | – | 7 | paired | -0.09299 | -0.04454 |
| 8 | backward_elimination | 5 | paired | +0.02881 | -0.00061 |
| 8 | best_party | 5 | paired | +0.03152 | -0.00204 |
| 8 | cost_aware | 5 | paired | +0.03152 | -0.00204 |
| 8 | diversity_selection | 5 | paired | +0.03152 | -0.00204 |
| 8 | dynamic_selection | 5 | paired | -0.01409 | -0.01209 |
| 8 | equal_weights | 5 | paired | -0.00484 | -0.00201 |
| 8 | exhaustive_selection | 5 | paired | +0.03152 | -0.00204 |
| 8 | forward_selection | 5 | paired | +0.03152 | -0.00204 |
| 8 | learned_weights | 5 | paired | +0.01986 | +0.00078 |
| 8 | stacking | 5 | paired | +0.03177 | +0.00583 |
| 8 | threshold | 5 | paired | +0.02103 | +0.00231 |
| 8 | top_k | 5 | paired | +0.03152 | -0.00204 |
| 9 | backward_elimination | 3 | paired | -0.02877 | -0.02103 |
| 9 | best_party | 3 | paired | +0.02458 | +0.00567 |
| 9 | cost_aware | 3 | paired | +0.02458 | +0.00567 |
| 9 | diversity_selection | 3 | paired | -0.02877 | -0.02103 |
| 9 | dynamic_selection | 3 | paired | -0.04333 | -0.03515 |
| 9 | equal_weights | 3 | paired | -0.03437 | -0.02006 |
| 9 | exhaustive_selection | 3 | paired | -0.02877 | -0.02103 |
| 9 | forward_selection | 3 | paired | -0.02877 | -0.02103 |
| 9 | learned_weights | 3 | paired | +0.01356 | +0.00502 |
| 9 | stacking | 3 | paired | +0.02619 | +0.00684 |
| 9 | threshold | 3 | paired | -0.02877 | -0.02103 |
| 9 | top_k | 3 | paired | -0.02877 | -0.02103 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02130 | -0.00335 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00351 | -0.01225 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00351 | -0.01225 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00261 | -0.01178 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00351 | -0.01225 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01387 | -0.00234 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00351 | -0.01225 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00002 | -0.01080 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02130 | -0.00335 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03281 | +0.00738 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05024 | -0.03827 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01861 | -0.01055 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02594 | -0.02105 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0461 | 0.9579 | – | – | – |
| 2 | – | – | 13.0441 | – | backward_elimination 1.0216, best_party 1.0147, cost_aware 1.0448, diversity_selection 0.9859, dynamic_selection 3.0903, equal_weights 2.9457, exhaustive_selection 0.9959, forward_selection 0.9760, learned_weights 2.8964, stacking 2.9100, threshold 0.9928, top_k 0.9968 | – | – |
| 3 | – | – | 5.6551 | 1.4029 | – | – | – |
| 4 | – | – | 0.0647 | 1.0595 | – | – | – |
| 5 | – | – | 5.3568 | 1.2157 | – | – | – |
| 6 | – | – | 0.0333 | 1.1474 | – | – | – |
| 7 | – | – | 5.3811 | 1.2123 | – | – | – |
| 8 | – | – | 13.0736 | – | backward_elimination 0.9401, best_party 0.8902, cost_aware 0.8989, diversity_selection 0.8723, dynamic_selection 2.7933, equal_weights 2.7854, exhaustive_selection 0.8797, forward_selection 0.8755, learned_weights 2.8892, stacking 2.8771, threshold 1.7766, top_k 0.8915 | – | – |
| 9 | – | – | 13.0917 | – | backward_elimination 1.8942, best_party 0.9111, cost_aware 0.8775, diversity_selection 1.8596, dynamic_selection 2.8237, equal_weights 2.7612, exhaustive_selection 1.8623, forward_selection 1.9115, learned_weights 2.8111, stacking 2.7651, threshold 1.8940, top_k 1.8189 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.18375 | 0.54562 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24628 | 0.66325 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26383 | 0.69378 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26383 | 0.69378 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24628 | 0.66325 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.16084 | 0.55786 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.15583 | 0.55411 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24628 | 0.66325 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24628 | 0.66325 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26381 | 0.69392 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33506 | 0.71743 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26383 | 0.69378 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24628 | 0.66325 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.15459 | 0.54446 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25093 | 0.66789 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26525 | 0.69418 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25093 | 0.66789 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25093 | 0.66789 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.16225 | 0.55953 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.15383 | 0.55237 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25093 | 0.66789 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25093 | 0.66789 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26529 | 0.69416 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32076 | 0.72294 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26525 | 0.69418 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25093 | 0.66789 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.18278 | 0.54490 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25124 | 0.66553 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26703 | 0.69375 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26703 | 0.69375 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25124 | 0.66553 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.16598 | 0.56341 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.15147 | 0.55008 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25124 | 0.66553 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25124 | 0.66553 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26676 | 0.69385 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31812 | 0.72295 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26703 | 0.69375 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25124 | 0.66553 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.15667 | -0.16210 |
| 2 | backward_elimination | 4 | paired | -0.09301 | -0.04612 |
| 2 | best_party | 4 | paired | -0.07546 | -0.01559 |
| 2 | cost_aware | 4 | paired | -0.07546 | -0.01559 |
| 2 | diversity_selection | 4 | paired | -0.09301 | -0.04612 |
| 2 | dynamic_selection | 4 | paired | -0.17845 | -0.15151 |
| 2 | equal_weights | 4 | paired | -0.18346 | -0.15526 |
| 2 | exhaustive_selection | 4 | paired | -0.09301 | -0.04612 |
| 2 | forward_selection | 4 | paired | -0.09301 | -0.04612 |
| 2 | learned_weights | 4 | paired | -0.07548 | -0.01545 |
| 2 | stacking | 4 | paired | -0.00423 | +0.00806 |
| 2 | threshold | 4 | paired | -0.07546 | -0.01559 |
| 2 | top_k | 4 | paired | -0.09301 | -0.04612 |
| 3 | – | 4 | paired | -0.18470 | -0.16491 |
| 5 | backward_elimination | 9 | paired | -0.08929 | -0.04008 |
| 5 | best_party | 9 | paired | -0.07496 | -0.01379 |
| 5 | cost_aware | 9 | paired | -0.08929 | -0.04008 |
| 5 | diversity_selection | 9 | paired | -0.08929 | -0.04008 |
| 5 | dynamic_selection | 9 | paired | -0.17797 | -0.14844 |
| 5 | equal_weights | 9 | paired | -0.18639 | -0.15560 |
| 5 | exhaustive_selection | 9 | paired | -0.08929 | -0.04008 |
| 5 | forward_selection | 9 | paired | -0.08929 | -0.04008 |
| 5 | learned_weights | 9 | paired | -0.07493 | -0.01381 |
| 5 | stacking | 9 | paired | -0.01946 | +0.01497 |
| 5 | threshold | 9 | paired | -0.07496 | -0.01379 |
| 5 | top_k | 9 | paired | -0.08929 | -0.04008 |
| 6 | – | 9 | paired | -0.15744 | -0.16307 |
| 8 | backward_elimination | 7 | paired | -0.08917 | -0.04219 |
| 8 | best_party | 7 | paired | -0.07338 | -0.01397 |
| 8 | cost_aware | 7 | paired | -0.07338 | -0.01397 |
| 8 | diversity_selection | 7 | paired | -0.08917 | -0.04219 |
| 8 | dynamic_selection | 7 | paired | -0.17443 | -0.14431 |
| 8 | equal_weights | 7 | paired | -0.18894 | -0.15764 |
| 8 | exhaustive_selection | 7 | paired | -0.08917 | -0.04219 |
| 8 | forward_selection | 7 | paired | -0.08917 | -0.04219 |
| 8 | learned_weights | 7 | paired | -0.07365 | -0.01387 |
| 8 | stacking | 7 | paired | -0.02229 | +0.01523 |
| 8 | threshold | 7 | paired | -0.07338 | -0.01397 |
| 8 | top_k | 7 | paired | -0.08917 | -0.04219 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09049 | -0.04279 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01533 | +0.01276 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16627 | -0.16336 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09049 | -0.04279 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09049 | -0.04279 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18627 | -0.15617 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09049 | -0.04279 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07938 | -0.02321 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09049 | -0.04279 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07469 | -0.01438 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07460 | -0.01445 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17695 | -0.14809 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07460 | -0.01445 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0120 | 0.2196 | – | – | – |
| 2 | – | – | 35.6340 | – | backward_elimination 0.7356, best_party 0.4467, cost_aware 0.4458, diversity_selection 0.6050, dynamic_selection 1.2777, equal_weights 1.2032, exhaustive_selection 0.6272, forward_selection 0.6288, learned_weights 1.1004, stacking 1.1677, threshold 0.3875, top_k 0.5914 | – | – |
| 3 | – | – | 0.0109 | 0.2190 | – | – | – |
| 4 | – | – | 162.8688 | 0.5746 | – | – | – |
| 5 | – | – | 36.3204 | – | backward_elimination 0.6228, best_party 0.4220, cost_aware 0.5988, diversity_selection 0.6232, dynamic_selection 1.2428, equal_weights 1.1957, exhaustive_selection 0.6281, forward_selection 0.6396, learned_weights 1.2133, stacking 1.2311, threshold 0.4343, top_k 0.6471 | – | – |
| 6 | – | – | 0.0132 | 0.2463 | – | – | – |
| 7 | – | – | 162.0717 | 0.7355 | – | – | – |
| 8 | – | – | 40.1178 | – | backward_elimination 0.6666, best_party 0.4163, cost_aware 0.4499, diversity_selection 0.5875, dynamic_selection 1.2079, equal_weights 1.2051, exhaustive_selection 0.5925, forward_selection 0.6096, learned_weights 1.1699, stacking 1.1387, threshold 0.4207, top_k 0.6339 | – | – |
| 9 | – | – | 107.7796 | 0.6348 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41634 | 0.75310 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41634 | 0.75310 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41634 | 0.75310 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41634 | 0.75310 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37124 | 0.73908 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37643 | 0.74183 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41634 | 0.75310 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41634 | 0.75310 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40369 | 0.74947 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42031 | 0.75789 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37643 | 0.74183 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41634 | 0.75310 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41634 | 0.75310 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41885 | 0.76012 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41885 | 0.76012 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41885 | 0.76012 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41885 | 0.76012 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37470 | 0.74492 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36515 | 0.74284 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37470 | 0.74492 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41885 | 0.76012 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41885 | 0.76012 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41203 | 0.75943 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41092 | 0.75454 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37470 | 0.74492 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41885 | 0.76012 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38584 | 0.74403 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41673 | 0.75436 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41673 | 0.75436 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41673 | 0.75436 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41673 | 0.75436 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37107 | 0.73762 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37726 | 0.74453 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41673 | 0.75436 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41673 | 0.75436 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41517 | 0.75805 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41782 | 0.75734 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37726 | 0.74453 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41673 | 0.75436 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37582 | 0.74523 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.38038 | 0.74496 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34109 | 0.72207 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.03049 | +0.00907 |
| 1 | best_party | 5 | paired | +0.03049 | +0.00907 |
| 1 | cost_aware | 5 | paired | +0.03049 | +0.00907 |
| 1 | diversity_selection | 5 | paired | +0.03049 | +0.00907 |
| 1 | dynamic_selection | 5 | paired | -0.01460 | -0.00495 |
| 1 | equal_weights | 5 | paired | -0.00941 | -0.00220 |
| 1 | exhaustive_selection | 5 | paired | +0.03049 | +0.00907 |
| 1 | forward_selection | 5 | paired | +0.03049 | +0.00907 |
| 1 | learned_weights | 5 | paired | +0.01785 | +0.00544 |
| 1 | stacking | 5 | paired | +0.03446 | +0.01386 |
| 1 | threshold | 5 | paired | -0.00941 | -0.00220 |
| 1 | top_k | 5 | paired | +0.03049 | +0.00907 |
| 2 | – | 5 | paired | +0.03049 | +0.00907 |
| 3 | – | 7 | paired | +0.04303 | +0.01489 |
| 4 | backward_elimination | 7 | paired | +0.04303 | +0.01489 |
| 4 | best_party | 7 | paired | +0.04303 | +0.01489 |
| 4 | cost_aware | 7 | paired | +0.04303 | +0.01489 |
| 4 | diversity_selection | 7 | paired | -0.00112 | -0.00031 |
| 4 | dynamic_selection | 7 | paired | -0.01067 | -0.00240 |
| 4 | equal_weights | 7 | paired | -0.00112 | -0.00031 |
| 4 | exhaustive_selection | 7 | paired | +0.04303 | +0.01489 |
| 4 | forward_selection | 7 | paired | +0.04303 | +0.01489 |
| 4 | learned_weights | 7 | paired | +0.03621 | +0.01420 |
| 4 | stacking | 7 | paired | +0.03510 | +0.00930 |
| 4 | threshold | 7 | paired | -0.00112 | -0.00031 |
| 4 | top_k | 7 | paired | +0.04303 | +0.01489 |
| 6 | backward_elimination | 8 | paired | +0.03635 | +0.00940 |
| 6 | best_party | 8 | paired | +0.03635 | +0.00940 |
| 6 | cost_aware | 8 | paired | +0.03635 | +0.00940 |
| 6 | diversity_selection | 8 | paired | +0.03635 | +0.00940 |
| 6 | dynamic_selection | 8 | paired | -0.00931 | -0.00734 |
| 6 | equal_weights | 8 | paired | -0.00312 | -0.00043 |
| 6 | exhaustive_selection | 8 | paired | +0.03635 | +0.00940 |
| 6 | forward_selection | 8 | paired | +0.03635 | +0.00940 |
| 6 | learned_weights | 8 | paired | +0.03479 | +0.01309 |
| 6 | stacking | 8 | paired | +0.03744 | +0.01238 |
| 6 | threshold | 8 | paired | -0.00312 | -0.00043 |
| 6 | top_k | 8 | paired | +0.03635 | +0.00940 |
| 9 | – | 8 | paired | -0.03930 | -0.02289 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03567 | +0.01185 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00455 | -0.00098 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01141 | +0.00036 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03662 | +0.01112 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01153 | -0.00490 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03662 | +0.01112 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02962 | +0.01091 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03662 | +0.01112 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03662 | +0.01112 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02191 | +0.00605 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03662 | +0.01112 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03662 | +0.01112 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00455 | -0.00098 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 22.1156 | – | backward_elimination 3.5018, best_party 3.2208, cost_aware 3.2427, diversity_selection 5.3677, dynamic_selection 8.0726, equal_weights 7.4867, exhaustive_selection 2.9812, forward_selection 3.2840, learned_weights 8.4679, stacking 6.8016, threshold 7.1174, top_k 3.4602 | 26771456 | – |
| 2 | – | – | 0.3268 | 3.5069 | – | 3362816 | – |
| 3 | – | – | 0.3191 | 3.6597 | – | 2842624 | – |
| 4 | – | – | 22.4005 | – | backward_elimination 2.7498, best_party 2.8520, cost_aware 3.1150, diversity_selection 6.4636, dynamic_selection 6.5381, equal_weights 6.6798, exhaustive_selection 3.4206, forward_selection 2.7764, learned_weights 6.0217, stacking 6.3817, threshold 6.5880, top_k 2.4553 | 24887296 | – |
| 5 | – | – | 11.7055 | 5.1055 | – | – | – |
| 6 | – | – | 18.7685 | – | backward_elimination 2.8690, best_party 2.8377, cost_aware 2.2832, diversity_selection 3.0685, dynamic_selection 6.9082, equal_weights 6.3382, exhaustive_selection 2.4965, forward_selection 2.6997, learned_weights 6.3954, stacking 6.5575, threshold 6.1479, top_k 2.7230 | 24576000 | – |
| 7 | – | – | 11.6723 | 4.7161 | – | – | – |
| 8 | – | – | 12.9180 | 5.5407 | – | – | – |
| 9 | – | – | 0.3023 | 4.1683 | – | 6103040 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

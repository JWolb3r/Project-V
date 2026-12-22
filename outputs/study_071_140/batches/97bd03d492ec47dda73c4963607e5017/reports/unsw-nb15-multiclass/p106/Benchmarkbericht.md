# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.27633 | 0.63637 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28357 | 0.63442 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28618 | 0.66688 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26739 | 0.61065 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26739 | 0.61065 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28618 | 0.66688 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26794 | 0.65351 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28618 | 0.66688 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26739 | 0.61065 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26739 | 0.61065 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28217 | 0.65646 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34236 | 0.71942 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28339 | 0.65857 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26739 | 0.61065 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.27362 | 0.63465 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29467 | 0.66138 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.27633 | 0.63637 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29989 | 0.66965 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29467 | 0.66138 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28554 | 0.65268 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29467 | 0.66138 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29467 | 0.66138 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29467 | 0.66138 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28549 | 0.64248 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33125 | 0.71422 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29467 | 0.66138 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29467 | 0.66138 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30917 | 0.68472 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28149 | 0.64847 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30917 | 0.68472 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30917 | 0.68472 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28922 | 0.65823 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30418 | 0.67357 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30917 | 0.68472 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30917 | 0.68472 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30709 | 0.68300 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33615 | 0.71929 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30917 | 0.68472 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30917 | 0.68472 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.06388 | -0.07160 |
| 2 | – | 5 | paired | -0.05684 | -0.07330 |
| 4 | backward_elimination | 3 | paired | -0.05311 | -0.04248 |
| 4 | best_party | 3 | paired | -0.07190 | -0.09872 |
| 4 | cost_aware | 3 | paired | -0.07190 | -0.09872 |
| 4 | diversity_selection | 3 | paired | -0.05311 | -0.04248 |
| 4 | dynamic_selection | 3 | paired | -0.07135 | -0.05586 |
| 4 | equal_weights | 3 | paired | -0.05311 | -0.04248 |
| 4 | exhaustive_selection | 3 | paired | -0.07190 | -0.09872 |
| 4 | forward_selection | 3 | paired | -0.07190 | -0.09872 |
| 4 | learned_weights | 3 | paired | -0.05712 | -0.05290 |
| 4 | stacking | 3 | paired | +0.00308 | +0.01005 |
| 4 | threshold | 3 | paired | -0.05590 | -0.05079 |
| 4 | top_k | 3 | paired | -0.07190 | -0.09872 |
| 6 | – | 3 | paired | -0.06567 | -0.07471 |
| 7 | backward_elimination | 8 | paired | -0.04555 | -0.04659 |
| 7 | best_party | 8 | paired | -0.06388 | -0.07160 |
| 7 | cost_aware | 8 | paired | -0.04032 | -0.03832 |
| 7 | diversity_selection | 8 | paired | -0.04555 | -0.04659 |
| 7 | dynamic_selection | 8 | paired | -0.05468 | -0.05529 |
| 7 | equal_weights | 8 | paired | -0.04555 | -0.04659 |
| 7 | exhaustive_selection | 8 | paired | -0.04555 | -0.04659 |
| 7 | forward_selection | 8 | paired | -0.04555 | -0.04659 |
| 7 | learned_weights | 8 | paired | -0.05472 | -0.06549 |
| 7 | stacking | 8 | paired | -0.00897 | +0.00625 |
| 7 | threshold | 8 | paired | -0.04555 | -0.04659 |
| 7 | top_k | 8 | paired | -0.04555 | -0.04659 |
| 9 | backward_elimination | 5 | paired | -0.03124 | -0.02300 |
| 9 | best_party | 5 | paired | -0.05893 | -0.05924 |
| 9 | cost_aware | 5 | paired | -0.03124 | -0.02300 |
| 9 | diversity_selection | 5 | paired | -0.03124 | -0.02300 |
| 9 | dynamic_selection | 5 | paired | -0.05119 | -0.04949 |
| 9 | equal_weights | 5 | paired | -0.03623 | -0.03415 |
| 9 | exhaustive_selection | 5 | paired | -0.03124 | -0.02300 |
| 9 | forward_selection | 5 | paired | -0.03124 | -0.02300 |
| 9 | learned_weights | 5 | paired | -0.03332 | -0.02472 |
| 9 | stacking | 5 | paired | -0.00426 | +0.01157 |
| 9 | threshold | 5 | paired | -0.03124 | -0.02300 |
| 9 | top_k | 5 | paired | -0.03124 | -0.02300 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04330 | -0.03736 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04423 | -0.04013 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04956 | -0.05610 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00338 | +0.00929 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04956 | -0.05610 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05907 | -0.05355 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06490 | -0.07652 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04330 | -0.03736 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06213 | -0.07321 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04496 | -0.04107 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04956 | -0.05610 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04839 | -0.04770 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04782 | -0.05334 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0105 | 0.2731 | – | – | – |
| 2 | – | – | 0.0148 | 0.4743 | – | – | – |
| 3 | – | – | 181.7901 | 0.5870 | – | – | – |
| 4 | – | – | 84.5310 | – | backward_elimination 0.9285, best_party 0.2429, cost_aware 0.2367, diversity_selection 0.8745, dynamic_selection 0.8798, equal_weights 0.8865, exhaustive_selection 0.2585, forward_selection 0.2245, learned_weights 0.8664, stacking 0.9143, threshold 0.6221, top_k 0.2347 | – | – |
| 5 | – | – | 152.4733 | 0.5920 | – | – | – |
| 6 | – | – | 0.0118 | 0.5603 | – | – | – |
| 7 | – | – | 51.3577 | – | backward_elimination 0.8841, best_party 0.2611, cost_aware 0.6369, diversity_selection 0.7685, dynamic_selection 0.9059, equal_weights 0.8133, exhaustive_selection 0.8379, forward_selection 0.8636, learned_weights 0.8344, stacking 0.8759, threshold 0.8480, top_k 0.8900 | – | – |
| 8 | – | – | 106.3367 | 0.5408 | – | – | – |
| 9 | – | – | 38.4966 | – | backward_elimination 0.6457, best_party 0.2495, cost_aware 0.6254, diversity_selection 0.6377, dynamic_selection 0.9247, equal_weights 0.9107, exhaustive_selection 0.6208, forward_selection 0.6183, learned_weights 0.8621, stacking 0.9132, threshold 0.6302, top_k 0.6786 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

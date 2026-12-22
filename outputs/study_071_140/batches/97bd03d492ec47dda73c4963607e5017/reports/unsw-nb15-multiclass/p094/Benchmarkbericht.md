# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.18204 | 0.56721 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31917 | 0.69454 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31917 | 0.69454 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31917 | 0.69454 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31917 | 0.69454 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31917 | 0.69454 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21006 | 0.61907 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26626 | 0.66687 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31917 | 0.69454 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31917 | 0.69454 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31917 | 0.69454 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33939 | 0.71500 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31917 | 0.69454 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31917 | 0.69454 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32419 | 0.69570 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32419 | 0.69570 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32419 | 0.69570 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32419 | 0.69570 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21010 | 0.62569 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.27551 | 0.67337 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32419 | 0.69570 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32419 | 0.69570 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32418 | 0.69569 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34192 | 0.72193 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32419 | 0.69570 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32419 | 0.69570 |
| 6 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.18521 | 0.57380 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 9 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31843 | 0.69561 |
| 9 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31843 | 0.69561 |
| 9 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31843 | 0.69561 |
| 9 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31843 | 0.69561 |
| 9 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21057 | 0.62341 |
| 9 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26594 | 0.67065 |
| 9 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31843 | 0.69561 |
| 9 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31843 | 0.69561 |
| 9 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31844 | 0.69562 |
| 9 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34179 | 0.71347 |
| 9 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31843 | 0.69561 |
| 9 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31843 | 0.69561 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.15725 | -0.14215 |
| 2 | – | 8 | paired | -0.02104 | -0.01343 |
| 4 | backward_elimination | 8 | paired | -0.02104 | -0.01343 |
| 4 | best_party | 8 | paired | -0.02104 | -0.01343 |
| 4 | cost_aware | 8 | paired | -0.02104 | -0.01343 |
| 4 | diversity_selection | 8 | paired | -0.02104 | -0.01343 |
| 4 | dynamic_selection | 8 | paired | -0.13016 | -0.08890 |
| 4 | equal_weights | 8 | paired | -0.07395 | -0.04110 |
| 4 | exhaustive_selection | 8 | paired | -0.02104 | -0.01343 |
| 4 | forward_selection | 8 | paired | -0.02104 | -0.01343 |
| 4 | learned_weights | 8 | paired | -0.02105 | -0.01343 |
| 4 | stacking | 8 | paired | -0.00083 | +0.00703 |
| 4 | threshold | 8 | paired | -0.02104 | -0.01343 |
| 4 | top_k | 8 | paired | -0.02104 | -0.01343 |
| 5 | backward_elimination | 6 | paired | -0.01623 | -0.01202 |
| 5 | best_party | 6 | paired | -0.01623 | -0.01202 |
| 5 | cost_aware | 6 | paired | -0.01623 | -0.01202 |
| 5 | diversity_selection | 6 | paired | -0.01623 | -0.01202 |
| 5 | dynamic_selection | 6 | paired | -0.13031 | -0.08203 |
| 5 | equal_weights | 6 | paired | -0.06490 | -0.03435 |
| 5 | exhaustive_selection | 6 | paired | -0.01623 | -0.01202 |
| 5 | forward_selection | 6 | paired | -0.01623 | -0.01202 |
| 5 | learned_weights | 6 | paired | -0.01623 | -0.01203 |
| 5 | stacking | 6 | paired | +0.00151 | +0.01421 |
| 5 | threshold | 6 | paired | -0.01623 | -0.01202 |
| 5 | top_k | 6 | paired | -0.01623 | -0.01202 |
| 7 | – | 6 | paired | -0.15520 | -0.13392 |
| 9 | backward_elimination | 3 | paired | -0.02086 | -0.01376 |
| 9 | best_party | 3 | paired | -0.02086 | -0.01376 |
| 9 | cost_aware | 3 | paired | -0.02086 | -0.01376 |
| 9 | diversity_selection | 3 | paired | -0.02086 | -0.01376 |
| 9 | dynamic_selection | 3 | paired | -0.12872 | -0.08595 |
| 9 | equal_weights | 3 | paired | -0.07335 | -0.03872 |
| 9 | exhaustive_selection | 3 | paired | -0.02086 | -0.01376 |
| 9 | forward_selection | 3 | paired | -0.02086 | -0.01376 |
| 9 | learned_weights | 3 | paired | -0.02085 | -0.01374 |
| 9 | stacking | 3 | paired | +0.00250 | +0.00411 |
| 9 | threshold | 3 | paired | -0.02086 | -0.01376 |
| 9 | top_k | 3 | paired | -0.02086 | -0.01376 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01938 | -0.01307 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01938 | -0.01307 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11116 | -0.09650 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01938 | -0.01307 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01938 | -0.01307 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01938 | -0.01307 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01938 | -0.01307 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07074 | -0.03806 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00106 | +0.00845 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01938 | -0.01307 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01938 | -0.01307 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12973 | -0.08563 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01938 | -0.01307 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0143 | 0.2655 | – | – | – |
| 2 | – | – | 0.0151 | 0.5095 | – | – | – |
| 3 | – | – | 180.3947 | 0.5339 | – | – | – |
| 4 | – | – | 146.7082 | – | backward_elimination 0.5768, best_party 0.4416, cost_aware 0.4673, diversity_selection 0.4337, dynamic_selection 0.7150, equal_weights 0.6464, exhaustive_selection 0.4669, forward_selection 0.4615, learned_weights 0.6755, stacking 0.6795, threshold 0.4422, top_k 0.4452 | – | – |
| 5 | – | – | 222.1431 | – | backward_elimination 0.4799, best_party 0.4544, cost_aware 0.4503, diversity_selection 0.4307, dynamic_selection 0.6978, equal_weights 0.6774, exhaustive_selection 0.4322, forward_selection 0.4587, learned_weights 0.6721, stacking 0.7024, threshold 0.4639, top_k 0.4632 | – | – |
| 6 | – | – | 161.8123 | 0.5639 | – | – | – |
| 7 | – | – | 0.0140 | 0.2503 | – | – | – |
| 8 | – | – | 129.4653 | 0.6053 | – | – | – |
| 9 | – | – | 218.1543 | – | backward_elimination 0.5272, best_party 0.4666, cost_aware 0.4679, diversity_selection 0.4713, dynamic_selection 0.7156, equal_weights 0.6933, exhaustive_selection 0.4552, forward_selection 0.4507, learned_weights 0.6589, stacking 0.6543, threshold 0.4398, top_k 0.4634 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46450 | 0.64375 |
| 1 | otto-group | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33585 | 0.48069 |
| 1 | otto-group | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46586 | 0.64003 |
| 1 | otto-group | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46450 | 0.64375 |
| 1 | otto-group | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51237 | 0.69247 |
| 1 | otto-group | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.44064 | 0.64876 |
| 1 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46450 | 0.64375 |
| 1 | otto-group | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46450 | 0.64375 |
| 1 | otto-group | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40897 | 0.59260 |
| 1 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.65319 | 0.74911 |
| 1 | otto-group | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43338 | 0.60924 |
| 1 | otto-group | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46450 | 0.64375 |
| 2 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 3 | otto-group | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.17739 | 0.45394 |
| 4 | otto-group | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28200 | 0.44869 |
| 5 | otto-group | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46645 | 0.63769 |
| 5 | otto-group | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34520 | 0.52553 |
| 5 | otto-group | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46645 | 0.63769 |
| 5 | otto-group | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46645 | 0.63769 |
| 5 | otto-group | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52772 | 0.69796 |
| 5 | otto-group | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42003 | 0.64657 |
| 5 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46645 | 0.63769 |
| 5 | otto-group | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46645 | 0.63769 |
| 5 | otto-group | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40225 | 0.60302 |
| 5 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64416 | 0.74087 |
| 5 | otto-group | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34520 | 0.52553 |
| 5 | otto-group | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45466 | 0.63373 |
| 6 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 7 | otto-group | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28570 | 0.42445 |
| 8 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 9 | otto-group | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47332 | 0.67106 |
| 9 | otto-group | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.39441 | 0.56141 |
| 9 | otto-group | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47332 | 0.67106 |
| 9 | otto-group | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47332 | 0.67106 |
| 9 | otto-group | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52096 | 0.69611 |
| 9 | otto-group | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40336 | 0.63559 |
| 9 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47332 | 0.67106 |
| 9 | otto-group | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47332 | 0.67106 |
| 9 | otto-group | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.44428 | 0.63316 |
| 9 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64690 | 0.74257 |
| 9 | otto-group | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.39441 | 0.56141 |
| 9 | otto-group | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47332 | 0.67106 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.19781 | -0.11094 |
| 1 | best_party | 8 | paired | -0.32647 | -0.27400 |
| 1 | cost_aware | 8 | paired | -0.19645 | -0.11466 |
| 1 | diversity_selection | 8 | paired | -0.19781 | -0.11094 |
| 1 | dynamic_selection | 8 | paired | -0.14995 | -0.06222 |
| 1 | equal_weights | 8 | paired | -0.22167 | -0.10593 |
| 1 | exhaustive_selection | 8 | paired | -0.19781 | -0.11094 |
| 1 | forward_selection | 8 | paired | -0.19781 | -0.11094 |
| 1 | learned_weights | 8 | paired | -0.25335 | -0.16209 |
| 1 | stacking | 8 | paired | -0.00913 | -0.00558 |
| 1 | threshold | 8 | paired | -0.22893 | -0.14544 |
| 1 | top_k | 8 | paired | -0.19781 | -0.11094 |
| 3 | – | 8 | paired | -0.48493 | -0.30074 |
| 4 | – | 2 | paired | -0.38228 | -0.30349 |
| 5 | backward_elimination | 6 | paired | -0.20440 | -0.11983 |
| 5 | best_party | 6 | paired | -0.32565 | -0.23198 |
| 5 | cost_aware | 6 | paired | -0.20440 | -0.11983 |
| 5 | diversity_selection | 6 | paired | -0.20440 | -0.11983 |
| 5 | dynamic_selection | 6 | paired | -0.14313 | -0.05955 |
| 5 | equal_weights | 6 | paired | -0.25082 | -0.11094 |
| 5 | exhaustive_selection | 6 | paired | -0.20440 | -0.11983 |
| 5 | forward_selection | 6 | paired | -0.20440 | -0.11983 |
| 5 | learned_weights | 6 | paired | -0.26860 | -0.15449 |
| 5 | stacking | 6 | paired | -0.02669 | -0.01665 |
| 5 | threshold | 6 | paired | -0.32565 | -0.23198 |
| 5 | top_k | 6 | paired | -0.21619 | -0.12379 |
| 7 | – | 6 | paired | -0.38515 | -0.33306 |
| 9 | backward_elimination | 2 | paired | -0.19097 | -0.08112 |
| 9 | best_party | 2 | paired | -0.26987 | -0.19077 |
| 9 | cost_aware | 2 | paired | -0.19097 | -0.08112 |
| 9 | diversity_selection | 2 | paired | -0.19097 | -0.08112 |
| 9 | dynamic_selection | 2 | paired | -0.14332 | -0.05608 |
| 9 | equal_weights | 2 | paired | -0.26092 | -0.11660 |
| 9 | exhaustive_selection | 2 | paired | -0.19097 | -0.08112 |
| 9 | forward_selection | 2 | paired | -0.19097 | -0.08112 |
| 9 | learned_weights | 2 | paired | -0.22000 | -0.11902 |
| 9 | stacking | 2 | paired | -0.01738 | -0.00962 |
| 9 | threshold | 2 | paired | -0.26987 | -0.19077 |
| 9 | top_k | 2 | paired | -0.19097 | -0.08112 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24447 | -0.11116 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14546 | -0.05928 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20166 | -0.10528 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19773 | -0.10396 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01773 | -0.01061 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24732 | -0.14520 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19773 | -0.10396 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19773 | -0.10396 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19727 | -0.10520 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19773 | -0.10396 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.30733 | -0.23225 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.41745 | -0.31243 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.27482 | -0.18940 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.5111 | – | backward_elimination 0.0573, best_party 0.0143, cost_aware 0.0422, diversity_selection 0.0535, dynamic_selection 0.0682, equal_weights 0.0719, exhaustive_selection 0.0567, forward_selection 0.0556, learned_weights 0.0714, stacking 0.0707, threshold 0.0274, top_k 0.0551 | – | – |
| 2 | – | – | 16.7918 | 0.0397 | – | – | – |
| 3 | – | – | 0.0048 | 0.0265 | – | – | – |
| 4 | – | – | 0.0052 | 0.0239 | – | – | – |
| 5 | – | – | 7.2243 | – | backward_elimination 0.0430, best_party 0.0139, cost_aware 0.0397, diversity_selection 0.0402, dynamic_selection 0.0709, equal_weights 0.0729, exhaustive_selection 0.0400, forward_selection 0.0400, learned_weights 0.0665, stacking 0.0673, threshold 0.0147, top_k 0.0664 | – | – |
| 6 | – | – | 12.5738 | 0.0506 | – | – | – |
| 7 | – | – | 0.0046 | 0.0238 | – | – | – |
| 8 | – | – | 12.2090 | 0.0416 | – | – | – |
| 9 | – | – | 6.2882 | – | backward_elimination 0.0467, best_party 0.0155, cost_aware 0.0433, diversity_selection 0.0429, dynamic_selection 0.0799, equal_weights 0.0676, exhaustive_selection 0.0414, forward_selection 0.0655, learned_weights 0.0718, stacking 0.0743, threshold 0.0146, top_k 0.0414 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

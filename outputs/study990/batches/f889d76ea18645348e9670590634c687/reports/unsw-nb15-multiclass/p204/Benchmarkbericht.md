# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33777 | 0.67917 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.29289 | 0.65611 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33777 | 0.67917 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33109 | 0.68642 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30683 | 0.68213 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34071 | 0.71038 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33777 | 0.67917 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33777 | 0.67917 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32269 | 0.68799 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40164 | 0.74039 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35602 | 0.70468 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33777 | 0.67917 |
| 3 | unsw-nb15-multiclass | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.29414 | 0.65736 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43850 | 0.74871 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43850 | 0.74871 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43850 | 0.74871 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43850 | 0.74871 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31398 | 0.68902 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30773 | 0.70345 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43850 | 0.74871 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43850 | 0.74871 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40968 | 0.74858 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40297 | 0.75308 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43850 | 0.74871 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43850 | 0.74871 |
| 5 | unsw-nb15-multiclass | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.29289 | 0.65611 |
| 6 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 7 | unsw-nb15-multiclass | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43850 | 0.74871 |
| 8 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37657 | 0.70710 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41645 | 0.71189 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37657 | 0.70710 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37657 | 0.70710 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32405 | 0.68918 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36593 | 0.72115 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37657 | 0.70710 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37657 | 0.70710 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.39593 | 0.72572 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43007 | 0.74766 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37591 | 0.71657 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37591 | 0.71657 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.05352 | -0.03963 |
| 2 | best_party | 1 | paired | -0.09840 | -0.06269 |
| 2 | cost_aware | 1 | paired | -0.05352 | -0.03963 |
| 2 | diversity_selection | 1 | paired | -0.06021 | -0.03238 |
| 2 | dynamic_selection | 1 | paired | -0.08446 | -0.03667 |
| 2 | equal_weights | 1 | paired | -0.05059 | -0.00842 |
| 2 | exhaustive_selection | 1 | paired | -0.05352 | -0.03963 |
| 2 | forward_selection | 1 | paired | -0.05352 | -0.03963 |
| 2 | learned_weights | 1 | paired | -0.06861 | -0.03081 |
| 2 | stacking | 1 | paired | +0.01034 | +0.02159 |
| 2 | threshold | 1 | paired | -0.03527 | -0.01412 |
| 2 | top_k | 1 | paired | -0.05352 | -0.03963 |
| 3 | – | 8 | paired | -0.09041 | -0.06090 |
| 4 | backward_elimination | 6 | paired | +0.05183 | +0.02988 |
| 4 | best_party | 6 | paired | +0.05183 | +0.02988 |
| 4 | cost_aware | 6 | paired | +0.05183 | +0.02988 |
| 4 | diversity_selection | 6 | paired | +0.05183 | +0.02988 |
| 4 | dynamic_selection | 6 | paired | -0.07269 | -0.02981 |
| 4 | equal_weights | 6 | paired | -0.07894 | -0.01539 |
| 4 | exhaustive_selection | 6 | paired | +0.05183 | +0.02988 |
| 4 | forward_selection | 6 | paired | +0.05183 | +0.02988 |
| 4 | learned_weights | 6 | paired | +0.02301 | +0.02975 |
| 4 | stacking | 6 | paired | +0.01630 | +0.03425 |
| 4 | threshold | 6 | paired | +0.05183 | +0.02988 |
| 4 | top_k | 6 | paired | +0.05183 | +0.02988 |
| 5 | – | 1 | paired | -0.09840 | -0.06269 |
| 7 | – | 6 | paired | +0.05183 | +0.02988 |
| 9 | backward_elimination | 8 | paired | -0.00798 | -0.01116 |
| 9 | best_party | 8 | paired | +0.03190 | -0.00638 |
| 9 | cost_aware | 8 | paired | -0.00798 | -0.01116 |
| 9 | diversity_selection | 8 | paired | -0.00798 | -0.01116 |
| 9 | dynamic_selection | 8 | paired | -0.06050 | -0.02909 |
| 9 | equal_weights | 8 | paired | -0.01863 | +0.00289 |
| 9 | exhaustive_selection | 8 | paired | -0.00798 | -0.01116 |
| 9 | forward_selection | 8 | paired | -0.00798 | -0.01116 |
| 9 | learned_weights | 8 | paired | +0.01138 | +0.00745 |
| 9 | stacking | 8 | paired | +0.04552 | +0.02940 |
| 9 | threshold | 8 | paired | -0.00864 | -0.00169 |
| 9 | top_k | 8 | paired | -0.00864 | -0.00169 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00322 | -0.00697 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00322 | -0.00697 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00264 | +0.00469 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00545 | -0.00455 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00322 | -0.00697 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00344 | -0.00381 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00489 | -0.01306 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04938 | -0.00697 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00322 | -0.00697 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07255 | -0.03186 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04566 | -0.03124 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02405 | +0.02841 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01141 | +0.00213 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3278 | 377.9359 | – | – | – |
| 2 | – | – | 2.1743 | – | backward_elimination 12.2754, best_party 12.8009, cost_aware 18.7079, diversity_selection 88.3447, dynamic_selection 365.7139, equal_weights 332.3414, exhaustive_selection 17.6810, forward_selection 18.0230, learned_weights 348.1168, stacking 338.9032, threshold 21.3944, top_k 15.4746 | 24027136 | – |
| 3 | – | – | 0.1949 | 20.3005 | – | 3399680 | – |
| 4 | – | – | 5.3006 | – | backward_elimination 8.3424, best_party 8.3108, cost_aware 10.0389, diversity_selection 8.4798, dynamic_selection 326.7088, equal_weights 321.9552, exhaustive_selection 10.2520, forward_selection 9.5223, learned_weights 308.9811, stacking 308.5335, threshold 10.4789, top_k 10.3448 | 27660288 | – |
| 5 | – | – | 0.0899 | 5.7016 | – | 4911104 | – |
| 6 | – | – | 1.5833 | 312.1457 | – | – | – |
| 7 | – | – | 0.4301 | 14.9657 | – | 3952640 | – |
| 8 | – | – | 1.2878 | 331.9536 | – | – | – |
| 9 | – | – | 5.6282 | – | backward_elimination 45.3065, best_party 36.4996, cost_aware 36.1478, diversity_selection 46.5850, dynamic_selection 291.9721, equal_weights 289.1756, exhaustive_selection 43.6403, forward_selection 43.1239, learned_weights 297.7616, stacking 296.1297, threshold 54.2187, top_k 54.8765 | 24662016 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

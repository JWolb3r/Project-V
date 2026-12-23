# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.18197 | 0.52012 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29746 | 0.66210 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29849 | 0.66552 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29849 | 0.66552 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29746 | 0.66210 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.25523 | 0.62145 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28212 | 0.64079 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29746 | 0.66210 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29746 | 0.66210 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30437 | 0.66714 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.33876 | 0.71755 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29849 | 0.66552 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29746 | 0.66210 |
| 3 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20901 | 0.57737 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26891 | 0.65125 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.27307 | 0.65239 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.27307 | 0.65239 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26891 | 0.65125 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.22617 | 0.59637 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24173 | 0.61102 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26891 | 0.65125 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26891 | 0.65125 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.27424 | 0.65114 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34835 | 0.71920 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.27307 | 0.65239 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.27307 | 0.65239 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 8 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20781 | 0.56547 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29720 | 0.64088 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29720 | 0.64088 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29720 | 0.64088 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29720 | 0.64088 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.22651 | 0.59071 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.27245 | 0.63343 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29720 | 0.64088 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29720 | 0.64088 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29417 | 0.64774 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34399 | 0.72196 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29720 | 0.64088 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29720 | 0.64088 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.15844 | -0.18759 |
| 2 | backward_elimination | 5 | paired | -0.04295 | -0.04562 |
| 2 | best_party | 5 | paired | -0.04192 | -0.04220 |
| 2 | cost_aware | 5 | paired | -0.04192 | -0.04220 |
| 2 | diversity_selection | 5 | paired | -0.04295 | -0.04562 |
| 2 | dynamic_selection | 5 | paired | -0.08518 | -0.08627 |
| 2 | equal_weights | 5 | paired | -0.05829 | -0.06693 |
| 2 | exhaustive_selection | 5 | paired | -0.04295 | -0.04562 |
| 2 | forward_selection | 5 | paired | -0.04295 | -0.04562 |
| 2 | learned_weights | 5 | paired | -0.03604 | -0.04058 |
| 2 | stacking | 5 | paired | -0.00165 | +0.00983 |
| 2 | threshold | 5 | paired | -0.04192 | -0.04220 |
| 2 | top_k | 5 | paired | -0.04295 | -0.04562 |
| 3 | – | 7 | paired | -0.13121 | -0.13060 |
| 6 | backward_elimination | 4 | paired | -0.07038 | -0.05812 |
| 6 | best_party | 4 | paired | -0.06622 | -0.05697 |
| 6 | cost_aware | 4 | paired | -0.06622 | -0.05697 |
| 6 | diversity_selection | 4 | paired | -0.07038 | -0.05812 |
| 6 | dynamic_selection | 4 | paired | -0.11312 | -0.11300 |
| 6 | equal_weights | 4 | paired | -0.09756 | -0.09835 |
| 6 | exhaustive_selection | 4 | paired | -0.07038 | -0.05812 |
| 6 | forward_selection | 4 | paired | -0.07038 | -0.05812 |
| 6 | learned_weights | 4 | paired | -0.06505 | -0.05822 |
| 6 | stacking | 4 | paired | +0.00906 | +0.00983 |
| 6 | threshold | 4 | paired | -0.06622 | -0.05697 |
| 6 | top_k | 4 | paired | -0.06622 | -0.05697 |
| 8 | – | 4 | paired | -0.13148 | -0.14390 |
| 9 | backward_elimination | 7 | paired | -0.04302 | -0.06709 |
| 9 | best_party | 7 | paired | -0.04302 | -0.06709 |
| 9 | cost_aware | 7 | paired | -0.04302 | -0.06709 |
| 9 | diversity_selection | 7 | paired | -0.04302 | -0.06709 |
| 9 | dynamic_selection | 7 | paired | -0.11371 | -0.11726 |
| 9 | equal_weights | 7 | paired | -0.06777 | -0.07454 |
| 9 | exhaustive_selection | 7 | paired | -0.04302 | -0.06709 |
| 9 | forward_selection | 7 | paired | -0.04302 | -0.06709 |
| 9 | learned_weights | 7 | paired | -0.04604 | -0.06023 |
| 9 | stacking | 7 | paired | +0.00377 | +0.01400 |
| 9 | threshold | 7 | paired | -0.04302 | -0.06709 |
| 9 | top_k | 7 | paired | -0.04302 | -0.06709 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05039 | -0.05542 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04905 | -0.05301 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05212 | -0.05694 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07454 | -0.07994 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05039 | -0.05542 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00373 | +0.01122 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05212 | -0.05694 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10400 | -0.10551 |
| linear_svm | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14037 | -0.15403 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05212 | -0.05694 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05039 | -0.05542 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05073 | -0.05656 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05212 | -0.05694 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0130 | 0.2834 | – | – | – |
| 2 | – | – | 30.1726 | – | backward_elimination 0.8490, best_party 0.4161, cost_aware 0.4086, diversity_selection 0.6507, dynamic_selection 0.9253, equal_weights 0.8953, exhaustive_selection 0.6198, forward_selection 0.6508, learned_weights 0.8509, stacking 0.9041, threshold 0.4229, top_k 0.5947 | – | – |
| 3 | – | – | 0.0123 | 0.2370 | – | – | – |
| 4 | – | – | 174.0944 | 0.6963 | – | – | – |
| 5 | – | – | 145.8958 | 0.5697 | – | – | – |
| 6 | – | – | 27.9876 | – | backward_elimination 0.6519, best_party 0.3838, cost_aware 0.4264, diversity_selection 0.6284, dynamic_selection 0.8505, equal_weights 0.8109, exhaustive_selection 0.6797, forward_selection 0.6656, learned_weights 0.8785, stacking 0.9202, threshold 0.4250, top_k 0.4841 | – | – |
| 7 | – | – | 119.6895 | 0.5439 | – | – | – |
| 8 | – | – | 0.0113 | 0.2556 | – | – | – |
| 9 | – | – | 31.8425 | – | backward_elimination 0.2786, best_party 0.2605, cost_aware 0.2579, diversity_selection 0.2655, dynamic_selection 0.9018, equal_weights 0.8446, exhaustive_selection 0.2666, forward_selection 0.2653, learned_weights 0.8836, stacking 0.8503, threshold 0.2723, top_k 0.2764 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.20391 | 0.52492 |
| 2 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 3 | forest-cover-type | linear_svm | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23474 | 0.55402 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27347 | 0.64224 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23277 | 0.59716 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50949 | 0.70089 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33205 | 0.64989 |
| 5 | forest-cover-type | linear_svm | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23150 | 0.54668 |
| 6 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29127 | 0.65670 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29127 | 0.65670 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29127 | 0.65670 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27474 | 0.63547 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.26689 | 0.63063 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23899 | 0.60345 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29127 | 0.65670 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29127 | 0.65670 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29127 | 0.65670 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49296 | 0.70806 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29127 | 0.65670 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29127 | 0.65670 |
| 8 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.28120 | 0.64387 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27984 | 0.66014 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27984 | 0.66014 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.28120 | 0.64387 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27512 | 0.64429 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.24776 | 0.61026 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.28120 | 0.64387 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.28120 | 0.64387 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27984 | 0.66014 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49376 | 0.70891 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27409 | 0.64230 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27984 | 0.66014 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.29712 | -0.18724 |
| 3 | – | 8 | paired | -0.26001 | -0.16089 |
| 4 | backward_elimination | 6 | paired | -0.16897 | -0.06227 |
| 4 | best_party | 6 | paired | -0.16897 | -0.06227 |
| 4 | cost_aware | 6 | paired | -0.16897 | -0.06227 |
| 4 | diversity_selection | 6 | paired | -0.16897 | -0.06227 |
| 4 | dynamic_selection | 6 | paired | -0.22756 | -0.06992 |
| 4 | equal_weights | 6 | paired | -0.26826 | -0.11500 |
| 4 | exhaustive_selection | 6 | paired | -0.16897 | -0.06227 |
| 4 | forward_selection | 6 | paired | -0.16897 | -0.06227 |
| 4 | learned_weights | 6 | paired | -0.16897 | -0.06227 |
| 4 | stacking | 6 | paired | +0.00847 | -0.01127 |
| 4 | threshold | 6 | paired | -0.16897 | -0.06227 |
| 4 | top_k | 6 | paired | -0.16897 | -0.06227 |
| 5 | – | 2 | paired | -0.26562 | -0.16753 |
| 7 | backward_elimination | 8 | paired | -0.20347 | -0.05822 |
| 7 | best_party | 8 | paired | -0.20347 | -0.05822 |
| 7 | cost_aware | 8 | paired | -0.20347 | -0.05822 |
| 7 | diversity_selection | 8 | paired | -0.22000 | -0.07945 |
| 7 | dynamic_selection | 8 | paired | -0.22785 | -0.08428 |
| 7 | equal_weights | 8 | paired | -0.25575 | -0.11146 |
| 7 | exhaustive_selection | 8 | paired | -0.20347 | -0.05822 |
| 7 | forward_selection | 8 | paired | -0.20347 | -0.05822 |
| 7 | learned_weights | 8 | paired | -0.20347 | -0.05822 |
| 7 | stacking | 8 | paired | -0.00178 | -0.00685 |
| 7 | threshold | 8 | paired | -0.20347 | -0.05822 |
| 7 | top_k | 8 | paired | -0.20347 | -0.05822 |
| 9 | backward_elimination | 2 | paired | -0.21592 | -0.07034 |
| 9 | best_party | 2 | paired | -0.21729 | -0.05408 |
| 9 | cost_aware | 2 | paired | -0.21729 | -0.05408 |
| 9 | diversity_selection | 2 | paired | -0.21592 | -0.07034 |
| 9 | dynamic_selection | 2 | paired | -0.22200 | -0.06993 |
| 9 | equal_weights | 2 | paired | -0.24936 | -0.10396 |
| 9 | exhaustive_selection | 2 | paired | -0.21592 | -0.07034 |
| 9 | forward_selection | 2 | paired | -0.21592 | -0.07034 |
| 9 | learned_weights | 2 | paired | -0.21729 | -0.05408 |
| 9 | stacking | 2 | paired | -0.00336 | -0.00530 |
| 9 | threshold | 2 | paired | -0.22303 | -0.07192 |
| 9 | top_k | 2 | paired | -0.21729 | -0.05408 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22580 | -0.07471 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19612 | -0.06361 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19658 | -0.05819 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00111 | -0.00781 |
| linear_svm | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.27425 | -0.17189 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.25779 | -0.11014 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19658 | -0.05819 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19658 | -0.05819 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19612 | -0.06361 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20163 | -0.07069 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19658 | -0.05819 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19849 | -0.06413 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19612 | -0.06361 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0476 | 0.1917 | – | – | – |
| 2 | – | – | 138.8276 | 0.3428 | – | – | – |
| 3 | – | – | 0.0483 | 0.1909 | – | – | – |
| 4 | – | – | 34.0606 | – | backward_elimination 0.1091, best_party 0.0914, cost_aware 0.0980, diversity_selection 0.0879, dynamic_selection 0.4603, equal_weights 0.4208, exhaustive_selection 0.0921, forward_selection 0.1010, learned_weights 0.4519, stacking 0.4126, threshold 0.0914, top_k 0.0982 | – | – |
| 5 | – | – | 0.0430 | 0.1999 | – | – | – |
| 6 | – | – | 141.2686 | 0.3568 | – | – | – |
| 7 | – | – | 31.9422 | – | backward_elimination 0.1040, best_party 0.0896, cost_aware 0.0946, diversity_selection 0.1813, dynamic_selection 0.4368, equal_weights 0.4483, exhaustive_selection 0.1017, forward_selection 0.0947, learned_weights 0.4587, stacking 0.4474, threshold 0.1011, top_k 0.1058 | – | – |
| 8 | – | – | 151.3565 | 0.3043 | – | – | – |
| 9 | – | – | 55.4538 | – | backward_elimination 0.2542, best_party 0.1131, cost_aware 0.1273, diversity_selection 0.2430, dynamic_selection 0.6404, equal_weights 0.5863, exhaustive_selection 0.2319, forward_selection 0.2322, learned_weights 0.5916, stacking 0.5159, threshold 0.1965, top_k 0.1006 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

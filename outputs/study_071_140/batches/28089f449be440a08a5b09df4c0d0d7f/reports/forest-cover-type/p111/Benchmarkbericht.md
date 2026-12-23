# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28120 | 0.64387 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27984 | 0.66014 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27984 | 0.66014 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28120 | 0.64387 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27512 | 0.64429 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24776 | 0.61026 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28120 | 0.64387 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28120 | 0.64387 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27984 | 0.66014 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49376 | 0.70891 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27409 | 0.64230 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27984 | 0.66014 |
| 3 | forest-cover-type | linear_svm | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23150 | 0.54668 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27347 | 0.64224 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23277 | 0.59716 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50949 | 0.70089 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33205 | 0.64989 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33205 | 0.64989 |
| 5 | forest-cover-type | linear_svm | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.20391 | 0.52492 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29127 | 0.65670 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29127 | 0.65670 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29127 | 0.65670 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27474 | 0.63547 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.26689 | 0.63063 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23899 | 0.60345 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29127 | 0.65670 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29127 | 0.65670 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29127 | 0.65670 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49296 | 0.70806 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29127 | 0.65670 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29127 | 0.65670 |
| 7 | forest-cover-type | linear_svm | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23474 | 0.55402 |
| 8 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.21592 | -0.07034 |
| 2 | best_party | 1 | paired | -0.21729 | -0.05408 |
| 2 | cost_aware | 1 | paired | -0.21729 | -0.05408 |
| 2 | diversity_selection | 1 | paired | -0.21592 | -0.07034 |
| 2 | dynamic_selection | 1 | paired | -0.22200 | -0.06993 |
| 2 | equal_weights | 1 | paired | -0.24936 | -0.10396 |
| 2 | exhaustive_selection | 1 | paired | -0.21592 | -0.07034 |
| 2 | forward_selection | 1 | paired | -0.21592 | -0.07034 |
| 2 | learned_weights | 1 | paired | -0.21729 | -0.05408 |
| 2 | stacking | 1 | paired | -0.00336 | -0.00530 |
| 2 | threshold | 1 | paired | -0.22303 | -0.07192 |
| 2 | top_k | 1 | paired | -0.21729 | -0.05408 |
| 3 | – | 1 | paired | -0.26562 | -0.16753 |
| 4 | backward_elimination | 8 | paired | -0.16897 | -0.06227 |
| 4 | best_party | 8 | paired | -0.16897 | -0.06227 |
| 4 | cost_aware | 8 | paired | -0.16897 | -0.06227 |
| 4 | diversity_selection | 8 | paired | -0.16897 | -0.06227 |
| 4 | dynamic_selection | 8 | paired | -0.22756 | -0.06992 |
| 4 | equal_weights | 8 | paired | -0.26826 | -0.11500 |
| 4 | exhaustive_selection | 8 | paired | -0.16897 | -0.06227 |
| 4 | forward_selection | 8 | paired | -0.16897 | -0.06227 |
| 4 | learned_weights | 8 | paired | -0.16897 | -0.06227 |
| 4 | stacking | 8 | paired | +0.00847 | -0.01127 |
| 4 | threshold | 8 | paired | -0.16897 | -0.06227 |
| 4 | top_k | 8 | paired | -0.16897 | -0.06227 |
| 5 | – | 8 | paired | -0.29712 | -0.18724 |
| 6 | backward_elimination | 9 | paired | -0.20347 | -0.05822 |
| 6 | best_party | 9 | paired | -0.20347 | -0.05822 |
| 6 | cost_aware | 9 | paired | -0.20347 | -0.05822 |
| 6 | diversity_selection | 9 | paired | -0.22000 | -0.07945 |
| 6 | dynamic_selection | 9 | paired | -0.22785 | -0.08428 |
| 6 | equal_weights | 9 | paired | -0.25575 | -0.11146 |
| 6 | exhaustive_selection | 9 | paired | -0.20347 | -0.05822 |
| 6 | forward_selection | 9 | paired | -0.20347 | -0.05822 |
| 6 | learned_weights | 9 | paired | -0.20347 | -0.05822 |
| 6 | stacking | 9 | paired | -0.00178 | -0.00685 |
| 6 | threshold | 9 | paired | -0.20347 | -0.05822 |
| 6 | top_k | 9 | paired | -0.20347 | -0.05822 |
| 7 | – | 9 | paired | -0.26001 | -0.16089 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.22580 | -0.07471 |
| linear_svm | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.27425 | -0.17189 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19849 | -0.06413 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.20163 | -0.07069 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00111 | -0.00781 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19612 | -0.06361 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19658 | -0.05819 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.25779 | -0.11014 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19612 | -0.06361 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19658 | -0.05819 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19612 | -0.06361 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19658 | -0.05819 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19658 | -0.05819 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 134.6239 | 0.2294 | – | – | – |
| 2 | – | – | 62.2462 | – | backward_elimination 0.2029, best_party 0.0990, cost_aware 0.0905, diversity_selection 0.1736, dynamic_selection 0.4407, equal_weights 0.4224, exhaustive_selection 0.1744, forward_selection 0.1698, learned_weights 0.4268, stacking 0.4172, threshold 0.1713, top_k 0.0941 | – | – |
| 3 | – | – | 0.0314 | 0.1794 | – | – | – |
| 4 | – | – | 39.6191 | – | backward_elimination 0.0991, best_party 0.0896, cost_aware 0.1044, diversity_selection 0.0915, dynamic_selection 0.4340, equal_weights 0.4166, exhaustive_selection 0.0978, forward_selection 0.0928, learned_weights 0.4528, stacking 0.4465, threshold 0.0928, top_k 0.1040 | – | – |
| 5 | – | – | 0.0465 | 0.1990 | – | – | – |
| 6 | – | – | 34.0875 | – | backward_elimination 0.0993, best_party 0.0885, cost_aware 0.0960, diversity_selection 0.1629, dynamic_selection 0.4326, equal_weights 0.4146, exhaustive_selection 0.1020, forward_selection 0.0872, learned_weights 0.4087, stacking 0.4551, threshold 0.0882, top_k 0.0929 | – | – |
| 7 | – | – | 0.0349 | 0.1846 | – | – | – |
| 8 | – | – | 135.2058 | 0.2872 | – | – | – |
| 9 | – | – | 148.7021 | 0.2237 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

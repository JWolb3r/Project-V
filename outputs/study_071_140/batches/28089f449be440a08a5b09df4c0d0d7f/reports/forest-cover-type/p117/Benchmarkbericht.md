# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27412 | 0.64671 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26493 | 0.65313 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26493 | 0.65313 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27412 | 0.64671 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26997 | 0.63814 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23914 | 0.61298 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27412 | 0.64671 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27412 | 0.64671 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26454 | 0.65321 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50333 | 0.70899 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26493 | 0.65313 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26493 | 0.65313 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27526 | 0.64549 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26420 | 0.65074 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27526 | 0.64549 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27526 | 0.64549 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26940 | 0.63513 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23902 | 0.61184 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27526 | 0.64549 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27526 | 0.64549 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26420 | 0.65074 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51033 | 0.71366 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24436 | 0.63230 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26420 | 0.65074 |
| 3 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 4 | forest-cover-type | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26420 | 0.65074 |
| 5 | forest-cover-type | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.22723 | 0.52116 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25097 | 0.61639 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28041 | 0.56044 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28041 | 0.56044 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28134 | 0.64454 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27503 | 0.63045 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25097 | 0.61639 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28134 | 0.64454 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28134 | 0.64454 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26462 | 0.64960 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52489 | 0.71275 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28134 | 0.64454 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28134 | 0.64454 |
| 7 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 8 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |
| 9 | forest-cover-type | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.22486 | 0.53378 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.22062 | -0.06820 |
| 1 | best_party | 8 | paired | -0.22981 | -0.06178 |
| 1 | cost_aware | 8 | paired | -0.22981 | -0.06178 |
| 1 | diversity_selection | 8 | paired | -0.22062 | -0.06820 |
| 1 | dynamic_selection | 8 | paired | -0.22477 | -0.07677 |
| 1 | equal_weights | 8 | paired | -0.25561 | -0.10193 |
| 1 | exhaustive_selection | 8 | paired | -0.22062 | -0.06820 |
| 1 | forward_selection | 8 | paired | -0.22062 | -0.06820 |
| 1 | learned_weights | 8 | paired | -0.23020 | -0.06170 |
| 1 | stacking | 8 | paired | +0.00859 | -0.00592 |
| 1 | threshold | 8 | paired | -0.22981 | -0.06178 |
| 1 | top_k | 8 | paired | -0.22981 | -0.06178 |
| 2 | backward_elimination | 3 | paired | -0.22186 | -0.06872 |
| 2 | best_party | 3 | paired | -0.23292 | -0.06348 |
| 2 | cost_aware | 3 | paired | -0.22186 | -0.06872 |
| 2 | diversity_selection | 3 | paired | -0.22186 | -0.06872 |
| 2 | dynamic_selection | 3 | paired | -0.22772 | -0.07909 |
| 2 | equal_weights | 3 | paired | -0.25810 | -0.10237 |
| 2 | exhaustive_selection | 3 | paired | -0.22186 | -0.06872 |
| 2 | forward_selection | 3 | paired | -0.22186 | -0.06872 |
| 2 | learned_weights | 3 | paired | -0.23292 | -0.06348 |
| 2 | stacking | 3 | paired | +0.01321 | -0.00055 |
| 2 | threshold | 3 | paired | -0.25276 | -0.08192 |
| 2 | top_k | 3 | paired | -0.23292 | -0.06348 |
| 4 | – | 3 | paired | -0.23292 | -0.06348 |
| 5 | – | 7 | paired | -0.27380 | -0.19100 |
| 6 | backward_elimination | 7 | paired | -0.25005 | -0.09577 |
| 6 | best_party | 7 | paired | -0.22061 | -0.15172 |
| 6 | cost_aware | 7 | paired | -0.22061 | -0.15172 |
| 6 | diversity_selection | 7 | paired | -0.21969 | -0.06761 |
| 6 | dynamic_selection | 7 | paired | -0.22600 | -0.08171 |
| 6 | equal_weights | 7 | paired | -0.25005 | -0.09577 |
| 6 | exhaustive_selection | 7 | paired | -0.21969 | -0.06761 |
| 6 | forward_selection | 7 | paired | -0.21969 | -0.06761 |
| 6 | learned_weights | 7 | paired | -0.23640 | -0.06255 |
| 6 | stacking | 7 | paired | +0.02387 | +0.00059 |
| 6 | threshold | 7 | paired | -0.21969 | -0.06761 |
| 6 | top_k | 7 | paired | -0.21969 | -0.06761 |
| 9 | – | 8 | paired | -0.26988 | -0.18113 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.23084 | -0.07757 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.25887 | -0.14520 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.22072 | -0.06818 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.22409 | -0.09407 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.25459 | -0.10003 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.22072 | -0.06818 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.23317 | -0.06258 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.22616 | -0.07919 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01522 | -0.00196 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.22778 | -0.09232 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.22072 | -0.06818 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.22747 | -0.06429 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.23409 | -0.07044 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 29.1020 | – | backward_elimination 0.1826, best_party 0.0957, cost_aware 0.0966, diversity_selection 0.1836, dynamic_selection 0.4906, equal_weights 0.4354, exhaustive_selection 0.1738, forward_selection 0.1555, learned_weights 0.3824, stacking 0.3830, threshold 0.0816, top_k 0.0818 | – | – |
| 2 | – | – | 33.8695 | – | backward_elimination 0.1791, best_party 0.0908, cost_aware 0.1609, diversity_selection 0.1697, dynamic_selection 0.4466, equal_weights 0.3994, exhaustive_selection 0.1850, forward_selection 0.1674, learned_weights 0.4270, stacking 0.4291, threshold 0.1626, top_k 0.0917 | – | – |
| 3 | – | – | 116.1929 | 0.1947 | – | – | – |
| 4 | – | – | 0.0540 | 0.2322 | – | – | – |
| 5 | – | – | 0.0385 | 0.1801 | – | – | – |
| 6 | – | – | 33.2236 | – | backward_elimination 0.4347, best_party 0.0975, cost_aware 0.0849, diversity_selection 0.1768, dynamic_selection 0.4518, equal_weights 0.4325, exhaustive_selection 0.1732, forward_selection 0.1722, learned_weights 0.4321, stacking 0.4384, threshold 0.1687, top_k 0.1952 | – | – |
| 7 | – | – | 120.5796 | 0.2197 | – | – | – |
| 8 | – | – | 122.1529 | 0.2348 | – | – | – |
| 9 | – | – | 0.0355 | 0.1741 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

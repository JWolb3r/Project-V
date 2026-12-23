# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41121 | 0.74430 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41823 | 0.74575 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41823 | 0.74575 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41823 | 0.74575 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41823 | 0.74575 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37210 | 0.73770 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.39730 | 0.74434 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41823 | 0.74575 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41823 | 0.74575 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41823 | 0.74575 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.43803 | 0.76623 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41823 | 0.74575 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41823 | 0.74575 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41121 | 0.74430 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41121 | 0.74430 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41121 | 0.74430 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41121 | 0.74430 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35555 | 0.72611 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36699 | 0.73613 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41121 | 0.74430 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41121 | 0.74430 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41121 | 0.74430 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.43121 | 0.76243 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41121 | 0.74430 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.41121 | 0.74430 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36651 | 0.73534 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38584 | 0.74403 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37582 | 0.74523 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.38038 | 0.74496 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.40013 | 0.74355 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.40013 | 0.74355 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.40013 | 0.74355 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38307 | 0.74120 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35733 | 0.73568 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38307 | 0.74120 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.40013 | 0.74355 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.40013 | 0.74355 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.39216 | 0.74253 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42771 | 0.75728 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38307 | 0.74120 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.40013 | 0.74355 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36260 | 0.73917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.03083 | -0.00066 |
| 2 | backward_elimination | 5 | paired | +0.03239 | +0.00172 |
| 2 | best_party | 5 | paired | +0.03239 | +0.00172 |
| 2 | cost_aware | 5 | paired | +0.03239 | +0.00172 |
| 2 | diversity_selection | 5 | paired | +0.03239 | +0.00172 |
| 2 | dynamic_selection | 5 | paired | -0.01375 | -0.00633 |
| 2 | equal_weights | 5 | paired | +0.01146 | +0.00031 |
| 2 | exhaustive_selection | 5 | paired | +0.03239 | +0.00172 |
| 2 | forward_selection | 5 | paired | +0.03239 | +0.00172 |
| 2 | learned_weights | 5 | paired | +0.03239 | +0.00172 |
| 2 | stacking | 5 | paired | +0.05219 | +0.02220 |
| 2 | threshold | 5 | paired | +0.03239 | +0.00172 |
| 2 | top_k | 5 | paired | +0.03239 | +0.00172 |
| 3 | backward_elimination | 7 | paired | +0.03083 | -0.00066 |
| 3 | best_party | 7 | paired | +0.03083 | -0.00066 |
| 3 | cost_aware | 7 | paired | +0.03083 | -0.00066 |
| 3 | diversity_selection | 7 | paired | +0.03083 | -0.00066 |
| 3 | dynamic_selection | 7 | paired | -0.02483 | -0.01885 |
| 3 | equal_weights | 7 | paired | -0.01340 | -0.00883 |
| 3 | exhaustive_selection | 7 | paired | +0.03083 | -0.00066 |
| 3 | forward_selection | 7 | paired | +0.03083 | -0.00066 |
| 3 | learned_weights | 7 | paired | +0.03083 | -0.00066 |
| 3 | stacking | 7 | paired | +0.05083 | +0.01747 |
| 3 | threshold | 7 | paired | +0.03083 | -0.00066 |
| 3 | top_k | 7 | paired | +0.03083 | -0.00066 |
| 4 | – | 5 | paired | -0.01933 | -0.00869 |
| 8 | backward_elimination | 6 | paired | +0.02431 | -0.00169 |
| 8 | best_party | 6 | paired | +0.02431 | -0.00169 |
| 8 | cost_aware | 6 | paired | +0.02431 | -0.00169 |
| 8 | diversity_selection | 6 | paired | +0.00725 | -0.00403 |
| 8 | dynamic_selection | 6 | paired | -0.01849 | -0.00955 |
| 8 | equal_weights | 6 | paired | +0.00725 | -0.00403 |
| 8 | exhaustive_selection | 6 | paired | +0.02431 | -0.00169 |
| 8 | forward_selection | 6 | paired | +0.02431 | -0.00169 |
| 8 | learned_weights | 6 | paired | +0.01634 | -0.00270 |
| 8 | stacking | 6 | paired | +0.05189 | +0.01205 |
| 8 | threshold | 6 | paired | +0.00725 | -0.00403 |
| 8 | top_k | 6 | paired | +0.02431 | -0.00169 |
| 9 | – | 6 | paired | -0.01322 | -0.00606 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00177 | -0.00418 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02918 | -0.00021 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02652 | -0.00055 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02918 | -0.00021 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02349 | -0.00099 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05164 | +0.01724 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02918 | -0.00021 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02918 | -0.00021 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02349 | -0.00099 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02918 | -0.00021 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01902 | -0.01158 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02918 | -0.00021 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00057 | -0.00514 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3272 | 4.6871 | – | 5341184 | – |
| 2 | – | – | 19.7700 | – | backward_elimination 2.5399, best_party 3.3997, cost_aware 2.8602, diversity_selection 3.0706, dynamic_selection 7.1787, equal_weights 7.3312, exhaustive_selection 3.3158, forward_selection 2.3905, learned_weights 5.2832, stacking 7.5599, threshold 2.5394, top_k 3.2979 | 23949312 | – |
| 3 | – | – | 18.7046 | – | backward_elimination 3.1856, best_party 3.7939, cost_aware 3.3784, diversity_selection 3.2318, dynamic_selection 6.3410, equal_weights 5.7074, exhaustive_selection 3.2303, forward_selection 3.0167, learned_weights 5.9091, stacking 5.7200, threshold 2.8819, top_k 2.8468 | 23322624 | – |
| 4 | – | – | 0.2762 | 3.9045 | – | 3923968 | – |
| 5 | – | – | 14.7094 | 4.7342 | – | – | – |
| 6 | – | – | 12.3585 | 4.4854 | – | – | – |
| 7 | – | – | 11.8317 | 5.2837 | – | – | – |
| 8 | – | – | 21.0877 | – | backward_elimination 2.3894, best_party 2.2417, cost_aware 2.1431, diversity_selection 4.6195, dynamic_selection 4.7067, equal_weights 4.6227, exhaustive_selection 2.0588, forward_selection 2.0827, learned_weights 4.8541, stacking 4.7847, threshold 4.4059, top_k 1.9689 | 25198592 | – |
| 9 | – | – | 0.4284 | 4.0020 | – | 4644864 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

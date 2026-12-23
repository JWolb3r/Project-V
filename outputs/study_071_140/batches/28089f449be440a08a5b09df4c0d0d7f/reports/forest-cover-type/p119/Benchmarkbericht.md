# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 2 | forest-cover-type | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34768 | 0.68838 |
| 3 | forest-cover-type | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32953 | 0.67207 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32953 | 0.67207 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32953 | 0.67207 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32953 | 0.67207 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32953 | 0.67207 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.25273 | 0.64151 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.16735 | 0.57207 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32953 | 0.67207 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32953 | 0.67207 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32953 | 0.67207 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49197 | 0.71077 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32953 | 0.67207 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32953 | 0.67207 |
| 5 | forest-cover-type | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37728 | 0.67361 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37728 | 0.67361 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37728 | 0.67361 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37728 | 0.67361 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37728 | 0.67361 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24613 | 0.64344 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.17345 | 0.58370 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37728 | 0.67361 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37728 | 0.67361 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37728 | 0.67361 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50230 | 0.71039 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37728 | 0.67361 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37728 | 0.67361 |
| 7 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 8 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34768 | 0.68838 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34768 | 0.68838 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34768 | 0.68838 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34768 | 0.68838 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.25902 | 0.65627 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.17658 | 0.60177 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34768 | 0.68838 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34768 | 0.68838 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34768 | 0.68838 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49650 | 0.71252 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34768 | 0.68838 |
| 9 | forest-cover-type | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34768 | 0.68838 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.14944 | -0.02583 |
| 3 | – | 8 | paired | -0.16522 | -0.04284 |
| 4 | backward_elimination | 8 | paired | -0.16522 | -0.04284 |
| 4 | best_party | 8 | paired | -0.16522 | -0.04284 |
| 4 | cost_aware | 8 | paired | -0.16522 | -0.04284 |
| 4 | diversity_selection | 8 | paired | -0.16522 | -0.04284 |
| 4 | dynamic_selection | 8 | paired | -0.24202 | -0.07341 |
| 4 | equal_weights | 8 | paired | -0.32739 | -0.14284 |
| 4 | exhaustive_selection | 8 | paired | -0.16522 | -0.04284 |
| 4 | forward_selection | 8 | paired | -0.16522 | -0.04284 |
| 4 | learned_weights | 8 | paired | -0.16522 | -0.04284 |
| 4 | stacking | 8 | paired | -0.00277 | -0.00414 |
| 4 | threshold | 8 | paired | -0.16522 | -0.04284 |
| 4 | top_k | 8 | paired | -0.16522 | -0.04284 |
| 5 | – | 7 | paired | -0.12375 | -0.03854 |
| 6 | backward_elimination | 7 | paired | -0.12375 | -0.03854 |
| 6 | best_party | 7 | paired | -0.12375 | -0.03854 |
| 6 | cost_aware | 7 | paired | -0.12375 | -0.03854 |
| 6 | diversity_selection | 7 | paired | -0.12375 | -0.03854 |
| 6 | dynamic_selection | 7 | paired | -0.25490 | -0.06872 |
| 6 | equal_weights | 7 | paired | -0.32758 | -0.12846 |
| 6 | exhaustive_selection | 7 | paired | -0.12375 | -0.03854 |
| 6 | forward_selection | 7 | paired | -0.12375 | -0.03854 |
| 6 | learned_weights | 7 | paired | -0.12375 | -0.03854 |
| 6 | stacking | 7 | paired | +0.00128 | -0.00177 |
| 6 | threshold | 7 | paired | -0.12375 | -0.03854 |
| 6 | top_k | 7 | paired | -0.12375 | -0.03854 |
| 9 | backward_elimination | 1 | paired | -0.14944 | -0.02583 |
| 9 | best_party | 1 | paired | -0.14944 | -0.02583 |
| 9 | cost_aware | 1 | paired | -0.14944 | -0.02583 |
| 9 | diversity_selection | 1 | paired | -0.14944 | -0.02583 |
| 9 | dynamic_selection | 1 | paired | -0.23810 | -0.05795 |
| 9 | equal_weights | 1 | paired | -0.32054 | -0.11245 |
| 9 | exhaustive_selection | 1 | paired | -0.14944 | -0.02583 |
| 9 | forward_selection | 1 | paired | -0.14944 | -0.02583 |
| 9 | learned_weights | 1 | paired | -0.14944 | -0.02583 |
| 9 | stacking | 1 | paired | -0.00062 | -0.00170 |
| 9 | threshold | 1 | paired | -0.14944 | -0.02583 |
| 9 | top_k | 1 | paired | -0.14944 | -0.02583 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.24500 | -0.06669 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14613 | -0.03574 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14613 | -0.03574 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14613 | -0.03574 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14613 | -0.03574 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14613 | -0.03574 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14613 | -0.03574 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14613 | -0.03574 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14613 | -0.03574 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.32517 | -0.12792 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14613 | -0.03574 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14613 | -0.03574 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00070 | -0.00254 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 105.5519 | 0.1897 | – | – | – |
| 2 | – | – | 0.0529 | 0.2238 | – | – | – |
| 3 | – | – | 0.0545 | 0.2288 | – | – | – |
| 4 | – | – | 35.7613 | – | backward_elimination 0.1278, best_party 0.0943, cost_aware 0.0827, diversity_selection 0.0789, dynamic_selection 0.3834, equal_weights 0.3500, exhaustive_selection 0.0789, forward_selection 0.0798, learned_weights 0.3759, stacking 0.3830, threshold 0.0896, top_k 0.0896 | – | – |
| 5 | – | – | 0.0542 | 0.2362 | – | – | – |
| 6 | – | – | 28.9323 | – | backward_elimination 0.0936, best_party 0.0851, cost_aware 0.0773, diversity_selection 0.0775, dynamic_selection 0.3755, equal_weights 0.3600, exhaustive_selection 0.0839, forward_selection 0.0782, learned_weights 0.3492, stacking 0.3589, threshold 0.0869, top_k 0.0858 | – | – |
| 7 | – | – | 111.7208 | 0.2177 | – | – | – |
| 8 | – | – | 119.3195 | 0.2157 | – | – | – |
| 9 | – | – | 31.1825 | – | backward_elimination 0.0925, best_party 0.0894, cost_aware 0.0847, diversity_selection 0.0838, dynamic_selection 0.3870, equal_weights 0.3643, exhaustive_selection 0.0803, forward_selection 0.0851, learned_weights 0.3608, stacking 0.3663, threshold 0.0844, top_k 0.0799 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

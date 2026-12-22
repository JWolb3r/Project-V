# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89050 | 0.99951 |
| 2 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89050 | 0.99951 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89050 | 0.99951 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89050 | 0.99951 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89050 | 0.99951 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67365 | 0.99895 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71851 | 0.99905 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89050 | 0.99951 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89050 | 0.99951 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89050 | 0.99951 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85578 | 0.99940 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89050 | 0.99951 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89050 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78552 | 0.99921 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.79226 | 0.99923 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87692 | 0.99947 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.58507 | 0.99881 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70188 | 0.99902 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 8 | credit-card-fraud | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.01096 | -0.00005 |
| 3 | – | 7 | paired | +0.00483 | +0.00002 |
| 4 | backward_elimination | 2 | paired | -0.01096 | -0.00005 |
| 4 | best_party | 2 | paired | -0.01096 | -0.00005 |
| 4 | cost_aware | 2 | paired | -0.01096 | -0.00005 |
| 4 | diversity_selection | 2 | paired | -0.01096 | -0.00005 |
| 4 | dynamic_selection | 2 | paired | -0.22782 | -0.00061 |
| 4 | equal_weights | 2 | paired | -0.18295 | -0.00051 |
| 4 | exhaustive_selection | 2 | paired | -0.01096 | -0.00005 |
| 4 | forward_selection | 2 | paired | -0.01096 | -0.00005 |
| 4 | learned_weights | 2 | paired | -0.01096 | -0.00005 |
| 4 | stacking | 2 | paired | -0.04568 | -0.00016 |
| 4 | threshold | 2 | paired | -0.01096 | -0.00005 |
| 4 | top_k | 2 | paired | -0.01096 | -0.00005 |
| 5 | backward_elimination | 7 | paired | +0.00483 | +0.00002 |
| 5 | best_party | 7 | paired | +0.00483 | +0.00002 |
| 5 | cost_aware | 7 | paired | +0.00483 | +0.00002 |
| 5 | diversity_selection | 7 | paired | +0.00483 | +0.00002 |
| 5 | dynamic_selection | 7 | paired | -0.10636 | -0.00032 |
| 5 | equal_weights | 7 | paired | -0.09962 | -0.00030 |
| 5 | exhaustive_selection | 7 | paired | +0.00483 | +0.00002 |
| 5 | forward_selection | 7 | paired | +0.00483 | +0.00002 |
| 5 | learned_weights | 7 | paired | +0.00483 | +0.00002 |
| 5 | stacking | 7 | paired | -0.01496 | -0.00005 |
| 5 | threshold | 7 | paired | +0.00483 | +0.00002 |
| 5 | top_k | 7 | paired | +0.00483 | +0.00002 |
| 6 | backward_elimination | 9 | paired | +0.00475 | +0.00002 |
| 6 | best_party | 9 | paired | +0.00475 | +0.00002 |
| 6 | cost_aware | 9 | paired | +0.00475 | +0.00002 |
| 6 | diversity_selection | 9 | paired | +0.00475 | +0.00002 |
| 6 | dynamic_selection | 9 | paired | -0.31164 | -0.00074 |
| 6 | equal_weights | 9 | paired | -0.19483 | -0.00053 |
| 6 | exhaustive_selection | 9 | paired | +0.00475 | +0.00002 |
| 6 | forward_selection | 9 | paired | +0.00475 | +0.00002 |
| 6 | learned_weights | 9 | paired | +0.00475 | +0.00002 |
| 6 | stacking | 9 | paired | -0.04093 | -0.00014 |
| 6 | threshold | 9 | paired | +0.00475 | +0.00002 |
| 6 | top_k | 9 | paired | +0.00475 | +0.00002 |
| 8 | – | 9 | paired | +0.00475 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.15913 | -0.00044 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03386 | -0.00012 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.21527 | -0.00056 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0226 | 0.2356 | – | – | – |
| 2 | – | – | 71.4289 | 0.2489 | – | – | – |
| 3 | – | – | 0.0229 | 0.2375 | – | – | – |
| 4 | – | – | 132.7102 | – | backward_elimination 0.2038, best_party 0.2716, cost_aware 0.2122, diversity_selection 0.2811, dynamic_selection 0.6432, equal_weights 0.6802, exhaustive_selection 0.2771, forward_selection 0.2063, learned_weights 0.6489, stacking 0.5788, threshold 0.2331, top_k 0.2129 | – | – |
| 5 | – | – | 127.1169 | – | backward_elimination 0.2433, best_party 0.2183, cost_aware 0.2335, diversity_selection 0.2235, dynamic_selection 0.7037, equal_weights 0.6063, exhaustive_selection 0.2684, forward_selection 0.2036, learned_weights 0.6431, stacking 0.6621, threshold 0.2041, top_k 0.2117 | – | – |
| 6 | – | – | 122.9572 | – | backward_elimination 0.2293, best_party 0.2049, cost_aware 0.2055, diversity_selection 0.2334, dynamic_selection 0.5175, equal_weights 0.5172, exhaustive_selection 0.2073, forward_selection 0.2277, learned_weights 0.5643, stacking 0.5505, threshold 0.1953, top_k 0.1865 | – | – |
| 7 | – | – | 69.3475 | 0.2300 | – | – | – |
| 8 | – | – | 0.0198 | 0.2348 | – | – | – |
| 9 | – | – | 68.3016 | 0.2055 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58507 | 0.99881 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70188 | 0.99902 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85578 | 0.99940 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89050 | 0.99951 |
| 4 | credit-card-fraud | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89050 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89050 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89050 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89050 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67365 | 0.99895 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71851 | 0.99905 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89050 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89050 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89050 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85578 | 0.99940 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89050 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89050 | 0.99951 |
| 6 | credit-card-fraud | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78552 | 0.99921 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.79226 | 0.99923 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87692 | 0.99947 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 8 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.00475 | +0.00002 |
| 1 | best_party | 9 | paired | +0.00475 | +0.00002 |
| 1 | cost_aware | 9 | paired | +0.00475 | +0.00002 |
| 1 | diversity_selection | 9 | paired | +0.00475 | +0.00002 |
| 1 | dynamic_selection | 9 | paired | -0.31164 | -0.00074 |
| 1 | equal_weights | 9 | paired | -0.19483 | -0.00053 |
| 1 | exhaustive_selection | 9 | paired | +0.00475 | +0.00002 |
| 1 | forward_selection | 9 | paired | +0.00475 | +0.00002 |
| 1 | learned_weights | 9 | paired | +0.00475 | +0.00002 |
| 1 | stacking | 9 | paired | -0.04093 | -0.00014 |
| 1 | threshold | 9 | paired | +0.00475 | +0.00002 |
| 1 | top_k | 9 | paired | +0.00475 | +0.00002 |
| 3 | – | 2 | paired | -0.01096 | -0.00005 |
| 4 | – | 8 | paired | +0.00483 | +0.00002 |
| 5 | backward_elimination | 2 | paired | -0.01096 | -0.00005 |
| 5 | best_party | 2 | paired | -0.01096 | -0.00005 |
| 5 | cost_aware | 2 | paired | -0.01096 | -0.00005 |
| 5 | diversity_selection | 2 | paired | -0.01096 | -0.00005 |
| 5 | dynamic_selection | 2 | paired | -0.22782 | -0.00061 |
| 5 | equal_weights | 2 | paired | -0.18295 | -0.00051 |
| 5 | exhaustive_selection | 2 | paired | -0.01096 | -0.00005 |
| 5 | forward_selection | 2 | paired | -0.01096 | -0.00005 |
| 5 | learned_weights | 2 | paired | -0.01096 | -0.00005 |
| 5 | stacking | 2 | paired | -0.04568 | -0.00016 |
| 5 | threshold | 2 | paired | -0.01096 | -0.00005 |
| 5 | top_k | 2 | paired | -0.01096 | -0.00005 |
| 6 | – | 9 | paired | +0.00475 | +0.00002 |
| 7 | backward_elimination | 8 | paired | +0.00483 | +0.00002 |
| 7 | best_party | 8 | paired | +0.00483 | +0.00002 |
| 7 | cost_aware | 8 | paired | +0.00483 | +0.00002 |
| 7 | diversity_selection | 8 | paired | +0.00483 | +0.00002 |
| 7 | dynamic_selection | 8 | paired | -0.10636 | -0.00032 |
| 7 | equal_weights | 8 | paired | -0.09962 | -0.00030 |
| 7 | exhaustive_selection | 8 | paired | +0.00483 | +0.00002 |
| 7 | forward_selection | 8 | paired | +0.00483 | +0.00002 |
| 7 | learned_weights | 8 | paired | +0.00483 | +0.00002 |
| 7 | stacking | 8 | paired | -0.01496 | -0.00005 |
| 7 | threshold | 8 | paired | +0.00483 | +0.00002 |
| 7 | top_k | 8 | paired | +0.00483 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03386 | -0.00012 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.15913 | -0.00044 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.21527 | -0.00056 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 122.7994 | – | backward_elimination 0.2028, best_party 0.1908, cost_aware 0.1902, diversity_selection 0.1910, dynamic_selection 0.5268, equal_weights 0.5146, exhaustive_selection 0.2037, forward_selection 0.2585, learned_weights 0.6067, stacking 0.6714, threshold 0.2696, top_k 0.2482 | – | – |
| 2 | – | – | 71.4558 | 0.2199 | – | – | – |
| 3 | – | – | 0.0231 | 0.2410 | – | – | – |
| 4 | – | – | 0.0207 | 0.2303 | – | – | – |
| 5 | – | – | 132.3849 | – | backward_elimination 0.2330, best_party 0.2122, cost_aware 0.2117, diversity_selection 0.2348, dynamic_selection 0.6356, equal_weights 0.6188, exhaustive_selection 0.2423, forward_selection 0.2005, learned_weights 0.6352, stacking 0.5932, threshold 0.2574, top_k 0.2091 | – | – |
| 6 | – | – | 0.0216 | 0.2362 | – | – | – |
| 7 | – | – | 127.0233 | – | backward_elimination 0.2131, best_party 0.2198, cost_aware 0.2043, diversity_selection 0.2093, dynamic_selection 0.6613, equal_weights 0.5824, exhaustive_selection 0.2321, forward_selection 0.1882, learned_weights 0.5537, stacking 0.6419, threshold 0.2112, top_k 0.2039 | – | – |
| 8 | – | – | 69.4615 | 0.2020 | – | – | – |
| 9 | – | – | 68.3383 | 0.2024 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

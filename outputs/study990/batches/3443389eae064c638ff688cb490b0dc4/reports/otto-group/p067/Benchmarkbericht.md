# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57517 | 0.73053 |
| 2 | otto-group | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.41644 | 0.62363 |
| 3 | otto-group | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49973 | 0.67720 |
| 4 | otto-group | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54451 | 0.71881 |
| 4 | otto-group | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52067 | 0.69069 |
| 4 | otto-group | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52067 | 0.69069 |
| 4 | otto-group | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54451 | 0.71881 |
| 4 | otto-group | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57642 | 0.73117 |
| 4 | otto-group | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54451 | 0.71881 |
| 4 | otto-group | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54451 | 0.71881 |
| 4 | otto-group | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54451 | 0.71881 |
| 4 | otto-group | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54619 | 0.72237 |
| 4 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70163 | 0.76753 |
| 4 | otto-group | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54451 | 0.71881 |
| 4 | otto-group | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54451 | 0.71881 |
| 5 | otto-group | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55211 | 0.71905 |
| 5 | otto-group | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52903 | 0.70588 |
| 5 | otto-group | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52903 | 0.70588 |
| 5 | otto-group | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55211 | 0.71905 |
| 5 | otto-group | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57552 | 0.73319 |
| 5 | otto-group | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55211 | 0.71905 |
| 5 | otto-group | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55211 | 0.71905 |
| 5 | otto-group | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55211 | 0.71905 |
| 5 | otto-group | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.53645 | 0.71437 |
| 5 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69733 | 0.77190 |
| 5 | otto-group | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52903 | 0.70588 |
| 5 | otto-group | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55211 | 0.71905 |
| 6 | otto-group | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54801 | 0.71728 |
| 6 | otto-group | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51318 | 0.67372 |
| 6 | otto-group | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54801 | 0.71728 |
| 6 | otto-group | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54801 | 0.71728 |
| 6 | otto-group | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57637 | 0.72713 |
| 6 | otto-group | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54801 | 0.71728 |
| 6 | otto-group | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54801 | 0.71728 |
| 6 | otto-group | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54801 | 0.71728 |
| 6 | otto-group | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55109 | 0.71824 |
| 6 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69052 | 0.76648 |
| 6 | otto-group | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54801 | 0.71728 |
| 6 | otto-group | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54801 | 0.71728 |
| 7 | otto-group | random_forest | 456 | central | identity / 1 | 0.58255 | 0.73344 |
| 8 | otto-group | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47573 | 0.66475 |
| 9 | otto-group | random_forest | 42 | central | identity / 1 | 0.58074 | 0.73093 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.16611 | -0.10981 |
| 3 | – | 9 | paired | -0.08101 | -0.05373 |
| 4 | backward_elimination | 9 | paired | -0.03623 | -0.01212 |
| 4 | best_party | 9 | paired | -0.06007 | -0.04024 |
| 4 | cost_aware | 9 | paired | -0.06007 | -0.04024 |
| 4 | diversity_selection | 9 | paired | -0.03623 | -0.01212 |
| 4 | dynamic_selection | 9 | paired | -0.00432 | +0.00024 |
| 4 | equal_weights | 9 | paired | -0.03623 | -0.01212 |
| 4 | exhaustive_selection | 9 | paired | -0.03623 | -0.01212 |
| 4 | forward_selection | 9 | paired | -0.03623 | -0.01212 |
| 4 | learned_weights | 9 | paired | -0.03455 | -0.00856 |
| 4 | stacking | 9 | paired | +0.12089 | +0.03660 |
| 4 | threshold | 9 | paired | -0.03623 | -0.01212 |
| 4 | top_k | 9 | paired | -0.03623 | -0.01212 |
| 5 | backward_elimination | 7 | paired | -0.03044 | -0.01438 |
| 5 | best_party | 7 | paired | -0.05352 | -0.02755 |
| 5 | cost_aware | 7 | paired | -0.05352 | -0.02755 |
| 5 | diversity_selection | 7 | paired | -0.03044 | -0.01438 |
| 5 | dynamic_selection | 7 | paired | -0.00703 | -0.00024 |
| 5 | equal_weights | 7 | paired | -0.03044 | -0.01438 |
| 5 | exhaustive_selection | 7 | paired | -0.03044 | -0.01438 |
| 5 | forward_selection | 7 | paired | -0.03044 | -0.01438 |
| 5 | learned_weights | 7 | paired | -0.04610 | -0.01907 |
| 5 | stacking | 7 | paired | +0.11477 | +0.03846 |
| 5 | threshold | 7 | paired | -0.05352 | -0.02755 |
| 5 | top_k | 7 | paired | -0.03044 | -0.01438 |
| 6 | backward_elimination | 1 | paired | -0.02716 | -0.01325 |
| 6 | best_party | 1 | paired | -0.06199 | -0.05680 |
| 6 | cost_aware | 1 | paired | -0.02716 | -0.01325 |
| 6 | diversity_selection | 1 | paired | -0.02716 | -0.01325 |
| 6 | dynamic_selection | 1 | paired | +0.00120 | -0.00339 |
| 6 | equal_weights | 1 | paired | -0.02716 | -0.01325 |
| 6 | exhaustive_selection | 1 | paired | -0.02716 | -0.01325 |
| 6 | forward_selection | 1 | paired | -0.02716 | -0.01325 |
| 6 | learned_weights | 1 | paired | -0.02408 | -0.01228 |
| 6 | stacking | 1 | paired | +0.11535 | +0.03596 |
| 6 | threshold | 1 | paired | -0.02716 | -0.01325 |
| 6 | top_k | 1 | paired | -0.02716 | -0.01325 |
| 8 | – | 1 | paired | -0.09944 | -0.06577 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03491 | -0.01331 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03128 | -0.01325 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.11552 | -0.07644 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03128 | -0.01325 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00338 | -0.00113 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03897 | -0.01764 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04692 | -0.02701 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05853 | -0.04153 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03128 | -0.01325 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03128 | -0.01325 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.11700 | +0.03701 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03128 | -0.01325 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03128 | -0.01325 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.6288 | 0.3100 | – | – | – |
| 2 | – | – | 0.1657 | 0.1986 | – | 2080768 | – |
| 3 | – | – | 0.1817 | 0.2220 | – | 4493312 | – |
| 4 | – | – | 7.7146 | – | backward_elimination 0.3783, best_party 0.1851, cost_aware 0.2127, diversity_selection 0.4329, dynamic_selection 0.4004, equal_weights 0.3526, exhaustive_selection 0.4302, forward_selection 0.4076, learned_weights 0.5178, stacking 0.4254, threshold 0.4100, top_k 0.3508 | 14094336 | – |
| 5 | – | – | 7.0440 | – | backward_elimination 0.4020, best_party 0.1712, cost_aware 0.2180, diversity_selection 0.3606, dynamic_selection 0.5169, equal_weights 0.4523, exhaustive_selection 0.5041, forward_selection 0.4511, learned_weights 0.4079, stacking 0.3583, threshold 0.1909, top_k 0.3626 | 12640256 | – |
| 6 | – | – | 7.2132 | – | backward_elimination 0.3328, best_party 0.1891, cost_aware 0.3437, diversity_selection 0.2925, dynamic_selection 0.3061, equal_weights 0.3919, exhaustive_selection 0.3852, forward_selection 0.3141, learned_weights 0.3764, stacking 0.3581, threshold 0.3575, top_k 0.3174 | 11657216 | – |
| 7 | – | – | 4.8332 | 0.2705 | – | – | – |
| 8 | – | – | 0.1839 | 0.2177 | – | 2105344 | – |
| 9 | – | – | 5.8265 | 0.3406 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

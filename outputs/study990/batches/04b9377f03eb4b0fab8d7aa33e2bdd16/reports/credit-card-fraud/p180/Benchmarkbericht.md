# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.74190 | 0.99884 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86863 | 0.99935 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86863 | 0.99935 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59609 | 0.99882 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77164 | 0.99917 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86480 | 0.99935 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87176 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 4 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79338 | 0.99921 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80488 | 0.99919 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80488 | 0.99919 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80488 | 0.99919 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55032 | 0.99875 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.76645 | 0.99914 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79338 | 0.99921 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80488 | 0.99919 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80955 | 0.99925 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82461 | 0.99928 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80338 | 0.99923 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84438 | 0.99935 |
| 6 | credit-card-fraud | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86863 | 0.99935 |
| 7 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83882 | 0.99933 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89403 | 0.99949 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89403 | 0.99949 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89403 | 0.99949 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55032 | 0.99875 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.74978 | 0.99912 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89403 | 0.99949 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89403 | 0.99949 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90730 | 0.99956 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87288 | 0.99944 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84172 | 0.99935 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89403 | 0.99949 |
| 9 | credit-card-fraud | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89403 | 0.99949 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.16513 | -0.00070 |
| 2 | backward_elimination | 3 | paired | -0.02275 | +0.00004 |
| 2 | best_party | 3 | paired | -0.01532 | -0.00004 |
| 2 | cost_aware | 3 | paired | -0.01532 | -0.00004 |
| 2 | diversity_selection | 3 | paired | -0.02275 | +0.00004 |
| 2 | dynamic_selection | 3 | paired | -0.28786 | -0.00056 |
| 2 | equal_weights | 3 | paired | -0.11231 | -0.00021 |
| 2 | exhaustive_selection | 3 | paired | -0.02275 | +0.00004 |
| 2 | forward_selection | 3 | paired | -0.02275 | +0.00004 |
| 2 | learned_weights | 3 | paired | -0.01915 | -0.00004 |
| 2 | stacking | 3 | paired | -0.01219 | +0.00007 |
| 2 | threshold | 3 | paired | -0.02275 | +0.00004 |
| 2 | top_k | 3 | paired | -0.02275 | +0.00004 |
| 5 | backward_elimination | 7 | paired | -0.11365 | -0.00033 |
| 5 | best_party | 7 | paired | -0.10215 | -0.00035 |
| 5 | cost_aware | 7 | paired | -0.10215 | -0.00035 |
| 5 | diversity_selection | 7 | paired | -0.10215 | -0.00035 |
| 5 | dynamic_selection | 7 | paired | -0.35671 | -0.00079 |
| 5 | equal_weights | 7 | paired | -0.14058 | -0.00040 |
| 5 | exhaustive_selection | 7 | paired | -0.11365 | -0.00033 |
| 5 | forward_selection | 7 | paired | -0.10215 | -0.00035 |
| 5 | learned_weights | 7 | paired | -0.09748 | -0.00030 |
| 5 | stacking | 7 | paired | -0.08242 | -0.00026 |
| 5 | threshold | 7 | paired | -0.10365 | -0.00032 |
| 5 | top_k | 7 | paired | -0.06265 | -0.00019 |
| 6 | – | 3 | paired | -0.01532 | -0.00004 |
| 8 | backward_elimination | 4 | paired | -0.06584 | -0.00025 |
| 8 | best_party | 4 | paired | -0.01062 | -0.00009 |
| 8 | cost_aware | 4 | paired | -0.01062 | -0.00009 |
| 8 | diversity_selection | 4 | paired | -0.01062 | -0.00009 |
| 8 | dynamic_selection | 4 | paired | -0.35434 | -0.00083 |
| 8 | equal_weights | 4 | paired | -0.15488 | -0.00046 |
| 8 | exhaustive_selection | 4 | paired | -0.01062 | -0.00009 |
| 8 | forward_selection | 4 | paired | -0.01062 | -0.00009 |
| 8 | learned_weights | 4 | paired | +0.00264 | -0.00002 |
| 8 | stacking | 4 | paired | -0.03178 | -0.00014 |
| 8 | threshold | 4 | paired | -0.06294 | -0.00023 |
| 8 | top_k | 4 | paired | -0.01062 | -0.00009 |
| 9 | – | 4 | paired | -0.01062 | -0.00009 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04901 | -0.00013 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04270 | -0.00016 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03800 | -0.00012 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.33297 | -0.00073 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.06369 | -0.00028 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04270 | -0.00016 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04213 | -0.00011 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04517 | -0.00013 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.06741 | -0.00018 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04517 | -0.00013 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.06311 | -0.00017 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.13592 | -0.00036 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03201 | -0.00008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0433 | 0.2804 | – | 6615040 | – |
| 2 | – | – | 670.5506 | – | backward_elimination 0.1713, best_party 0.0877, cost_aware 0.0799, diversity_selection 0.1872, dynamic_selection 0.5052, equal_weights 0.4935, exhaustive_selection 0.1803, forward_selection 0.1843, learned_weights 0.4809, stacking 0.5361, threshold 0.1826, top_k 0.1906 | 9146368 | – |
| 3 | – | – | 10.1574 | 0.2086 | – | – | – |
| 4 | – | – | 16.6072 | 0.2250 | – | – | – |
| 5 | – | – | 826.9009 | – | backward_elimination 0.2696, best_party 0.0923, cost_aware 0.0740, diversity_selection 0.0798, dynamic_selection 0.3950, equal_weights 0.4036, exhaustive_selection 0.2283, forward_selection 0.1011, learned_weights 0.5716, stacking 0.3954, threshold 0.3077, top_k 0.2546 | 9584640 | – |
| 6 | – | – | 0.0315 | 0.1899 | – | 9420800 | – |
| 7 | – | – | 43.2190 | 0.2697 | – | – | – |
| 8 | – | – | 454.0437 | – | backward_elimination 0.2286, best_party 0.0900, cost_aware 0.0864, diversity_selection 0.0923, dynamic_selection 0.5273, equal_weights 0.4639, exhaustive_selection 0.1054, forward_selection 0.1036, learned_weights 0.4062, stacking 0.4539, threshold 0.2048, top_k 0.0869 | 9785344 | – |
| 9 | – | – | 0.0506 | 0.2228 | – | 6660096 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

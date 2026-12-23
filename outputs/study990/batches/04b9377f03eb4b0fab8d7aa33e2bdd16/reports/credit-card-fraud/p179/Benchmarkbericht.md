# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83882 | 0.99933 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89403 | 0.99949 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89403 | 0.99949 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89403 | 0.99949 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55032 | 0.99875 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.74978 | 0.99912 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89403 | 0.99949 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89403 | 0.99949 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90730 | 0.99956 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87288 | 0.99944 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84172 | 0.99935 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89403 | 0.99949 |
| 2 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 3 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 4 | credit-card-fraud | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89403 | 0.99949 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79338 | 0.99921 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80488 | 0.99919 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80488 | 0.99919 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80488 | 0.99919 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55032 | 0.99875 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.76645 | 0.99914 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79338 | 0.99921 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80488 | 0.99919 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80955 | 0.99925 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.82461 | 0.99928 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80338 | 0.99923 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84438 | 0.99935 |
| 6 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 7 | credit-card-fraud | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.74190 | 0.99884 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86863 | 0.99935 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86863 | 0.99935 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59609 | 0.99882 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77164 | 0.99917 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86480 | 0.99935 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86863 | 0.99935 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.06584 | -0.00025 |
| 1 | best_party | 3 | paired | -0.01062 | -0.00009 |
| 1 | cost_aware | 3 | paired | -0.01062 | -0.00009 |
| 1 | diversity_selection | 3 | paired | -0.01062 | -0.00009 |
| 1 | dynamic_selection | 3 | paired | -0.35434 | -0.00083 |
| 1 | equal_weights | 3 | paired | -0.15488 | -0.00046 |
| 1 | exhaustive_selection | 3 | paired | -0.01062 | -0.00009 |
| 1 | forward_selection | 3 | paired | -0.01062 | -0.00009 |
| 1 | learned_weights | 3 | paired | +0.00264 | -0.00002 |
| 1 | stacking | 3 | paired | -0.03178 | -0.00014 |
| 1 | threshold | 3 | paired | -0.06294 | -0.00023 |
| 1 | top_k | 3 | paired | -0.01062 | -0.00009 |
| 4 | – | 3 | paired | -0.01062 | -0.00009 |
| 5 | backward_elimination | 6 | paired | -0.11365 | -0.00033 |
| 5 | best_party | 6 | paired | -0.10215 | -0.00035 |
| 5 | cost_aware | 6 | paired | -0.10215 | -0.00035 |
| 5 | diversity_selection | 6 | paired | -0.10215 | -0.00035 |
| 5 | dynamic_selection | 6 | paired | -0.35671 | -0.00079 |
| 5 | equal_weights | 6 | paired | -0.14058 | -0.00040 |
| 5 | exhaustive_selection | 6 | paired | -0.11365 | -0.00033 |
| 5 | forward_selection | 6 | paired | -0.10215 | -0.00035 |
| 5 | learned_weights | 6 | paired | -0.09748 | -0.00030 |
| 5 | stacking | 6 | paired | -0.08242 | -0.00026 |
| 5 | threshold | 6 | paired | -0.10365 | -0.00032 |
| 5 | top_k | 6 | paired | -0.06265 | -0.00019 |
| 7 | – | 6 | paired | -0.16513 | -0.00070 |
| 8 | backward_elimination | 2 | paired | -0.02275 | +0.00004 |
| 8 | best_party | 2 | paired | -0.01532 | -0.00004 |
| 8 | cost_aware | 2 | paired | -0.01532 | -0.00004 |
| 8 | diversity_selection | 2 | paired | -0.02275 | +0.00004 |
| 8 | dynamic_selection | 2 | paired | -0.28786 | -0.00056 |
| 8 | equal_weights | 2 | paired | -0.11231 | -0.00021 |
| 8 | exhaustive_selection | 2 | paired | -0.02275 | +0.00004 |
| 8 | forward_selection | 2 | paired | -0.02275 | +0.00004 |
| 8 | learned_weights | 2 | paired | -0.01915 | -0.00004 |
| 8 | stacking | 2 | paired | -0.01219 | +0.00007 |
| 8 | threshold | 2 | paired | -0.02275 | +0.00004 |
| 8 | top_k | 2 | paired | -0.02275 | +0.00004 |
| 9 | – | 2 | paired | -0.01532 | -0.00004 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.33297 | -0.00073 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04270 | -0.00016 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03800 | -0.00012 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04517 | -0.00013 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04213 | -0.00011 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.13592 | -0.00036 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06311 | -0.00017 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04901 | -0.00013 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06741 | -0.00018 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04270 | -0.00016 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04517 | -0.00013 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03201 | -0.00008 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06369 | -0.00028 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 454.2448 | – | backward_elimination 0.2570, best_party 0.0861, cost_aware 0.1380, diversity_selection 0.0891, dynamic_selection 0.5572, equal_weights 0.5178, exhaustive_selection 0.0977, forward_selection 0.0897, learned_weights 0.4643, stacking 0.4934, threshold 0.1909, top_k 0.1111 | 10125312 | – |
| 2 | – | – | 9.8222 | 0.2137 | – | – | – |
| 3 | – | – | 16.3448 | 0.3714 | – | – | – |
| 4 | – | – | 0.0532 | 0.3136 | – | 6639616 | – |
| 5 | – | – | 824.0130 | – | backward_elimination 0.2189, best_party 0.0752, cost_aware 0.0946, diversity_selection 0.0966, dynamic_selection 0.4887, equal_weights 0.4693, exhaustive_selection 0.3245, forward_selection 0.1175, learned_weights 0.5065, stacking 0.4811, threshold 0.3877, top_k 0.2858 | 10104832 | – |
| 6 | – | – | 42.6298 | 0.2964 | – | – | – |
| 7 | – | – | 0.0338 | 0.2141 | – | 6615040 | – |
| 8 | – | – | 665.4229 | – | backward_elimination 0.2056, best_party 0.1098, cost_aware 0.0843, diversity_selection 0.1684, dynamic_selection 0.5140, equal_weights 0.4234, exhaustive_selection 0.2020, forward_selection 0.1992, learned_weights 0.4424, stacking 0.3978, threshold 0.1799, top_k 0.1757 | 9601024 | – |
| 9 | – | – | 0.0310 | 0.2562 | – | 6488064 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40668 | 0.45806 |
| 1 | otto-group | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34081 | 0.39423 |
| 1 | otto-group | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40683 | 0.46824 |
| 1 | otto-group | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40683 | 0.46824 |
| 1 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47306 | 0.63728 |
| 1 | otto-group | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40668 | 0.45806 |
| 1 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40683 | 0.46824 |
| 1 | otto-group | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40683 | 0.46824 |
| 1 | otto-group | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40681 | 0.45976 |
| 1 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56236 | 0.68665 |
| 1 | otto-group | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40668 | 0.45806 |
| 1 | otto-group | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40668 | 0.45806 |
| 2 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 3 | otto-group | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41585 | 0.50057 |
| 3 | otto-group | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37636 | 0.49709 |
| 3 | otto-group | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42451 | 0.52642 |
| 3 | otto-group | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42451 | 0.52642 |
| 3 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46214 | 0.64019 |
| 3 | otto-group | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41585 | 0.50057 |
| 3 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42451 | 0.52642 |
| 3 | otto-group | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42451 | 0.52642 |
| 3 | otto-group | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41597 | 0.51495 |
| 3 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.55938 | 0.68520 |
| 3 | otto-group | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37636 | 0.49709 |
| 3 | otto-group | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41585 | 0.50057 |
| 4 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 5 | otto-group | naive_bayes | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35390 | 0.39973 |
| 6 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 7 | otto-group | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41898 | 0.47035 |
| 7 | otto-group | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35198 | 0.44788 |
| 7 | otto-group | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42179 | 0.49079 |
| 7 | otto-group | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42179 | 0.49079 |
| 7 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46409 | 0.62371 |
| 7 | otto-group | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41898 | 0.47035 |
| 7 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42179 | 0.49079 |
| 7 | otto-group | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42179 | 0.49079 |
| 7 | otto-group | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41686 | 0.47455 |
| 7 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58141 | 0.69255 |
| 7 | otto-group | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42005 | 0.47309 |
| 7 | otto-group | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42179 | 0.49079 |
| 8 | otto-group | naive_bayes | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32321 | 0.39625 |
| 9 | otto-group | naive_bayes | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33275 | 0.41694 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.12561 | -0.15498 |
| 1 | best_party | 2 | paired | -0.19148 | -0.21881 |
| 1 | cost_aware | 2 | paired | -0.12546 | -0.14480 |
| 1 | diversity_selection | 2 | paired | -0.12546 | -0.14480 |
| 1 | dynamic_selection | 2 | paired | -0.05923 | +0.02424 |
| 1 | equal_weights | 2 | paired | -0.12561 | -0.15498 |
| 1 | exhaustive_selection | 2 | paired | -0.12546 | -0.14480 |
| 1 | forward_selection | 2 | paired | -0.12546 | -0.14480 |
| 1 | learned_weights | 2 | paired | -0.12548 | -0.15328 |
| 1 | stacking | 2 | paired | +0.03007 | +0.07361 |
| 1 | threshold | 2 | paired | -0.12561 | -0.15498 |
| 1 | top_k | 2 | paired | -0.12561 | -0.15498 |
| 3 | backward_elimination | 4 | paired | -0.11513 | -0.11296 |
| 3 | best_party | 4 | paired | -0.15463 | -0.11644 |
| 3 | cost_aware | 4 | paired | -0.10648 | -0.08710 |
| 3 | diversity_selection | 4 | paired | -0.10648 | -0.08710 |
| 3 | dynamic_selection | 4 | paired | -0.06885 | +0.02666 |
| 3 | equal_weights | 4 | paired | -0.11513 | -0.11296 |
| 3 | exhaustive_selection | 4 | paired | -0.10648 | -0.08710 |
| 3 | forward_selection | 4 | paired | -0.10648 | -0.08710 |
| 3 | learned_weights | 4 | paired | -0.11501 | -0.09858 |
| 3 | stacking | 4 | paired | +0.02839 | +0.07167 |
| 3 | threshold | 4 | paired | -0.15463 | -0.11644 |
| 3 | top_k | 4 | paired | -0.11513 | -0.11296 |
| 5 | – | 6 | paired | -0.18442 | -0.21744 |
| 7 | backward_elimination | 6 | paired | -0.11934 | -0.14682 |
| 7 | best_party | 6 | paired | -0.18634 | -0.16928 |
| 7 | cost_aware | 6 | paired | -0.11652 | -0.12637 |
| 7 | diversity_selection | 6 | paired | -0.11652 | -0.12637 |
| 7 | dynamic_selection | 6 | paired | -0.07422 | +0.00654 |
| 7 | equal_weights | 6 | paired | -0.11934 | -0.14682 |
| 7 | exhaustive_selection | 6 | paired | -0.11652 | -0.12637 |
| 7 | forward_selection | 6 | paired | -0.11652 | -0.12637 |
| 7 | learned_weights | 6 | paired | -0.12146 | -0.14261 |
| 7 | stacking | 6 | paired | +0.04310 | +0.07539 |
| 7 | threshold | 6 | paired | -0.11827 | -0.14407 |
| 7 | top_k | 6 | paired | -0.11652 | -0.12637 |
| 8 | – | 4 | paired | -0.20777 | -0.21728 |
| 9 | – | 2 | paired | -0.19954 | -0.19611 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12065 | -0.13149 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11615 | -0.11942 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11615 | -0.11942 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17748 | -0.16817 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03385 | +0.07356 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19724 | -0.21027 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11615 | -0.11942 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12003 | -0.13825 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06743 | +0.01915 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11909 | -0.13144 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12003 | -0.13825 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13283 | -0.13849 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11615 | -0.11942 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8235 | – | backward_elimination 0.3496, best_party 0.0851, cost_aware 0.2720, diversity_selection 0.2560, dynamic_selection 0.4009, equal_weights 0.3626, exhaustive_selection 0.2090, forward_selection 0.2017, learned_weights 0.3761, stacking 0.3633, threshold 0.3249, top_k 0.3428 | 11153408 | – |
| 2 | – | – | 0.6083 | 0.3371 | – | – | – |
| 3 | – | – | 0.9089 | – | backward_elimination 0.3138, best_party 0.1355, cost_aware 0.2494, diversity_selection 0.2054, dynamic_selection 0.4446, equal_weights 0.3516, exhaustive_selection 0.3148, forward_selection 0.3192, learned_weights 0.3363, stacking 0.3241, threshold 0.0634, top_k 0.3815 | 13340672 | – |
| 4 | – | – | 0.5707 | 0.3458 | – | – | – |
| 5 | – | – | 0.0330 | 0.1502 | – | 1470464 | – |
| 6 | – | – | 0.4771 | 0.4170 | – | – | – |
| 7 | – | – | 0.9173 | – | backward_elimination 0.4755, best_party 0.0847, cost_aware 0.2263, diversity_selection 0.2191, dynamic_selection 0.3746, equal_weights 0.3735, exhaustive_selection 0.2692, forward_selection 0.2273, learned_weights 0.4782, stacking 0.4158, threshold 0.3091, top_k 0.2488 | 11325440 | – |
| 8 | – | – | 0.0472 | 0.1399 | – | 3502080 | – |
| 9 | – | – | 0.0332 | 0.1194 | – | 2330624 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

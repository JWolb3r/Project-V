# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 2 | otto-group | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54371 | 0.70750 |
| 2 | otto-group | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50365 | 0.65789 |
| 2 | otto-group | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54371 | 0.70750 |
| 2 | otto-group | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54371 | 0.70750 |
| 2 | otto-group | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56426 | 0.72390 |
| 2 | otto-group | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53483 | 0.71469 |
| 2 | otto-group | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54371 | 0.70750 |
| 2 | otto-group | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54371 | 0.70750 |
| 2 | otto-group | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54755 | 0.71453 |
| 2 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69465 | 0.76430 |
| 2 | otto-group | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54371 | 0.70750 |
| 2 | otto-group | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54371 | 0.70750 |
| 3 | otto-group | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55197 | 0.70661 |
| 3 | otto-group | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53051 | 0.67090 |
| 3 | otto-group | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53051 | 0.67090 |
| 3 | otto-group | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55197 | 0.70661 |
| 3 | otto-group | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56005 | 0.72285 |
| 3 | otto-group | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53693 | 0.71380 |
| 3 | otto-group | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55197 | 0.70661 |
| 3 | otto-group | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55197 | 0.70661 |
| 3 | otto-group | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55760 | 0.71744 |
| 3 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69867 | 0.76519 |
| 3 | otto-group | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55197 | 0.70661 |
| 3 | otto-group | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55197 | 0.70661 |
| 4 | otto-group | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39674 | 0.60714 |
| 5 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 6 | otto-group | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53394 | 0.70936 |
| 6 | otto-group | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49079 | 0.66912 |
| 6 | otto-group | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.52914 | 0.69473 |
| 6 | otto-group | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53394 | 0.70936 |
| 6 | otto-group | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55614 | 0.72107 |
| 6 | otto-group | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53394 | 0.70936 |
| 6 | otto-group | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53394 | 0.70936 |
| 6 | otto-group | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53394 | 0.70936 |
| 6 | otto-group | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50240 | 0.69118 |
| 6 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70142 | 0.77133 |
| 6 | otto-group | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49079 | 0.66912 |
| 6 | otto-group | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53394 | 0.70936 |
| 7 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |
| 8 | otto-group | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40359 | 0.59106 |
| 9 | otto-group | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38225 | 0.61579 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.03904 | -0.02618 |
| 2 | best_party | 5 | paired | -0.07910 | -0.07579 |
| 2 | cost_aware | 5 | paired | -0.03904 | -0.02618 |
| 2 | diversity_selection | 5 | paired | -0.03904 | -0.02618 |
| 2 | dynamic_selection | 5 | paired | -0.01849 | -0.00978 |
| 2 | equal_weights | 5 | paired | -0.04791 | -0.01899 |
| 2 | exhaustive_selection | 5 | paired | -0.03904 | -0.02618 |
| 2 | forward_selection | 5 | paired | -0.03904 | -0.02618 |
| 2 | learned_weights | 5 | paired | -0.03520 | -0.01915 |
| 2 | stacking | 5 | paired | +0.11190 | +0.03062 |
| 2 | threshold | 5 | paired | -0.03904 | -0.02618 |
| 2 | top_k | 5 | paired | -0.03904 | -0.02618 |
| 3 | backward_elimination | 7 | paired | -0.02782 | -0.02408 |
| 3 | best_party | 7 | paired | -0.04927 | -0.05979 |
| 3 | cost_aware | 7 | paired | -0.04927 | -0.05979 |
| 3 | diversity_selection | 7 | paired | -0.02782 | -0.02408 |
| 3 | dynamic_selection | 7 | paired | -0.01974 | -0.00784 |
| 3 | equal_weights | 7 | paired | -0.04285 | -0.01689 |
| 3 | exhaustive_selection | 7 | paired | -0.02782 | -0.02408 |
| 3 | forward_selection | 7 | paired | -0.02782 | -0.02408 |
| 3 | learned_weights | 7 | paired | -0.02219 | -0.01325 |
| 3 | stacking | 7 | paired | +0.11888 | +0.03450 |
| 3 | threshold | 7 | paired | -0.02782 | -0.02408 |
| 3 | top_k | 7 | paired | -0.02782 | -0.02408 |
| 4 | – | 7 | paired | -0.18305 | -0.12355 |
| 6 | backward_elimination | 1 | paired | -0.04014 | -0.02109 |
| 6 | best_party | 1 | paired | -0.08329 | -0.06133 |
| 6 | cost_aware | 1 | paired | -0.04493 | -0.03571 |
| 6 | diversity_selection | 1 | paired | -0.04014 | -0.02109 |
| 6 | dynamic_selection | 1 | paired | -0.01794 | -0.00937 |
| 6 | equal_weights | 1 | paired | -0.04014 | -0.02109 |
| 6 | exhaustive_selection | 1 | paired | -0.04014 | -0.02109 |
| 6 | forward_selection | 1 | paired | -0.04014 | -0.02109 |
| 6 | learned_weights | 1 | paired | -0.07168 | -0.03927 |
| 6 | stacking | 1 | paired | +0.12734 | +0.04089 |
| 6 | threshold | 1 | paired | -0.08329 | -0.06133 |
| 6 | top_k | 1 | paired | -0.04014 | -0.02109 |
| 8 | – | 1 | paired | -0.17049 | -0.13938 |
| 9 | – | 5 | paired | -0.20050 | -0.11789 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03566 | -0.02378 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03566 | -0.02378 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05005 | -0.03720 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04302 | -0.02389 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04364 | -0.01899 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03566 | -0.02378 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.11937 | +0.03534 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03566 | -0.02378 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07056 | -0.06564 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18468 | -0.12694 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01872 | -0.00900 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04441 | -0.04056 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03566 | -0.02378 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2532 | 0.0920 | – | – | – |
| 2 | – | – | 5.1063 | – | backward_elimination 0.1622, best_party 0.0787, cost_aware 0.1784, diversity_selection 0.1601, dynamic_selection 0.2734, equal_weights 0.2263, exhaustive_selection 0.1428, forward_selection 0.1448, learned_weights 0.2075, stacking 0.2054, threshold 0.1431, top_k 0.1392 | – | – |
| 3 | – | – | 4.4676 | – | backward_elimination 0.1350, best_party 0.0676, cost_aware 0.0664, diversity_selection 0.1330, dynamic_selection 0.2186, equal_weights 0.1972, exhaustive_selection 0.1340, forward_selection 0.1344, learned_weights 0.1962, stacking 0.1976, threshold 0.1343, top_k 0.1396 | – | – |
| 4 | – | – | 0.0330 | 0.0702 | – | – | – |
| 5 | – | – | 2.3048 | 0.0902 | – | – | – |
| 6 | – | – | 4.9183 | – | backward_elimination 0.1988, best_party 0.0659, cost_aware 0.1313, diversity_selection 0.2406, dynamic_selection 0.2192, equal_weights 0.2207, exhaustive_selection 0.2288, forward_selection 0.2258, learned_weights 0.2211, stacking 0.2244, threshold 0.0732, top_k 0.2227 | – | – |
| 7 | – | – | 2.2746 | 0.0898 | – | – | – |
| 8 | – | – | 0.0365 | 0.0741 | – | – | – |
| 9 | – | – | 0.0356 | 0.0813 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39674 | 0.60714 |
| 2 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 3 | otto-group | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.40359 | 0.59106 |
| 4 | otto-group | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38225 | 0.61579 |
| 5 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 6 | otto-group | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55197 | 0.70661 |
| 6 | otto-group | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53051 | 0.67090 |
| 6 | otto-group | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53051 | 0.67090 |
| 6 | otto-group | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55197 | 0.70661 |
| 6 | otto-group | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56005 | 0.72285 |
| 6 | otto-group | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53693 | 0.71380 |
| 6 | otto-group | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55197 | 0.70661 |
| 6 | otto-group | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55197 | 0.70661 |
| 6 | otto-group | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55760 | 0.71744 |
| 6 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69867 | 0.76519 |
| 6 | otto-group | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55197 | 0.70661 |
| 6 | otto-group | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55197 | 0.70661 |
| 7 | otto-group | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53394 | 0.70936 |
| 7 | otto-group | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49079 | 0.66912 |
| 7 | otto-group | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52914 | 0.69473 |
| 7 | otto-group | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53394 | 0.70936 |
| 7 | otto-group | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55614 | 0.72107 |
| 7 | otto-group | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53394 | 0.70936 |
| 7 | otto-group | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53394 | 0.70936 |
| 7 | otto-group | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53394 | 0.70936 |
| 7 | otto-group | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50240 | 0.69118 |
| 7 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70142 | 0.77133 |
| 7 | otto-group | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49079 | 0.66912 |
| 7 | otto-group | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53394 | 0.70936 |
| 8 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |
| 9 | otto-group | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54371 | 0.70750 |
| 9 | otto-group | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50365 | 0.65789 |
| 9 | otto-group | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54371 | 0.70750 |
| 9 | otto-group | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54371 | 0.70750 |
| 9 | otto-group | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56426 | 0.72390 |
| 9 | otto-group | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53483 | 0.71469 |
| 9 | otto-group | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54371 | 0.70750 |
| 9 | otto-group | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54371 | 0.70750 |
| 9 | otto-group | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54755 | 0.71453 |
| 9 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69465 | 0.76430 |
| 9 | otto-group | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54371 | 0.70750 |
| 9 | otto-group | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54371 | 0.70750 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.18305 | -0.12355 |
| 3 | – | 2 | paired | -0.17049 | -0.13938 |
| 4 | – | 5 | paired | -0.20050 | -0.11789 |
| 6 | backward_elimination | 8 | paired | -0.02782 | -0.02408 |
| 6 | best_party | 8 | paired | -0.04927 | -0.05979 |
| 6 | cost_aware | 8 | paired | -0.04927 | -0.05979 |
| 6 | diversity_selection | 8 | paired | -0.02782 | -0.02408 |
| 6 | dynamic_selection | 8 | paired | -0.01974 | -0.00784 |
| 6 | equal_weights | 8 | paired | -0.04285 | -0.01689 |
| 6 | exhaustive_selection | 8 | paired | -0.02782 | -0.02408 |
| 6 | forward_selection | 8 | paired | -0.02782 | -0.02408 |
| 6 | learned_weights | 8 | paired | -0.02219 | -0.01325 |
| 6 | stacking | 8 | paired | +0.11888 | +0.03450 |
| 6 | threshold | 8 | paired | -0.02782 | -0.02408 |
| 6 | top_k | 8 | paired | -0.02782 | -0.02408 |
| 7 | backward_elimination | 2 | paired | -0.04014 | -0.02109 |
| 7 | best_party | 2 | paired | -0.08329 | -0.06133 |
| 7 | cost_aware | 2 | paired | -0.04493 | -0.03571 |
| 7 | diversity_selection | 2 | paired | -0.04014 | -0.02109 |
| 7 | dynamic_selection | 2 | paired | -0.01794 | -0.00937 |
| 7 | equal_weights | 2 | paired | -0.04014 | -0.02109 |
| 7 | exhaustive_selection | 2 | paired | -0.04014 | -0.02109 |
| 7 | forward_selection | 2 | paired | -0.04014 | -0.02109 |
| 7 | learned_weights | 2 | paired | -0.07168 | -0.03927 |
| 7 | stacking | 2 | paired | +0.12734 | +0.04089 |
| 7 | threshold | 2 | paired | -0.08329 | -0.06133 |
| 7 | top_k | 2 | paired | -0.04014 | -0.02109 |
| 9 | backward_elimination | 5 | paired | -0.03904 | -0.02618 |
| 9 | best_party | 5 | paired | -0.07910 | -0.07579 |
| 9 | cost_aware | 5 | paired | -0.03904 | -0.02618 |
| 9 | diversity_selection | 5 | paired | -0.03904 | -0.02618 |
| 9 | dynamic_selection | 5 | paired | -0.01849 | -0.00978 |
| 9 | equal_weights | 5 | paired | -0.04791 | -0.01899 |
| 9 | exhaustive_selection | 5 | paired | -0.03904 | -0.02618 |
| 9 | forward_selection | 5 | paired | -0.03904 | -0.02618 |
| 9 | learned_weights | 5 | paired | -0.03520 | -0.01915 |
| 9 | stacking | 5 | paired | +0.11190 | +0.03062 |
| 9 | threshold | 5 | paired | -0.03904 | -0.02618 |
| 9 | top_k | 5 | paired | -0.03904 | -0.02618 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04441 | -0.04056 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03566 | -0.02378 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01872 | -0.00900 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03566 | -0.02378 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04302 | -0.02389 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18468 | -0.12694 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07056 | -0.06564 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05005 | -0.03720 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03566 | -0.02378 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03566 | -0.02378 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.11937 | +0.03534 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04364 | -0.01899 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03566 | -0.02378 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0341 | 0.0739 | – | – | – |
| 2 | – | – | 2.4387 | 0.1098 | – | – | – |
| 3 | – | – | 0.0367 | 0.0736 | – | – | – |
| 4 | – | – | 0.0414 | 0.0854 | – | – | – |
| 5 | – | – | 2.4838 | 0.0935 | – | – | – |
| 6 | – | – | 4.4987 | – | backward_elimination 0.1393, best_party 0.0652, cost_aware 0.0678, diversity_selection 0.1364, dynamic_selection 0.1969, equal_weights 0.1975, exhaustive_selection 0.1366, forward_selection 0.1351, learned_weights 0.1972, stacking 0.1979, threshold 0.1363, top_k 0.1364 | – | – |
| 7 | – | – | 4.7250 | – | backward_elimination 0.2005, best_party 0.0662, cost_aware 0.1305, diversity_selection 0.1982, dynamic_selection 0.2394, equal_weights 0.2149, exhaustive_selection 0.2198, forward_selection 0.2266, learned_weights 0.2257, stacking 0.2230, threshold 0.0946, top_k 0.2180 | – | – |
| 8 | – | – | 2.2417 | 0.0853 | – | – | – |
| 9 | – | – | 5.0389 | – | backward_elimination 0.1574, best_party 0.0777, cost_aware 0.1478, diversity_selection 0.1480, dynamic_selection 0.2218, equal_weights 0.2240, exhaustive_selection 0.1609, forward_selection 0.1769, learned_weights 0.2304, stacking 0.2199, threshold 0.1429, top_k 0.1410 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

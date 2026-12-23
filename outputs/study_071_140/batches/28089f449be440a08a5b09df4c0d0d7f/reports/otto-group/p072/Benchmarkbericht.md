# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 2 | otto-group | random_forest | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54419 | 0.70596 |
| 2 | otto-group | random_forest | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50063 | 0.66362 |
| 2 | otto-group | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54419 | 0.70596 |
| 2 | otto-group | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54419 | 0.70596 |
| 2 | otto-group | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55963 | 0.71986 |
| 2 | otto-group | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53322 | 0.71130 |
| 2 | otto-group | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54419 | 0.70596 |
| 2 | otto-group | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54419 | 0.70596 |
| 2 | otto-group | random_forest | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52143 | 0.69505 |
| 2 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69192 | 0.76535 |
| 2 | otto-group | random_forest | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51984 | 0.69990 |
| 2 | otto-group | random_forest | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53322 | 0.71130 |
| 3 | otto-group | random_forest | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46015 | 0.64358 |
| 4 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 5 | otto-group | random_forest | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.39708 | 0.61118 |
| 6 | otto-group | random_forest | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54326 | 0.71437 |
| 6 | otto-group | random_forest | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50281 | 0.63122 |
| 6 | otto-group | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54376 | 0.69279 |
| 6 | otto-group | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54326 | 0.71437 |
| 6 | otto-group | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57101 | 0.72204 |
| 6 | otto-group | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54326 | 0.71437 |
| 6 | otto-group | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54326 | 0.71437 |
| 6 | otto-group | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54326 | 0.71437 |
| 6 | otto-group | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54038 | 0.71227 |
| 6 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70892 | 0.77335 |
| 6 | otto-group | random_forest | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53404 | 0.69643 |
| 6 | otto-group | random_forest | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54326 | 0.71437 |
| 7 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |
| 8 | otto-group | random_forest | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52856 | 0.70984 |
| 8 | otto-group | random_forest | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46015 | 0.64358 |
| 8 | otto-group | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51677 | 0.69336 |
| 8 | otto-group | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52856 | 0.70984 |
| 8 | otto-group | random_forest | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56372 | 0.72398 |
| 8 | otto-group | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52856 | 0.70984 |
| 8 | otto-group | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52856 | 0.70984 |
| 8 | otto-group | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52856 | 0.70984 |
| 8 | otto-group | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52365 | 0.70645 |
| 8 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70071 | 0.77149 |
| 8 | otto-group | random_forest | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51677 | 0.69336 |
| 8 | otto-group | random_forest | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52856 | 0.70984 |
| 9 | otto-group | random_forest | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.45153 | 0.63583 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | -0.03856 | -0.02771 |
| 2 | best_party | 4 | paired | -0.08212 | -0.07005 |
| 2 | cost_aware | 4 | paired | -0.03856 | -0.02771 |
| 2 | diversity_selection | 4 | paired | -0.03856 | -0.02771 |
| 2 | dynamic_selection | 4 | paired | -0.02312 | -0.01382 |
| 2 | equal_weights | 4 | paired | -0.04953 | -0.02238 |
| 2 | exhaustive_selection | 4 | paired | -0.03856 | -0.02771 |
| 2 | forward_selection | 4 | paired | -0.03856 | -0.02771 |
| 2 | learned_weights | 4 | paired | -0.06132 | -0.03862 |
| 2 | stacking | 4 | paired | +0.10917 | +0.03167 |
| 2 | threshold | 4 | paired | -0.06291 | -0.03378 |
| 2 | top_k | 4 | paired | -0.04953 | -0.02238 |
| 3 | – | 1 | paired | -0.11393 | -0.08686 |
| 5 | – | 7 | paired | -0.18270 | -0.11951 |
| 6 | backward_elimination | 7 | paired | -0.03653 | -0.01632 |
| 6 | best_party | 7 | paired | -0.07698 | -0.09947 |
| 6 | cost_aware | 7 | paired | -0.03603 | -0.03790 |
| 6 | diversity_selection | 7 | paired | -0.03653 | -0.01632 |
| 6 | dynamic_selection | 7 | paired | -0.00878 | -0.00865 |
| 6 | equal_weights | 7 | paired | -0.03653 | -0.01632 |
| 6 | exhaustive_selection | 7 | paired | -0.03653 | -0.01632 |
| 6 | forward_selection | 7 | paired | -0.03653 | -0.01632 |
| 6 | learned_weights | 7 | paired | -0.03940 | -0.01842 |
| 6 | stacking | 7 | paired | +0.12914 | +0.04266 |
| 6 | threshold | 7 | paired | -0.04575 | -0.03426 |
| 6 | top_k | 7 | paired | -0.03653 | -0.01632 |
| 8 | backward_elimination | 1 | paired | -0.04552 | -0.02060 |
| 8 | best_party | 1 | paired | -0.11393 | -0.08686 |
| 8 | cost_aware | 1 | paired | -0.05731 | -0.03709 |
| 8 | diversity_selection | 1 | paired | -0.04552 | -0.02060 |
| 8 | dynamic_selection | 1 | paired | -0.01036 | -0.00646 |
| 8 | equal_weights | 1 | paired | -0.04552 | -0.02060 |
| 8 | exhaustive_selection | 1 | paired | -0.04552 | -0.02060 |
| 8 | forward_selection | 1 | paired | -0.04552 | -0.02060 |
| 8 | learned_weights | 1 | paired | -0.05043 | -0.02400 |
| 8 | stacking | 1 | paired | +0.12663 | +0.04105 |
| 8 | threshold | 1 | paired | -0.05731 | -0.03709 |
| 8 | top_k | 1 | paired | -0.04552 | -0.02060 |
| 9 | – | 4 | paired | -0.13122 | -0.09785 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14262 | -0.10141 |
| random_forest | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09101 | -0.08546 |
| random_forest | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04386 | -0.01977 |
| random_forest | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04396 | -0.03423 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01408 | -0.00964 |
| random_forest | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12165 | +0.03846 |
| random_forest | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05532 | -0.03504 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04020 | -0.02155 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05038 | -0.02701 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04020 | -0.02155 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04020 | -0.02155 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04020 | -0.02155 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04386 | -0.01977 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.6008 | 0.0911 | – | – | – |
| 2 | – | – | 4.8044 | – | backward_elimination 0.1922, best_party 0.0733, cost_aware 0.1522, diversity_selection 0.1521, dynamic_selection 0.2460, equal_weights 0.2611, exhaustive_selection 0.1631, forward_selection 0.1638, learned_weights 0.2655, stacking 0.2719, threshold 0.1626, top_k 0.2328 | – | – |
| 3 | – | – | 0.0455 | 0.0862 | – | – | – |
| 4 | – | – | 2.5831 | 0.1029 | – | – | – |
| 5 | – | – | 0.0451 | 0.0864 | – | – | – |
| 6 | – | – | 5.2294 | – | backward_elimination 0.2393, best_party 0.0750, cost_aware 0.1590, diversity_selection 0.2298, dynamic_selection 0.2201, equal_weights 0.2212, exhaustive_selection 0.2286, forward_selection 0.2470, learned_weights 0.2228, stacking 0.2100, threshold 0.1475, top_k 0.2136 | – | – |
| 7 | – | – | 2.5917 | 0.0906 | – | – | – |
| 8 | – | – | 6.4728 | – | backward_elimination 0.2134, best_party 0.0766, cost_aware 0.1602, diversity_selection 0.2266, dynamic_selection 0.2376, equal_weights 0.2315, exhaustive_selection 0.2644, forward_selection 0.2490, learned_weights 0.2480, stacking 0.2641, threshold 0.1883, top_k 0.2239 | – | – |
| 9 | – | – | 0.0432 | 0.0860 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

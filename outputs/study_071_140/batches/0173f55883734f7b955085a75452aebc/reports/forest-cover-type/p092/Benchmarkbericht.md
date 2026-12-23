# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44934 | 0.69299 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44934 | 0.69299 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44934 | 0.69299 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44934 | 0.69299 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42293 | 0.70256 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37346 | 0.68314 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44934 | 0.69299 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44934 | 0.69299 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44889 | 0.69448 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51916 | 0.70820 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44934 | 0.69299 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44934 | 0.69299 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37184 | 0.62804 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37184 | 0.62804 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37184 | 0.62804 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36537 | 0.67219 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.38606 | 0.67549 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36537 | 0.67219 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37184 | 0.62804 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37184 | 0.62804 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37479 | 0.68091 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51276 | 0.70230 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36537 | 0.67219 |
| 2 | forest-cover-type | linear_svm | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37184 | 0.62804 |
| 3 | forest-cover-type | linear_svm | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37184 | 0.62804 |
| 4 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 5 | forest-cover-type | linear_svm | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36554 | 0.69545 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36554 | 0.69545 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36554 | 0.69545 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36554 | 0.69545 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36554 | 0.69545 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36844 | 0.69983 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32998 | 0.68629 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36554 | 0.69545 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36554 | 0.69545 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36357 | 0.69603 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48926 | 0.71707 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36554 | 0.69545 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36554 | 0.69545 |
| 7 | forest-cover-type | linear_svm | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44934 | 0.69299 |
| 8 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.05168 | -0.01917 |
| 1 | best_party | 8 | paired | -0.05168 | -0.01917 |
| 1 | cost_aware | 8 | paired | -0.05168 | -0.01917 |
| 1 | diversity_selection | 8 | paired | -0.05168 | -0.01917 |
| 1 | dynamic_selection | 8 | paired | -0.07809 | -0.00960 |
| 1 | equal_weights | 8 | paired | -0.12756 | -0.02902 |
| 1 | exhaustive_selection | 8 | paired | -0.05168 | -0.01917 |
| 1 | forward_selection | 8 | paired | -0.05168 | -0.01917 |
| 1 | learned_weights | 8 | paired | -0.05213 | -0.01768 |
| 1 | stacking | 8 | paired | +0.01813 | -0.00396 |
| 1 | threshold | 8 | paired | -0.05168 | -0.01917 |
| 1 | top_k | 8 | paired | -0.05168 | -0.01917 |
| 2 | backward_elimination | 4 | paired | -0.12528 | -0.08618 |
| 2 | best_party | 4 | paired | -0.12528 | -0.08618 |
| 2 | cost_aware | 4 | paired | -0.12528 | -0.08618 |
| 2 | diversity_selection | 4 | paired | -0.13175 | -0.04202 |
| 2 | dynamic_selection | 4 | paired | -0.11106 | -0.03873 |
| 2 | equal_weights | 4 | paired | -0.13175 | -0.04202 |
| 2 | exhaustive_selection | 4 | paired | -0.12528 | -0.08618 |
| 2 | forward_selection | 4 | paired | -0.12528 | -0.08618 |
| 2 | learned_weights | 4 | paired | -0.12233 | -0.03330 |
| 2 | stacking | 4 | paired | +0.01564 | -0.01192 |
| 2 | threshold | 4 | paired | -0.13175 | -0.04202 |
| 2 | top_k | 4 | paired | -0.12528 | -0.08618 |
| 3 | – | 4 | paired | -0.12528 | -0.08618 |
| 5 | – | 9 | paired | -0.12921 | -0.01947 |
| 6 | backward_elimination | 9 | paired | -0.12921 | -0.01947 |
| 6 | best_party | 9 | paired | -0.12921 | -0.01947 |
| 6 | cost_aware | 9 | paired | -0.12921 | -0.01947 |
| 6 | diversity_selection | 9 | paired | -0.12921 | -0.01947 |
| 6 | dynamic_selection | 9 | paired | -0.12630 | -0.01509 |
| 6 | equal_weights | 9 | paired | -0.16477 | -0.02862 |
| 6 | exhaustive_selection | 9 | paired | -0.12921 | -0.01947 |
| 6 | forward_selection | 9 | paired | -0.12921 | -0.01947 |
| 6 | learned_weights | 9 | paired | -0.13118 | -0.01888 |
| 6 | stacking | 9 | paired | -0.00549 | +0.00216 |
| 6 | threshold | 9 | paired | -0.12921 | -0.01947 |
| 6 | top_k | 9 | paired | -0.12921 | -0.01947 |
| 7 | – | 8 | paired | -0.05168 | -0.01917 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10206 | -0.04161 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10206 | -0.04161 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10421 | -0.02689 |
| linear_svm | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10206 | -0.04161 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10206 | -0.04161 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10515 | -0.02114 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00943 | -0.00457 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14136 | -0.03322 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10421 | -0.02689 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10206 | -0.04161 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10188 | -0.02329 |
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10206 | -0.04161 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10206 | -0.04161 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 83.6244 | – | backward_elimination 0.1777, best_party 0.1491, cost_aware 0.1475, diversity_selection 0.1553, dynamic_selection 0.3229, equal_weights 0.2981, exhaustive_selection 0.1575, forward_selection 0.1570, learned_weights 0.3290, stacking 0.3129, threshold 0.1491, top_k 0.1775 | – | – |
| 2 | – | – | 119.7083 | – | backward_elimination 0.1781, best_party 0.1502, cost_aware 0.1518, diversity_selection 0.3338, dynamic_selection 0.3734, equal_weights 0.3565, exhaustive_selection 0.1697, forward_selection 0.1710, learned_weights 0.3887, stacking 0.3558, threshold 0.3335, top_k 0.1708 | – | – |
| 3 | – | – | 0.0743 | 0.3271 | – | – | – |
| 4 | – | – | 175.8044 | 0.4090 | – | – | – |
| 5 | – | – | 0.0756 | 0.3060 | – | – | – |
| 6 | – | – | 116.3259 | – | backward_elimination 0.1685, best_party 0.1807, cost_aware 0.1716, diversity_selection 0.1764, dynamic_selection 0.3517, equal_weights 0.3471, exhaustive_selection 0.1702, forward_selection 0.1715, learned_weights 0.3499, stacking 0.3552, threshold 0.1772, top_k 0.1881 | – | – |
| 7 | – | – | 0.0667 | 0.2767 | – | – | – |
| 8 | – | – | 153.9249 | 0.3266 | – | – | – |
| 9 | – | – | 182.4131 | 0.3082 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

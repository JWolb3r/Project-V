# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47916 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48157 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48157 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48157 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48157 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48157 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50755 | 0.91835 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48157 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48199 | 0.91935 |
| 2 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48199 | 0.91935 |
| 2 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48199 | 0.91935 |
| 2 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48199 | 0.91935 |
| 2 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48199 | 0.91935 |
| 2 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48199 | 0.91935 |
| 2 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50698 | 0.91857 |
| 2 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48199 | 0.91935 |
| 3 | home-credit-default-risk | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 5 | home-credit-default-risk | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48199 | 0.91935 |
| 6 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48153 | 0.91914 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48153 | 0.91914 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48153 | 0.91914 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48153 | 0.91914 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48153 | 0.91914 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50610 | 0.91828 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48153 | 0.91914 |
| 8 | home-credit-default-risk | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.01011 | -0.00018 |
| 1 | best_party | 4 | paired | -0.00769 | -0.00013 |
| 1 | cost_aware | 4 | paired | -0.00769 | -0.00013 |
| 1 | diversity_selection | 4 | paired | -0.00769 | -0.00013 |
| 1 | dynamic_selection | 4 | paired | -0.01030 | -0.00015 |
| 1 | equal_weights | 4 | paired | -0.01030 | -0.00015 |
| 1 | exhaustive_selection | 4 | paired | -0.00769 | -0.00013 |
| 1 | forward_selection | 4 | paired | -0.00769 | -0.00013 |
| 1 | learned_weights | 4 | paired | -0.01009 | -0.00013 |
| 1 | stacking | 4 | paired | +0.01829 | -0.00107 |
| 1 | threshold | 4 | paired | -0.01030 | -0.00015 |
| 1 | top_k | 4 | paired | -0.00769 | -0.00013 |
| 2 | backward_elimination | 6 | paired | -0.00520 | +0.00031 |
| 2 | best_party | 6 | paired | -0.00520 | +0.00031 |
| 2 | cost_aware | 6 | paired | -0.00520 | +0.00031 |
| 2 | diversity_selection | 6 | paired | -0.00520 | +0.00031 |
| 2 | dynamic_selection | 6 | paired | -0.00822 | +0.00023 |
| 2 | equal_weights | 6 | paired | -0.00822 | +0.00023 |
| 2 | exhaustive_selection | 6 | paired | -0.00520 | +0.00031 |
| 2 | forward_selection | 6 | paired | -0.00520 | +0.00031 |
| 2 | learned_weights | 6 | paired | -0.00801 | +0.00024 |
| 2 | stacking | 6 | paired | +0.01980 | -0.00047 |
| 2 | threshold | 6 | paired | -0.00822 | +0.00023 |
| 2 | top_k | 6 | paired | -0.00520 | +0.00031 |
| 3 | – | 4 | paired | -0.01030 | -0.00015 |
| 5 | – | 6 | paired | -0.00520 | +0.00031 |
| 7 | backward_elimination | 9 | paired | -0.01130 | -0.00023 |
| 7 | best_party | 9 | paired | -0.00873 | -0.00036 |
| 7 | cost_aware | 9 | paired | -0.00873 | -0.00036 |
| 7 | diversity_selection | 9 | paired | -0.00873 | -0.00036 |
| 7 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 7 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 7 | exhaustive_selection | 9 | paired | -0.00873 | -0.00036 |
| 7 | forward_selection | 9 | paired | -0.00873 | -0.00036 |
| 7 | learned_weights | 9 | paired | -0.01130 | -0.00024 |
| 7 | stacking | 9 | paired | +0.01584 | -0.00122 |
| 7 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 7 | top_k | 9 | paired | -0.00873 | -0.00036 |
| 8 | – | 9 | paired | -0.01130 | -0.00023 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00893 | -0.00002 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00721 | -0.00006 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00887 | -0.00003 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00721 | -0.00006 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00721 | -0.00006 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00721 | -0.00006 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00980 | -0.00004 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01797 | -0.00092 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00721 | -0.00006 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00721 | -0.00006 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.6266 | – | backward_elimination 0.0716, best_party 0.1886, cost_aware 0.1836, diversity_selection 0.1822, dynamic_selection 0.3028, equal_weights 0.3264, exhaustive_selection 0.1784, forward_selection 0.1750, learned_weights 0.3047, stacking 0.3037, threshold 0.3065, top_k 0.1753 | – | – |
| 2 | – | – | 17.9470 | – | backward_elimination 0.0727, best_party 0.0634, cost_aware 0.0602, diversity_selection 0.0628, dynamic_selection 0.3164, equal_weights 0.3042, exhaustive_selection 0.0621, forward_selection 0.0633, learned_weights 0.3064, stacking 0.2995, threshold 0.3303, top_k 0.0619 | – | – |
| 3 | – | – | 0.0255 | 0.1643 | – | – | – |
| 4 | – | – | 66.1195 | 0.2884 | – | – | – |
| 5 | – | – | 0.0257 | 0.1496 | – | – | – |
| 6 | – | – | 75.9798 | 0.3382 | – | – | – |
| 7 | – | – | 16.3807 | – | backward_elimination 0.0916, best_party 0.1726, cost_aware 0.1652, diversity_selection 0.1706, dynamic_selection 0.3067, equal_weights 0.3032, exhaustive_selection 0.1694, forward_selection 0.1731, learned_weights 0.3034, stacking 0.3004, threshold 0.3098, top_k 0.1693 | – | – |
| 8 | – | – | 0.0285 | 0.1757 | – | – | – |
| 9 | – | – | 77.2564 | 0.3681 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

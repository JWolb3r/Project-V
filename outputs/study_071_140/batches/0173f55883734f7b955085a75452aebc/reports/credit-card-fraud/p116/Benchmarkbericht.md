# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81232 | 0.99926 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81232 | 0.99926 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81232 | 0.99926 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81232 | 0.99926 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57377 | 0.99879 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60685 | 0.99884 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81232 | 0.99926 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81232 | 0.99926 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81801 | 0.99930 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81801 | 0.99930 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80537 | 0.99926 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81232 | 0.99926 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69975 | 0.99900 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79342 | 0.99909 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79342 | 0.99909 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79342 | 0.99909 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52565 | 0.99872 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79342 | 0.99909 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79342 | 0.99909 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77864 | 0.99919 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83317 | 0.99933 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77164 | 0.99917 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79342 | 0.99909 |
| 4 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 5 | credit-card-fraud | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64101 | 0.99884 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80537 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77618 | 0.99903 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80537 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80537 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53815 | 0.99874 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68453 | 0.99898 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80537 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80537 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76450 | 0.99916 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71851 | 0.99905 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77618 | 0.99903 |
| 7 | credit-card-fraud | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79342 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |
| 9 | credit-card-fraud | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81232 | 0.99926 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.06255 | -0.00021 |
| 2 | best_party | 8 | paired | -0.06255 | -0.00021 |
| 2 | cost_aware | 8 | paired | -0.06255 | -0.00021 |
| 2 | diversity_selection | 8 | paired | -0.06255 | -0.00021 |
| 2 | dynamic_selection | 8 | paired | -0.30110 | -0.00068 |
| 2 | equal_weights | 8 | paired | -0.26802 | -0.00063 |
| 2 | exhaustive_selection | 8 | paired | -0.06255 | -0.00021 |
| 2 | forward_selection | 8 | paired | -0.06255 | -0.00021 |
| 2 | learned_weights | 8 | paired | -0.05686 | -0.00018 |
| 2 | stacking | 8 | paired | -0.05686 | -0.00018 |
| 2 | threshold | 8 | paired | -0.06950 | -0.00021 |
| 2 | top_k | 8 | paired | -0.06255 | -0.00021 |
| 3 | backward_elimination | 4 | paired | -0.17512 | -0.00047 |
| 3 | best_party | 4 | paired | -0.08145 | -0.00039 |
| 3 | cost_aware | 4 | paired | -0.08145 | -0.00039 |
| 3 | diversity_selection | 4 | paired | -0.08145 | -0.00039 |
| 3 | dynamic_selection | 4 | paired | -0.37520 | -0.00079 |
| 3 | equal_weights | 4 | paired | -0.34921 | -0.00075 |
| 3 | exhaustive_selection | 4 | paired | -0.08145 | -0.00039 |
| 3 | forward_selection | 4 | paired | -0.08145 | -0.00039 |
| 3 | learned_weights | 4 | paired | -0.09622 | -0.00028 |
| 3 | stacking | 4 | paired | -0.04170 | -0.00014 |
| 3 | threshold | 4 | paired | -0.10323 | -0.00030 |
| 3 | top_k | 4 | paired | -0.08145 | -0.00039 |
| 5 | – | 1 | paired | -0.23385 | -0.00063 |
| 6 | backward_elimination | 1 | paired | -0.06950 | -0.00021 |
| 6 | best_party | 1 | paired | -0.09869 | -0.00044 |
| 6 | cost_aware | 1 | paired | -0.06950 | -0.00021 |
| 6 | diversity_selection | 1 | paired | -0.06950 | -0.00021 |
| 6 | dynamic_selection | 1 | paired | -0.33672 | -0.00074 |
| 6 | equal_weights | 1 | paired | -0.19034 | -0.00049 |
| 6 | exhaustive_selection | 1 | paired | -0.06950 | -0.00021 |
| 6 | forward_selection | 1 | paired | -0.06950 | -0.00021 |
| 6 | learned_weights | 1 | paired | -0.11037 | -0.00032 |
| 6 | stacking | 1 | paired | -0.06596 | -0.00021 |
| 6 | threshold | 1 | paired | -0.15636 | -0.00042 |
| 6 | top_k | 1 | paired | -0.09869 | -0.00044 |
| 7 | – | 4 | paired | -0.08145 | -0.00039 |
| 9 | – | 8 | paired | -0.06255 | -0.00021 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26919 | -0.00063 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08782 | -0.00026 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07117 | -0.00027 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05484 | -0.00018 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07117 | -0.00027 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10239 | -0.00030 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.33767 | -0.00074 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12595 | -0.00041 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08090 | -0.00035 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08090 | -0.00035 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07117 | -0.00027 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10969 | -0.00031 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07117 | -0.00027 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2536 | 0.0891 | – | – | – |
| 2 | – | – | 3.0888 | – | backward_elimination 0.0353, best_party 0.0298, cost_aware 0.0297, diversity_selection 0.0291, dynamic_selection 0.1538, equal_weights 0.1417, exhaustive_selection 0.0292, forward_selection 0.0296, learned_weights 0.1609, stacking 0.1593, threshold 0.0600, top_k 0.0313 | – | – |
| 3 | – | – | 3.2436 | – | backward_elimination 0.0333, best_party 0.0341, cost_aware 0.0318, diversity_selection 0.0295, dynamic_selection 0.1583, equal_weights 0.1534, exhaustive_selection 0.0328, forward_selection 0.0313, learned_weights 0.1552, stacking 0.1576, threshold 0.0914, top_k 0.0326 | – | – |
| 4 | – | – | 1.2305 | 0.0910 | – | – | – |
| 5 | – | – | 0.0116 | 0.0802 | – | – | – |
| 6 | – | – | 3.2168 | – | backward_elimination 0.0608, best_party 0.0325, cost_aware 0.0593, diversity_selection 0.0605, dynamic_selection 0.1559, equal_weights 0.1423, exhaustive_selection 0.0593, forward_selection 0.0611, learned_weights 0.1462, stacking 0.1395, threshold 0.0595, top_k 0.0285 | – | – |
| 7 | – | – | 0.0109 | 0.0771 | – | – | – |
| 8 | – | – | 1.1894 | 0.0877 | – | – | – |
| 9 | – | – | 0.0115 | 0.0724 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

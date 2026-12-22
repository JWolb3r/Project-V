# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.55032 | 0.99875 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68254 | 0.99896 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83019 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82125 | 0.99930 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58568 | 0.99865 |
| 3 | credit-card-fraud | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68340 | 0.99891 |
| 4 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 5 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82185 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82185 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82185 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82185 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69330 | 0.99900 |
| 5 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.73977 | 0.99909 |
| 5 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82185 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82185 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80537 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82415 | 0.99932 |
| 5 | credit-card-fraud | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79226 | 0.99923 |
| 5 | credit-card-fraud | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82185 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 7 | credit-card-fraud | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79665 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79665 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79665 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79665 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79665 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.55032 | 0.99875 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.62615 | 0.99886 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79665 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79665 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80612 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83604 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78683 | 0.99919 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79665 | 0.99909 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.03875 | -0.00012 |
| 1 | best_party | 4 | paired | -0.03875 | -0.00012 |
| 1 | cost_aware | 4 | paired | -0.03875 | -0.00012 |
| 1 | diversity_selection | 4 | paired | -0.03875 | -0.00012 |
| 1 | dynamic_selection | 4 | paired | -0.32455 | -0.00072 |
| 1 | equal_weights | 4 | paired | -0.19233 | -0.00051 |
| 1 | exhaustive_selection | 4 | paired | -0.03875 | -0.00012 |
| 1 | forward_selection | 4 | paired | -0.03875 | -0.00012 |
| 1 | learned_weights | 4 | paired | -0.04468 | -0.00014 |
| 1 | stacking | 4 | paired | -0.05362 | -0.00018 |
| 1 | threshold | 4 | paired | -0.03875 | -0.00012 |
| 1 | top_k | 4 | paired | -0.03875 | -0.00012 |
| 2 | – | 9 | paired | -0.28918 | -0.00083 |
| 3 | – | 4 | paired | -0.19147 | -0.00056 |
| 5 | backward_elimination | 9 | paired | -0.05302 | -0.00021 |
| 5 | best_party | 9 | paired | -0.05302 | -0.00021 |
| 5 | cost_aware | 9 | paired | -0.05302 | -0.00021 |
| 5 | diversity_selection | 9 | paired | -0.05302 | -0.00021 |
| 5 | dynamic_selection | 9 | paired | -0.18157 | -0.00047 |
| 5 | equal_weights | 9 | paired | -0.13510 | -0.00039 |
| 5 | exhaustive_selection | 9 | paired | -0.05302 | -0.00021 |
| 5 | forward_selection | 9 | paired | -0.05302 | -0.00021 |
| 5 | learned_weights | 9 | paired | -0.06950 | -0.00021 |
| 5 | stacking | 9 | paired | -0.05072 | -0.00016 |
| 5 | threshold | 9 | paired | -0.08261 | -0.00025 |
| 5 | top_k | 9 | paired | -0.05302 | -0.00021 |
| 7 | – | 6 | paired | -0.07822 | -0.00039 |
| 8 | backward_elimination | 6 | paired | -0.07822 | -0.00039 |
| 8 | best_party | 6 | paired | -0.07822 | -0.00039 |
| 8 | cost_aware | 6 | paired | -0.07822 | -0.00039 |
| 8 | diversity_selection | 6 | paired | -0.07822 | -0.00039 |
| 8 | dynamic_selection | 6 | paired | -0.32455 | -0.00072 |
| 8 | equal_weights | 6 | paired | -0.24872 | -0.00061 |
| 8 | exhaustive_selection | 6 | paired | -0.07822 | -0.00039 |
| 8 | forward_selection | 6 | paired | -0.07822 | -0.00039 |
| 8 | learned_weights | 6 | paired | -0.06875 | -0.00023 |
| 8 | stacking | 6 | paired | -0.03883 | -0.00014 |
| 8 | threshold | 6 | paired | -0.08803 | -0.00028 |
| 8 | top_k | 6 | paired | -0.07822 | -0.00039 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04772 | -0.00016 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05666 | -0.00024 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.19205 | -0.00050 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.18629 | -0.00059 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05666 | -0.00024 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06980 | -0.00022 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05666 | -0.00024 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.27689 | -0.00064 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05666 | -0.00024 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05666 | -0.00024 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06098 | -0.00019 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05666 | -0.00024 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05666 | -0.00024 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.0141 | – | backward_elimination 0.0345, best_party 0.0368, cost_aware 0.0346, diversity_selection 0.0329, dynamic_selection 0.1753, equal_weights 0.1596, exhaustive_selection 0.0314, forward_selection 0.0316, learned_weights 0.1553, stacking 0.1408, threshold 0.0314, top_k 0.0312 | – | – |
| 2 | – | – | 0.0141 | 0.0896 | – | – | – |
| 3 | – | – | 0.0130 | 0.0899 | – | – | – |
| 4 | – | – | 1.2131 | 0.1109 | – | – | – |
| 5 | – | – | 3.1000 | – | backward_elimination 0.0352, best_party 0.0369, cost_aware 0.0316, diversity_selection 0.0325, dynamic_selection 0.1638, equal_weights 0.1475, exhaustive_selection 0.0341, forward_selection 0.0303, learned_weights 0.1534, stacking 0.1512, threshold 0.0603, top_k 0.0310 | – | – |
| 6 | – | – | 1.2188 | 0.0872 | – | – | – |
| 7 | – | – | 0.0145 | 0.0991 | – | – | – |
| 8 | – | – | 3.1122 | – | backward_elimination 0.0343, best_party 0.0320, cost_aware 0.0327, diversity_selection 0.0331, dynamic_selection 0.1707, equal_weights 0.1569, exhaustive_selection 0.0318, forward_selection 0.0312, learned_weights 0.1491, stacking 0.1516, threshold 0.0697, top_k 0.0342 | – | – |
| 9 | – | – | 1.2291 | 0.0907 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

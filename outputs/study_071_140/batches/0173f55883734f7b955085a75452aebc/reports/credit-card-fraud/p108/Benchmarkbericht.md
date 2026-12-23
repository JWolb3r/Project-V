# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 2 | credit-card-fraud | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82726 | 0.99932 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82726 | 0.99932 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82726 | 0.99932 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80537 | 0.99926 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81801 | 0.99930 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84195 | 0.99937 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84195 | 0.99937 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69975 | 0.99900 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.73977 | 0.99909 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83317 | 0.99933 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78952 | 0.99921 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 5 | credit-card-fraud | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78658 | 0.99903 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78658 | 0.99903 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78658 | 0.99903 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78658 | 0.99903 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78658 | 0.99903 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.75721 | 0.99914 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77864 | 0.99919 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78658 | 0.99903 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78658 | 0.99903 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81175 | 0.99928 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83317 | 0.99933 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78552 | 0.99921 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78658 | 0.99903 |
| 7 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 8 | credit-card-fraud | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64745 | 0.99891 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.04761 | -0.00016 |
| 3 | backward_elimination | 1 | paired | -0.03875 | -0.00012 |
| 3 | best_party | 1 | paired | -0.04761 | -0.00016 |
| 3 | cost_aware | 1 | paired | -0.04761 | -0.00016 |
| 3 | diversity_selection | 1 | paired | -0.03875 | -0.00012 |
| 3 | dynamic_selection | 1 | paired | -0.06950 | -0.00021 |
| 3 | equal_weights | 1 | paired | -0.05686 | -0.00018 |
| 3 | exhaustive_selection | 1 | paired | -0.03875 | -0.00012 |
| 3 | forward_selection | 1 | paired | -0.03875 | -0.00012 |
| 3 | learned_weights | 1 | paired | -0.03292 | -0.00011 |
| 3 | stacking | 1 | paired | -0.03292 | -0.00011 |
| 3 | threshold | 1 | paired | -0.03875 | -0.00012 |
| 3 | top_k | 1 | paired | -0.03875 | -0.00012 |
| 4 | backward_elimination | 9 | paired | -0.03875 | -0.00012 |
| 4 | best_party | 9 | paired | -0.03875 | -0.00012 |
| 4 | cost_aware | 9 | paired | -0.03875 | -0.00012 |
| 4 | diversity_selection | 9 | paired | -0.03875 | -0.00012 |
| 4 | dynamic_selection | 9 | paired | -0.17512 | -0.00047 |
| 4 | equal_weights | 9 | paired | -0.13510 | -0.00039 |
| 4 | exhaustive_selection | 9 | paired | -0.03875 | -0.00012 |
| 4 | forward_selection | 9 | paired | -0.03875 | -0.00012 |
| 4 | learned_weights | 9 | paired | -0.03875 | -0.00012 |
| 4 | stacking | 9 | paired | -0.04170 | -0.00014 |
| 4 | threshold | 9 | paired | -0.08535 | -0.00026 |
| 4 | top_k | 9 | paired | -0.03875 | -0.00012 |
| 5 | – | 7 | paired | -0.08829 | -0.00044 |
| 6 | backward_elimination | 7 | paired | -0.08829 | -0.00044 |
| 6 | best_party | 7 | paired | -0.08829 | -0.00044 |
| 6 | cost_aware | 7 | paired | -0.08829 | -0.00044 |
| 6 | diversity_selection | 7 | paired | -0.08829 | -0.00044 |
| 6 | dynamic_selection | 7 | paired | -0.11766 | -0.00033 |
| 6 | equal_weights | 7 | paired | -0.09622 | -0.00028 |
| 6 | exhaustive_selection | 7 | paired | -0.08829 | -0.00044 |
| 6 | forward_selection | 7 | paired | -0.08829 | -0.00044 |
| 6 | learned_weights | 7 | paired | -0.06312 | -0.00019 |
| 6 | stacking | 7 | paired | -0.04170 | -0.00014 |
| 6 | threshold | 7 | paired | -0.08935 | -0.00026 |
| 6 | top_k | 7 | paired | -0.08829 | -0.00044 |
| 8 | – | 9 | paired | -0.22741 | -0.00056 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.12110 | -0.00039 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09606 | -0.00028 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04493 | -0.00014 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05526 | -0.00023 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05526 | -0.00023 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05526 | -0.00023 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05526 | -0.00023 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05526 | -0.00023 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07115 | -0.00022 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03877 | -0.00013 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.12076 | -0.00034 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05821 | -0.00024 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05821 | -0.00024 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3393 | 0.0914 | – | – | – |
| 2 | – | – | 0.0126 | 0.0897 | – | – | – |
| 3 | – | – | 2.1448 | – | backward_elimination 0.0670, best_party 0.0344, cost_aware 0.0355, diversity_selection 0.0659, dynamic_selection 0.1079, equal_weights 0.0959, exhaustive_selection 0.0647, forward_selection 0.0623, learned_weights 0.0934, stacking 0.1040, threshold 0.1031, top_k 0.0797 | – | – |
| 4 | – | – | 2.1541 | – | backward_elimination 0.0373, best_party 0.0382, cost_aware 0.0340, diversity_selection 0.0346, dynamic_selection 0.1170, equal_weights 0.0997, exhaustive_selection 0.0337, forward_selection 0.0359, learned_weights 0.0947, stacking 0.0960, threshold 0.0639, top_k 0.0332 | – | – |
| 5 | – | – | 0.0133 | 0.0940 | – | – | – |
| 6 | – | – | 2.1337 | – | backward_elimination 0.0355, best_party 0.0316, cost_aware 0.0341, diversity_selection 0.0340, dynamic_selection 0.1099, equal_weights 0.0962, exhaustive_selection 0.0365, forward_selection 0.0354, learned_weights 0.1107, stacking 0.0997, threshold 0.0874, top_k 0.0384 | – | – |
| 7 | – | – | 1.3405 | 0.0940 | – | – | – |
| 8 | – | – | 0.0125 | 0.0838 | – | – | – |
| 9 | – | – | 1.3362 | 0.0978 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52565 | 0.99872 |
| 2 | credit-card-fraud | linear_svm | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80955 | 0.99925 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78219 | 0.99900 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78219 | 0.99900 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78219 | 0.99900 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78219 | 0.99900 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52565 | 0.99872 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61736 | 0.99886 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78219 | 0.99900 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78219 | 0.99900 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78282 | 0.99919 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82125 | 0.99930 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80256 | 0.99925 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78219 | 0.99900 |
| 4 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79899 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79899 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79899 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79899 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57377 | 0.99879 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61599 | 0.99884 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79899 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79899 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78777 | 0.99907 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82726 | 0.99932 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79899 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79899 | 0.99910 |
| 6 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 7 | credit-card-fraud | linear_svm | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79899 | 0.99910 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80955 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80955 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80955 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80955 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58507 | 0.99881 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66640 | 0.99895 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80955 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80955 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78552 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83019 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.74220 | 0.99910 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80955 | 0.99925 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.34921 | -0.00075 |
| 2 | – | 6 | paired | -0.06532 | -0.00023 |
| 3 | backward_elimination | 9 | paired | -0.09268 | -0.00047 |
| 3 | best_party | 9 | paired | -0.09268 | -0.00047 |
| 3 | cost_aware | 9 | paired | -0.09268 | -0.00047 |
| 3 | diversity_selection | 9 | paired | -0.09268 | -0.00047 |
| 3 | dynamic_selection | 9 | paired | -0.34921 | -0.00075 |
| 3 | equal_weights | 9 | paired | -0.25751 | -0.00061 |
| 3 | exhaustive_selection | 9 | paired | -0.09268 | -0.00047 |
| 3 | forward_selection | 9 | paired | -0.09268 | -0.00047 |
| 3 | learned_weights | 9 | paired | -0.09205 | -0.00028 |
| 3 | stacking | 9 | paired | -0.05362 | -0.00018 |
| 3 | threshold | 9 | paired | -0.07230 | -0.00023 |
| 3 | top_k | 9 | paired | -0.09268 | -0.00047 |
| 5 | backward_elimination | 4 | paired | -0.07588 | -0.00037 |
| 5 | best_party | 4 | paired | -0.07588 | -0.00037 |
| 5 | cost_aware | 4 | paired | -0.07588 | -0.00037 |
| 5 | diversity_selection | 4 | paired | -0.07588 | -0.00037 |
| 5 | dynamic_selection | 4 | paired | -0.30110 | -0.00068 |
| 5 | equal_weights | 4 | paired | -0.25888 | -0.00063 |
| 5 | exhaustive_selection | 4 | paired | -0.07588 | -0.00037 |
| 5 | forward_selection | 4 | paired | -0.07588 | -0.00037 |
| 5 | learned_weights | 4 | paired | -0.08710 | -0.00040 |
| 5 | stacking | 4 | paired | -0.04761 | -0.00016 |
| 5 | threshold | 4 | paired | -0.07588 | -0.00037 |
| 5 | top_k | 4 | paired | -0.07588 | -0.00037 |
| 7 | – | 4 | paired | -0.07588 | -0.00037 |
| 8 | backward_elimination | 6 | paired | -0.06532 | -0.00023 |
| 8 | best_party | 6 | paired | -0.06532 | -0.00023 |
| 8 | cost_aware | 6 | paired | -0.06532 | -0.00023 |
| 8 | diversity_selection | 6 | paired | -0.06532 | -0.00023 |
| 8 | dynamic_selection | 6 | paired | -0.28980 | -0.00067 |
| 8 | equal_weights | 6 | paired | -0.20847 | -0.00053 |
| 8 | exhaustive_selection | 6 | paired | -0.06532 | -0.00023 |
| 8 | forward_selection | 6 | paired | -0.06532 | -0.00023 |
| 8 | learned_weights | 6 | paired | -0.08935 | -0.00026 |
| 8 | stacking | 6 | paired | -0.04468 | -0.00014 |
| 8 | threshold | 6 | paired | -0.13267 | -0.00037 |
| 8 | top_k | 6 | paired | -0.06532 | -0.00023 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24162 | -0.00059 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07796 | -0.00036 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07796 | -0.00036 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09362 | -0.00032 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07796 | -0.00036 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07796 | -0.00036 |
| linear_svm | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16347 | -0.00045 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.31337 | -0.00070 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08950 | -0.00032 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07796 | -0.00036 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04863 | -0.00016 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07796 | -0.00036 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07796 | -0.00036 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0113 | 0.0772 | – | – | – |
| 2 | – | – | 0.0130 | 0.0768 | – | – | – |
| 3 | – | – | 3.1886 | – | backward_elimination 0.0329, best_party 0.0305, cost_aware 0.0302, diversity_selection 0.0304, dynamic_selection 0.1606, equal_weights 0.1401, exhaustive_selection 0.0301, forward_selection 0.0299, learned_weights 0.1336, stacking 0.1421, threshold 0.0568, top_k 0.0313 | – | – |
| 4 | – | – | 1.3138 | 0.1034 | – | – | – |
| 5 | – | – | 3.1650 | – | backward_elimination 0.0320, best_party 0.0327, cost_aware 0.0342, diversity_selection 0.0330, dynamic_selection 0.1656, equal_weights 0.1530, exhaustive_selection 0.0323, forward_selection 0.0345, learned_weights 0.1637, stacking 0.1520, threshold 0.0317, top_k 0.0380 | – | – |
| 6 | – | – | 1.2131 | 0.0895 | – | – | – |
| 7 | – | – | 0.0118 | 0.0795 | – | – | – |
| 8 | – | – | 3.1616 | – | backward_elimination 0.0350, best_party 0.0369, cost_aware 0.0321, diversity_selection 0.0371, dynamic_selection 0.2156, equal_weights 0.1746, exhaustive_selection 0.0321, forward_selection 0.0313, learned_weights 0.1490, stacking 0.1398, threshold 0.0587, top_k 0.0311 | – | – |
| 9 | – | – | 1.2174 | 0.0922 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

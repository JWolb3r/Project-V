# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80955 | 0.99925 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80955 | 0.99925 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80955 | 0.99925 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80955 | 0.99925 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58507 | 0.99881 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.66640 | 0.99895 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80955 | 0.99925 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80955 | 0.99925 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78552 | 0.99921 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83019 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.74220 | 0.99910 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80955 | 0.99925 |
| 2 | credit-card-fraud | linear_svm | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80955 | 0.99925 |
| 3 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 4 | credit-card-fraud | linear_svm | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.52565 | 0.99872 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79899 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79899 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79899 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79899 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.57377 | 0.99879 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61599 | 0.99884 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79899 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79899 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78777 | 0.99907 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82726 | 0.99932 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79899 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79899 | 0.99910 |
| 6 | credit-card-fraud | linear_svm | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79899 | 0.99910 |
| 7 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78219 | 0.99900 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78219 | 0.99900 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78219 | 0.99900 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78219 | 0.99900 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.52565 | 0.99872 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61736 | 0.99886 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78219 | 0.99900 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78219 | 0.99900 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78282 | 0.99919 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82125 | 0.99930 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80256 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78219 | 0.99900 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.06532 | -0.00023 |
| 1 | best_party | 7 | paired | -0.06532 | -0.00023 |
| 1 | cost_aware | 7 | paired | -0.06532 | -0.00023 |
| 1 | diversity_selection | 7 | paired | -0.06532 | -0.00023 |
| 1 | dynamic_selection | 7 | paired | -0.28980 | -0.00067 |
| 1 | equal_weights | 7 | paired | -0.20847 | -0.00053 |
| 1 | exhaustive_selection | 7 | paired | -0.06532 | -0.00023 |
| 1 | forward_selection | 7 | paired | -0.06532 | -0.00023 |
| 1 | learned_weights | 7 | paired | -0.08935 | -0.00026 |
| 1 | stacking | 7 | paired | -0.04468 | -0.00014 |
| 1 | threshold | 7 | paired | -0.13267 | -0.00037 |
| 1 | top_k | 7 | paired | -0.06532 | -0.00023 |
| 2 | – | 7 | paired | -0.06532 | -0.00023 |
| 4 | – | 9 | paired | -0.34921 | -0.00075 |
| 5 | backward_elimination | 3 | paired | -0.07588 | -0.00037 |
| 5 | best_party | 3 | paired | -0.07588 | -0.00037 |
| 5 | cost_aware | 3 | paired | -0.07588 | -0.00037 |
| 5 | diversity_selection | 3 | paired | -0.07588 | -0.00037 |
| 5 | dynamic_selection | 3 | paired | -0.30110 | -0.00068 |
| 5 | equal_weights | 3 | paired | -0.25888 | -0.00063 |
| 5 | exhaustive_selection | 3 | paired | -0.07588 | -0.00037 |
| 5 | forward_selection | 3 | paired | -0.07588 | -0.00037 |
| 5 | learned_weights | 3 | paired | -0.08710 | -0.00040 |
| 5 | stacking | 3 | paired | -0.04761 | -0.00016 |
| 5 | threshold | 3 | paired | -0.07588 | -0.00037 |
| 5 | top_k | 3 | paired | -0.07588 | -0.00037 |
| 6 | – | 3 | paired | -0.07588 | -0.00037 |
| 8 | backward_elimination | 9 | paired | -0.09268 | -0.00047 |
| 8 | best_party | 9 | paired | -0.09268 | -0.00047 |
| 8 | cost_aware | 9 | paired | -0.09268 | -0.00047 |
| 8 | diversity_selection | 9 | paired | -0.09268 | -0.00047 |
| 8 | dynamic_selection | 9 | paired | -0.34921 | -0.00075 |
| 8 | equal_weights | 9 | paired | -0.25751 | -0.00061 |
| 8 | exhaustive_selection | 9 | paired | -0.09268 | -0.00047 |
| 8 | forward_selection | 9 | paired | -0.09268 | -0.00047 |
| 8 | learned_weights | 9 | paired | -0.09205 | -0.00028 |
| 8 | stacking | 9 | paired | -0.05362 | -0.00018 |
| 8 | threshold | 9 | paired | -0.07230 | -0.00023 |
| 8 | top_k | 9 | paired | -0.09268 | -0.00047 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09362 | -0.00032 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07796 | -0.00036 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08950 | -0.00032 |
| linear_svm | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16347 | -0.00045 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07796 | -0.00036 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07796 | -0.00036 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07796 | -0.00036 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07796 | -0.00036 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07796 | -0.00036 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07796 | -0.00036 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04863 | -0.00016 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.24162 | -0.00059 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.31337 | -0.00070 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.3723 | – | backward_elimination 0.0308, best_party 0.0302, cost_aware 0.0300, diversity_selection 0.0302, dynamic_selection 0.1528, equal_weights 0.1409, exhaustive_selection 0.0286, forward_selection 0.0319, learned_weights 0.1459, stacking 0.1437, threshold 0.0595, top_k 0.0312 | – | – |
| 2 | – | – | 0.0126 | 0.0764 | – | – | – |
| 3 | – | – | 1.3676 | 0.0968 | – | – | – |
| 4 | – | – | 0.0124 | 0.0768 | – | – | – |
| 5 | – | – | 3.3142 | – | backward_elimination 0.0398, best_party 0.0327, cost_aware 0.0330, diversity_selection 0.0356, dynamic_selection 0.1691, equal_weights 0.1516, exhaustive_selection 0.0308, forward_selection 0.0315, learned_weights 0.1466, stacking 0.1490, threshold 0.0313, top_k 0.0336 | – | – |
| 6 | – | – | 0.0121 | 0.0767 | – | – | – |
| 7 | – | – | 1.2702 | 0.0873 | – | – | – |
| 8 | – | – | 3.3179 | – | backward_elimination 0.0382, best_party 0.0352, cost_aware 0.0311, diversity_selection 0.0305, dynamic_selection 0.1473, equal_weights 0.1403, exhaustive_selection 0.0308, forward_selection 0.0310, learned_weights 0.1504, stacking 0.1429, threshold 0.0561, top_k 0.0312 | – | – |
| 9 | – | – | 1.3297 | 0.0954 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

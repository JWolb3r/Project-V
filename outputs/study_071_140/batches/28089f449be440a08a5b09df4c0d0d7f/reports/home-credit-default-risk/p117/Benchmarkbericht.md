# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47976 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47976 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47976 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47976 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47976 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49692 | 0.91836 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47976 | 0.91924 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47896 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47896 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47896 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47896 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47896 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49898 | 0.91880 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47896 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 5 | home-credit-default-risk | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47938 | 0.91930 |
| 6 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47915 | 0.91921 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47915 | 0.91921 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47915 | 0.91921 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47915 | 0.91921 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47915 | 0.91921 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47896 | 0.91922 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49656 | 0.91839 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47915 | 0.91921 |
| 8 | home-credit-default-risk | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47917 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.01030 | -0.00015 |
| 1 | best_party | 4 | paired | -0.00950 | -0.00018 |
| 1 | cost_aware | 4 | paired | -0.00950 | -0.00018 |
| 1 | diversity_selection | 4 | paired | -0.00950 | -0.00018 |
| 1 | dynamic_selection | 4 | paired | -0.01030 | -0.00015 |
| 1 | equal_weights | 4 | paired | -0.01030 | -0.00015 |
| 1 | exhaustive_selection | 4 | paired | -0.00950 | -0.00018 |
| 1 | forward_selection | 4 | paired | -0.00950 | -0.00018 |
| 1 | learned_weights | 4 | paired | -0.01030 | -0.00015 |
| 1 | stacking | 4 | paired | +0.00765 | -0.00106 |
| 1 | threshold | 4 | paired | -0.01030 | -0.00015 |
| 1 | top_k | 4 | paired | -0.00950 | -0.00018 |
| 2 | backward_elimination | 9 | paired | -0.01130 | -0.00023 |
| 2 | best_party | 9 | paired | -0.01130 | -0.00024 |
| 2 | cost_aware | 9 | paired | -0.01130 | -0.00024 |
| 2 | diversity_selection | 9 | paired | -0.01130 | -0.00024 |
| 2 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 2 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 2 | exhaustive_selection | 9 | paired | -0.01130 | -0.00024 |
| 2 | forward_selection | 9 | paired | -0.01130 | -0.00024 |
| 2 | learned_weights | 9 | paired | -0.01130 | -0.00023 |
| 2 | stacking | 9 | paired | +0.00872 | -0.00070 |
| 2 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 2 | top_k | 9 | paired | -0.01130 | -0.00024 |
| 3 | – | 4 | paired | -0.01030 | -0.00015 |
| 5 | – | 9 | paired | -0.01088 | -0.00020 |
| 7 | backward_elimination | 6 | paired | -0.00822 | +0.00021 |
| 7 | best_party | 6 | paired | -0.00804 | +0.00016 |
| 7 | cost_aware | 6 | paired | -0.00804 | +0.00016 |
| 7 | diversity_selection | 6 | paired | -0.00804 | +0.00016 |
| 7 | dynamic_selection | 6 | paired | -0.00822 | +0.00023 |
| 7 | equal_weights | 6 | paired | -0.00822 | +0.00023 |
| 7 | exhaustive_selection | 6 | paired | -0.00804 | +0.00016 |
| 7 | forward_selection | 6 | paired | -0.00804 | +0.00016 |
| 7 | learned_weights | 6 | paired | -0.00823 | +0.00018 |
| 7 | stacking | 6 | paired | +0.00938 | -0.00065 |
| 7 | threshold | 6 | paired | -0.00822 | +0.00023 |
| 7 | top_k | 6 | paired | -0.00804 | +0.00016 |
| 8 | – | 6 | paired | -0.00802 | +0.00023 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00961 | -0.00009 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00961 | -0.00009 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00994 | -0.00007 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00858 | -0.00080 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00961 | -0.00009 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00961 | -0.00009 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00961 | -0.00009 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00961 | -0.00009 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00973 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 20.7835 | – | backward_elimination 0.1242, best_party 0.1096, cost_aware 0.1075, diversity_selection 0.1067, dynamic_selection 0.5510, equal_weights 0.6226, exhaustive_selection 0.1145, forward_selection 0.1079, learned_weights 0.5503, stacking 0.5795, threshold 0.5336, top_k 0.1052 | – | – |
| 2 | – | – | 21.4531 | – | backward_elimination 0.1052, best_party 0.1097, cost_aware 0.1178, diversity_selection 0.1064, dynamic_selection 0.5704, equal_weights 0.5990, exhaustive_selection 0.1159, forward_selection 0.1201, learned_weights 0.6006, stacking 0.5595, threshold 0.5827, top_k 0.1085 | – | – |
| 3 | – | – | 0.0187 | 0.2072 | – | – | – |
| 4 | – | – | 82.7241 | 0.4392 | – | – | – |
| 5 | – | – | 0.0147 | 0.1995 | – | – | – |
| 6 | – | – | 94.5851 | 0.4423 | – | – | – |
| 7 | – | – | 25.8949 | – | backward_elimination 0.1058, best_party 0.1033, cost_aware 0.1038, diversity_selection 0.1213, dynamic_selection 0.6082, equal_weights 0.5583, exhaustive_selection 0.1271, forward_selection 0.1257, learned_weights 0.6593, stacking 0.5331, threshold 0.5428, top_k 0.1088 | – | – |
| 8 | – | – | 0.0291 | 0.2997 | – | – | – |
| 9 | – | – | 96.8537 | 0.4677 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

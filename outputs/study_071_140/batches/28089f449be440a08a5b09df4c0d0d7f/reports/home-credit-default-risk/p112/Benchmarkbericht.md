# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49984 | 0.91904 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.91924 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48379 | 0.91939 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48379 | 0.91939 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48379 | 0.91939 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48379 | 0.91939 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48379 | 0.91939 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48379 | 0.91939 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47958 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50569 | 0.91880 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48379 | 0.91939 |
| 3 | home-credit-default-risk | linear_svm | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48379 | 0.91939 |
| 4 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 5 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 6 | home-credit-default-risk | linear_svm | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49397 | 0.91883 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.01130 | -0.00023 |
| 1 | best_party | 9 | paired | -0.01090 | -0.00026 |
| 1 | cost_aware | 9 | paired | -0.01090 | -0.00026 |
| 1 | diversity_selection | 9 | paired | -0.01090 | -0.00026 |
| 1 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 1 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 1 | exhaustive_selection | 9 | paired | -0.01090 | -0.00026 |
| 1 | forward_selection | 9 | paired | -0.01090 | -0.00026 |
| 1 | learned_weights | 9 | paired | -0.01130 | -0.00023 |
| 1 | stacking | 9 | paired | +0.00958 | -0.00046 |
| 1 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 1 | top_k | 9 | paired | -0.01090 | -0.00026 |
| 2 | backward_elimination | 4 | paired | -0.00548 | -0.00003 |
| 2 | best_party | 4 | paired | -0.00548 | -0.00003 |
| 2 | cost_aware | 4 | paired | -0.00548 | -0.00003 |
| 2 | diversity_selection | 4 | paired | -0.00548 | -0.00003 |
| 2 | dynamic_selection | 4 | paired | -0.01030 | -0.00015 |
| 2 | equal_weights | 4 | paired | -0.01030 | -0.00015 |
| 2 | exhaustive_selection | 4 | paired | -0.00548 | -0.00003 |
| 2 | forward_selection | 4 | paired | -0.00548 | -0.00003 |
| 2 | learned_weights | 4 | paired | -0.00969 | -0.00013 |
| 2 | stacking | 4 | paired | +0.01643 | -0.00062 |
| 2 | threshold | 4 | paired | -0.01030 | -0.00015 |
| 2 | top_k | 4 | paired | -0.00548 | -0.00003 |
| 3 | – | 4 | paired | -0.00548 | -0.00003 |
| 6 | – | 9 | paired | -0.01130 | -0.00023 |
| 7 | – | 5 | paired | -0.00822 | +0.00023 |
| 8 | backward_elimination | 5 | paired | -0.00824 | +0.00016 |
| 8 | best_party | 5 | paired | -0.00824 | +0.00016 |
| 8 | cost_aware | 5 | paired | -0.00824 | +0.00016 |
| 8 | diversity_selection | 5 | paired | -0.00824 | +0.00016 |
| 8 | dynamic_selection | 5 | paired | -0.00822 | +0.00023 |
| 8 | equal_weights | 5 | paired | -0.00822 | +0.00023 |
| 8 | exhaustive_selection | 5 | paired | -0.00824 | +0.00016 |
| 8 | forward_selection | 5 | paired | -0.00824 | +0.00016 |
| 8 | learned_weights | 5 | paired | -0.00822 | +0.00023 |
| 8 | stacking | 5 | paired | +0.00679 | -0.00021 |
| 8 | threshold | 5 | paired | -0.00822 | +0.00023 |
| 8 | top_k | 5 | paired | -0.00824 | +0.00016 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01093 | -0.00043 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00834 | -0.00003 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00973 | -0.00004 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00821 | -0.00004 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00821 | -0.00004 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00821 | -0.00004 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00821 | -0.00004 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00833 | -0.00001 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00821 | -0.00004 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00821 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.5961 | – | backward_elimination 0.1353, best_party 0.0872, cost_aware 0.0866, diversity_selection 0.0880, dynamic_selection 0.3157, equal_weights 0.3248, exhaustive_selection 0.0836, forward_selection 0.0841, learned_weights 0.3873, stacking 0.3563, threshold 0.3361, top_k 0.0884 | – | – |
| 2 | – | – | 13.5478 | – | backward_elimination 0.0968, best_party 0.0948, cost_aware 0.0829, diversity_selection 0.0811, dynamic_selection 0.3559, equal_weights 0.4327, exhaustive_selection 0.0809, forward_selection 0.1024, learned_weights 0.3592, stacking 0.3206, threshold 0.3426, top_k 0.0755 | – | – |
| 3 | – | – | 0.0149 | 0.1630 | – | – | – |
| 4 | – | – | 96.0529 | 0.7388 | – | – | – |
| 5 | – | – | 88.3783 | 0.2875 | – | – | – |
| 6 | – | – | 0.0244 | 0.2033 | – | – | – |
| 7 | – | – | 0.0184 | 0.1172 | – | – | – |
| 8 | – | – | 12.3996 | – | backward_elimination 0.0833, best_party 0.0716, cost_aware 0.0750, diversity_selection 0.0687, dynamic_selection 0.4635, equal_weights 0.5295, exhaustive_selection 0.1070, forward_selection 0.0841, learned_weights 0.4018, stacking 0.3360, threshold 0.3161, top_k 0.0735 | – | – |
| 9 | – | – | 87.5245 | 0.3452 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

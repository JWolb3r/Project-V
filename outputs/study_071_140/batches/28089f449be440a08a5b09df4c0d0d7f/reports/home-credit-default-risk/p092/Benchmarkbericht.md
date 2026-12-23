# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48607 | 0.91919 |
| 2 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48607 | 0.91919 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48607 | 0.91919 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48607 | 0.91919 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48607 | 0.91919 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48607 | 0.91919 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48607 | 0.91919 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48282 | 0.91945 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51285 | 0.91818 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48607 | 0.91919 |
| 4 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 5 | home-credit-default-risk | linear_svm | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47934 | 0.91916 |
| 6 | home-credit-default-risk | linear_svm | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47937 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48018 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48018 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48018 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48018 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48018 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48018 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50295 | 0.91807 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48018 | 0.91929 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48412 | 0.91919 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48412 | 0.91919 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48412 | 0.91919 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48412 | 0.91919 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48412 | 0.91919 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48412 | 0.91919 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47916 | 0.91924 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51039 | 0.91867 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48412 | 0.91919 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.00319 | -0.00023 |
| 3 | backward_elimination | 2 | paired | -0.00319 | -0.00023 |
| 3 | best_party | 2 | paired | -0.00319 | -0.00023 |
| 3 | cost_aware | 2 | paired | -0.00319 | -0.00023 |
| 3 | diversity_selection | 2 | paired | -0.00319 | -0.00023 |
| 3 | dynamic_selection | 2 | paired | -0.01030 | -0.00015 |
| 3 | equal_weights | 2 | paired | -0.01030 | -0.00015 |
| 3 | exhaustive_selection | 2 | paired | -0.00319 | -0.00023 |
| 3 | forward_selection | 2 | paired | -0.00319 | -0.00023 |
| 3 | learned_weights | 2 | paired | -0.00645 | +0.00003 |
| 3 | stacking | 2 | paired | +0.02359 | -0.00124 |
| 3 | threshold | 2 | paired | -0.01030 | -0.00015 |
| 3 | top_k | 2 | paired | -0.00319 | -0.00023 |
| 5 | – | 4 | paired | -0.00785 | +0.00011 |
| 6 | – | 9 | paired | -0.01090 | -0.00024 |
| 7 | backward_elimination | 4 | paired | -0.00701 | +0.00024 |
| 7 | best_party | 4 | paired | -0.00701 | +0.00024 |
| 7 | cost_aware | 4 | paired | -0.00701 | +0.00024 |
| 7 | diversity_selection | 4 | paired | -0.00701 | +0.00024 |
| 7 | dynamic_selection | 4 | paired | -0.00801 | +0.00024 |
| 7 | equal_weights | 4 | paired | -0.00801 | +0.00024 |
| 7 | exhaustive_selection | 4 | paired | -0.00701 | +0.00024 |
| 7 | forward_selection | 4 | paired | -0.00701 | +0.00024 |
| 7 | learned_weights | 4 | paired | -0.00801 | +0.00024 |
| 7 | stacking | 4 | paired | +0.01576 | -0.00098 |
| 7 | threshold | 4 | paired | -0.00801 | +0.00024 |
| 7 | top_k | 4 | paired | -0.00701 | +0.00024 |
| 8 | backward_elimination | 9 | paired | -0.00615 | -0.00031 |
| 8 | best_party | 9 | paired | -0.00615 | -0.00031 |
| 8 | cost_aware | 9 | paired | -0.00615 | -0.00031 |
| 8 | diversity_selection | 9 | paired | -0.00615 | -0.00031 |
| 8 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 8 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 8 | exhaustive_selection | 9 | paired | -0.00615 | -0.00031 |
| 8 | forward_selection | 9 | paired | -0.00615 | -0.00031 |
| 8 | learned_weights | 9 | paired | -0.01110 | -0.00026 |
| 8 | stacking | 9 | paired | +0.02013 | -0.00083 |
| 8 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 8 | top_k | 9 | paired | -0.00615 | -0.00031 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00852 | +0.00001 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00987 | -0.00004 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00545 | -0.00010 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00545 | -0.00010 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00987 | -0.00004 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00545 | -0.00010 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01983 | -0.00101 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00545 | -0.00010 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00545 | -0.00010 |
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00545 | -0.00010 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00987 | -0.00004 |
| linear_svm | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00731 | -0.00012 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00545 | -0.00010 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0279 | 0.2248 | – | – | – |
| 2 | – | – | 66.6288 | 0.2940 | – | – | – |
| 3 | – | – | 27.8615 | – | backward_elimination 0.1487, best_party 0.1323, cost_aware 0.1333, diversity_selection 0.1354, dynamic_selection 0.2637, equal_weights 0.2594, exhaustive_selection 0.1343, forward_selection 0.1304, learned_weights 0.2571, stacking 0.2684, threshold 0.2931, top_k 0.1432 | – | – |
| 4 | – | – | 73.7648 | 0.3511 | – | – | – |
| 5 | – | – | 0.0271 | 0.2372 | – | – | – |
| 6 | – | – | 0.0200 | 0.1649 | – | – | – |
| 7 | – | – | 41.9882 | – | backward_elimination 0.1552, best_party 0.1472, cost_aware 0.1487, diversity_selection 0.1499, dynamic_selection 0.2669, equal_weights 0.2902, exhaustive_selection 0.1650, forward_selection 0.1552, learned_weights 0.2705, stacking 0.2627, threshold 0.2495, top_k 0.1454 | – | – |
| 8 | – | – | 27.3702 | – | backward_elimination 0.1654, best_party 0.1532, cost_aware 0.1541, diversity_selection 0.1540, dynamic_selection 0.2767, equal_weights 0.2635, exhaustive_selection 0.1544, forward_selection 0.1536, learned_weights 0.2643, stacking 0.2898, threshold 0.2629, top_k 0.1654 | – | – |
| 9 | – | – | 76.0267 | 0.3718 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

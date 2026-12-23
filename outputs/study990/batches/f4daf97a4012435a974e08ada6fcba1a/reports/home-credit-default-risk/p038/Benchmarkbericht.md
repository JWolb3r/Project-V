# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16084 | 0.16090 |
| 3 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 4 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17033 | 0.17067 |
| 5 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.12624 | 0.12695 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.15600 | 0.15601 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.15600 | 0.15601 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.15600 | 0.15601 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.15600 | 0.15601 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17846 | 0.17916 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.14019 | 0.14037 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.15600 | 0.15601 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.15600 | 0.15601 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.12574 | 0.12648 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.15600 | 0.15601 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.15600 | 0.15601 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16084 | 0.16090 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16084 | 0.16090 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16084 | 0.16090 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16084 | 0.16090 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17479 | 0.17529 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.13800 | 0.13827 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16084 | 0.16090 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16084 | 0.16090 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.15974 | 0.15978 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16084 | 0.16090 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16084 | 0.16090 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17033 | 0.17067 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17033 | 0.17067 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17033 | 0.17067 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17033 | 0.17067 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.19268 | 0.19449 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.14712 | 0.14716 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17033 | 0.17067 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17033 | 0.17067 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16936 | 0.16967 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17033 | 0.17067 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17033 | 0.17067 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | +0.02592 | +0.02559 |
| 4 | – | 9 | paired | +0.02726 | +0.02749 |
| 5 | – | 1 | paired | -0.01105 | -0.01060 |
| 6 | backward_elimination | 1 | paired | +0.01871 | +0.01845 |
| 6 | best_party | 1 | paired | +0.01871 | +0.01845 |
| 6 | cost_aware | 1 | paired | +0.01871 | +0.01845 |
| 6 | diversity_selection | 1 | paired | +0.01871 | +0.01845 |
| 6 | dynamic_selection | 1 | paired | +0.04117 | +0.04161 |
| 6 | equal_weights | 1 | paired | +0.00290 | +0.00281 |
| 6 | exhaustive_selection | 1 | paired | +0.01871 | +0.01845 |
| 6 | forward_selection | 1 | paired | +0.01871 | +0.01845 |
| 6 | learned_weights | 1 | paired | -0.01155 | -0.01107 |
| 6 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 6 | threshold | 1 | paired | +0.01871 | +0.01845 |
| 6 | top_k | 1 | paired | +0.01871 | +0.01845 |
| 7 | backward_elimination | 3 | paired | +0.02592 | +0.02559 |
| 7 | best_party | 3 | paired | +0.02592 | +0.02559 |
| 7 | cost_aware | 3 | paired | +0.02592 | +0.02559 |
| 7 | diversity_selection | 3 | paired | +0.02592 | +0.02559 |
| 7 | dynamic_selection | 3 | paired | +0.03986 | +0.03998 |
| 7 | equal_weights | 3 | paired | +0.00307 | +0.00296 |
| 7 | exhaustive_selection | 3 | paired | +0.02592 | +0.02559 |
| 7 | forward_selection | 3 | paired | +0.02592 | +0.02559 |
| 7 | learned_weights | 3 | paired | +0.02481 | +0.02447 |
| 7 | stacking | 3 | paired | +0.34405 | +0.78396 |
| 7 | threshold | 3 | paired | +0.02592 | +0.02559 |
| 7 | top_k | 3 | paired | +0.02592 | +0.02559 |
| 8 | backward_elimination | 9 | paired | +0.02726 | +0.02749 |
| 8 | best_party | 9 | paired | +0.02726 | +0.02749 |
| 8 | cost_aware | 9 | paired | +0.02726 | +0.02749 |
| 8 | diversity_selection | 9 | paired | +0.02726 | +0.02749 |
| 8 | dynamic_selection | 9 | paired | +0.04961 | +0.05131 |
| 8 | equal_weights | 9 | paired | +0.00405 | +0.00398 |
| 8 | exhaustive_selection | 9 | paired | +0.02726 | +0.02749 |
| 8 | forward_selection | 9 | paired | +0.02726 | +0.02749 |
| 8 | learned_weights | 9 | paired | +0.02630 | +0.02649 |
| 8 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 8 | threshold | 9 | paired | +0.02726 | +0.02749 |
| 8 | top_k | 9 | paired | +0.02726 | +0.02749 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02396 | +0.02385 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02396 | +0.02385 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02396 | +0.02385 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00334 | +0.00325 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02396 | +0.02385 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02396 | +0.02385 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01319 | +0.01329 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02396 | +0.02385 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04355 | +0.04430 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01404 | +0.01416 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02396 | +0.02385 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02396 | +0.02385 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.7769 | 2.0187 | – | – | – |
| 2 | – | – | 0.1875 | 1.7180 | – | 8056832 | – |
| 3 | – | – | 10.9763 | 3.3523 | – | – | – |
| 4 | – | – | 0.2143 | 1.3134 | – | 5701632 | – |
| 5 | – | – | 0.1611 | 1.5134 | – | 5701632 | – |
| 6 | – | – | 2.4081 | – | backward_elimination 2.0668, best_party 1.7752, cost_aware 1.9574, diversity_selection 2.5080, dynamic_selection 3.0849, equal_weights 1.9621, exhaustive_selection 2.5412, forward_selection 1.9381, learned_weights 3.3258, stacking 3.2167, threshold 1.8783, top_k 1.7897 | 34123776 | – |
| 7 | – | – | 2.9647 | – | backward_elimination 1.7144, best_party 1.6764, cost_aware 1.6402, diversity_selection 1.5029, dynamic_selection 3.7979, equal_weights 2.8063, exhaustive_selection 1.1931, forward_selection 1.4531, learned_weights 2.9522, stacking 3.2913, threshold 1.4913, top_k 1.5740 | 20987904 | – |
| 8 | – | – | 3.7677 | – | backward_elimination 1.6628, best_party 1.9723, cost_aware 1.5884, diversity_selection 1.2426, dynamic_selection 2.4277, equal_weights 3.7025, exhaustive_selection 1.7968, forward_selection 1.7495, learned_weights 3.8947, stacking 3.1286, threshold 1.6871, top_k 2.1202 | 34357248 | – |
| 9 | – | – | 6.5824 | 1.4250 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

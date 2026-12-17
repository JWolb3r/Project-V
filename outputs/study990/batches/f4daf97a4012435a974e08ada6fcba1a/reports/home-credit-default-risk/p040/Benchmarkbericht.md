# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.18202 | 0.18295 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.18202 | 0.18295 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.18202 | 0.18295 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.18202 | 0.18295 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.19424 | 0.19619 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.14765 | 0.14768 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.18202 | 0.18295 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.18202 | 0.18295 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.18178 | 0.18269 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.18202 | 0.18295 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.18202 | 0.18295 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.19509 | 0.19697 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.19509 | 0.19697 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.19509 | 0.19697 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.19509 | 0.19697 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.20212 | 0.20475 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.14048 | 0.14068 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.19509 | 0.19697 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.19509 | 0.19697 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.19493 | 0.19679 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.19509 | 0.19697 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.19509 | 0.19697 |
| 4 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.19509 | 0.19697 |
| 5 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 6 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21139 | 0.21514 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21139 | 0.21514 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21139 | 0.21514 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21139 | 0.21514 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21139 | 0.21514 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21680 | 0.22129 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.14386 | 0.14394 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21139 | 0.21514 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21139 | 0.21514 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21122 | 0.21495 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21139 | 0.21514 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21139 | 0.21514 |
| 8 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.18202 | 0.18295 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.03895 | +0.03977 |
| 2 | best_party | 9 | paired | +0.03895 | +0.03977 |
| 2 | cost_aware | 9 | paired | +0.03895 | +0.03977 |
| 2 | diversity_selection | 9 | paired | +0.03895 | +0.03977 |
| 2 | dynamic_selection | 9 | paired | +0.05117 | +0.05301 |
| 2 | equal_weights | 9 | paired | +0.00458 | +0.00450 |
| 2 | exhaustive_selection | 9 | paired | +0.03895 | +0.03977 |
| 2 | forward_selection | 9 | paired | +0.03895 | +0.03977 |
| 2 | learned_weights | 9 | paired | +0.03871 | +0.03951 |
| 2 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 2 | threshold | 9 | paired | +0.03895 | +0.03977 |
| 2 | top_k | 9 | paired | +0.03895 | +0.03977 |
| 3 | backward_elimination | 5 | paired | +0.06017 | +0.06166 |
| 3 | best_party | 5 | paired | +0.06017 | +0.06166 |
| 3 | cost_aware | 5 | paired | +0.06017 | +0.06166 |
| 3 | diversity_selection | 5 | paired | +0.06017 | +0.06166 |
| 3 | dynamic_selection | 5 | paired | +0.06719 | +0.06944 |
| 3 | equal_weights | 5 | paired | +0.00556 | +0.00537 |
| 3 | exhaustive_selection | 5 | paired | +0.06017 | +0.06166 |
| 3 | forward_selection | 5 | paired | +0.06017 | +0.06166 |
| 3 | learned_weights | 5 | paired | +0.06000 | +0.06148 |
| 3 | stacking | 5 | paired | +0.34405 | +0.78396 |
| 3 | threshold | 5 | paired | +0.06017 | +0.06166 |
| 3 | top_k | 5 | paired | +0.06017 | +0.06166 |
| 4 | – | 5 | paired | +0.06017 | +0.06166 |
| 6 | – | 1 | paired | +0.07409 | +0.07759 |
| 7 | backward_elimination | 1 | paired | +0.07409 | +0.07759 |
| 7 | best_party | 1 | paired | +0.07409 | +0.07759 |
| 7 | cost_aware | 1 | paired | +0.07409 | +0.07759 |
| 7 | diversity_selection | 1 | paired | +0.07409 | +0.07759 |
| 7 | dynamic_selection | 1 | paired | +0.07951 | +0.08374 |
| 7 | equal_weights | 1 | paired | +0.00656 | +0.00639 |
| 7 | exhaustive_selection | 1 | paired | +0.07409 | +0.07759 |
| 7 | forward_selection | 1 | paired | +0.07409 | +0.07759 |
| 7 | learned_weights | 1 | paired | +0.07393 | +0.07739 |
| 7 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 7 | threshold | 1 | paired | +0.07409 | +0.07759 |
| 7 | top_k | 1 | paired | +0.07409 | +0.07759 |
| 8 | – | 9 | paired | +0.03895 | +0.03977 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.05774 | +0.05967 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.05774 | +0.05967 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.05755 | +0.05946 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00557 | +0.00542 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.05774 | +0.05967 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.05774 | +0.05967 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.05774 | +0.05967 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.05774 | +0.05967 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.05774 | +0.05967 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.06596 | +0.06873 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.05774 | +0.05967 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.05774 | +0.05967 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.34054 | +0.78059 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.8794 | 1.5292 | – | – | – |
| 2 | – | – | 4.6352 | – | backward_elimination 2.6214, best_party 2.5366, cost_aware 2.1499, diversity_selection 1.9461, dynamic_selection 3.5240, equal_weights 3.2914, exhaustive_selection 2.0733, forward_selection 2.2363, learned_weights 3.2511, stacking 3.4254, threshold 2.5789, top_k 1.9876 | 35897344 | – |
| 3 | – | – | 3.5638 | – | backward_elimination 1.9012, best_party 1.7410, cost_aware 1.9839, diversity_selection 2.0491, dynamic_selection 3.7754, equal_weights 2.9382, exhaustive_selection 1.9699, forward_selection 1.6774, learned_weights 3.8390, stacking 3.3297, threshold 1.5756, top_k 1.8355 | 23093248 | – |
| 4 | – | – | 0.1546 | 1.3525 | – | 7483392 | – |
| 5 | – | – | 11.0361 | 3.1255 | – | – | – |
| 6 | – | – | 0.2762 | 2.2637 | – | 5701632 | – |
| 7 | – | – | 3.9018 | – | backward_elimination 1.9450, best_party 2.2573, cost_aware 2.3936, diversity_selection 2.1946, dynamic_selection 3.7200, equal_weights 3.2120, exhaustive_selection 1.8183, forward_selection 2.1367, learned_weights 3.1800, stacking 4.3200, threshold 2.2252, top_k 0.9546 | 35045376 | – |
| 8 | – | – | 0.2108 | 2.4972 | – | 5713920 | – |
| 9 | – | – | 15.8684 | 4.2185 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 3 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.08468 | 0.08935 |
| 4 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52237 | 0.86521 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24527 | 0.25500 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24527 | 0.25500 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24527 | 0.25500 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24527 | 0.25500 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.30658 | 0.33571 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.12255 | 0.12352 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24527 | 0.25500 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24527 | 0.25500 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.17280 | 0.17319 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24527 | 0.25500 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24527 | 0.25500 |
| 6 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15826 | 0.15830 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52188 | 0.74406 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52188 | 0.74406 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52188 | 0.74406 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52188 | 0.74406 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52782 | 0.75712 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.16324 | 0.16333 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52188 | 0.74406 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52188 | 0.74406 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51304 | 0.71382 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52188 | 0.74406 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52188 | 0.74406 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52237 | 0.86521 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52237 | 0.86521 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52237 | 0.86521 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52237 | 0.86521 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52754 | 0.86640 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.12180 | 0.12286 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52237 | 0.86521 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52237 | 0.86521 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52276 | 0.86428 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52237 | 0.86521 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52237 | 0.86521 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 9 | paired | -0.05839 | -0.05383 |
| 4 | – | 2 | paired | +0.38745 | +0.72990 |
| 5 | backward_elimination | 1 | paired | +0.10797 | +0.11744 |
| 5 | best_party | 1 | paired | +0.10797 | +0.11744 |
| 5 | cost_aware | 1 | paired | +0.10797 | +0.11744 |
| 5 | diversity_selection | 1 | paired | +0.10797 | +0.11744 |
| 5 | dynamic_selection | 1 | paired | +0.16929 | +0.19815 |
| 5 | equal_weights | 1 | paired | -0.01474 | -0.01403 |
| 5 | exhaustive_selection | 1 | paired | +0.10797 | +0.11744 |
| 5 | forward_selection | 1 | paired | +0.10797 | +0.11744 |
| 5 | learned_weights | 1 | paired | +0.03550 | +0.03564 |
| 5 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 5 | threshold | 1 | paired | +0.10797 | +0.11744 |
| 5 | top_k | 1 | paired | +0.10797 | +0.11744 |
| 6 | – | 1 | paired | +0.02097 | +0.02075 |
| 7 | backward_elimination | 9 | paired | +0.37881 | +0.60088 |
| 7 | best_party | 9 | paired | +0.37881 | +0.60088 |
| 7 | cost_aware | 9 | paired | +0.37881 | +0.60088 |
| 7 | diversity_selection | 9 | paired | +0.37881 | +0.60088 |
| 7 | dynamic_selection | 9 | paired | +0.38475 | +0.61394 |
| 7 | equal_weights | 9 | paired | +0.02017 | +0.02015 |
| 7 | exhaustive_selection | 9 | paired | +0.37881 | +0.60088 |
| 7 | forward_selection | 9 | paired | +0.37881 | +0.60088 |
| 7 | learned_weights | 9 | paired | +0.36997 | +0.57064 |
| 7 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 7 | threshold | 9 | paired | +0.37881 | +0.60088 |
| 7 | top_k | 9 | paired | +0.37881 | +0.60088 |
| 8 | backward_elimination | 2 | paired | +0.38745 | +0.72990 |
| 8 | best_party | 2 | paired | +0.38745 | +0.72990 |
| 8 | cost_aware | 2 | paired | +0.38745 | +0.72990 |
| 8 | diversity_selection | 2 | paired | +0.38745 | +0.72990 |
| 8 | dynamic_selection | 2 | paired | +0.39262 | +0.73109 |
| 8 | equal_weights | 2 | paired | -0.01313 | -0.01245 |
| 8 | exhaustive_selection | 2 | paired | +0.38745 | +0.72990 |
| 8 | forward_selection | 2 | paired | +0.38745 | +0.72990 |
| 8 | learned_weights | 2 | paired | +0.38784 | +0.72897 |
| 8 | stacking | 2 | paired | +0.34405 | +0.78396 |
| 8 | threshold | 2 | paired | +0.38745 | +0.72990 |
| 8 | top_k | 2 | paired | +0.38745 | +0.72990 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.11668 | +0.23227 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.29141 | +0.48274 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.29141 | +0.48274 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.29141 | +0.48274 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.26444 | +0.44508 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00257 | -0.00211 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.29141 | +0.48274 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.29141 | +0.48274 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.29141 | +0.48274 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.31555 | +0.51439 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.29141 | +0.48274 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.29141 | +0.48274 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.4011 | 3.2773 | – | – | – |
| 2 | – | – | 8.8996 | 1.8815 | – | – | – |
| 3 | – | – | 0.1221 | 0.4284 | – | 6524928 | – |
| 4 | – | – | 0.1240 | 0.5948 | – | 6385664 | – |
| 5 | – | – | 3.5554 | – | backward_elimination 0.2943, best_party 0.2284, cost_aware 0.2385, diversity_selection 0.2333, dynamic_selection 1.5518, equal_weights 1.5890, exhaustive_selection 0.2993, forward_selection 0.2465, learned_weights 1.5373, stacking 1.5351, threshold 0.3161, top_k 0.2095 | 16846848 | – |
| 6 | – | – | 0.1214 | 0.7417 | – | 8454144 | – |
| 7 | – | – | 2.6139 | – | backward_elimination 0.2851, best_party 0.3285, cost_aware 0.3001, diversity_selection 0.3114, dynamic_selection 1.4896, equal_weights 1.2346, exhaustive_selection 0.2665, forward_selection 0.2934, learned_weights 1.2540, stacking 1.4255, threshold 0.2759, top_k 0.3232 | 33869824 | – |
| 8 | – | – | 4.2988 | – | backward_elimination 0.2443, best_party 0.1682, cost_aware 0.1727, diversity_selection 0.2321, dynamic_selection 1.3457, equal_weights 1.2530, exhaustive_selection 0.1752, forward_selection 0.2234, learned_weights 1.2340, stacking 1.4740, threshold 0.2029, top_k 0.1588 | 24915968 | – |
| 9 | – | – | 6.4804 | 1.3710 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54227 | 0.97986 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54227 | 0.97986 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55370 | 0.98845 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54193 | 0.98373 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 2 | credit-card-fraud | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54227 | 0.97986 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57551 | 0.98903 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57551 | 0.98903 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57551 | 0.98903 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57551 | 0.98903 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57044 | 0.99033 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57551 | 0.98903 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57551 | 0.98903 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57551 | 0.98903 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57551 | 0.98903 |
| 4 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54264 | 0.98002 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54264 | 0.98002 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55422 | 0.98754 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54275 | 0.98432 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49967 | 0.99868 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54673 | 0.98188 |
| 6 | credit-card-fraud | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54264 | 0.98002 |
| 7 | credit-card-fraud | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57551 | 0.98903 |
| 8 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.00625 | +0.00279 |
| 1 | best_party | 8 | paired | +0.00179 | +0.00077 |
| 1 | cost_aware | 8 | paired | +0.00179 | +0.00077 |
| 1 | diversity_selection | 8 | paired | +0.00625 | +0.00279 |
| 1 | dynamic_selection | 8 | paired | +0.01322 | +0.00936 |
| 1 | equal_weights | 8 | paired | +0.00625 | +0.00279 |
| 1 | exhaustive_selection | 8 | paired | +0.00625 | +0.00279 |
| 1 | forward_selection | 8 | paired | +0.00625 | +0.00279 |
| 1 | learned_weights | 8 | paired | +0.00145 | +0.00463 |
| 1 | stacking | 8 | paired | -0.04081 | +0.01959 |
| 1 | threshold | 8 | paired | +0.00625 | +0.00279 |
| 1 | top_k | 8 | paired | +0.00625 | +0.00279 |
| 2 | – | 8 | paired | +0.00179 | +0.00077 |
| 3 | backward_elimination | 9 | paired | +0.03503 | +0.00994 |
| 3 | best_party | 9 | paired | +0.03503 | +0.00994 |
| 3 | cost_aware | 9 | paired | +0.03503 | +0.00994 |
| 3 | diversity_selection | 9 | paired | +0.03503 | +0.00994 |
| 3 | dynamic_selection | 9 | paired | +0.02996 | +0.01124 |
| 3 | equal_weights | 9 | paired | +0.00625 | +0.00279 |
| 3 | exhaustive_selection | 9 | paired | +0.03503 | +0.00994 |
| 3 | forward_selection | 9 | paired | +0.03503 | +0.00994 |
| 3 | learned_weights | 9 | paired | +0.03503 | +0.00994 |
| 3 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 3 | threshold | 9 | paired | +0.00625 | +0.00279 |
| 3 | top_k | 9 | paired | +0.03503 | +0.00994 |
| 5 | backward_elimination | 4 | paired | +0.00625 | +0.00279 |
| 5 | best_party | 4 | paired | +0.00217 | +0.00093 |
| 5 | cost_aware | 4 | paired | +0.00217 | +0.00093 |
| 5 | diversity_selection | 4 | paired | +0.00625 | +0.00279 |
| 5 | dynamic_selection | 4 | paired | +0.01374 | +0.00844 |
| 5 | equal_weights | 4 | paired | +0.00625 | +0.00279 |
| 5 | exhaustive_selection | 4 | paired | +0.00625 | +0.00279 |
| 5 | forward_selection | 4 | paired | +0.00625 | +0.00279 |
| 5 | learned_weights | 4 | paired | +0.00227 | +0.00523 |
| 5 | stacking | 4 | paired | -0.04081 | +0.01959 |
| 5 | threshold | 4 | paired | +0.00625 | +0.00279 |
| 5 | top_k | 4 | paired | +0.00625 | +0.00279 |
| 6 | – | 4 | paired | +0.00217 | +0.00093 |
| 7 | – | 9 | paired | +0.03503 | +0.00994 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01897 | +0.00968 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01300 | +0.00388 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01584 | +0.00517 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01584 | +0.00517 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00625 | +0.00279 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01584 | +0.00517 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01292 | +0.00660 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01584 | +0.00517 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01584 | +0.00517 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01300 | +0.00388 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00625 | +0.00279 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01300 | +0.00388 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7897 | – | backward_elimination 0.2538, best_party 0.1096, cost_aware 0.1356, diversity_selection 0.2424, dynamic_selection 0.2549, equal_weights 0.2517, exhaustive_selection 0.2701, forward_selection 0.2519, learned_weights 0.2050, stacking 0.2160, threshold 0.2094, top_k 0.2547 | 9920512 | – |
| 2 | – | – | 0.0518 | 0.3392 | – | 9261056 | – |
| 3 | – | – | 0.9290 | – | backward_elimination 0.1157, best_party 0.0932, cost_aware 0.0988, diversity_selection 0.1142, dynamic_selection 0.2010, equal_weights 0.2199, exhaustive_selection 0.1319, forward_selection 0.1264, learned_weights 0.2241, stacking 0.2439, threshold 0.2834, top_k 0.1115 | 11526144 | – |
| 4 | – | – | 0.7537 | 0.3028 | – | – | – |
| 5 | – | – | 0.7226 | – | backward_elimination 0.2293, best_party 0.1392, cost_aware 0.1128, diversity_selection 0.2399, dynamic_selection 0.2393, equal_weights 0.2184, exhaustive_selection 0.2531, forward_selection 0.2103, learned_weights 0.2173, stacking 0.2681, threshold 0.2552, top_k 0.2383 | 9420800 | – |
| 6 | – | – | 0.0446 | 0.2772 | – | 10113024 | – |
| 7 | – | – | 0.0466 | 0.3152 | – | 11636736 | – |
| 8 | – | – | 0.8544 | 0.3229 | – | – | – |
| 9 | – | – | 0.8539 | 0.3426 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

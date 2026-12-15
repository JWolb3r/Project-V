# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54227 | 0.97986 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54227 | 0.97986 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55370 | 0.98845 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54193 | 0.98373 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 2 | credit-card-fraud | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57551 | 0.98903 |
| 3 | credit-card-fraud | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54227 | 0.97986 |
| 4 | credit-card-fraud | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54264 | 0.98002 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57551 | 0.98903 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57551 | 0.98903 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57551 | 0.98903 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57551 | 0.98903 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57044 | 0.99033 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57551 | 0.98903 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57551 | 0.98903 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57551 | 0.98903 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49967 | 0.99868 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57551 | 0.98903 |
| 6 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 7 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54264 | 0.98002 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54264 | 0.98002 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55422 | 0.98754 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54275 | 0.98432 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54673 | 0.98188 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.00625 | +0.00279 |
| 1 | best_party | 7 | paired | +0.00179 | +0.00077 |
| 1 | cost_aware | 7 | paired | +0.00179 | +0.00077 |
| 1 | diversity_selection | 7 | paired | +0.00625 | +0.00279 |
| 1 | dynamic_selection | 7 | paired | +0.01322 | +0.00936 |
| 1 | equal_weights | 7 | paired | +0.00625 | +0.00279 |
| 1 | exhaustive_selection | 7 | paired | +0.00625 | +0.00279 |
| 1 | forward_selection | 7 | paired | +0.00625 | +0.00279 |
| 1 | learned_weights | 7 | paired | +0.00145 | +0.00463 |
| 1 | stacking | 7 | paired | -0.04081 | +0.01959 |
| 1 | threshold | 7 | paired | +0.00625 | +0.00279 |
| 1 | top_k | 7 | paired | +0.00625 | +0.00279 |
| 2 | – | 9 | paired | +0.03503 | +0.00994 |
| 3 | – | 7 | paired | +0.00179 | +0.00077 |
| 4 | – | 6 | paired | +0.00217 | +0.00093 |
| 5 | backward_elimination | 9 | paired | +0.03503 | +0.00994 |
| 5 | best_party | 9 | paired | +0.03503 | +0.00994 |
| 5 | cost_aware | 9 | paired | +0.03503 | +0.00994 |
| 5 | diversity_selection | 9 | paired | +0.03503 | +0.00994 |
| 5 | dynamic_selection | 9 | paired | +0.02996 | +0.01124 |
| 5 | equal_weights | 9 | paired | +0.00625 | +0.00279 |
| 5 | exhaustive_selection | 9 | paired | +0.03503 | +0.00994 |
| 5 | forward_selection | 9 | paired | +0.03503 | +0.00994 |
| 5 | learned_weights | 9 | paired | +0.03503 | +0.00994 |
| 5 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 5 | threshold | 9 | paired | +0.00625 | +0.00279 |
| 5 | top_k | 9 | paired | +0.03503 | +0.00994 |
| 8 | backward_elimination | 6 | paired | +0.00625 | +0.00279 |
| 8 | best_party | 6 | paired | +0.00217 | +0.00093 |
| 8 | cost_aware | 6 | paired | +0.00217 | +0.00093 |
| 8 | diversity_selection | 6 | paired | +0.00625 | +0.00279 |
| 8 | dynamic_selection | 6 | paired | +0.01374 | +0.00844 |
| 8 | equal_weights | 6 | paired | +0.00625 | +0.00279 |
| 8 | exhaustive_selection | 6 | paired | +0.00625 | +0.00279 |
| 8 | forward_selection | 6 | paired | +0.00625 | +0.00279 |
| 8 | learned_weights | 6 | paired | +0.00227 | +0.00523 |
| 8 | stacking | 6 | paired | -0.04081 | +0.01959 |
| 8 | threshold | 6 | paired | +0.00625 | +0.00279 |
| 8 | top_k | 6 | paired | +0.00625 | +0.00279 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01584 | +0.00517 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00625 | +0.00279 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01897 | +0.00968 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01300 | +0.00388 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01292 | +0.00660 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01584 | +0.00517 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01584 | +0.00517 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01300 | +0.00388 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00625 | +0.00279 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01584 | +0.00517 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01300 | +0.00388 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01584 | +0.00517 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5326 | – | backward_elimination 0.2246, best_party 0.1094, cost_aware 0.0949, diversity_selection 0.2495, dynamic_selection 0.2527, equal_weights 0.2374, exhaustive_selection 0.2249, forward_selection 0.1995, learned_weights 0.1991, stacking 0.2269, threshold 0.2270, top_k 0.2293 | 8626176 | – |
| 2 | – | – | 0.0459 | 0.2198 | – | 12664832 | – |
| 3 | – | – | 0.0370 | 0.2013 | – | 9809920 | – |
| 4 | – | – | 0.0409 | 0.2041 | – | 8843264 | – |
| 5 | – | – | 0.5415 | – | backward_elimination 0.1220, best_party 0.1114, cost_aware 0.1163, diversity_selection 0.1208, dynamic_selection 0.2693, equal_weights 0.2804, exhaustive_selection 0.1217, forward_selection 0.1404, learned_weights 0.2667, stacking 0.2613, threshold 0.2143, top_k 0.1172 | 11702272 | – |
| 6 | – | – | 0.7103 | 0.3105 | – | – | – |
| 7 | – | – | 0.7458 | 0.2872 | – | – | – |
| 8 | – | – | 0.5827 | – | backward_elimination 0.2110, best_party 0.1127, cost_aware 0.1138, diversity_selection 0.1992, dynamic_selection 0.2286, equal_weights 0.2100, exhaustive_selection 0.2245, forward_selection 0.2208, learned_weights 0.2614, stacking 0.2580, threshold 0.1845, top_k 0.2467 | 10670080 | – |
| 9 | – | – | 0.7834 | 0.2437 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

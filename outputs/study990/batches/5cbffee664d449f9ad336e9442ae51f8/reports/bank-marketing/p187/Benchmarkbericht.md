# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60400 | 0.88400 |
| 2 | bank-marketing | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60400 | 0.88400 |
| 2 | bank-marketing | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60400 | 0.88400 |
| 2 | bank-marketing | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60400 | 0.88400 |
| 2 | bank-marketing | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52823 | 0.88555 |
| 2 | bank-marketing | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55940 | 0.88754 |
| 2 | bank-marketing | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60400 | 0.88400 |
| 2 | bank-marketing | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60400 | 0.88400 |
| 2 | bank-marketing | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57648 | 0.88698 |
| 2 | bank-marketing | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55940 | 0.88754 |
| 2 | bank-marketing | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55940 | 0.88754 |
| 2 | bank-marketing | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60400 | 0.88400 |
| 3 | bank-marketing | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60658 | 0.88278 |
| 4 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 5 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60658 | 0.88278 |
| 5 | bank-marketing | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60658 | 0.88278 |
| 5 | bank-marketing | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60658 | 0.88278 |
| 5 | bank-marketing | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60658 | 0.88278 |
| 5 | bank-marketing | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55283 | 0.88920 |
| 5 | bank-marketing | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58394 | 0.89229 |
| 5 | bank-marketing | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60658 | 0.88278 |
| 5 | bank-marketing | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60658 | 0.88278 |
| 5 | bank-marketing | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60207 | 0.89141 |
| 5 | bank-marketing | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58370 | 0.89207 |
| 5 | bank-marketing | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58394 | 0.89229 |
| 5 | bank-marketing | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60658 | 0.88278 |
| 6 | bank-marketing | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58350 | 0.87637 |
| 7 | bank-marketing | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60400 | 0.88400 |
| 8 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 9 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61207 | 0.88499 |
| 9 | bank-marketing | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61207 | 0.88499 |
| 9 | bank-marketing | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61207 | 0.88499 |
| 9 | bank-marketing | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61207 | 0.88499 |
| 9 | bank-marketing | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52238 | 0.88588 |
| 9 | bank-marketing | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55346 | 0.88687 |
| 9 | bank-marketing | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61207 | 0.88499 |
| 9 | bank-marketing | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61207 | 0.88499 |
| 9 | bank-marketing | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59057 | 0.88920 |
| 9 | bank-marketing | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55346 | 0.88687 |
| 9 | bank-marketing | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55346 | 0.88687 |
| 9 | bank-marketing | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61207 | 0.88499 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.00991 | -0.00254 |
| 2 | best_party | 8 | paired | -0.00991 | -0.00254 |
| 2 | cost_aware | 8 | paired | -0.00991 | -0.00254 |
| 2 | diversity_selection | 8 | paired | -0.00991 | -0.00254 |
| 2 | dynamic_selection | 8 | paired | -0.08569 | -0.00100 |
| 2 | equal_weights | 8 | paired | -0.05451 | +0.00100 |
| 2 | exhaustive_selection | 8 | paired | -0.00991 | -0.00254 |
| 2 | forward_selection | 8 | paired | -0.00991 | -0.00254 |
| 2 | learned_weights | 8 | paired | -0.03743 | +0.00044 |
| 2 | stacking | 8 | paired | -0.05451 | +0.00100 |
| 2 | threshold | 8 | paired | -0.05451 | +0.00100 |
| 2 | top_k | 8 | paired | -0.00991 | -0.00254 |
| 3 | – | 4 | paired | -0.01981 | -0.00431 |
| 5 | backward_elimination | 4 | paired | -0.01981 | -0.00431 |
| 5 | best_party | 4 | paired | -0.01981 | -0.00431 |
| 5 | cost_aware | 4 | paired | -0.01981 | -0.00431 |
| 5 | diversity_selection | 4 | paired | -0.01981 | -0.00431 |
| 5 | dynamic_selection | 4 | paired | -0.07356 | +0.00210 |
| 5 | equal_weights | 4 | paired | -0.04246 | +0.00520 |
| 5 | exhaustive_selection | 4 | paired | -0.01981 | -0.00431 |
| 5 | forward_selection | 4 | paired | -0.01981 | -0.00431 |
| 5 | learned_weights | 4 | paired | -0.02432 | +0.00431 |
| 5 | stacking | 4 | paired | -0.04270 | +0.00498 |
| 5 | threshold | 4 | paired | -0.04246 | +0.00520 |
| 5 | top_k | 4 | paired | -0.01981 | -0.00431 |
| 6 | – | 1 | paired | -0.03133 | -0.00851 |
| 7 | – | 8 | paired | -0.00991 | -0.00254 |
| 9 | backward_elimination | 1 | paired | -0.00276 | +0.00011 |
| 9 | best_party | 1 | paired | -0.00276 | +0.00011 |
| 9 | cost_aware | 1 | paired | -0.00276 | +0.00011 |
| 9 | diversity_selection | 1 | paired | -0.00276 | +0.00011 |
| 9 | dynamic_selection | 1 | paired | -0.09245 | +0.00100 |
| 9 | equal_weights | 1 | paired | -0.06137 | +0.00199 |
| 9 | exhaustive_selection | 1 | paired | -0.00276 | +0.00011 |
| 9 | forward_selection | 1 | paired | -0.00276 | +0.00011 |
| 9 | learned_weights | 1 | paired | -0.02426 | +0.00431 |
| 9 | stacking | 1 | paired | -0.06137 | +0.00199 |
| 9 | threshold | 1 | paired | -0.06137 | +0.00199 |
| 9 | top_k | 1 | paired | -0.00276 | +0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01083 | -0.00225 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01083 | -0.00225 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01083 | -0.00225 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01083 | -0.00225 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05278 | +0.00273 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01083 | -0.00225 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01083 | -0.00225 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02867 | +0.00302 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08390 | +0.00070 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05278 | +0.00273 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01083 | -0.00225 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05286 | +0.00265 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02035 | -0.00512 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1454 | 1.3379 | – | – | – |
| 2 | – | – | 0.1596 | – | backward_elimination 0.9147, best_party 1.0007, cost_aware 0.9754, diversity_selection 0.9996, dynamic_selection 1.2893, equal_weights 1.2532, exhaustive_selection 0.6258, forward_selection 0.6558, learned_weights 1.2733, stacking 1.4080, threshold 1.2966, top_k 0.6430 | 5652480 | – |
| 3 | – | – | 0.0437 | 0.9046 | – | 425984 | – |
| 4 | – | – | 0.1515 | 1.4074 | – | – | – |
| 5 | – | – | 0.1569 | – | backward_elimination 0.9483, best_party 0.9838, cost_aware 0.9604, diversity_selection 0.9656, dynamic_selection 1.9316, equal_weights 1.9308, exhaustive_selection 0.9829, forward_selection 0.9778, learned_weights 1.9467, stacking 1.9574, threshold 1.9428, top_k 1.0398 | 5079040 | – |
| 6 | – | – | 0.0280 | 0.9884 | – | 20480 | – |
| 7 | – | – | 0.0276 | 0.9327 | – | 540672 | – |
| 8 | – | – | 0.1254 | 1.4017 | – | – | – |
| 9 | – | – | 0.1604 | – | backward_elimination 1.0033, best_party 0.9981, cost_aware 1.0356, diversity_selection 1.3057, dynamic_selection 2.0108, equal_weights 2.1691, exhaustive_selection 1.0840, forward_selection 0.8678, learned_weights 1.7873, stacking 1.7855, threshold 2.0147, top_k 0.9823 | 5074944 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

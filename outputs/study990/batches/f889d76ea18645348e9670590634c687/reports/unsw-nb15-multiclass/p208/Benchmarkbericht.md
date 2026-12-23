# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32128 | 0.66532 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35237 | 0.70885 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40794 | 0.75612 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35237 | 0.70885 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35237 | 0.70885 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.30647 | 0.68604 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34164 | 0.72368 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35237 | 0.70885 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35237 | 0.70885 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36805 | 0.74067 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41226 | 0.74250 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35237 | 0.70885 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35237 | 0.70885 |
| 4 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39227 | 0.69900 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41890 | 0.70921 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41890 | 0.70921 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39227 | 0.69900 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.31555 | 0.68165 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34894 | 0.70658 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39227 | 0.69900 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39227 | 0.69900 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38805 | 0.69954 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39708 | 0.73621 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39227 | 0.69900 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39227 | 0.69900 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38281 | 0.71596 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36735 | 0.69154 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36735 | 0.69154 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38281 | 0.71596 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32757 | 0.68260 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36991 | 0.71634 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38281 | 0.71596 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38281 | 0.71596 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39077 | 0.71957 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41680 | 0.73437 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39391 | 0.71143 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38281 | 0.71596 |
| 7 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 8 | unsw-nb15-multiclass | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.29019 | 0.63335 |
| 9 | unsw-nb15-multiclass | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40794 | 0.75612 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.06327 | -0.05294 |
| 3 | backward_elimination | 4 | paired | -0.03431 | -0.00998 |
| 3 | best_party | 4 | paired | +0.02126 | +0.03728 |
| 3 | cost_aware | 4 | paired | -0.03431 | -0.00998 |
| 3 | diversity_selection | 4 | paired | -0.03431 | -0.00998 |
| 3 | dynamic_selection | 4 | paired | -0.08020 | -0.03279 |
| 3 | equal_weights | 4 | paired | -0.04503 | +0.00485 |
| 3 | exhaustive_selection | 4 | paired | -0.03431 | -0.00998 |
| 3 | forward_selection | 4 | paired | -0.03431 | -0.00998 |
| 3 | learned_weights | 4 | paired | -0.01863 | +0.02184 |
| 3 | stacking | 4 | paired | +0.02559 | +0.02366 |
| 3 | threshold | 4 | paired | -0.03431 | -0.00998 |
| 3 | top_k | 4 | paired | -0.03431 | -0.00998 |
| 5 | backward_elimination | 1 | paired | +0.00097 | -0.01980 |
| 5 | best_party | 1 | paired | +0.02760 | -0.00959 |
| 5 | cost_aware | 1 | paired | +0.02760 | -0.00959 |
| 5 | diversity_selection | 1 | paired | +0.00097 | -0.01980 |
| 5 | dynamic_selection | 1 | paired | -0.07574 | -0.03714 |
| 5 | equal_weights | 1 | paired | -0.04235 | -0.01222 |
| 5 | exhaustive_selection | 1 | paired | +0.00097 | -0.01980 |
| 5 | forward_selection | 1 | paired | +0.00097 | -0.01980 |
| 5 | learned_weights | 1 | paired | -0.00325 | -0.01926 |
| 5 | stacking | 1 | paired | +0.00579 | +0.01741 |
| 5 | threshold | 1 | paired | +0.00097 | -0.01980 |
| 5 | top_k | 1 | paired | +0.00097 | -0.01980 |
| 6 | backward_elimination | 7 | paired | -0.00174 | -0.00230 |
| 6 | best_party | 7 | paired | -0.01720 | -0.02672 |
| 6 | cost_aware | 7 | paired | -0.01720 | -0.02672 |
| 6 | diversity_selection | 7 | paired | -0.00174 | -0.00230 |
| 6 | dynamic_selection | 7 | paired | -0.05698 | -0.03567 |
| 6 | equal_weights | 7 | paired | -0.01465 | -0.00192 |
| 6 | exhaustive_selection | 7 | paired | -0.00174 | -0.00230 |
| 6 | forward_selection | 7 | paired | -0.00174 | -0.00230 |
| 6 | learned_weights | 7 | paired | +0.00622 | +0.00131 |
| 6 | stacking | 7 | paired | +0.03225 | +0.01611 |
| 6 | threshold | 7 | paired | +0.00936 | -0.00684 |
| 6 | top_k | 7 | paired | -0.00174 | -0.00230 |
| 8 | – | 1 | paired | -0.10111 | -0.08545 |
| 9 | – | 4 | paired | +0.02126 | +0.03728 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00522 | +0.00129 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.07097 | -0.03520 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04770 | -0.03370 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03401 | -0.00310 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01056 | +0.00033 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01169 | -0.01069 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01169 | -0.01069 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02121 | +0.01906 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00797 | -0.01543 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01169 | -0.01069 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01169 | -0.01069 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01169 | -0.01069 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00799 | -0.01220 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5108 | 151.8558 | – | – | – |
| 2 | – | – | 0.0469 | 37.5716 | – | 2531328 | – |
| 3 | – | – | 4.1312 | – | backward_elimination 44.8860, best_party 31.3770, cost_aware 44.0405, diversity_selection 45.0624, dynamic_selection 342.8081, equal_weights 339.3153, exhaustive_selection 40.2372, forward_selection 40.3239, learned_weights 317.5862, stacking 313.0527, threshold 36.6763, top_k 38.4157 | 26759168 | – |
| 4 | – | – | 0.7743 | 267.0322 | – | – | – |
| 5 | – | – | 1.9665 | – | backward_elimination 16.8587, best_party 11.3471, cost_aware 11.6934, diversity_selection 16.6171, dynamic_selection 356.2044, equal_weights 317.1848, exhaustive_selection 19.4703, forward_selection 19.5546, learned_weights 315.6793, stacking 319.4538, threshold 20.2385, top_k 19.3433 | 24739840 | – |
| 6 | – | – | 1.4922 | – | backward_elimination 87.3972, best_party 7.4130, cost_aware 6.9475, diversity_selection 88.3184, dynamic_selection 311.0903, equal_weights 316.6596, exhaustive_selection 89.5551, forward_selection 90.9676, learned_weights 303.4457, stacking 293.0823, threshold 15.3865, top_k 83.3617 | 24526848 | – |
| 7 | – | – | 0.7890 | 398.2579 | – | – | – |
| 8 | – | – | 0.1318 | 12.8105 | – | 3100672 | – |
| 9 | – | – | 0.1222 | 27.9038 | – | 3391488 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

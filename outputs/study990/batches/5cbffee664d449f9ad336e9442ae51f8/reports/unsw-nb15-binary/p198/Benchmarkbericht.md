# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87377 | 0.88281 |
| 2 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87377 | 0.88281 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87377 | 0.88281 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87377 | 0.88281 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87377 | 0.88281 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88263 | 0.89147 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88078 | 0.88952 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87377 | 0.88281 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87377 | 0.88281 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87377 | 0.88281 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88490 | 0.89378 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87080 | 0.87933 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87377 | 0.88281 |
| 4 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87085 | 0.87995 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80790 | 0.81656 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84637 | 0.85478 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87085 | 0.87995 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89251 | 0.90257 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87085 | 0.87995 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87085 | 0.87995 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87085 | 0.87995 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87645 | 0.88541 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87667 | 0.88597 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87085 | 0.87995 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87085 | 0.87995 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88656 | 0.89556 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86568 | 0.87630 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86482 | 0.87374 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88656 | 0.89556 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89430 | 0.90414 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88656 | 0.89556 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88656 | 0.89556 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88656 | 0.89556 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88561 | 0.89463 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89085 | 0.89998 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88656 | 0.89556 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88656 | 0.89556 |
| 7 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 8 | unsw-nb15-binary | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88039 | 0.89010 |
| 9 | unsw-nb15-binary | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86568 | 0.87630 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.00788 | +0.00782 |
| 3 | backward_elimination | 7 | paired | +0.00788 | +0.00782 |
| 3 | best_party | 7 | paired | +0.00788 | +0.00782 |
| 3 | cost_aware | 7 | paired | +0.00788 | +0.00782 |
| 3 | diversity_selection | 7 | paired | +0.00788 | +0.00782 |
| 3 | dynamic_selection | 7 | paired | +0.01674 | +0.01648 |
| 3 | equal_weights | 7 | paired | +0.01489 | +0.01454 |
| 3 | exhaustive_selection | 7 | paired | +0.00788 | +0.00782 |
| 3 | forward_selection | 7 | paired | +0.00788 | +0.00782 |
| 3 | learned_weights | 7 | paired | +0.00788 | +0.00782 |
| 3 | stacking | 7 | paired | +0.01901 | +0.01879 |
| 3 | threshold | 7 | paired | +0.00491 | +0.00435 |
| 3 | top_k | 7 | paired | +0.00788 | +0.00782 |
| 5 | backward_elimination | 4 | paired | +0.00519 | +0.00517 |
| 5 | best_party | 4 | paired | -0.05776 | -0.05822 |
| 5 | cost_aware | 4 | paired | -0.01929 | -0.02000 |
| 5 | diversity_selection | 4 | paired | +0.00519 | +0.00517 |
| 5 | dynamic_selection | 4 | paired | +0.02685 | +0.02779 |
| 5 | equal_weights | 4 | paired | +0.00519 | +0.00517 |
| 5 | exhaustive_selection | 4 | paired | +0.00519 | +0.00517 |
| 5 | forward_selection | 4 | paired | +0.00519 | +0.00517 |
| 5 | learned_weights | 4 | paired | +0.01079 | +0.01064 |
| 5 | stacking | 4 | paired | +0.01102 | +0.01120 |
| 5 | threshold | 4 | paired | +0.00519 | +0.00517 |
| 5 | top_k | 4 | paired | +0.00519 | +0.00517 |
| 6 | backward_elimination | 2 | paired | +0.02146 | +0.02135 |
| 6 | best_party | 2 | paired | +0.00058 | +0.00209 |
| 6 | cost_aware | 2 | paired | -0.00028 | -0.00047 |
| 6 | diversity_selection | 2 | paired | +0.02146 | +0.02135 |
| 6 | dynamic_selection | 2 | paired | +0.02920 | +0.02992 |
| 6 | equal_weights | 2 | paired | +0.02146 | +0.02135 |
| 6 | exhaustive_selection | 2 | paired | +0.02146 | +0.02135 |
| 6 | forward_selection | 2 | paired | +0.02146 | +0.02135 |
| 6 | learned_weights | 2 | paired | +0.02051 | +0.02042 |
| 6 | stacking | 2 | paired | +0.02575 | +0.02577 |
| 6 | threshold | 2 | paired | +0.02146 | +0.02135 |
| 6 | top_k | 2 | paired | +0.02146 | +0.02135 |
| 8 | – | 4 | paired | +0.01473 | +0.01532 |
| 9 | – | 2 | paired | +0.00058 | +0.00209 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01151 | +0.01145 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02426 | +0.02473 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01385 | +0.01369 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00773 | +0.00841 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01151 | +0.01145 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01151 | +0.01145 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01643 | -0.01610 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00390 | -0.00421 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01052 | +0.01029 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01151 | +0.01145 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01151 | +0.01145 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01306 | +0.01296 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01859 | +0.01858 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1079 | 54.6261 | – | 3149824 | – |
| 2 | – | – | 0.5730 | 200.8121 | – | – | – |
| 3 | – | – | 1.7254 | – | backward_elimination 50.0769, best_party 54.1503, cost_aware 49.2835, diversity_selection 51.2515, dynamic_selection 257.3732, equal_weights 254.0589, exhaustive_selection 51.6182, forward_selection 56.3833, learned_weights 253.1380, stacking 246.0551, threshold 238.7417, top_k 58.2392 | 25530368 | – |
| 4 | – | – | 0.4745 | 205.5044 | – | – | – |
| 5 | – | – | 1.1576 | – | backward_elimination 290.4024, best_party 56.8134, cost_aware 232.7438, diversity_selection 267.9530, dynamic_selection 283.5235, equal_weights 244.2850, exhaustive_selection 209.4262, forward_selection 289.3019, learned_weights 270.1266, stacking 282.1891, threshold 283.4033, top_k 277.1122 | 27017216 | – |
| 6 | – | – | 1.1854 | – | backward_elimination 288.2880, best_party 53.0616, cost_aware 230.2024, diversity_selection 274.2554, dynamic_selection 287.7110, equal_weights 286.6925, exhaustive_selection 276.9079, forward_selection 282.6131, learned_weights 267.8083, stacking 278.0387, threshold 291.7756, top_k 290.4759 | 24788992 | – |
| 7 | – | – | 0.6047 | 218.5403 | – | – | – |
| 8 | – | – | 0.3457 | 161.9679 | – | 3371008 | – |
| 9 | – | – | 0.1574 | 56.5158 | – | 4259840 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

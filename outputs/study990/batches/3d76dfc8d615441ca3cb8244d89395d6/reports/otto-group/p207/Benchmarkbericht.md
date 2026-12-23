# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60259 | 0.71671 |
| 1 | otto-group | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48397 | 0.57660 |
| 1 | otto-group | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58627 | 0.69910 |
| 1 | otto-group | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60259 | 0.71671 |
| 1 | otto-group | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.56441 | 0.71170 |
| 1 | otto-group | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59593 | 0.72172 |
| 1 | otto-group | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60259 | 0.71671 |
| 1 | otto-group | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60259 | 0.71671 |
| 1 | otto-group | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60408 | 0.72269 |
| 1 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67100 | 0.74943 |
| 1 | otto-group | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.56451 | 0.66710 |
| 1 | otto-group | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60259 | 0.71671 |
| 2 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 3 | otto-group | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60369 | 0.73037 |
| 3 | otto-group | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50714 | 0.58331 |
| 3 | otto-group | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59631 | 0.71517 |
| 3 | otto-group | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60369 | 0.73037 |
| 3 | otto-group | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.56865 | 0.72132 |
| 3 | otto-group | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60369 | 0.73037 |
| 3 | otto-group | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60369 | 0.73037 |
| 3 | otto-group | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60369 | 0.73037 |
| 3 | otto-group | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60360 | 0.72334 |
| 3 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67751 | 0.75703 |
| 3 | otto-group | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50714 | 0.58331 |
| 3 | otto-group | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60369 | 0.73037 |
| 4 | otto-group | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58898 | 0.71728 |
| 4 | otto-group | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46395 | 0.56779 |
| 4 | otto-group | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57335 | 0.69352 |
| 4 | otto-group | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58898 | 0.71728 |
| 4 | otto-group | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.55793 | 0.71162 |
| 4 | otto-group | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58898 | 0.71728 |
| 4 | otto-group | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58898 | 0.71728 |
| 4 | otto-group | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58898 | 0.71728 |
| 4 | otto-group | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59236 | 0.71873 |
| 4 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.66532 | 0.74733 |
| 4 | otto-group | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57335 | 0.69352 |
| 4 | otto-group | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58898 | 0.71728 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46395 | 0.56779 |
| 7 | otto-group | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37444 | 0.50057 |
| 8 | otto-group | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44407 | 0.56303 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.10496 | -0.05082 |
| 1 | best_party | 9 | paired | -0.22358 | -0.19093 |
| 1 | cost_aware | 9 | paired | -0.12128 | -0.06844 |
| 1 | diversity_selection | 9 | paired | -0.10496 | -0.05082 |
| 1 | dynamic_selection | 9 | paired | -0.14314 | -0.05583 |
| 1 | equal_weights | 9 | paired | -0.11162 | -0.04581 |
| 1 | exhaustive_selection | 9 | paired | -0.10496 | -0.05082 |
| 1 | forward_selection | 9 | paired | -0.10496 | -0.05082 |
| 1 | learned_weights | 9 | paired | -0.10347 | -0.04484 |
| 1 | stacking | 9 | paired | -0.03655 | -0.01810 |
| 1 | threshold | 9 | paired | -0.14304 | -0.10044 |
| 1 | top_k | 9 | paired | -0.10496 | -0.05082 |
| 3 | backward_elimination | 2 | paired | -0.10316 | -0.03693 |
| 3 | best_party | 2 | paired | -0.19971 | -0.18399 |
| 3 | cost_aware | 2 | paired | -0.11054 | -0.05212 |
| 3 | diversity_selection | 2 | paired | -0.10316 | -0.03693 |
| 3 | dynamic_selection | 2 | paired | -0.13820 | -0.04598 |
| 3 | equal_weights | 2 | paired | -0.10316 | -0.03693 |
| 3 | exhaustive_selection | 2 | paired | -0.10316 | -0.03693 |
| 3 | forward_selection | 2 | paired | -0.10316 | -0.03693 |
| 3 | learned_weights | 2 | paired | -0.10324 | -0.04396 |
| 3 | stacking | 2 | paired | -0.02934 | -0.01026 |
| 3 | threshold | 2 | paired | -0.19971 | -0.18399 |
| 3 | top_k | 2 | paired | -0.10316 | -0.03693 |
| 4 | backward_elimination | 5 | paired | -0.11914 | -0.05026 |
| 4 | best_party | 5 | paired | -0.24417 | -0.19974 |
| 4 | cost_aware | 5 | paired | -0.13478 | -0.07401 |
| 4 | diversity_selection | 5 | paired | -0.11914 | -0.05026 |
| 4 | dynamic_selection | 5 | paired | -0.15020 | -0.05591 |
| 4 | equal_weights | 5 | paired | -0.11914 | -0.05026 |
| 4 | exhaustive_selection | 5 | paired | -0.11914 | -0.05026 |
| 4 | forward_selection | 5 | paired | -0.11914 | -0.05026 |
| 4 | learned_weights | 5 | paired | -0.11577 | -0.04880 |
| 4 | stacking | 5 | paired | -0.04281 | -0.02020 |
| 4 | threshold | 5 | paired | -0.13478 | -0.07401 |
| 4 | top_k | 5 | paired | -0.11914 | -0.05026 |
| 6 | – | 5 | paired | -0.24417 | -0.19974 |
| 7 | – | 2 | paired | -0.33241 | -0.26673 |
| 8 | – | 9 | paired | -0.26348 | -0.20451 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.28002 | -0.22366 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11131 | -0.04433 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10909 | -0.04600 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.15918 | -0.11948 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10909 | -0.04600 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10909 | -0.04600 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10909 | -0.04600 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10909 | -0.04600 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10749 | -0.04587 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.12220 | -0.06486 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03623 | -0.01619 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.22249 | -0.19155 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.14385 | -0.05257 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2943 | – | backward_elimination 12.1666, best_party 3.4493, cost_aware 9.0933, diversity_selection 11.9011, dynamic_selection 11.9089, equal_weights 17.3225, exhaustive_selection 11.4828, forward_selection 11.1426, learned_weights 15.3531, stacking 12.1503, threshold 4.4780, top_k 9.9054 | 12533760 | – |
| 2 | – | – | 0.4216 | 5.3947 | – | – | – |
| 3 | – | – | 1.5734 | – | backward_elimination 12.3300, best_party 2.4237, cost_aware 5.7703, diversity_selection 13.2102, dynamic_selection 12.8910, equal_weights 14.9483, exhaustive_selection 15.3080, forward_selection 11.3743, learned_weights 12.7408, stacking 11.7328, threshold 2.4066, top_k 14.2157 | 11329536 | – |
| 4 | – | – | 1.0851 | – | backward_elimination 11.5531, best_party 1.2957, cost_aware 10.0843, diversity_selection 15.4900, dynamic_selection 9.3204, equal_weights 11.3999, exhaustive_selection 16.2982, forward_selection 17.3253, learned_weights 14.3152, stacking 13.5051, threshold 7.3298, top_k 11.4304 | 10997760 | – |
| 5 | – | – | 0.4073 | 5.5951 | – | – | – |
| 6 | – | – | 0.0994 | 2.8030 | – | 1335296 | – |
| 7 | – | – | 0.0801 | 2.9894 | – | 1413120 | – |
| 8 | – | – | 0.0858 | 2.8016 | – | 1818624 | – |
| 9 | – | – | 0.5612 | 7.0194 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

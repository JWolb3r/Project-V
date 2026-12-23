# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58898 | 0.71728 |
| 1 | otto-group | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46395 | 0.56779 |
| 1 | otto-group | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57335 | 0.69352 |
| 1 | otto-group | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58898 | 0.71728 |
| 1 | otto-group | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.55793 | 0.71162 |
| 1 | otto-group | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58898 | 0.71728 |
| 1 | otto-group | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58898 | 0.71728 |
| 1 | otto-group | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58898 | 0.71728 |
| 1 | otto-group | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59236 | 0.71873 |
| 1 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66532 | 0.74733 |
| 1 | otto-group | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57335 | 0.69352 |
| 1 | otto-group | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58898 | 0.71728 |
| 2 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 3 | otto-group | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44407 | 0.56303 |
| 4 | otto-group | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60369 | 0.73037 |
| 4 | otto-group | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50714 | 0.58331 |
| 4 | otto-group | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59631 | 0.71517 |
| 4 | otto-group | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60369 | 0.73037 |
| 4 | otto-group | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56865 | 0.72132 |
| 4 | otto-group | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60369 | 0.73037 |
| 4 | otto-group | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60369 | 0.73037 |
| 4 | otto-group | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60369 | 0.73037 |
| 4 | otto-group | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60360 | 0.72334 |
| 4 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67751 | 0.75703 |
| 4 | otto-group | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50714 | 0.58331 |
| 4 | otto-group | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60369 | 0.73037 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37444 | 0.50057 |
| 7 | otto-group | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46395 | 0.56779 |
| 8 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |
| 9 | otto-group | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60259 | 0.71671 |
| 9 | otto-group | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48397 | 0.57660 |
| 9 | otto-group | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58627 | 0.69910 |
| 9 | otto-group | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60259 | 0.71671 |
| 9 | otto-group | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56441 | 0.71170 |
| 9 | otto-group | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59593 | 0.72172 |
| 9 | otto-group | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60259 | 0.71671 |
| 9 | otto-group | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60259 | 0.71671 |
| 9 | otto-group | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60408 | 0.72269 |
| 9 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67100 | 0.74943 |
| 9 | otto-group | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56451 | 0.66710 |
| 9 | otto-group | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60259 | 0.71671 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.11914 | -0.05026 |
| 1 | best_party | 5 | paired | -0.24417 | -0.19974 |
| 1 | cost_aware | 5 | paired | -0.13478 | -0.07401 |
| 1 | diversity_selection | 5 | paired | -0.11914 | -0.05026 |
| 1 | dynamic_selection | 5 | paired | -0.15020 | -0.05591 |
| 1 | equal_weights | 5 | paired | -0.11914 | -0.05026 |
| 1 | exhaustive_selection | 5 | paired | -0.11914 | -0.05026 |
| 1 | forward_selection | 5 | paired | -0.11914 | -0.05026 |
| 1 | learned_weights | 5 | paired | -0.11577 | -0.04880 |
| 1 | stacking | 5 | paired | -0.04281 | -0.02020 |
| 1 | threshold | 5 | paired | -0.13478 | -0.07401 |
| 1 | top_k | 5 | paired | -0.11914 | -0.05026 |
| 3 | – | 8 | paired | -0.26348 | -0.20451 |
| 4 | backward_elimination | 2 | paired | -0.10316 | -0.03693 |
| 4 | best_party | 2 | paired | -0.19971 | -0.18399 |
| 4 | cost_aware | 2 | paired | -0.11054 | -0.05212 |
| 4 | diversity_selection | 2 | paired | -0.10316 | -0.03693 |
| 4 | dynamic_selection | 2 | paired | -0.13820 | -0.04598 |
| 4 | equal_weights | 2 | paired | -0.10316 | -0.03693 |
| 4 | exhaustive_selection | 2 | paired | -0.10316 | -0.03693 |
| 4 | forward_selection | 2 | paired | -0.10316 | -0.03693 |
| 4 | learned_weights | 2 | paired | -0.10324 | -0.04396 |
| 4 | stacking | 2 | paired | -0.02934 | -0.01026 |
| 4 | threshold | 2 | paired | -0.19971 | -0.18399 |
| 4 | top_k | 2 | paired | -0.10316 | -0.03693 |
| 6 | – | 2 | paired | -0.33241 | -0.26673 |
| 7 | – | 5 | paired | -0.24417 | -0.19974 |
| 9 | backward_elimination | 8 | paired | -0.10496 | -0.05082 |
| 9 | best_party | 8 | paired | -0.22358 | -0.19093 |
| 9 | cost_aware | 8 | paired | -0.12128 | -0.06844 |
| 9 | diversity_selection | 8 | paired | -0.10496 | -0.05082 |
| 9 | dynamic_selection | 8 | paired | -0.14314 | -0.05583 |
| 9 | equal_weights | 8 | paired | -0.11162 | -0.04581 |
| 9 | exhaustive_selection | 8 | paired | -0.10496 | -0.05082 |
| 9 | forward_selection | 8 | paired | -0.10496 | -0.05082 |
| 9 | learned_weights | 8 | paired | -0.10347 | -0.04484 |
| 9 | stacking | 8 | paired | -0.03655 | -0.01810 |
| 9 | threshold | 8 | paired | -0.14304 | -0.10044 |
| 9 | top_k | 8 | paired | -0.10496 | -0.05082 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10909 | -0.04600 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10909 | -0.04600 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.22249 | -0.19155 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03623 | -0.01619 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.11131 | -0.04433 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10749 | -0.04587 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.28002 | -0.22366 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.14385 | -0.05257 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10909 | -0.04600 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10909 | -0.04600 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.12220 | -0.06486 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.15918 | -0.11948 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10909 | -0.04600 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5401 | – | backward_elimination 11.5058, best_party 3.5218, cost_aware 5.4375, diversity_selection 12.7196, dynamic_selection 14.2607, equal_weights 13.9434, exhaustive_selection 15.0888, forward_selection 14.3046, learned_weights 16.0266, stacking 12.1260, threshold 8.5716, top_k 12.2955 | 11300864 | – |
| 2 | – | – | 0.4147 | 4.9782 | – | – | – |
| 3 | – | – | 0.0561 | 3.6291 | – | 1204224 | – |
| 4 | – | – | 1.3654 | – | backward_elimination 14.0111, best_party 3.2422, cost_aware 8.9628, diversity_selection 15.1386, dynamic_selection 12.0228, equal_weights 13.2365, exhaustive_selection 13.0608, forward_selection 17.0913, learned_weights 13.6145, stacking 14.7761, threshold 3.5482, top_k 11.4722 | 11190272 | – |
| 5 | – | – | 0.2644 | 7.6895 | – | – | – |
| 6 | – | – | 0.0561 | 2.1825 | – | 1708032 | – |
| 7 | – | – | 0.0401 | 3.1819 | – | 1499136 | – |
| 8 | – | – | 0.2986 | 4.9434 | – | – | – |
| 9 | – | – | 1.2468 | – | backward_elimination 8.9315, best_party 2.7539, cost_aware 7.7940, diversity_selection 9.1624, dynamic_selection 13.3452, equal_weights 13.7128, exhaustive_selection 12.9680, forward_selection 11.7888, learned_weights 17.4716, stacking 13.9398, threshold 6.0061, top_k 9.1686 | 12279808 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

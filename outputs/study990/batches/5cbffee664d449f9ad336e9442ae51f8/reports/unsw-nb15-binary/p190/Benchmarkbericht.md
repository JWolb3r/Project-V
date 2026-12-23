# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 2 | unsw-nb15-binary | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86598 | 0.87574 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86078 | 0.86939 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85437 | 0.86388 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85437 | 0.86388 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86078 | 0.86939 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88423 | 0.89368 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86078 | 0.86939 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86078 | 0.86939 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86078 | 0.86939 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86040 | 0.86966 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87168 | 0.88114 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86078 | 0.86939 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86078 | 0.86939 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81774 | 0.82510 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.78144 | 0.78844 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.78144 | 0.78844 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81774 | 0.82510 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88156 | 0.89087 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81774 | 0.82510 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81774 | 0.82510 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81774 | 0.82510 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.80092 | 0.80827 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88167 | 0.89119 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81774 | 0.82510 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81774 | 0.82510 |
| 5 | unsw-nb15-binary | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87316 | 0.88302 |
| 6 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85250 | 0.86078 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83205 | 0.84121 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83205 | 0.84121 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85250 | 0.86078 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88038 | 0.89002 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85250 | 0.86078 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85250 | 0.86078 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85250 | 0.86078 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84526 | 0.85438 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86209 | 0.87151 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85250 | 0.86078 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85250 | 0.86078 |
| 8 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 9 | unsw-nb15-binary | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87218 | 0.88205 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00088 | +0.00153 |
| 3 | backward_elimination | 1 | paired | -0.00432 | -0.00482 |
| 3 | best_party | 1 | paired | -0.01073 | -0.01033 |
| 3 | cost_aware | 1 | paired | -0.01073 | -0.01033 |
| 3 | diversity_selection | 1 | paired | -0.00432 | -0.00482 |
| 3 | dynamic_selection | 1 | paired | +0.01913 | +0.01947 |
| 3 | equal_weights | 1 | paired | -0.00432 | -0.00482 |
| 3 | exhaustive_selection | 1 | paired | -0.00432 | -0.00482 |
| 3 | forward_selection | 1 | paired | -0.00432 | -0.00482 |
| 3 | learned_weights | 1 | paired | -0.00470 | -0.00455 |
| 3 | stacking | 1 | paired | +0.00658 | +0.00693 |
| 3 | threshold | 1 | paired | -0.00432 | -0.00482 |
| 3 | top_k | 1 | paired | -0.00432 | -0.00482 |
| 4 | backward_elimination | 6 | paired | -0.04792 | -0.04967 |
| 4 | best_party | 6 | paired | -0.08422 | -0.08633 |
| 4 | cost_aware | 6 | paired | -0.08422 | -0.08633 |
| 4 | diversity_selection | 6 | paired | -0.04792 | -0.04967 |
| 4 | dynamic_selection | 6 | paired | +0.01590 | +0.01609 |
| 4 | equal_weights | 6 | paired | -0.04792 | -0.04967 |
| 4 | exhaustive_selection | 6 | paired | -0.04792 | -0.04967 |
| 4 | forward_selection | 6 | paired | -0.04792 | -0.04967 |
| 4 | learned_weights | 6 | paired | -0.06474 | -0.06651 |
| 4 | stacking | 6 | paired | +0.01602 | +0.01642 |
| 4 | threshold | 6 | paired | -0.04792 | -0.04967 |
| 4 | top_k | 6 | paired | -0.04792 | -0.04967 |
| 5 | – | 6 | paired | +0.00750 | +0.00824 |
| 7 | backward_elimination | 8 | paired | -0.01339 | -0.01421 |
| 7 | best_party | 8 | paired | -0.03384 | -0.03377 |
| 7 | cost_aware | 8 | paired | -0.03384 | -0.03377 |
| 7 | diversity_selection | 8 | paired | -0.01339 | -0.01421 |
| 7 | dynamic_selection | 8 | paired | +0.01449 | +0.01503 |
| 7 | equal_weights | 8 | paired | -0.01339 | -0.01421 |
| 7 | exhaustive_selection | 8 | paired | -0.01339 | -0.01421 |
| 7 | forward_selection | 8 | paired | -0.01339 | -0.01421 |
| 7 | learned_weights | 8 | paired | -0.02063 | -0.02061 |
| 7 | stacking | 8 | paired | -0.00380 | -0.00348 |
| 7 | threshold | 8 | paired | -0.01339 | -0.01421 |
| 7 | top_k | 8 | paired | -0.01339 | -0.01421 |
| 9 | – | 8 | paired | +0.00629 | +0.00706 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02188 | -0.02290 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04293 | -0.04348 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04293 | -0.04348 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02188 | -0.02290 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02188 | -0.02290 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02188 | -0.02290 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02188 | -0.02290 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02188 | -0.02290 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01650 | +0.01687 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03002 | -0.03056 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00627 | +0.00662 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00489 | +0.00561 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02188 | -0.02290 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6752 | 208.1041 | – | – | – |
| 2 | – | – | 0.1530 | 69.3231 | – | 3649536 | – |
| 3 | – | – | 1.0828 | – | backward_elimination 238.9957, best_party 166.7752, cost_aware 174.2397, diversity_selection 238.9438, dynamic_selection 230.5569, equal_weights 239.5365, exhaustive_selection 231.8871, forward_selection 240.7677, learned_weights 230.7312, stacking 229.6616, threshold 255.9198, top_k 235.6728 | 23343104 | – |
| 4 | – | – | 1.0032 | – | backward_elimination 238.0309, best_party 56.6343, cost_aware 60.1488, diversity_selection 239.6224, dynamic_selection 237.5642, equal_weights 226.5237, exhaustive_selection 244.5756, forward_selection 236.1139, learned_weights 241.5606, stacking 240.2649, threshold 234.1474, top_k 231.9526 | 26165248 | – |
| 5 | – | – | 0.3500 | 190.3014 | – | 2883584 | – |
| 6 | – | – | 0.5146 | 203.2584 | – | – | – |
| 7 | – | – | 1.0488 | – | backward_elimination 230.8809, best_party 61.4801, cost_aware 65.8258, diversity_selection 240.1664, dynamic_selection 247.2672, equal_weights 235.5476, exhaustive_selection 244.9094, forward_selection 217.1529, learned_weights 239.0481, stacking 237.6442, threshold 246.2918, top_k 236.1160 | 25104384 | – |
| 8 | – | – | 0.6239 | 221.2549 | – | – | – |
| 9 | – | – | 0.2950 | 180.9187 | – | 3964928 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

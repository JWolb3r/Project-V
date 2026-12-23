# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64383 | 0.88654 |
| 2 | bank-marketing | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64383 | 0.88654 |
| 2 | bank-marketing | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64383 | 0.88654 |
| 2 | bank-marketing | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64383 | 0.88654 |
| 2 | bank-marketing | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50707 | 0.88422 |
| 2 | bank-marketing | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54731 | 0.88687 |
| 2 | bank-marketing | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64383 | 0.88654 |
| 2 | bank-marketing | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64383 | 0.88654 |
| 2 | bank-marketing | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59217 | 0.88809 |
| 2 | bank-marketing | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59198 | 0.88842 |
| 2 | bank-marketing | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64383 | 0.88654 |
| 2 | bank-marketing | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64383 | 0.88654 |
| 3 | bank-marketing | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64383 | 0.88654 |
| 4 | bank-marketing | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64084 | 0.88389 |
| 5 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61379 | 0.88522 |
| 5 | bank-marketing | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61379 | 0.88522 |
| 5 | bank-marketing | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61379 | 0.88522 |
| 5 | bank-marketing | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61379 | 0.88522 |
| 5 | bank-marketing | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.52477 | 0.88599 |
| 5 | bank-marketing | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54978 | 0.88654 |
| 5 | bank-marketing | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61379 | 0.88522 |
| 5 | bank-marketing | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61379 | 0.88522 |
| 5 | bank-marketing | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57656 | 0.88765 |
| 5 | bank-marketing | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55085 | 0.88698 |
| 5 | bank-marketing | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54978 | 0.88654 |
| 5 | bank-marketing | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61379 | 0.88522 |
| 6 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 7 | bank-marketing | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61379 | 0.88522 |
| 8 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64084 | 0.88389 |
| 8 | bank-marketing | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64084 | 0.88389 |
| 8 | bank-marketing | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64084 | 0.88389 |
| 8 | bank-marketing | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64084 | 0.88389 |
| 8 | bank-marketing | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.53364 | 0.88776 |
| 8 | bank-marketing | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.56363 | 0.88853 |
| 8 | bank-marketing | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64084 | 0.88389 |
| 8 | bank-marketing | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64084 | 0.88389 |
| 8 | bank-marketing | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60826 | 0.88853 |
| 8 | bank-marketing | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58625 | 0.88787 |
| 8 | bank-marketing | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64084 | 0.88389 |
| 8 | bank-marketing | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64084 | 0.88389 |
| 9 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.02992 | +0.00000 |
| 2 | best_party | 9 | paired | +0.02992 | +0.00000 |
| 2 | cost_aware | 9 | paired | +0.02992 | +0.00000 |
| 2 | diversity_selection | 9 | paired | +0.02992 | +0.00000 |
| 2 | dynamic_selection | 9 | paired | -0.10684 | -0.00232 |
| 2 | equal_weights | 9 | paired | -0.06660 | +0.00033 |
| 2 | exhaustive_selection | 9 | paired | +0.02992 | +0.00000 |
| 2 | forward_selection | 9 | paired | +0.02992 | +0.00000 |
| 2 | learned_weights | 9 | paired | -0.02174 | +0.00155 |
| 2 | stacking | 9 | paired | -0.02193 | +0.00188 |
| 2 | threshold | 9 | paired | +0.02992 | +0.00000 |
| 2 | top_k | 9 | paired | +0.02992 | +0.00000 |
| 3 | – | 9 | paired | +0.02992 | +0.00000 |
| 4 | – | 6 | paired | +0.01445 | -0.00321 |
| 5 | backward_elimination | 1 | paired | -0.00105 | +0.00033 |
| 5 | best_party | 1 | paired | -0.00105 | +0.00033 |
| 5 | cost_aware | 1 | paired | -0.00105 | +0.00033 |
| 5 | diversity_selection | 1 | paired | -0.00105 | +0.00033 |
| 5 | dynamic_selection | 1 | paired | -0.09007 | +0.00111 |
| 5 | equal_weights | 1 | paired | -0.06506 | +0.00166 |
| 5 | exhaustive_selection | 1 | paired | -0.00105 | +0.00033 |
| 5 | forward_selection | 1 | paired | -0.00105 | +0.00033 |
| 5 | learned_weights | 1 | paired | -0.03827 | +0.00276 |
| 5 | stacking | 1 | paired | -0.06398 | +0.00210 |
| 5 | threshold | 1 | paired | -0.06506 | +0.00166 |
| 5 | top_k | 1 | paired | -0.00105 | +0.00033 |
| 7 | – | 1 | paired | -0.00105 | +0.00033 |
| 8 | backward_elimination | 6 | paired | +0.01445 | -0.00321 |
| 8 | best_party | 6 | paired | +0.01445 | -0.00321 |
| 8 | cost_aware | 6 | paired | +0.01445 | -0.00321 |
| 8 | diversity_selection | 6 | paired | +0.01445 | -0.00321 |
| 8 | dynamic_selection | 6 | paired | -0.09275 | +0.00066 |
| 8 | equal_weights | 6 | paired | -0.06276 | +0.00144 |
| 8 | exhaustive_selection | 6 | paired | +0.01445 | -0.00321 |
| 8 | forward_selection | 6 | paired | +0.01445 | -0.00321 |
| 8 | learned_weights | 6 | paired | -0.01814 | +0.00144 |
| 8 | stacking | 6 | paired | -0.04015 | +0.00077 |
| 8 | threshold | 6 | paired | +0.01445 | -0.00321 |
| 8 | top_k | 6 | paired | +0.01445 | -0.00321 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.09655 | -0.00018 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01444 | -0.00096 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06481 | +0.00114 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01444 | -0.00096 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04202 | +0.00159 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02605 | +0.00192 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01444 | -0.00096 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01444 | -0.00096 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01444 | -0.00096 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01444 | -0.00096 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01444 | -0.00096 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01444 | -0.00096 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00690 | -0.00052 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1304 | 1.2348 | – | – | – |
| 2 | – | – | 0.1475 | – | backward_elimination 1.0042, best_party 0.9965, cost_aware 0.9647, diversity_selection 0.6768, dynamic_selection 1.9708, equal_weights 1.8415, exhaustive_selection 0.6433, forward_selection 0.6182, learned_weights 1.5165, stacking 1.9475, threshold 0.7498, top_k 0.9597 | 5550080 | – |
| 3 | – | – | 0.0251 | 0.9131 | – | 516096 | – |
| 4 | – | – | 0.0298 | 0.8897 | – | 20480 | – |
| 5 | – | – | 0.2031 | – | backward_elimination 0.7498, best_party 0.8840, cost_aware 1.1478, diversity_selection 1.1607, dynamic_selection 1.4236, equal_weights 1.4243, exhaustive_selection 1.1681, forward_selection 1.1737, learned_weights 1.4888, stacking 1.4789, threshold 1.4483, top_k 1.1843 | 5771264 | – |
| 6 | – | – | 0.1320 | 1.2823 | – | – | – |
| 7 | – | – | 0.0320 | 1.1189 | – | 811008 | – |
| 8 | – | – | 0.1481 | – | backward_elimination 1.0110, best_party 1.0078, cost_aware 1.0555, diversity_selection 1.1953, dynamic_selection 2.1594, equal_weights 1.8830, exhaustive_selection 1.1623, forward_selection 1.1233, learned_weights 1.9446, stacking 2.1282, threshold 0.9884, top_k 1.1570 | 5472256 | – |
| 9 | – | – | 0.1287 | 1.2453 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

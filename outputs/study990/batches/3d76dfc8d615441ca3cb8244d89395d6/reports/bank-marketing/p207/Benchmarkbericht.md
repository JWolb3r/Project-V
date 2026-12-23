# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57460 | 0.89174 |
| 1 | bank-marketing | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58410 | 0.88267 |
| 1 | bank-marketing | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58410 | 0.88267 |
| 1 | bank-marketing | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58410 | 0.88267 |
| 1 | bank-marketing | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48878 | 0.88488 |
| 1 | bank-marketing | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52254 | 0.88721 |
| 1 | bank-marketing | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58410 | 0.88267 |
| 1 | bank-marketing | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58410 | 0.88267 |
| 1 | bank-marketing | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52649 | 0.88732 |
| 1 | bank-marketing | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59331 | 0.89163 |
| 1 | bank-marketing | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52254 | 0.88721 |
| 1 | bank-marketing | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58410 | 0.88267 |
| 2 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 3 | bank-marketing | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.56858 | 0.88897 |
| 4 | bank-marketing | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.56853 | 0.88201 |
| 5 | bank-marketing | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60370 | 0.88820 |
| 6 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 7 | bank-marketing | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57213 | 0.88997 |
| 7 | bank-marketing | knn | 123 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60370 | 0.88820 |
| 7 | bank-marketing | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60370 | 0.88820 |
| 7 | bank-marketing | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60370 | 0.88820 |
| 7 | bank-marketing | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48382 | 0.88367 |
| 7 | bank-marketing | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52254 | 0.88721 |
| 7 | bank-marketing | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60370 | 0.88820 |
| 7 | bank-marketing | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60370 | 0.88820 |
| 7 | bank-marketing | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.54053 | 0.88897 |
| 7 | bank-marketing | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59836 | 0.89108 |
| 7 | bank-marketing | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57213 | 0.88997 |
| 7 | bank-marketing | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60370 | 0.88820 |
| 8 | bank-marketing | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57990 | 0.88853 |
| 8 | bank-marketing | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57990 | 0.88853 |
| 8 | bank-marketing | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57990 | 0.88853 |
| 8 | bank-marketing | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57990 | 0.88853 |
| 8 | bank-marketing | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47841 | 0.88367 |
| 8 | bank-marketing | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51193 | 0.88687 |
| 8 | bank-marketing | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57990 | 0.88853 |
| 8 | bank-marketing | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57990 | 0.88853 |
| 8 | bank-marketing | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51489 | 0.88643 |
| 8 | bank-marketing | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57352 | 0.88886 |
| 8 | bank-marketing | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51193 | 0.88687 |
| 8 | bank-marketing | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57990 | 0.88853 |
| 9 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.04024 | +0.00686 |
| 1 | best_party | 2 | paired | -0.03073 | -0.00221 |
| 1 | cost_aware | 2 | paired | -0.03073 | -0.00221 |
| 1 | diversity_selection | 2 | paired | -0.03073 | -0.00221 |
| 1 | dynamic_selection | 2 | paired | -0.12605 | +0.00000 |
| 1 | equal_weights | 2 | paired | -0.09230 | +0.00232 |
| 1 | exhaustive_selection | 2 | paired | -0.03073 | -0.00221 |
| 1 | forward_selection | 2 | paired | -0.03073 | -0.00221 |
| 1 | learned_weights | 2 | paired | -0.08834 | +0.00243 |
| 1 | stacking | 2 | paired | -0.02152 | +0.00675 |
| 1 | threshold | 2 | paired | -0.09230 | +0.00232 |
| 1 | top_k | 2 | paired | -0.03073 | -0.00221 |
| 3 | – | 2 | paired | -0.04625 | +0.00409 |
| 4 | – | 9 | paired | -0.04539 | -0.00453 |
| 5 | – | 6 | paired | -0.02269 | +0.00111 |
| 7 | backward_elimination | 6 | paired | -0.05426 | +0.00288 |
| 7 | best_party | 6 | paired | -0.02269 | +0.00111 |
| 7 | cost_aware | 6 | paired | -0.02269 | +0.00111 |
| 7 | diversity_selection | 6 | paired | -0.02269 | +0.00111 |
| 7 | dynamic_selection | 6 | paired | -0.14257 | -0.00343 |
| 7 | equal_weights | 6 | paired | -0.10386 | +0.00011 |
| 7 | exhaustive_selection | 6 | paired | -0.02269 | +0.00111 |
| 7 | forward_selection | 6 | paired | -0.02269 | +0.00111 |
| 7 | learned_weights | 6 | paired | -0.08586 | +0.00188 |
| 7 | stacking | 6 | paired | -0.02803 | +0.00398 |
| 7 | threshold | 6 | paired | -0.05426 | +0.00288 |
| 7 | top_k | 6 | paired | -0.02269 | +0.00111 |
| 8 | backward_elimination | 9 | paired | -0.03401 | +0.00199 |
| 8 | best_party | 9 | paired | -0.03401 | +0.00199 |
| 8 | cost_aware | 9 | paired | -0.03401 | +0.00199 |
| 8 | diversity_selection | 9 | paired | -0.03401 | +0.00199 |
| 8 | dynamic_selection | 9 | paired | -0.13550 | -0.00288 |
| 8 | equal_weights | 9 | paired | -0.10198 | +0.00033 |
| 8 | exhaustive_selection | 9 | paired | -0.03401 | +0.00199 |
| 8 | forward_selection | 9 | paired | -0.03401 | +0.00199 |
| 8 | learned_weights | 9 | paired | -0.09902 | -0.00011 |
| 8 | stacking | 9 | paired | -0.04039 | +0.00232 |
| 8 | threshold | 9 | paired | -0.10198 | +0.00033 |
| 8 | top_k | 9 | paired | -0.03401 | +0.00199 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.13471 | -0.00210 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02915 | +0.00029 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.09108 | +0.00140 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.08284 | +0.00184 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.09938 | +0.00092 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02915 | +0.00029 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02915 | +0.00029 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04284 | +0.00391 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03811 | +0.00022 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02915 | +0.00029 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02915 | +0.00029 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02998 | +0.00435 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02915 | +0.00029 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6599 | – | backward_elimination 2.1152, best_party 0.4330, cost_aware 0.4268, diversity_selection 0.4485, dynamic_selection 2.3500, equal_weights 2.2835, exhaustive_selection 0.4249, forward_selection 0.4267, learned_weights 2.4854, stacking 3.1994, threshold 2.6605, top_k 0.4276 | 5492736 | – |
| 2 | – | – | 0.1850 | 1.5240 | – | – | – |
| 3 | – | – | 0.0401 | 1.3841 | – | 454656 | – |
| 4 | – | – | 0.0339 | 0.6346 | – | 102400 | – |
| 5 | – | – | 0.0315 | 1.6579 | – | 102400 | – |
| 6 | – | – | 0.1838 | 1.7189 | – | – | – |
| 7 | – | – | 0.7659 | – | backward_elimination 2.3847, best_party 1.5051, cost_aware 1.4608, diversity_selection 1.4279, dynamic_selection 3.1034, equal_weights 2.2138, exhaustive_selection 1.1519, forward_selection 1.3085, learned_weights 3.0825, stacking 3.6253, threshold 2.6033, top_k 1.6320 | 5341184 | – |
| 8 | – | – | 0.6207 | – | backward_elimination 1.4586, best_party 1.2404, cost_aware 1.1279, diversity_selection 1.2312, dynamic_selection 3.2494, equal_weights 3.8066, exhaustive_selection 1.1393, forward_selection 1.1027, learned_weights 3.7556, stacking 3.9264, threshold 3.4929, top_k 0.8896 | 5967872 | – |
| 9 | – | – | 0.1646 | 1.6638 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

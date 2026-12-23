# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61000 | 0.88157 |
| 2 | bank-marketing | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61000 | 0.88157 |
| 2 | bank-marketing | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61000 | 0.88157 |
| 2 | bank-marketing | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61000 | 0.88157 |
| 2 | bank-marketing | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48765 | 0.88433 |
| 2 | bank-marketing | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51763 | 0.88577 |
| 2 | bank-marketing | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61000 | 0.88157 |
| 2 | bank-marketing | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61000 | 0.88157 |
| 2 | bank-marketing | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54681 | 0.88709 |
| 2 | bank-marketing | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55777 | 0.88721 |
| 2 | bank-marketing | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61000 | 0.88157 |
| 2 | bank-marketing | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61000 | 0.88157 |
| 3 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60889 | 0.88267 |
| 3 | bank-marketing | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60889 | 0.88267 |
| 3 | bank-marketing | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60889 | 0.88267 |
| 3 | bank-marketing | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60889 | 0.88267 |
| 3 | bank-marketing | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48583 | 0.88422 |
| 3 | bank-marketing | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51352 | 0.88555 |
| 3 | bank-marketing | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60889 | 0.88267 |
| 3 | bank-marketing | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60889 | 0.88267 |
| 3 | bank-marketing | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.53772 | 0.88732 |
| 3 | bank-marketing | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56234 | 0.88787 |
| 3 | bank-marketing | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.53395 | 0.88721 |
| 3 | bank-marketing | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60889 | 0.88267 |
| 4 | bank-marketing | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60889 | 0.88267 |
| 5 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61245 | 0.88245 |
| 5 | bank-marketing | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61245 | 0.88245 |
| 5 | bank-marketing | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61245 | 0.88245 |
| 5 | bank-marketing | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61245 | 0.88245 |
| 5 | bank-marketing | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51254 | 0.88654 |
| 5 | bank-marketing | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55342 | 0.88909 |
| 5 | bank-marketing | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61245 | 0.88245 |
| 5 | bank-marketing | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61245 | 0.88245 |
| 5 | bank-marketing | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56721 | 0.89019 |
| 5 | bank-marketing | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58215 | 0.89008 |
| 5 | bank-marketing | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58672 | 0.89152 |
| 5 | bank-marketing | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61245 | 0.88245 |
| 6 | bank-marketing | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61000 | 0.88157 |
| 7 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 8 | bank-marketing | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61245 | 0.88245 |
| 9 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.00391 | -0.00498 |
| 2 | best_party | 9 | paired | -0.00391 | -0.00498 |
| 2 | cost_aware | 9 | paired | -0.00391 | -0.00498 |
| 2 | diversity_selection | 9 | paired | -0.00391 | -0.00498 |
| 2 | dynamic_selection | 9 | paired | -0.12626 | -0.00221 |
| 2 | equal_weights | 9 | paired | -0.09628 | -0.00077 |
| 2 | exhaustive_selection | 9 | paired | -0.00391 | -0.00498 |
| 2 | forward_selection | 9 | paired | -0.00391 | -0.00498 |
| 2 | learned_weights | 9 | paired | -0.06711 | +0.00055 |
| 2 | stacking | 9 | paired | -0.05614 | +0.00066 |
| 2 | threshold | 9 | paired | -0.00391 | -0.00498 |
| 2 | top_k | 9 | paired | -0.00391 | -0.00498 |
| 3 | backward_elimination | 1 | paired | -0.00595 | -0.00221 |
| 3 | best_party | 1 | paired | -0.00595 | -0.00221 |
| 3 | cost_aware | 1 | paired | -0.00595 | -0.00221 |
| 3 | diversity_selection | 1 | paired | -0.00595 | -0.00221 |
| 3 | dynamic_selection | 1 | paired | -0.12900 | -0.00066 |
| 3 | equal_weights | 1 | paired | -0.10131 | +0.00066 |
| 3 | exhaustive_selection | 1 | paired | -0.00595 | -0.00221 |
| 3 | forward_selection | 1 | paired | -0.00595 | -0.00221 |
| 3 | learned_weights | 1 | paired | -0.07711 | +0.00243 |
| 3 | stacking | 1 | paired | -0.05249 | +0.00299 |
| 3 | threshold | 1 | paired | -0.08088 | +0.00232 |
| 3 | top_k | 1 | paired | -0.00595 | -0.00221 |
| 4 | – | 1 | paired | -0.00595 | -0.00221 |
| 5 | backward_elimination | 7 | paired | -0.01395 | -0.00464 |
| 5 | best_party | 7 | paired | -0.01395 | -0.00464 |
| 5 | cost_aware | 7 | paired | -0.01395 | -0.00464 |
| 5 | diversity_selection | 7 | paired | -0.01395 | -0.00464 |
| 5 | dynamic_selection | 7 | paired | -0.11385 | -0.00055 |
| 5 | equal_weights | 7 | paired | -0.07297 | +0.00199 |
| 5 | exhaustive_selection | 7 | paired | -0.01395 | -0.00464 |
| 5 | forward_selection | 7 | paired | -0.01395 | -0.00464 |
| 5 | learned_weights | 7 | paired | -0.05918 | +0.00310 |
| 5 | stacking | 7 | paired | -0.04425 | +0.00299 |
| 5 | threshold | 7 | paired | -0.03968 | +0.00442 |
| 5 | top_k | 7 | paired | -0.01395 | -0.00464 |
| 6 | – | 9 | paired | -0.00391 | -0.00498 |
| 8 | – | 7 | paired | -0.01395 | -0.00464 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00793 | -0.00394 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06780 | +0.00203 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00793 | -0.00394 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00793 | -0.00394 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.12304 | -0.00114 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00793 | -0.00394 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05096 | +0.00221 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00793 | -0.00394 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00793 | -0.00394 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.09019 | +0.00063 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.04149 | +0.00059 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00793 | -0.00394 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00793 | -0.00394 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2168 | 1.6516 | – | – | – |
| 2 | – | – | 0.2403 | – | backward_elimination 1.1388, best_party 0.8171, cost_aware 0.9039, diversity_selection 0.9331, dynamic_selection 2.7384, equal_weights 2.7177, exhaustive_selection 0.8795, forward_selection 0.8694, learned_weights 2.5932, stacking 2.4572, threshold 0.7838, top_k 0.9790 | 6348800 | – |
| 3 | – | – | 0.2703 | – | backward_elimination 1.0345, best_party 0.9375, cost_aware 1.0287, diversity_selection 0.9296, dynamic_selection 2.9723, equal_weights 3.1393, exhaustive_selection 0.7655, forward_selection 0.7219, learned_weights 3.2610, stacking 2.3679, threshold 2.0248, top_k 0.6887 | 6062080 | – |
| 4 | – | – | 0.0337 | 1.1127 | – | 28672 | – |
| 5 | – | – | 0.2119 | – | backward_elimination 0.7286, best_party 0.6962, cost_aware 0.7291, diversity_selection 0.9547, dynamic_selection 3.1531, equal_weights 2.7192, exhaustive_selection 1.0198, forward_selection 1.0829, learned_weights 3.2491, stacking 2.1967, threshold 2.0013, top_k 0.9788 | 6021120 | – |
| 6 | – | – | 0.0250 | 0.9087 | – | 737280 | – |
| 7 | – | – | 0.1276 | 1.4182 | – | – | – |
| 8 | – | – | 0.0351 | 1.1005 | – | 151552 | – |
| 9 | – | – | 0.1610 | 1.3209 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

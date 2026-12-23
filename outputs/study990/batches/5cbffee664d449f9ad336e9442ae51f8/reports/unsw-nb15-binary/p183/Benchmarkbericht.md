# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 2 | unsw-nb15-binary | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86841 | 0.87751 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86781 | 0.87694 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86781 | 0.87694 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86781 | 0.87694 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85303 | 0.86130 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86867 | 0.87780 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85303 | 0.86130 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86781 | 0.87694 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86781 | 0.87694 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86781 | 0.87694 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86811 | 0.87723 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86781 | 0.87694 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86781 | 0.87694 |
| 4 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 5 | unsw-nb15-binary | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86781 | 0.87694 |
| 6 | unsw-nb15-binary | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 7 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86842 | 0.87754 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86811 | 0.87723 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86811 | 0.87723 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86842 | 0.87754 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86818 | 0.87730 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86842 | 0.87754 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86842 | 0.87754 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86842 | 0.87754 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86811 | 0.87723 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86819 | 0.87730 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86811 | 0.87723 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86842 | 0.87754 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86841 | 0.87751 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86841 | 0.87751 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86841 | 0.87751 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85359 | 0.86183 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86893 | 0.87803 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85359 | 0.86183 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86841 | 0.87751 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86841 | 0.87751 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86841 | 0.87751 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86856 | 0.87766 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86841 | 0.87751 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86841 | 0.87751 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | +0.00252 | +0.00253 |
| 3 | backward_elimination | 4 | paired | +0.00215 | +0.00216 |
| 3 | best_party | 4 | paired | +0.00215 | +0.00216 |
| 3 | cost_aware | 4 | paired | +0.00215 | +0.00216 |
| 3 | diversity_selection | 4 | paired | -0.01263 | -0.01348 |
| 3 | dynamic_selection | 4 | paired | +0.00301 | +0.00302 |
| 3 | equal_weights | 4 | paired | -0.01263 | -0.01348 |
| 3 | exhaustive_selection | 4 | paired | +0.00215 | +0.00216 |
| 3 | forward_selection | 4 | paired | +0.00215 | +0.00216 |
| 3 | learned_weights | 4 | paired | +0.00215 | +0.00216 |
| 3 | stacking | 4 | paired | +0.00245 | +0.00246 |
| 3 | threshold | 4 | paired | +0.00215 | +0.00216 |
| 3 | top_k | 4 | paired | +0.00215 | +0.00216 |
| 5 | – | 4 | paired | +0.00215 | +0.00216 |
| 6 | – | 1 | paired | -0.46012 | -0.19359 |
| 8 | backward_elimination | 1 | paired | +0.00332 | +0.00332 |
| 8 | best_party | 1 | paired | +0.00301 | +0.00302 |
| 8 | cost_aware | 1 | paired | +0.00301 | +0.00302 |
| 8 | diversity_selection | 1 | paired | +0.00332 | +0.00332 |
| 8 | dynamic_selection | 1 | paired | +0.00308 | +0.00309 |
| 8 | equal_weights | 1 | paired | +0.00332 | +0.00332 |
| 8 | exhaustive_selection | 1 | paired | +0.00332 | +0.00332 |
| 8 | forward_selection | 1 | paired | +0.00332 | +0.00332 |
| 8 | learned_weights | 1 | paired | +0.00301 | +0.00302 |
| 8 | stacking | 1 | paired | +0.00309 | +0.00309 |
| 8 | threshold | 1 | paired | +0.00301 | +0.00302 |
| 8 | top_k | 1 | paired | +0.00332 | +0.00332 |
| 9 | backward_elimination | 7 | paired | +0.00252 | +0.00253 |
| 9 | best_party | 7 | paired | +0.00252 | +0.00253 |
| 9 | cost_aware | 7 | paired | +0.00252 | +0.00253 |
| 9 | diversity_selection | 7 | paired | -0.01231 | -0.01316 |
| 9 | dynamic_selection | 7 | paired | +0.00304 | +0.00305 |
| 9 | equal_weights | 7 | paired | -0.01231 | -0.01316 |
| 9 | exhaustive_selection | 7 | paired | +0.00252 | +0.00253 |
| 9 | forward_selection | 7 | paired | +0.00252 | +0.00253 |
| 9 | learned_weights | 7 | paired | +0.00252 | +0.00253 |
| 9 | stacking | 7 | paired | +0.00267 | +0.00267 |
| 9 | threshold | 7 | paired | +0.00252 | +0.00253 |
| 9 | top_k | 7 | paired | +0.00252 | +0.00253 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00267 | +0.00267 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00267 | +0.00267 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00721 | -0.00777 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00305 | +0.00305 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00721 | -0.00777 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.15181 | -0.06297 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00267 | +0.00267 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00267 | +0.00267 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00256 | +0.00257 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00256 | +0.00257 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00256 | +0.00257 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00256 | +0.00257 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00273 | +0.00274 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6045 | 207.9476 | – | – | – |
| 2 | – | – | 0.2802 | 123.8214 | – | 3641344 | – |
| 3 | – | – | 1.1339 | – | backward_elimination 115.4409, best_party 116.0553, cost_aware 117.7415, diversity_selection 238.1214, dynamic_selection 244.8123, equal_weights 229.5343, exhaustive_selection 120.6599, forward_selection 121.6883, learned_weights 239.1989, stacking 238.1177, threshold 116.4871, top_k 121.0716 | 26402816 | – |
| 4 | – | – | 0.5429 | 207.5863 | – | – | – |
| 5 | – | – | 0.3714 | 120.2515 | – | 3313664 | – |
| 6 | – | – | 0.1746 | 119.0458 | – | 3944448 | – |
| 7 | – | – | 0.5288 | 202.2608 | – | – | – |
| 8 | – | – | 1.0187 | – | backward_elimination 227.5966, best_party 118.9199, cost_aware 121.4453, diversity_selection 224.7403, dynamic_selection 233.9047, equal_weights 223.6015, exhaustive_selection 250.1819, forward_selection 235.1411, learned_weights 248.4230, stacking 233.3587, threshold 116.7660, top_k 236.8188 | 23691264 | – |
| 9 | – | – | 1.0813 | – | backward_elimination 115.4786, best_party 130.3066, cost_aware 118.6401, diversity_selection 237.5671, dynamic_selection 242.3108, equal_weights 239.9007, exhaustive_selection 119.3118, forward_selection 128.1201, learned_weights 252.6597, stacking 228.9095, threshold 115.3820, top_k 120.6918 | 26206208 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62971 | 0.88544 |
| 3 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62276 | 0.88676 |
| 3 | bank-marketing | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62276 | 0.88676 |
| 3 | bank-marketing | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62276 | 0.88676 |
| 3 | bank-marketing | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62276 | 0.88676 |
| 3 | bank-marketing | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51591 | 0.88555 |
| 3 | bank-marketing | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54257 | 0.88455 |
| 3 | bank-marketing | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62276 | 0.88676 |
| 3 | bank-marketing | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62276 | 0.88676 |
| 3 | bank-marketing | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58250 | 0.88544 |
| 3 | bank-marketing | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54880 | 0.88621 |
| 3 | bank-marketing | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54257 | 0.88455 |
| 3 | bank-marketing | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62276 | 0.88676 |
| 4 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60418 | 0.87980 |
| 4 | bank-marketing | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60418 | 0.87980 |
| 4 | bank-marketing | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60418 | 0.87980 |
| 4 | bank-marketing | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60418 | 0.87980 |
| 4 | bank-marketing | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52215 | 0.88555 |
| 4 | bank-marketing | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.53837 | 0.88455 |
| 4 | bank-marketing | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60418 | 0.87980 |
| 4 | bank-marketing | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60418 | 0.87980 |
| 4 | bank-marketing | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57189 | 0.88665 |
| 4 | bank-marketing | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54039 | 0.88444 |
| 4 | bank-marketing | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.53837 | 0.88455 |
| 4 | bank-marketing | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60418 | 0.87980 |
| 5 | bank-marketing | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60418 | 0.87980 |
| 6 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 7 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 8 | bank-marketing | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62276 | 0.88676 |
| 9 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62971 | 0.88544 |
| 9 | bank-marketing | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62971 | 0.88544 |
| 9 | bank-marketing | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62971 | 0.88544 |
| 9 | bank-marketing | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62971 | 0.88544 |
| 9 | bank-marketing | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54261 | 0.88798 |
| 9 | bank-marketing | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57329 | 0.88864 |
| 9 | bank-marketing | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62971 | 0.88544 |
| 9 | bank-marketing | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62971 | 0.88544 |
| 9 | bank-marketing | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60120 | 0.89019 |
| 9 | bank-marketing | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58711 | 0.88920 |
| 9 | bank-marketing | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57329 | 0.88864 |
| 9 | bank-marketing | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62971 | 0.88544 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.01488 | +0.00055 |
| 3 | backward_elimination | 6 | paired | -0.00364 | -0.00033 |
| 3 | best_party | 6 | paired | -0.00364 | -0.00033 |
| 3 | cost_aware | 6 | paired | -0.00364 | -0.00033 |
| 3 | diversity_selection | 6 | paired | -0.00364 | -0.00033 |
| 3 | dynamic_selection | 6 | paired | -0.11048 | -0.00155 |
| 3 | equal_weights | 6 | paired | -0.08382 | -0.00254 |
| 3 | exhaustive_selection | 6 | paired | -0.00364 | -0.00033 |
| 3 | forward_selection | 6 | paired | -0.00364 | -0.00033 |
| 3 | learned_weights | 6 | paired | -0.04389 | -0.00166 |
| 3 | stacking | 6 | paired | -0.07759 | -0.00088 |
| 3 | threshold | 6 | paired | -0.08382 | -0.00254 |
| 3 | top_k | 6 | paired | -0.00364 | -0.00033 |
| 4 | backward_elimination | 7 | paired | -0.00973 | -0.00675 |
| 4 | best_party | 7 | paired | -0.00973 | -0.00675 |
| 4 | cost_aware | 7 | paired | -0.00973 | -0.00675 |
| 4 | diversity_selection | 7 | paired | -0.00973 | -0.00675 |
| 4 | dynamic_selection | 7 | paired | -0.09176 | -0.00100 |
| 4 | equal_weights | 7 | paired | -0.07554 | -0.00199 |
| 4 | exhaustive_selection | 7 | paired | -0.00973 | -0.00675 |
| 4 | forward_selection | 7 | paired | -0.00973 | -0.00675 |
| 4 | learned_weights | 7 | paired | -0.04202 | +0.00011 |
| 4 | stacking | 7 | paired | -0.07352 | -0.00210 |
| 4 | threshold | 7 | paired | -0.07554 | -0.00199 |
| 4 | top_k | 7 | paired | -0.00973 | -0.00675 |
| 5 | – | 7 | paired | -0.00973 | -0.00675 |
| 8 | – | 6 | paired | -0.00364 | -0.00033 |
| 9 | backward_elimination | 1 | paired | +0.01488 | +0.00055 |
| 9 | best_party | 1 | paired | +0.01488 | +0.00055 |
| 9 | cost_aware | 1 | paired | +0.01488 | +0.00055 |
| 9 | diversity_selection | 1 | paired | +0.01488 | +0.00055 |
| 9 | dynamic_selection | 1 | paired | -0.07223 | +0.00310 |
| 9 | equal_weights | 1 | paired | -0.04154 | +0.00376 |
| 9 | exhaustive_selection | 1 | paired | +0.01488 | +0.00055 |
| 9 | forward_selection | 1 | paired | +0.01488 | +0.00055 |
| 9 | learned_weights | 1 | paired | -0.01363 | +0.00531 |
| 9 | stacking | 1 | paired | -0.02772 | +0.00431 |
| 9 | threshold | 1 | paired | -0.04154 | +0.00376 |
| 9 | top_k | 1 | paired | +0.01488 | +0.00055 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00050 | -0.00217 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03318 | +0.00125 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00050 | -0.00217 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00050 | -0.00217 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00050 | -0.00217 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05961 | +0.00044 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06697 | -0.00026 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00050 | -0.00217 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00050 | -0.00217 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00050 | -0.00217 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06697 | -0.00026 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.09149 | +0.00018 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00050 | -0.00217 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1348 | 1.3257 | – | – | – |
| 2 | – | – | 0.0298 | 0.9454 | – | 1105920 | – |
| 3 | – | – | 0.1650 | – | backward_elimination 0.7630, best_party 0.6506, cost_aware 0.6462, diversity_selection 0.6790, dynamic_selection 1.9041, equal_weights 1.9527, exhaustive_selection 0.9674, forward_selection 0.9689, learned_weights 1.9601, stacking 1.9655, threshold 1.9301, top_k 0.9664 | 5398528 | – |
| 4 | – | – | 0.1829 | – | backward_elimination 0.6409, best_party 0.6379, cost_aware 0.6542, diversity_selection 0.6485, dynamic_selection 1.3124, equal_weights 1.3287, exhaustive_selection 0.6254, forward_selection 0.6383, learned_weights 1.3152, stacking 1.2978, threshold 1.3526, top_k 0.6658 | 5816320 | – |
| 5 | – | – | 0.0276 | 1.0294 | – | 45056 | – |
| 6 | – | – | 0.1392 | 1.3184 | – | – | – |
| 7 | – | – | 0.1343 | 1.2309 | – | – | – |
| 8 | – | – | 0.1692 | 0.9837 | – | 495616 | – |
| 9 | – | – | 0.1634 | – | backward_elimination 0.6530, best_party 0.6630, cost_aware 0.7645, diversity_selection 0.7306, dynamic_selection 1.3242, equal_weights 1.3273, exhaustive_selection 0.8419, forward_selection 0.8511, learned_weights 2.3514, stacking 2.3217, threshold 2.0892, top_k 1.1543 | 5890048 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

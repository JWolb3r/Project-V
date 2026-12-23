# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61213 | 0.87935 |
| 1 | bank-marketing | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61213 | 0.87935 |
| 1 | bank-marketing | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61213 | 0.87935 |
| 1 | bank-marketing | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61213 | 0.87935 |
| 1 | bank-marketing | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.52246 | 0.88599 |
| 1 | bank-marketing | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56153 | 0.88909 |
| 1 | bank-marketing | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61213 | 0.87935 |
| 1 | bank-marketing | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61213 | 0.87935 |
| 1 | bank-marketing | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58192 | 0.88931 |
| 1 | bank-marketing | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56153 | 0.88909 |
| 1 | bank-marketing | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56153 | 0.88909 |
| 1 | bank-marketing | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61213 | 0.87935 |
| 2 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 3 | bank-marketing | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61213 | 0.87935 |
| 4 | bank-marketing | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60285 | 0.88975 |
| 4 | bank-marketing | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60285 | 0.88975 |
| 4 | bank-marketing | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60285 | 0.88975 |
| 4 | bank-marketing | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60285 | 0.88975 |
| 4 | bank-marketing | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.52661 | 0.88643 |
| 4 | bank-marketing | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55906 | 0.88787 |
| 4 | bank-marketing | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60285 | 0.88975 |
| 4 | bank-marketing | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60285 | 0.88975 |
| 4 | bank-marketing | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58298 | 0.88698 |
| 4 | bank-marketing | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60224 | 0.88831 |
| 4 | bank-marketing | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55906 | 0.88787 |
| 4 | bank-marketing | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60285 | 0.88975 |
| 5 | bank-marketing | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58711 | 0.88190 |
| 6 | bank-marketing | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59559 | 0.87913 |
| 7 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 8 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60250 | 0.88134 |
| 8 | bank-marketing | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60250 | 0.88134 |
| 8 | bank-marketing | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60250 | 0.88134 |
| 8 | bank-marketing | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60250 | 0.88134 |
| 8 | bank-marketing | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51837 | 0.88687 |
| 8 | bank-marketing | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55223 | 0.88853 |
| 8 | bank-marketing | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60250 | 0.88134 |
| 8 | bank-marketing | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60250 | 0.88134 |
| 8 | bank-marketing | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58000 | 0.88920 |
| 8 | bank-marketing | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58000 | 0.88920 |
| 8 | bank-marketing | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55223 | 0.88853 |
| 8 | bank-marketing | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60250 | 0.88134 |
| 9 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00179 | -0.00719 |
| 1 | best_party | 9 | paired | -0.00179 | -0.00719 |
| 1 | cost_aware | 9 | paired | -0.00179 | -0.00719 |
| 1 | diversity_selection | 9 | paired | -0.00179 | -0.00719 |
| 1 | dynamic_selection | 9 | paired | -0.09145 | -0.00055 |
| 1 | equal_weights | 9 | paired | -0.05238 | +0.00254 |
| 1 | exhaustive_selection | 9 | paired | -0.00179 | -0.00719 |
| 1 | forward_selection | 9 | paired | -0.00179 | -0.00719 |
| 1 | learned_weights | 9 | paired | -0.03199 | +0.00276 |
| 1 | stacking | 9 | paired | -0.05238 | +0.00254 |
| 1 | threshold | 9 | paired | -0.05238 | +0.00254 |
| 1 | top_k | 9 | paired | -0.00179 | -0.00719 |
| 3 | – | 9 | paired | -0.00179 | -0.00719 |
| 4 | backward_elimination | 7 | paired | -0.02355 | +0.00265 |
| 4 | best_party | 7 | paired | -0.02355 | +0.00265 |
| 4 | cost_aware | 7 | paired | -0.02355 | +0.00265 |
| 4 | diversity_selection | 7 | paired | -0.02355 | +0.00265 |
| 4 | dynamic_selection | 7 | paired | -0.09978 | -0.00066 |
| 4 | equal_weights | 7 | paired | -0.06734 | +0.00077 |
| 4 | exhaustive_selection | 7 | paired | -0.02355 | +0.00265 |
| 4 | forward_selection | 7 | paired | -0.02355 | +0.00265 |
| 4 | learned_weights | 7 | paired | -0.04341 | -0.00011 |
| 4 | stacking | 7 | paired | -0.02415 | +0.00122 |
| 4 | threshold | 7 | paired | -0.06734 | +0.00077 |
| 4 | top_k | 7 | paired | -0.02355 | +0.00265 |
| 5 | – | 2 | paired | -0.02772 | -0.00299 |
| 6 | – | 7 | paired | -0.03080 | -0.00796 |
| 8 | backward_elimination | 2 | paired | -0.01233 | -0.00354 |
| 8 | best_party | 2 | paired | -0.01233 | -0.00354 |
| 8 | cost_aware | 2 | paired | -0.01233 | -0.00354 |
| 8 | diversity_selection | 2 | paired | -0.01233 | -0.00354 |
| 8 | dynamic_selection | 2 | paired | -0.09646 | +0.00199 |
| 8 | equal_weights | 2 | paired | -0.06260 | +0.00365 |
| 8 | exhaustive_selection | 2 | paired | -0.01233 | -0.00354 |
| 8 | forward_selection | 2 | paired | -0.01233 | -0.00354 |
| 8 | learned_weights | 2 | paired | -0.03484 | +0.00431 |
| 8 | stacking | 2 | paired | -0.03484 | +0.00431 |
| 8 | threshold | 2 | paired | -0.06260 | +0.00365 |
| 8 | top_k | 2 | paired | -0.01233 | -0.00354 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.09590 | +0.00026 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01256 | -0.00269 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06077 | +0.00232 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03675 | +0.00232 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01256 | -0.00269 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03712 | +0.00269 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01256 | -0.00269 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01256 | -0.00269 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06077 | +0.00232 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02010 | -0.00605 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01256 | -0.00269 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01256 | -0.00269 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01256 | -0.00269 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1641 | – | backward_elimination 0.8431, best_party 0.6342, cost_aware 0.6467, diversity_selection 0.6552, dynamic_selection 1.7267, equal_weights 1.9369, exhaustive_selection 0.9611, forward_selection 0.9671, learned_weights 1.9636, stacking 1.9332, threshold 1.9257, top_k 0.9561 | 5591040 | – |
| 2 | – | – | 0.1546 | 1.1069 | – | – | – |
| 3 | – | – | 0.0257 | 0.9984 | – | 184320 | – |
| 4 | – | – | 0.1524 | – | backward_elimination 0.9436, best_party 0.9352, cost_aware 0.9400, diversity_selection 0.9448, dynamic_selection 2.0254, equal_weights 2.0335, exhaustive_selection 0.9374, forward_selection 0.9248, learned_weights 1.9825, stacking 2.0438, threshold 1.9507, top_k 0.9735 | 6074368 | – |
| 5 | – | – | 0.0259 | 0.8697 | – | 589824 | – |
| 6 | – | – | 0.0331 | 1.0676 | – | 1069056 | – |
| 7 | – | – | 0.1327 | 1.3477 | – | – | – |
| 8 | – | – | 0.1468 | – | backward_elimination 1.2639, best_party 1.2690, cost_aware 1.3213, diversity_selection 1.4086, dynamic_selection 1.9130, equal_weights 2.3307, exhaustive_selection 1.0550, forward_selection 1.1716, learned_weights 2.2295, stacking 2.1396, threshold 2.0399, top_k 0.9003 | 5652480 | – |
| 9 | – | – | 0.1477 | 1.3529 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

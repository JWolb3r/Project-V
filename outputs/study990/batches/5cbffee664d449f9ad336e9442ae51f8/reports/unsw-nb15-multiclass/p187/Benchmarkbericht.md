# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38947 | 0.72342 |
| 1 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40485 | 0.72559 |
| 1 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40485 | 0.72559 |
| 1 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38947 | 0.72342 |
| 1 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37224 | 0.71770 |
| 1 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38947 | 0.72342 |
| 1 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38947 | 0.72342 |
| 1 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38947 | 0.72342 |
| 1 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40327 | 0.73082 |
| 1 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.39725 | 0.74066 |
| 1 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38947 | 0.72342 |
| 1 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38947 | 0.72342 |
| 2 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36824 | 0.70440 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38668 | 0.70467 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38668 | 0.70467 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36824 | 0.70440 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33925 | 0.69305 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36824 | 0.70440 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36824 | 0.70440 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36824 | 0.70440 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36453 | 0.70226 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36609 | 0.71916 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36824 | 0.70440 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36824 | 0.70440 |
| 4 | unsw-nb15-multiclass | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38668 | 0.70467 |
| 5 | unsw-nb15-multiclass | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40485 | 0.72559 |
| 6 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 7 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 8 | unsw-nb15-multiclass | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40532 | 0.72058 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40532 | 0.72058 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40532 | 0.72058 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40532 | 0.72058 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40532 | 0.72058 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36173 | 0.71703 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.39178 | 0.72300 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40532 | 0.72058 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40532 | 0.72058 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40580 | 0.72480 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.39452 | 0.73415 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40532 | 0.72058 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40532 | 0.72058 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.00492 | +0.00516 |
| 1 | best_party | 7 | paired | +0.02030 | +0.00733 |
| 1 | cost_aware | 7 | paired | +0.02030 | +0.00733 |
| 1 | diversity_selection | 7 | paired | +0.00492 | +0.00516 |
| 1 | dynamic_selection | 7 | paired | -0.01231 | -0.00056 |
| 1 | equal_weights | 7 | paired | +0.00492 | +0.00516 |
| 1 | exhaustive_selection | 7 | paired | +0.00492 | +0.00516 |
| 1 | forward_selection | 7 | paired | +0.00492 | +0.00516 |
| 1 | learned_weights | 7 | paired | +0.01872 | +0.01256 |
| 1 | stacking | 7 | paired | +0.01270 | +0.02240 |
| 1 | threshold | 7 | paired | +0.00492 | +0.00516 |
| 1 | top_k | 7 | paired | +0.00492 | +0.00516 |
| 3 | backward_elimination | 2 | paired | -0.02305 | -0.01439 |
| 3 | best_party | 2 | paired | -0.00461 | -0.01413 |
| 3 | cost_aware | 2 | paired | -0.00461 | -0.01413 |
| 3 | diversity_selection | 2 | paired | -0.02305 | -0.01439 |
| 3 | dynamic_selection | 2 | paired | -0.05204 | -0.02575 |
| 3 | equal_weights | 2 | paired | -0.02305 | -0.01439 |
| 3 | exhaustive_selection | 2 | paired | -0.02305 | -0.01439 |
| 3 | forward_selection | 2 | paired | -0.02305 | -0.01439 |
| 3 | learned_weights | 2 | paired | -0.02677 | -0.01654 |
| 3 | stacking | 2 | paired | -0.02521 | +0.00037 |
| 3 | threshold | 2 | paired | -0.02305 | -0.01439 |
| 3 | top_k | 2 | paired | -0.02305 | -0.01439 |
| 4 | – | 2 | paired | -0.00461 | -0.01413 |
| 5 | – | 7 | paired | +0.02030 | +0.00733 |
| 8 | – | 6 | paired | +0.01865 | +0.00175 |
| 9 | backward_elimination | 6 | paired | +0.01865 | +0.00175 |
| 9 | best_party | 6 | paired | +0.01865 | +0.00175 |
| 9 | cost_aware | 6 | paired | +0.01865 | +0.00175 |
| 9 | diversity_selection | 6 | paired | +0.01865 | +0.00175 |
| 9 | dynamic_selection | 6 | paired | -0.02494 | -0.00181 |
| 9 | equal_weights | 6 | paired | +0.00511 | +0.00417 |
| 9 | exhaustive_selection | 6 | paired | +0.01865 | +0.00175 |
| 9 | forward_selection | 6 | paired | +0.01865 | +0.00175 |
| 9 | learned_weights | 6 | paired | +0.01913 | +0.00597 |
| 9 | stacking | 6 | paired | +0.00784 | +0.01531 |
| 9 | threshold | 6 | paired | +0.01865 | +0.00175 |
| 9 | top_k | 6 | paired | +0.01865 | +0.00175 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00156 | +0.01269 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01145 | -0.00168 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02977 | -0.00937 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00017 | -0.00249 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00017 | -0.00249 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00017 | -0.00249 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01145 | -0.00168 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00017 | -0.00249 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01145 | -0.00168 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00370 | +0.00066 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00017 | -0.00249 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00434 | -0.00169 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00017 | -0.00249 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0791 | – | backward_elimination 238.4719, best_party 121.6260, cost_aware 122.1008, diversity_selection 251.4344, dynamic_selection 252.2394, equal_weights 236.2454, exhaustive_selection 239.3256, forward_selection 219.9196, learned_weights 186.7854, stacking 202.7776, threshold 244.5473, top_k 233.6633 | 25346048 | – |
| 2 | – | – | 0.5309 | 199.6551 | – | – | – |
| 3 | – | – | 1.1693 | – | backward_elimination 247.5436, best_party 123.4552, cost_aware 116.8350, diversity_selection 244.4884, dynamic_selection 245.4283, equal_weights 243.5049, exhaustive_selection 232.3672, forward_selection 239.4484, learned_weights 238.2948, stacking 236.8713, threshold 245.2369, top_k 244.0921 | 23920640 | – |
| 4 | – | – | 0.2074 | 117.7945 | – | 3571712 | – |
| 5 | – | – | 0.1844 | 114.3139 | – | 2826240 | – |
| 6 | – | – | 0.5670 | 203.7028 | – | – | – |
| 7 | – | – | 0.5880 | 216.5459 | – | – | – |
| 8 | – | – | 0.2188 | 118.5715 | – | 3502080 | – |
| 9 | – | – | 1.1536 | – | backward_elimination 119.1790, best_party 119.3805, cost_aware 118.8083, diversity_selection 113.6275, dynamic_selection 239.2122, equal_weights 252.3300, exhaustive_selection 124.7502, forward_selection 117.4821, learned_weights 247.0713, stacking 245.1044, threshold 127.5626, top_k 122.0488 | 25985024 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

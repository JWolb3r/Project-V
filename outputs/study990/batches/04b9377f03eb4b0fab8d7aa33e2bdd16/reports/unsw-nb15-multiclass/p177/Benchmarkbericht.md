# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24961 | 0.66774 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24961 | 0.66774 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24961 | 0.66774 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24961 | 0.66774 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19787 | 0.59433 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.22998 | 0.66148 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24961 | 0.66774 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24961 | 0.66774 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23723 | 0.68241 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34900 | 0.72236 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24961 | 0.66774 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24961 | 0.66774 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25768 | 0.65478 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25768 | 0.65478 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25768 | 0.65478 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25768 | 0.65478 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.22710 | 0.65746 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23267 | 0.66930 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25768 | 0.65478 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25768 | 0.65478 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24378 | 0.69959 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30995 | 0.72349 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24382 | 0.69988 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25768 | 0.65478 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23776 | 0.67842 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.20515 | 0.61176 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.21553 | 0.63223 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29492 | 0.71586 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29492 | 0.71586 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29492 | 0.71586 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29492 | 0.71586 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23274 | 0.66956 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24208 | 0.69279 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29492 | 0.71586 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29492 | 0.71586 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29171 | 0.71636 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35037 | 0.73958 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29492 | 0.71586 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29492 | 0.71586 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | +0.00462 | -0.03324 |
| 2 | best_party | 8 | paired | +0.00462 | -0.03324 |
| 2 | cost_aware | 8 | paired | +0.00462 | -0.03324 |
| 2 | diversity_selection | 8 | paired | +0.00462 | -0.03324 |
| 2 | dynamic_selection | 8 | paired | -0.04712 | -0.10665 |
| 2 | equal_weights | 8 | paired | -0.01501 | -0.03950 |
| 2 | exhaustive_selection | 8 | paired | +0.00462 | -0.03324 |
| 2 | forward_selection | 8 | paired | +0.00462 | -0.03324 |
| 2 | learned_weights | 8 | paired | -0.00776 | -0.01856 |
| 2 | stacking | 8 | paired | +0.10401 | +0.02139 |
| 2 | threshold | 8 | paired | +0.00462 | -0.03324 |
| 2 | top_k | 8 | paired | +0.00462 | -0.03324 |
| 3 | backward_elimination | 7 | paired | -0.00823 | -0.06148 |
| 3 | best_party | 7 | paired | -0.00823 | -0.06148 |
| 3 | cost_aware | 7 | paired | -0.00823 | -0.06148 |
| 3 | diversity_selection | 7 | paired | -0.00823 | -0.06148 |
| 3 | dynamic_selection | 7 | paired | -0.03881 | -0.05881 |
| 3 | equal_weights | 7 | paired | -0.03323 | -0.04696 |
| 3 | exhaustive_selection | 7 | paired | -0.00823 | -0.06148 |
| 3 | forward_selection | 7 | paired | -0.00823 | -0.06148 |
| 3 | learned_weights | 7 | paired | -0.02213 | -0.01668 |
| 3 | stacking | 7 | paired | +0.04405 | +0.00723 |
| 3 | threshold | 7 | paired | -0.02209 | -0.01639 |
| 3 | top_k | 7 | paired | -0.00823 | -0.06148 |
| 4 | – | 1 | paired | -0.09857 | -0.05854 |
| 5 | – | 7 | paired | -0.06075 | -0.10450 |
| 6 | – | 8 | paired | -0.02946 | -0.06875 |
| 9 | backward_elimination | 1 | paired | -0.04141 | -0.02110 |
| 9 | best_party | 1 | paired | -0.04141 | -0.02110 |
| 9 | cost_aware | 1 | paired | -0.04141 | -0.02110 |
| 9 | diversity_selection | 1 | paired | -0.04141 | -0.02110 |
| 9 | dynamic_selection | 1 | paired | -0.10359 | -0.06739 |
| 9 | equal_weights | 1 | paired | -0.09425 | -0.04417 |
| 9 | exhaustive_selection | 1 | paired | -0.04141 | -0.02110 |
| 9 | forward_selection | 1 | paired | -0.04141 | -0.02110 |
| 9 | learned_weights | 1 | paired | -0.04462 | -0.02060 |
| 9 | stacking | 1 | paired | +0.01404 | +0.00262 |
| 9 | threshold | 1 | paired | -0.04141 | -0.02110 |
| 9 | top_k | 1 | paired | -0.04141 | -0.02110 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01963 | -0.02358 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06293 | -0.07727 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01501 | -0.03861 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01501 | -0.03861 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01501 | -0.03861 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06317 | -0.07762 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04750 | -0.04354 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01501 | -0.03861 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01501 | -0.03861 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02483 | -0.01861 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01501 | -0.03861 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05403 | +0.01041 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01501 | -0.03861 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 207.3649 | 1.6455 | – | – | – |
| 2 | – | – | 394.3343 | – | backward_elimination 0.7983, best_party 0.8205, cost_aware 0.8170, diversity_selection 0.7198, dynamic_selection 3.0123, equal_weights 2.9296, exhaustive_selection 0.6385, forward_selection 0.6708, learned_weights 3.0656, stacking 2.9266, threshold 0.6342, top_k 0.6536 | 24363008 | – |
| 3 | – | – | 333.3713 | – | backward_elimination 0.6685, best_party 0.6551, cost_aware 0.7544, diversity_selection 0.6642, dynamic_selection 3.3230, equal_weights 2.9012, exhaustive_selection 0.5457, forward_selection 0.6807, learned_weights 3.0877, stacking 2.8874, threshold 1.3208, top_k 0.5819 | 25509888 | – |
| 4 | – | – | 0.0433 | 1.2527 | – | 3899392 | – |
| 5 | – | – | 0.0282 | 0.8053 | – | 4489216 | – |
| 6 | – | – | 0.0354 | 1.2332 | – | 4108288 | – |
| 7 | – | – | 127.8833 | 1.4290 | – | – | – |
| 8 | – | – | 139.9432 | 1.5685 | – | – | – |
| 9 | – | – | 692.6944 | – | backward_elimination 0.5899, best_party 0.5672, cost_aware 0.5904, diversity_selection 0.5617, dynamic_selection 2.7909, equal_weights 2.7376, exhaustive_selection 0.5820, forward_selection 0.5634, learned_weights 2.7331, stacking 2.7522, threshold 0.5891, top_k 0.5388 | 25227264 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

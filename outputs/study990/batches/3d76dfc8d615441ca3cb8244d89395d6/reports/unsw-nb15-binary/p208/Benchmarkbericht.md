# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89545 | 0.90449 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.77475 | 0.78207 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82119 | 0.82902 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89545 | 0.90449 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89840 | 0.90733 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89582 | 0.90493 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89545 | 0.90449 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89545 | 0.90449 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88583 | 0.89479 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89577 | 0.90466 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89582 | 0.90493 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89066 | 0.89933 |
| 2 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 3 | unsw-nb15-binary | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88866 | 0.89814 |
| 4 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 5 | unsw-nb15-binary | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86522 | 0.87588 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89152 | 0.90052 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86525 | 0.87447 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86525 | 0.87447 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89152 | 0.90052 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89256 | 0.90177 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88758 | 0.89656 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89152 | 0.90052 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89152 | 0.90052 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86874 | 0.87786 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89438 | 0.90334 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88758 | 0.89656 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89152 | 0.90052 |
| 7 | unsw-nb15-binary | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86525 | 0.87447 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88009 | 0.88930 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86824 | 0.87788 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86824 | 0.87788 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88130 | 0.89081 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88878 | 0.89843 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88567 | 0.89523 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88009 | 0.88930 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88009 | 0.88930 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87430 | 0.88375 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88576 | 0.89504 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87779 | 0.88712 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88130 | 0.89081 |
| 9 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.02956 | +0.02951 |
| 1 | best_party | 9 | paired | -0.09114 | -0.09292 |
| 1 | cost_aware | 9 | paired | -0.04470 | -0.04597 |
| 1 | diversity_selection | 9 | paired | +0.02956 | +0.02951 |
| 1 | dynamic_selection | 9 | paired | +0.03251 | +0.03234 |
| 1 | equal_weights | 9 | paired | +0.02993 | +0.02995 |
| 1 | exhaustive_selection | 9 | paired | +0.02956 | +0.02951 |
| 1 | forward_selection | 9 | paired | +0.02956 | +0.02951 |
| 1 | learned_weights | 9 | paired | +0.01994 | +0.01980 |
| 1 | stacking | 9 | paired | +0.02988 | +0.02967 |
| 1 | threshold | 9 | paired | +0.02993 | +0.02995 |
| 1 | top_k | 9 | paired | +0.02477 | +0.02434 |
| 3 | – | 9 | paired | +0.02277 | +0.02315 |
| 5 | – | 2 | paired | +0.00012 | +0.00167 |
| 6 | backward_elimination | 4 | paired | +0.02586 | +0.02574 |
| 6 | best_party | 4 | paired | -0.00040 | -0.00030 |
| 6 | cost_aware | 4 | paired | -0.00040 | -0.00030 |
| 6 | diversity_selection | 4 | paired | +0.02586 | +0.02574 |
| 6 | dynamic_selection | 4 | paired | +0.02691 | +0.02699 |
| 6 | equal_weights | 4 | paired | +0.02192 | +0.02178 |
| 6 | exhaustive_selection | 4 | paired | +0.02586 | +0.02574 |
| 6 | forward_selection | 4 | paired | +0.02586 | +0.02574 |
| 6 | learned_weights | 4 | paired | +0.00308 | +0.00309 |
| 6 | stacking | 4 | paired | +0.02872 | +0.02856 |
| 6 | threshold | 4 | paired | +0.02192 | +0.02178 |
| 6 | top_k | 4 | paired | +0.02586 | +0.02574 |
| 7 | – | 4 | paired | -0.00040 | -0.00030 |
| 8 | backward_elimination | 2 | paired | +0.01499 | +0.01508 |
| 8 | best_party | 2 | paired | +0.00314 | +0.00367 |
| 8 | cost_aware | 2 | paired | +0.00314 | +0.00367 |
| 8 | diversity_selection | 2 | paired | +0.01620 | +0.01660 |
| 8 | dynamic_selection | 2 | paired | +0.02368 | +0.02422 |
| 8 | equal_weights | 2 | paired | +0.02057 | +0.02102 |
| 8 | exhaustive_selection | 2 | paired | +0.01499 | +0.01508 |
| 8 | forward_selection | 2 | paired | +0.01499 | +0.01508 |
| 8 | learned_weights | 2 | paired | +0.00920 | +0.00954 |
| 8 | stacking | 2 | paired | +0.02066 | +0.02083 |
| 8 | threshold | 2 | paired | +0.01269 | +0.01291 |
| 8 | top_k | 2 | paired | +0.01620 | +0.01660 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02414 | +0.02425 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02347 | +0.02345 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02387 | +0.02395 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02770 | +0.02785 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02642 | +0.02635 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02228 | +0.02223 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02947 | -0.02985 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01399 | -0.01420 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02152 | +0.02154 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00750 | +0.00817 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02347 | +0.02345 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01074 | +0.01081 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02347 | +0.02345 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.7670 | – | backward_elimination 101.9829, best_party 18.1900, cost_aware 95.5373, diversity_selection 101.0406, dynamic_selection 342.0756, equal_weights 342.2048, exhaustive_selection 105.5954, forward_selection 110.0173, learned_weights 335.9793, stacking 307.9071, threshold 310.3928, top_k 114.4011 | 25313280 | – |
| 2 | – | – | 0.6014 | 271.0933 | – | – | – |
| 3 | – | – | 0.0647 | 84.4278 | – | 2596864 | – |
| 4 | – | – | 0.9004 | 282.7160 | – | – | – |
| 5 | – | – | 0.0836 | 14.6982 | – | 3063808 | – |
| 6 | – | – | 7.0384 | – | backward_elimination 247.5073, best_party 30.7858, cost_aware 30.5233, diversity_selection 251.5983, dynamic_selection 346.4372, equal_weights 330.1484, exhaustive_selection 242.9117, forward_selection 225.3857, learned_weights 288.7553, stacking 335.4672, threshold 310.6319, top_k 229.6969 | 26800128 | – |
| 7 | – | – | 0.1671 | 38.1379 | – | 3661824 | – |
| 8 | – | – | 2.3848 | – | backward_elimination 293.4525, best_party 202.8236, cost_aware 189.2426, diversity_selection 223.4868, dynamic_selection 290.7704, equal_weights 298.1966, exhaustive_selection 238.7139, forward_selection 294.5167, learned_weights 325.5634, stacking 318.3368, threshold 333.9097, top_k 257.6126 | 23896064 | – |
| 9 | – | – | 1.0114 | 272.1613 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

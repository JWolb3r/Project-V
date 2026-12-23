# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 2 | bank-marketing | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47088 | 0.88322 |
| 2 | bank-marketing | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48234 | 0.88444 |
| 2 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48225 | 0.88422 |
| 2 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61430 | 0.89141 |
| 2 | bank-marketing | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 3 | bank-marketing | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49195 | 0.88234 |
| 4 | bank-marketing | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52474 | 0.88278 |
| 5 | bank-marketing | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 5 | bank-marketing | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 5 | bank-marketing | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 5 | bank-marketing | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 5 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47463 | 0.88334 |
| 5 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 5 | bank-marketing | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 5 | bank-marketing | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51314 | 0.88621 |
| 5 | bank-marketing | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60749 | 0.89008 |
| 5 | bank-marketing | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 5 | bank-marketing | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 6 | bank-marketing | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60492 | 0.89196 |
| 6 | bank-marketing | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60492 | 0.89196 |
| 6 | bank-marketing | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60492 | 0.89196 |
| 6 | bank-marketing | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60492 | 0.89196 |
| 6 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46991 | 0.88311 |
| 6 | bank-marketing | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47750 | 0.88367 |
| 6 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60492 | 0.89196 |
| 6 | bank-marketing | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60492 | 0.89196 |
| 6 | bank-marketing | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49586 | 0.88510 |
| 6 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60257 | 0.88997 |
| 6 | bank-marketing | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58078 | 0.89108 |
| 6 | bank-marketing | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60492 | 0.89196 |
| 7 | bank-marketing | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.53748 | 0.88168 |
| 8 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | +0.01136 | +0.00100 |
| 2 | best_party | 8 | paired | +0.01136 | +0.00100 |
| 2 | cost_aware | 8 | paired | +0.01136 | +0.00100 |
| 2 | diversity_selection | 8 | paired | +0.01136 | +0.00100 |
| 2 | dynamic_selection | 8 | paired | -0.12961 | -0.00730 |
| 2 | equal_weights | 8 | paired | -0.11815 | -0.00608 |
| 2 | exhaustive_selection | 8 | paired | +0.01136 | +0.00100 |
| 2 | forward_selection | 8 | paired | +0.01136 | +0.00100 |
| 2 | learned_weights | 8 | paired | -0.11824 | -0.00630 |
| 2 | stacking | 8 | paired | +0.01381 | +0.00088 |
| 2 | threshold | 8 | paired | +0.01136 | +0.00100 |
| 2 | top_k | 8 | paired | +0.01136 | +0.00100 |
| 3 | – | 9 | paired | -0.12791 | -0.01227 |
| 4 | – | 8 | paired | -0.07575 | -0.00774 |
| 5 | backward_elimination | 1 | paired | -0.00352 | -0.00022 |
| 5 | best_party | 1 | paired | -0.00352 | -0.00022 |
| 5 | cost_aware | 1 | paired | -0.00352 | -0.00022 |
| 5 | diversity_selection | 1 | paired | -0.00352 | -0.00022 |
| 5 | dynamic_selection | 1 | paired | -0.13896 | -0.00918 |
| 5 | equal_weights | 1 | paired | -0.13326 | -0.00885 |
| 5 | exhaustive_selection | 1 | paired | -0.00352 | -0.00022 |
| 5 | forward_selection | 1 | paired | -0.00352 | -0.00022 |
| 5 | learned_weights | 1 | paired | -0.09475 | -0.00597 |
| 5 | stacking | 1 | paired | -0.00040 | -0.00210 |
| 5 | threshold | 1 | paired | -0.00352 | -0.00022 |
| 5 | top_k | 1 | paired | -0.00352 | -0.00022 |
| 6 | backward_elimination | 9 | paired | -0.01494 | -0.00265 |
| 6 | best_party | 9 | paired | -0.01494 | -0.00265 |
| 6 | cost_aware | 9 | paired | -0.01494 | -0.00265 |
| 6 | diversity_selection | 9 | paired | -0.01494 | -0.00265 |
| 6 | dynamic_selection | 9 | paired | -0.14995 | -0.01150 |
| 6 | equal_weights | 9 | paired | -0.14236 | -0.01095 |
| 6 | exhaustive_selection | 9 | paired | -0.01494 | -0.00265 |
| 6 | forward_selection | 9 | paired | -0.01494 | -0.00265 |
| 6 | learned_weights | 9 | paired | -0.12400 | -0.00951 |
| 6 | stacking | 9 | paired | -0.01729 | -0.00464 |
| 6 | threshold | 9 | paired | -0.03908 | -0.00354 |
| 6 | top_k | 9 | paired | -0.01494 | -0.00265 |
| 7 | – | 1 | paired | -0.07041 | -0.01051 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00237 | -0.00063 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00237 | -0.00063 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00237 | -0.00063 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.09136 | -0.01017 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.11233 | -0.00726 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00129 | -0.00195 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00237 | -0.00063 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01041 | -0.00092 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00237 | -0.00063 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13126 | -0.00863 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13951 | -0.00933 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00237 | -0.00063 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00237 | -0.00063 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0436 | 0.0638 | – | – | – |
| 2 | – | – | 2.5075 | – | backward_elimination 0.0240, best_party 0.0236, cost_aware 0.0227, diversity_selection 0.0234, dynamic_selection 0.2194, equal_weights 0.2097, exhaustive_selection 0.0226, forward_selection 0.0222, learned_weights 0.2169, stacking 0.2183, threshold 0.0234, top_k 0.0235 | – | – |
| 3 | – | – | 0.0225 | 0.0527 | – | – | – |
| 4 | – | – | 0.0197 | 0.0530 | – | – | – |
| 5 | – | – | 2.4383 | – | backward_elimination 0.0236, best_party 0.0239, cost_aware 0.0232, diversity_selection 0.0226, dynamic_selection 0.1884, equal_weights 0.1937, exhaustive_selection 0.0237, forward_selection 0.0236, learned_weights 0.1973, stacking 0.2122, threshold 0.0228, top_k 0.0227 | – | – |
| 6 | – | – | 2.6748 | – | backward_elimination 0.0456, best_party 0.0465, cost_aware 0.0463, diversity_selection 0.0456, dynamic_selection 0.2196, equal_weights 0.2179, exhaustive_selection 0.0460, forward_selection 0.0452, learned_weights 0.2223, stacking 0.2193, threshold 0.0764, top_k 0.0461 | – | – |
| 7 | – | – | 0.0180 | 0.0487 | – | – | – |
| 8 | – | – | 1.0527 | 0.0618 | – | – | – |
| 9 | – | – | 1.0085 | 0.0615 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

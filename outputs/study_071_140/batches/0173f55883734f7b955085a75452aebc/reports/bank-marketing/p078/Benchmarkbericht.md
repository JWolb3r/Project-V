# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51548 | 0.88367 |
| 2 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 3 | bank-marketing | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60041 | 0.88765 |
| 3 | bank-marketing | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60041 | 0.88765 |
| 3 | bank-marketing | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60041 | 0.88765 |
| 3 | bank-marketing | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60041 | 0.88765 |
| 3 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50867 | 0.88555 |
| 3 | bank-marketing | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53690 | 0.88721 |
| 3 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60041 | 0.88765 |
| 3 | bank-marketing | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60041 | 0.88765 |
| 3 | bank-marketing | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55331 | 0.88820 |
| 3 | bank-marketing | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60603 | 0.89063 |
| 3 | bank-marketing | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.57946 | 0.89041 |
| 3 | bank-marketing | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60041 | 0.88765 |
| 4 | bank-marketing | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59900 | 0.89019 |
| 5 | bank-marketing | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60409 | 0.89218 |
| 6 | bank-marketing | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59900 | 0.89019 |
| 6 | bank-marketing | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59900 | 0.89019 |
| 6 | bank-marketing | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59900 | 0.89019 |
| 6 | bank-marketing | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59900 | 0.89019 |
| 6 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48409 | 0.88433 |
| 6 | bank-marketing | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49751 | 0.88499 |
| 6 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59900 | 0.89019 |
| 6 | bank-marketing | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59900 | 0.89019 |
| 6 | bank-marketing | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55224 | 0.88931 |
| 6 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60579 | 0.88909 |
| 6 | bank-marketing | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53055 | 0.88665 |
| 6 | bank-marketing | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59900 | 0.89019 |
| 7 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 8 | bank-marketing | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60409 | 0.89218 |
| 8 | bank-marketing | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60409 | 0.89218 |
| 8 | bank-marketing | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60409 | 0.89218 |
| 8 | bank-marketing | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60409 | 0.89218 |
| 8 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49489 | 0.88488 |
| 8 | bank-marketing | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51173 | 0.88654 |
| 8 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60409 | 0.89218 |
| 8 | bank-marketing | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60409 | 0.89218 |
| 8 | bank-marketing | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53323 | 0.88820 |
| 8 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61340 | 0.89152 |
| 8 | bank-marketing | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60409 | 0.89218 |
| 8 | bank-marketing | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60409 | 0.89218 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.10438 | -0.01095 |
| 3 | backward_elimination | 9 | paired | -0.01945 | -0.00697 |
| 3 | best_party | 9 | paired | -0.01945 | -0.00697 |
| 3 | cost_aware | 9 | paired | -0.01945 | -0.00697 |
| 3 | diversity_selection | 9 | paired | -0.01945 | -0.00697 |
| 3 | dynamic_selection | 9 | paired | -0.11119 | -0.00907 |
| 3 | equal_weights | 9 | paired | -0.08296 | -0.00741 |
| 3 | exhaustive_selection | 9 | paired | -0.01945 | -0.00697 |
| 3 | forward_selection | 9 | paired | -0.01945 | -0.00697 |
| 3 | learned_weights | 9 | paired | -0.06655 | -0.00641 |
| 3 | stacking | 9 | paired | -0.01383 | -0.00398 |
| 3 | threshold | 9 | paired | -0.04040 | -0.00420 |
| 3 | top_k | 9 | paired | -0.01945 | -0.00697 |
| 4 | – | 2 | paired | -0.00889 | -0.00199 |
| 5 | – | 7 | paired | +0.00360 | +0.00166 |
| 6 | backward_elimination | 2 | paired | -0.00889 | -0.00199 |
| 6 | best_party | 2 | paired | -0.00889 | -0.00199 |
| 6 | cost_aware | 2 | paired | -0.00889 | -0.00199 |
| 6 | diversity_selection | 2 | paired | -0.00889 | -0.00199 |
| 6 | dynamic_selection | 2 | paired | -0.12380 | -0.00785 |
| 6 | equal_weights | 2 | paired | -0.11038 | -0.00719 |
| 6 | exhaustive_selection | 2 | paired | -0.00889 | -0.00199 |
| 6 | forward_selection | 2 | paired | -0.00889 | -0.00199 |
| 6 | learned_weights | 2 | paired | -0.05565 | -0.00288 |
| 6 | stacking | 2 | paired | -0.00210 | -0.00310 |
| 6 | threshold | 2 | paired | -0.07734 | -0.00553 |
| 6 | top_k | 2 | paired | -0.00889 | -0.00199 |
| 8 | backward_elimination | 7 | paired | +0.00360 | +0.00166 |
| 8 | best_party | 7 | paired | +0.00360 | +0.00166 |
| 8 | cost_aware | 7 | paired | +0.00360 | +0.00166 |
| 8 | diversity_selection | 7 | paired | +0.00360 | +0.00166 |
| 8 | dynamic_selection | 7 | paired | -0.10560 | -0.00564 |
| 8 | equal_weights | 7 | paired | -0.08876 | -0.00398 |
| 8 | exhaustive_selection | 7 | paired | +0.00360 | +0.00166 |
| 8 | forward_selection | 7 | paired | +0.00360 | +0.00166 |
| 8 | learned_weights | 7 | paired | -0.06725 | -0.00232 |
| 8 | stacking | 7 | paired | +0.01292 | +0.00100 |
| 8 | threshold | 7 | paired | +0.00360 | +0.00166 |
| 8 | top_k | 7 | paired | +0.00360 | +0.00166 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00100 | -0.00203 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00824 | -0.00243 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03805 | -0.00269 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00824 | -0.00243 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00824 | -0.00243 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06315 | -0.00387 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03656 | -0.00376 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00824 | -0.00243 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11353 | -0.00752 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00824 | -0.00243 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09403 | -0.00619 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00824 | -0.00243 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00824 | -0.00243 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0165 | 0.0518 | – | – | – |
| 2 | – | – | 0.9638 | 0.0592 | – | – | – |
| 3 | – | – | 1.9136 | – | backward_elimination 0.0474, best_party 0.0458, cost_aware 0.0465, diversity_selection 0.0447, dynamic_selection 0.1407, equal_weights 0.1415, exhaustive_selection 0.0485, forward_selection 0.0488, learned_weights 0.1442, stacking 0.1429, threshold 0.0988, top_k 0.0474 | – | – |
| 4 | – | – | 0.0189 | 0.0464 | – | – | – |
| 5 | – | – | 0.0212 | 0.0550 | – | – | – |
| 6 | – | – | 1.9114 | – | backward_elimination 0.0442, best_party 0.0437, cost_aware 0.0427, diversity_selection 0.0435, dynamic_selection 0.1422, equal_weights 0.1473, exhaustive_selection 0.0443, forward_selection 0.0451, learned_weights 0.1506, stacking 0.1469, threshold 0.1034, top_k 0.0444 | – | – |
| 7 | – | – | 0.9826 | 0.0598 | – | – | – |
| 8 | – | – | 1.9606 | – | backward_elimination 0.0518, best_party 0.0522, cost_aware 0.0516, diversity_selection 0.0520, dynamic_selection 0.1401, equal_weights 0.1370, exhaustive_selection 0.0511, forward_selection 0.0520, learned_weights 0.1474, stacking 0.1355, threshold 0.0506, top_k 0.0520 | – | – |
| 9 | – | – | 0.9639 | 0.0577 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

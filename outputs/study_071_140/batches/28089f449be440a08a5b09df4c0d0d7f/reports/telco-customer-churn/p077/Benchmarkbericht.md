# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69461 | 0.77999 |
| 3 | telco-customer-churn | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71776 | 0.79773 |
| 4 | telco-customer-churn | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69436 | 0.77573 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69535 | 0.78282 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69535 | 0.78282 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69535 | 0.78282 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69535 | 0.78282 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68955 | 0.79702 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71459 | 0.80341 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69535 | 0.78282 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69535 | 0.78282 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71508 | 0.80128 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71040 | 0.79915 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71459 | 0.80341 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69535 | 0.78282 |
| 6 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 7 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68703 | 0.78566 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71776 | 0.79773 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71776 | 0.79773 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72084 | 0.80837 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68577 | 0.79560 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72084 | 0.80837 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68703 | 0.78566 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72084 | 0.80837 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72481 | 0.80979 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72658 | 0.80908 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72084 | 0.80837 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72084 | 0.80837 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71412 | 0.79276 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70170 | 0.78353 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70170 | 0.78353 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70947 | 0.79489 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68804 | 0.79063 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70947 | 0.79489 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71412 | 0.79276 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70170 | 0.78353 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70878 | 0.79418 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69675 | 0.78992 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70947 | 0.79489 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70947 | 0.79489 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.01543 | -0.01419 |
| 3 | – | 7 | paired | -0.00098 | -0.00284 |
| 4 | – | 1 | paired | -0.01548 | -0.01632 |
| 5 | backward_elimination | 6 | paired | -0.01469 | -0.01136 |
| 5 | best_party | 6 | paired | -0.01469 | -0.01136 |
| 5 | cost_aware | 6 | paired | -0.01469 | -0.01136 |
| 5 | diversity_selection | 6 | paired | -0.01469 | -0.01136 |
| 5 | dynamic_selection | 6 | paired | -0.02049 | +0.00284 |
| 5 | equal_weights | 6 | paired | +0.00455 | +0.00923 |
| 5 | exhaustive_selection | 6 | paired | -0.01469 | -0.01136 |
| 5 | forward_selection | 6 | paired | -0.01469 | -0.01136 |
| 5 | learned_weights | 6 | paired | +0.00504 | +0.00710 |
| 5 | stacking | 6 | paired | +0.00036 | +0.00497 |
| 5 | threshold | 6 | paired | +0.00455 | +0.00923 |
| 5 | top_k | 6 | paired | -0.01469 | -0.01136 |
| 8 | backward_elimination | 7 | paired | -0.03171 | -0.01490 |
| 8 | best_party | 7 | paired | -0.00098 | -0.00284 |
| 8 | cost_aware | 7 | paired | -0.00098 | -0.00284 |
| 8 | diversity_selection | 7 | paired | +0.00210 | +0.00781 |
| 8 | dynamic_selection | 7 | paired | -0.03297 | -0.00497 |
| 8 | equal_weights | 7 | paired | +0.00210 | +0.00781 |
| 8 | exhaustive_selection | 7 | paired | -0.03171 | -0.01490 |
| 8 | forward_selection | 7 | paired | +0.00210 | +0.00781 |
| 8 | learned_weights | 7 | paired | +0.00607 | +0.00923 |
| 8 | stacking | 7 | paired | +0.00784 | +0.00852 |
| 8 | threshold | 7 | paired | +0.00210 | +0.00781 |
| 8 | top_k | 7 | paired | +0.00210 | +0.00781 |
| 9 | backward_elimination | 1 | paired | +0.00428 | +0.00071 |
| 9 | best_party | 1 | paired | -0.00814 | -0.00852 |
| 9 | cost_aware | 1 | paired | -0.00814 | -0.00852 |
| 9 | diversity_selection | 1 | paired | -0.00037 | +0.00284 |
| 9 | dynamic_selection | 1 | paired | -0.02179 | -0.00142 |
| 9 | equal_weights | 1 | paired | -0.00037 | +0.00284 |
| 9 | exhaustive_selection | 1 | paired | +0.00428 | +0.00071 |
| 9 | forward_selection | 1 | paired | -0.00814 | -0.00852 |
| 9 | learned_weights | 1 | paired | -0.00105 | +0.00213 |
| 9 | stacking | 1 | paired | -0.01309 | -0.00213 |
| 9 | threshold | 1 | paired | -0.00037 | +0.00284 |
| 9 | top_k | 1 | paired | -0.00037 | +0.00284 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01404 | -0.00852 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00209 | +0.00662 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00793 | -0.00757 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01063 | -0.01112 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02508 | -0.00118 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01404 | -0.00852 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00432 | -0.00024 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00432 | -0.00024 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00335 | +0.00615 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00691 | -0.00402 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00209 | +0.00662 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00163 | +0.00379 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00793 | -0.00757 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2517 | 0.0233 | – | – | – |
| 2 | – | – | 0.0210 | 0.0217 | – | – | – |
| 3 | – | – | 0.0213 | 0.0217 | – | – | – |
| 4 | – | – | 0.0238 | 0.0215 | – | – | – |
| 5 | – | – | 0.6661 | – | backward_elimination 0.0216, best_party 0.0201, cost_aware 0.0192, diversity_selection 0.0195, dynamic_selection 0.0553, equal_weights 0.0546, exhaustive_selection 0.0194, forward_selection 0.0192, learned_weights 0.0557, stacking 0.0557, threshold 0.0556, top_k 0.0194 | – | – |
| 6 | – | – | 0.2563 | 0.0267 | – | – | – |
| 7 | – | – | 0.2370 | 0.0223 | – | – | – |
| 8 | – | – | 0.6498 | – | backward_elimination 0.0340, best_party 0.0184, cost_aware 0.0187, diversity_selection 0.0510, dynamic_selection 0.0538, equal_weights 0.0539, exhaustive_selection 0.0356, forward_selection 0.0552, learned_weights 0.0529, stacking 0.0519, threshold 0.0515, top_k 0.0516 | – | – |
| 9 | – | – | 0.7022 | – | backward_elimination 0.0369, best_party 0.0187, cost_aware 0.0191, diversity_selection 0.0548, dynamic_selection 0.0541, equal_weights 0.0538, exhaustive_selection 0.0360, forward_selection 0.0184, learned_weights 0.0541, stacking 0.0538, threshold 0.0538, top_k 0.0549 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

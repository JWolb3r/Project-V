# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 3 | telco-customer-churn | knn | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.65501 | 0.75302 |
| 4 | telco-customer-churn | knn | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69233 | 0.79276 |
| 4 | telco-customer-churn | knn | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69367 | 0.76863 |
| 4 | telco-customer-churn | knn | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69367 | 0.76863 |
| 4 | telco-customer-churn | knn | 123 | party_local / diversity_selection (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69608 | 0.78850 |
| 4 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63638 | 0.78211 |
| 4 | telco-customer-churn | knn | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69233 | 0.79276 |
| 4 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69608 | 0.78850 |
| 4 | telco-customer-churn | knn | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69367 | 0.76863 |
| 4 | telco-customer-churn | knn | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69600 | 0.79205 |
| 4 | telco-customer-churn | knn | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68955 | 0.79063 |
| 4 | telco-customer-churn | knn | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69233 | 0.79276 |
| 4 | telco-customer-churn | knn | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69608 | 0.78850 |
| 5 | telco-customer-churn | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.66361 | 0.77644 |
| 5 | telco-customer-churn | knn | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67364 | 0.76366 |
| 5 | telco-customer-churn | knn | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67364 | 0.76366 |
| 5 | telco-customer-churn | knn | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67364 | 0.76366 |
| 5 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60206 | 0.77431 |
| 5 | telco-customer-churn | knn | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.66481 | 0.78141 |
| 5 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.66361 | 0.77644 |
| 5 | telco-customer-churn | knn | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67364 | 0.76366 |
| 5 | telco-customer-churn | knn | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67436 | 0.78708 |
| 5 | telco-customer-churn | knn | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67969 | 0.78424 |
| 5 | telco-customer-churn | knn | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.65672 | 0.78850 |
| 5 | telco-customer-churn | knn | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67364 | 0.76366 |
| 6 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 7 | telco-customer-churn | knn | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71371 | 0.79418 |
| 7 | telco-customer-churn | knn | 456 | party_local / best_party (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69242 | 0.77431 |
| 7 | telco-customer-churn | knn | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69242 | 0.77431 |
| 7 | telco-customer-churn | knn | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69242 | 0.77431 |
| 7 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61523 | 0.77502 |
| 7 | telco-customer-churn | knn | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67735 | 0.78424 |
| 7 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69242 | 0.77431 |
| 7 | telco-customer-churn | knn | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69242 | 0.77431 |
| 7 | telco-customer-churn | knn | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70873 | 0.79347 |
| 7 | telco-customer-churn | knn | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70353 | 0.79276 |
| 7 | telco-customer-churn | knn | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71371 | 0.79418 |
| 7 | telco-customer-churn | knn | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69242 | 0.77431 |
| 8 | telco-customer-churn | knn | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.66540 | 0.75302 |
| 9 | telco-customer-churn | knn | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59998 | 0.70972 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.04695 | -0.02271 |
| 4 | backward_elimination | 2 | paired | -0.00962 | +0.01703 |
| 4 | best_party | 2 | paired | -0.00829 | -0.00710 |
| 4 | cost_aware | 2 | paired | -0.00829 | -0.00710 |
| 4 | diversity_selection | 2 | paired | -0.00588 | +0.01278 |
| 4 | dynamic_selection | 2 | paired | -0.06557 | +0.00639 |
| 4 | equal_weights | 2 | paired | -0.00962 | +0.01703 |
| 4 | exhaustive_selection | 2 | paired | -0.00588 | +0.01278 |
| 4 | forward_selection | 2 | paired | -0.00829 | -0.00710 |
| 4 | learned_weights | 2 | paired | -0.00595 | +0.01632 |
| 4 | stacking | 2 | paired | -0.01241 | +0.01490 |
| 4 | threshold | 2 | paired | -0.00962 | +0.01703 |
| 4 | top_k | 2 | paired | -0.00588 | +0.01278 |
| 5 | backward_elimination | 1 | paired | -0.03218 | +0.01207 |
| 5 | best_party | 1 | paired | -0.02215 | -0.00071 |
| 5 | cost_aware | 1 | paired | -0.02215 | -0.00071 |
| 5 | diversity_selection | 1 | paired | -0.02215 | -0.00071 |
| 5 | dynamic_selection | 1 | paired | -0.09373 | +0.00994 |
| 5 | equal_weights | 1 | paired | -0.03098 | +0.01703 |
| 5 | exhaustive_selection | 1 | paired | -0.03218 | +0.01207 |
| 5 | forward_selection | 1 | paired | -0.02215 | -0.00071 |
| 5 | learned_weights | 1 | paired | -0.02144 | +0.02271 |
| 5 | stacking | 1 | paired | -0.01610 | +0.01987 |
| 5 | threshold | 1 | paired | -0.03907 | +0.02413 |
| 5 | top_k | 1 | paired | -0.02215 | -0.00071 |
| 7 | backward_elimination | 6 | paired | +0.00527 | +0.01561 |
| 7 | best_party | 6 | paired | -0.01602 | -0.00426 |
| 7 | cost_aware | 6 | paired | -0.01602 | -0.00426 |
| 7 | diversity_selection | 6 | paired | -0.01602 | -0.00426 |
| 7 | dynamic_selection | 6 | paired | -0.09322 | -0.00355 |
| 7 | equal_weights | 6 | paired | -0.03109 | +0.00568 |
| 7 | exhaustive_selection | 6 | paired | -0.01602 | -0.00426 |
| 7 | forward_selection | 6 | paired | -0.01602 | -0.00426 |
| 7 | learned_weights | 6 | paired | +0.00028 | +0.01490 |
| 7 | stacking | 6 | paired | -0.00491 | +0.01419 |
| 7 | threshold | 6 | paired | +0.00527 | +0.01561 |
| 7 | top_k | 6 | paired | -0.01602 | -0.00426 |
| 8 | – | 1 | paired | -0.03039 | -0.01136 |
| 9 | – | 6 | paired | -0.10846 | -0.06884 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01468 | +0.00260 |
| knn | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01548 | -0.00402 |
| knn | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02390 | +0.01325 |
| knn | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06193 | -0.03430 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01802 | +0.00686 |
| knn | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01447 | +0.01893 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01218 | +0.01490 |
| knn | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01548 | -0.00402 |
| knn | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00904 | +0.01798 |
| knn | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01548 | -0.00402 |
| knn | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01114 | +0.01632 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08417 | +0.00426 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01468 | +0.00260 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2453 | 0.1032 | – | – | – |
| 2 | – | – | 0.1281 | 0.0823 | – | – | – |
| 3 | – | – | 0.0356 | 0.0520 | – | 159744 | – |
| 4 | – | – | 0.5353 | – | backward_elimination 0.3870, best_party 0.0759, cost_aware 0.0632, diversity_selection 0.0720, dynamic_selection 0.1216, equal_weights 0.1150, exhaustive_selection 0.1547, forward_selection 0.0714, learned_weights 0.2066, stacking 0.1239, threshold 0.2349, top_k 0.2656 | 6369280 | – |
| 5 | – | – | 0.5224 | – | backward_elimination 0.2367, best_party 0.0485, cost_aware 0.0733, diversity_selection 0.0643, dynamic_selection 0.3811, equal_weights 0.3977, exhaustive_selection 0.1795, forward_selection 0.0375, learned_weights 0.1940, stacking 0.1630, threshold 0.1087, top_k 0.0281 | 6742016 | – |
| 6 | – | – | 0.1351 | 0.0795 | – | – | – |
| 7 | – | – | 0.4988 | – | backward_elimination 0.0832, best_party 0.0248, cost_aware 0.0334, diversity_selection 0.0312, dynamic_selection 0.2027, equal_weights 0.3474, exhaustive_selection 0.0657, forward_selection 0.0720, learned_weights 0.5627, stacking 0.4011, threshold 0.2301, top_k 0.0888 | 6549504 | – |
| 8 | – | – | 0.0224 | 0.0672 | – | 172032 | – |
| 9 | – | – | 0.0529 | 0.0391 | – | 204800 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

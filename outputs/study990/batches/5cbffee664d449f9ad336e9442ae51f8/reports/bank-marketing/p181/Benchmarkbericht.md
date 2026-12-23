# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61981 | 0.88510 |
| 1 | bank-marketing | knn | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61981 | 0.88510 |
| 1 | bank-marketing | knn | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61981 | 0.88510 |
| 1 | bank-marketing | knn | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61981 | 0.88510 |
| 1 | bank-marketing | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54885 | 0.88864 |
| 1 | bank-marketing | knn | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58311 | 0.89041 |
| 1 | bank-marketing | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61981 | 0.88510 |
| 1 | bank-marketing | knn | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61981 | 0.88510 |
| 1 | bank-marketing | knn | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60473 | 0.88909 |
| 1 | bank-marketing | knn | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59334 | 0.88964 |
| 1 | bank-marketing | knn | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58311 | 0.89041 |
| 1 | bank-marketing | knn | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61981 | 0.88510 |
| 2 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60536 | 0.88300 |
| 2 | bank-marketing | knn | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60536 | 0.88300 |
| 2 | bank-marketing | knn | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60536 | 0.88300 |
| 2 | bank-marketing | knn | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60536 | 0.88300 |
| 2 | bank-marketing | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51928 | 0.88588 |
| 2 | bank-marketing | knn | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55974 | 0.88931 |
| 2 | bank-marketing | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60536 | 0.88300 |
| 2 | bank-marketing | knn | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60536 | 0.88300 |
| 2 | bank-marketing | knn | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58594 | 0.88920 |
| 2 | bank-marketing | knn | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.56900 | 0.88875 |
| 2 | bank-marketing | knn | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55974 | 0.88931 |
| 2 | bank-marketing | knn | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60536 | 0.88300 |
| 3 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 4 | bank-marketing | knn | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59504 | 0.88002 |
| 5 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 6 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60755 | 0.88577 |
| 6 | bank-marketing | knn | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60755 | 0.88577 |
| 6 | bank-marketing | knn | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60755 | 0.88577 |
| 6 | bank-marketing | knn | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60755 | 0.88577 |
| 6 | bank-marketing | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51418 | 0.88533 |
| 6 | bank-marketing | knn | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54405 | 0.88632 |
| 6 | bank-marketing | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60755 | 0.88577 |
| 6 | bank-marketing | knn | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60755 | 0.88577 |
| 6 | bank-marketing | knn | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58524 | 0.88909 |
| 6 | bank-marketing | knn | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54781 | 0.88665 |
| 6 | bank-marketing | knn | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54405 | 0.88632 |
| 6 | bank-marketing | knn | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60755 | 0.88577 |
| 7 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 8 | bank-marketing | knn | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58143 | 0.87902 |
| 9 | bank-marketing | knn | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60755 | 0.88577 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.00659 | -0.00199 |
| 1 | best_party | 5 | paired | -0.00659 | -0.00199 |
| 1 | cost_aware | 5 | paired | -0.00659 | -0.00199 |
| 1 | diversity_selection | 5 | paired | -0.00659 | -0.00199 |
| 1 | dynamic_selection | 5 | paired | -0.07754 | +0.00155 |
| 1 | equal_weights | 5 | paired | -0.04329 | +0.00332 |
| 1 | exhaustive_selection | 5 | paired | -0.00659 | -0.00199 |
| 1 | forward_selection | 5 | paired | -0.00659 | -0.00199 |
| 1 | learned_weights | 5 | paired | -0.02166 | +0.00199 |
| 1 | stacking | 5 | paired | -0.03305 | +0.00254 |
| 1 | threshold | 5 | paired | -0.04329 | +0.00332 |
| 1 | top_k | 5 | paired | -0.00659 | -0.00199 |
| 2 | backward_elimination | 3 | paired | -0.00947 | -0.00188 |
| 2 | best_party | 3 | paired | -0.00947 | -0.00188 |
| 2 | cost_aware | 3 | paired | -0.00947 | -0.00188 |
| 2 | diversity_selection | 3 | paired | -0.00947 | -0.00188 |
| 2 | dynamic_selection | 3 | paired | -0.09555 | +0.00100 |
| 2 | equal_weights | 3 | paired | -0.05509 | +0.00442 |
| 2 | exhaustive_selection | 3 | paired | -0.00947 | -0.00188 |
| 2 | forward_selection | 3 | paired | -0.00947 | -0.00188 |
| 2 | learned_weights | 3 | paired | -0.02889 | +0.00431 |
| 2 | stacking | 3 | paired | -0.04583 | +0.00387 |
| 2 | threshold | 3 | paired | -0.05509 | +0.00442 |
| 2 | top_k | 3 | paired | -0.00947 | -0.00188 |
| 4 | – | 5 | paired | -0.03136 | -0.00708 |
| 6 | backward_elimination | 7 | paired | -0.00636 | -0.00077 |
| 6 | best_party | 7 | paired | -0.00636 | -0.00077 |
| 6 | cost_aware | 7 | paired | -0.00636 | -0.00077 |
| 6 | diversity_selection | 7 | paired | -0.00636 | -0.00077 |
| 6 | dynamic_selection | 7 | paired | -0.09973 | -0.00122 |
| 6 | equal_weights | 7 | paired | -0.06986 | -0.00022 |
| 6 | exhaustive_selection | 7 | paired | -0.00636 | -0.00077 |
| 6 | forward_selection | 7 | paired | -0.00636 | -0.00077 |
| 6 | learned_weights | 7 | paired | -0.02867 | +0.00254 |
| 6 | stacking | 7 | paired | -0.06610 | +0.00011 |
| 6 | threshold | 7 | paired | -0.06986 | -0.00022 |
| 6 | top_k | 7 | paired | -0.00636 | -0.00077 |
| 8 | – | 3 | paired | -0.03340 | -0.00586 |
| 9 | – | 7 | paired | -0.00636 | -0.00077 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09094 | +0.00044 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00747 | -0.00155 |
| knn | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05608 | +0.00251 |
| knn | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04833 | +0.00217 |
| knn | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05608 | +0.00251 |
| knn | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00747 | -0.00155 |
| knn | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00747 | -0.00155 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00747 | -0.00155 |
| knn | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02371 | -0.00457 |
| knn | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00747 | -0.00155 |
| knn | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02641 | +0.00295 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00747 | -0.00155 |
| knn | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00747 | -0.00155 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1735 | – | backward_elimination 0.9276, best_party 1.0139, cost_aware 0.7574, diversity_selection 0.9122, dynamic_selection 1.9912, equal_weights 1.9470, exhaustive_selection 0.9957, forward_selection 0.9832, learned_weights 1.9525, stacking 1.9078, threshold 1.9368, top_k 0.9704 | 5386240 | – |
| 2 | – | – | 0.1650 | – | backward_elimination 0.9634, best_party 0.9633, cost_aware 0.9624, diversity_selection 0.9721, dynamic_selection 1.9620, equal_weights 1.9570, exhaustive_selection 0.9645, forward_selection 0.9711, learned_weights 1.9643, stacking 2.0225, threshold 2.0108, top_k 1.1103 | 6586368 | – |
| 3 | – | – | 0.1712 | 1.4577 | – | – | – |
| 4 | – | – | 0.0384 | 1.0517 | – | 311296 | – |
| 5 | – | – | 0.1556 | 1.4514 | – | – | – |
| 6 | – | – | 0.1766 | – | backward_elimination 1.1553, best_party 1.0031, cost_aware 1.0658, diversity_selection 0.8471, dynamic_selection 2.0006, equal_weights 1.8963, exhaustive_selection 1.1726, forward_selection 1.2699, learned_weights 2.1508, stacking 2.0562, threshold 2.0545, top_k 0.9734 | 7180288 | – |
| 7 | – | – | 0.1786 | 1.4727 | – | – | – |
| 8 | – | – | 0.0292 | 1.0485 | – | 28672 | – |
| 9 | – | – | 0.0307 | 1.0457 | – | 28672 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

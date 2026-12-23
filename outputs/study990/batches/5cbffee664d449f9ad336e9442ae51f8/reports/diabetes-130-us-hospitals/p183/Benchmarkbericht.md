# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36663 | 0.52964 |
| 2 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36407 | 0.53633 |
| 3 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36275 | 0.53376 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36275 | 0.53376 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36275 | 0.53376 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36275 | 0.53376 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33063 | 0.54277 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34673 | 0.53670 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36275 | 0.53376 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36275 | 0.53376 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35779 | 0.53440 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31654 | 0.55104 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34673 | 0.53670 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36275 | 0.53376 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36407 | 0.53633 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36407 | 0.53633 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36407 | 0.53633 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36407 | 0.53633 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32251 | 0.54993 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34634 | 0.54224 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36407 | 0.53633 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36407 | 0.53633 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35927 | 0.53894 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32359 | 0.55067 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36407 | 0.53633 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36407 | 0.53633 |
| 6 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 7 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 8 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36275 | 0.53376 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36663 | 0.52964 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36663 | 0.52964 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36663 | 0.52964 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35456 | 0.54296 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32497 | 0.54716 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35456 | 0.54296 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36663 | 0.52964 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36663 | 0.52964 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36685 | 0.53911 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32470 | 0.55308 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35456 | 0.54296 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36663 | 0.52964 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.00449 | -0.00982 |
| 2 | – | 6 | paired | -0.00338 | +0.00143 |
| 4 | backward_elimination | 3 | paired | -0.00509 | -0.00729 |
| 4 | best_party | 3 | paired | -0.00509 | -0.00729 |
| 4 | cost_aware | 3 | paired | -0.00509 | -0.00729 |
| 4 | diversity_selection | 3 | paired | -0.00509 | -0.00729 |
| 4 | dynamic_selection | 3 | paired | -0.03721 | +0.00171 |
| 4 | equal_weights | 3 | paired | -0.02111 | -0.00436 |
| 4 | exhaustive_selection | 3 | paired | -0.00509 | -0.00729 |
| 4 | forward_selection | 3 | paired | -0.00509 | -0.00729 |
| 4 | learned_weights | 3 | paired | -0.01006 | -0.00665 |
| 4 | stacking | 3 | paired | -0.05131 | +0.00998 |
| 4 | threshold | 3 | paired | -0.02111 | -0.00436 |
| 4 | top_k | 3 | paired | -0.00509 | -0.00729 |
| 5 | backward_elimination | 6 | paired | -0.00338 | +0.00143 |
| 5 | best_party | 6 | paired | -0.00338 | +0.00143 |
| 5 | cost_aware | 6 | paired | -0.00338 | +0.00143 |
| 5 | diversity_selection | 6 | paired | -0.00338 | +0.00143 |
| 5 | dynamic_selection | 6 | paired | -0.04493 | +0.01503 |
| 5 | equal_weights | 6 | paired | -0.02110 | +0.00734 |
| 5 | exhaustive_selection | 6 | paired | -0.00338 | +0.00143 |
| 5 | forward_selection | 6 | paired | -0.00338 | +0.00143 |
| 5 | learned_weights | 6 | paired | -0.00817 | +0.00404 |
| 5 | stacking | 6 | paired | -0.04385 | +0.01576 |
| 5 | threshold | 6 | paired | -0.00338 | +0.00143 |
| 5 | top_k | 6 | paired | -0.00338 | +0.00143 |
| 8 | – | 3 | paired | -0.00509 | -0.00729 |
| 9 | backward_elimination | 7 | paired | -0.00449 | -0.00982 |
| 9 | best_party | 7 | paired | -0.00449 | -0.00982 |
| 9 | cost_aware | 7 | paired | -0.00449 | -0.00982 |
| 9 | diversity_selection | 7 | paired | -0.01656 | +0.00350 |
| 9 | dynamic_selection | 7 | paired | -0.04615 | +0.00770 |
| 9 | equal_weights | 7 | paired | -0.01656 | +0.00350 |
| 9 | exhaustive_selection | 7 | paired | -0.00449 | -0.00982 |
| 9 | forward_selection | 7 | paired | -0.00449 | -0.00982 |
| 9 | learned_weights | 7 | paired | -0.00426 | -0.00035 |
| 9 | stacking | 7 | paired | -0.04642 | +0.01362 |
| 9 | threshold | 7 | paired | -0.01656 | +0.00350 |
| 9 | top_k | 7 | paired | -0.00449 | -0.00982 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00834 | -0.00079 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00432 | -0.00523 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04276 | +0.00815 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01368 | +0.00019 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00432 | -0.00523 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00750 | -0.00099 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00432 | -0.00523 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00432 | -0.00523 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00432 | -0.00523 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00432 | -0.00523 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04719 | +0.01312 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01959 | +0.00216 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00432 | -0.00523 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4096 | 31.6613 | – | 29929472 | – |
| 2 | – | – | 0.3930 | 31.1397 | – | 29360128 | – |
| 3 | – | – | 3.4785 | 62.5015 | – | – | – |
| 4 | – | – | 1.9012 | – | backward_elimination 38.8961, best_party 32.6071, cost_aware 27.9394, diversity_selection 26.0727, dynamic_selection 82.9908, equal_weights 85.9214, exhaustive_selection 44.5291, forward_selection 38.2141, learned_weights 81.4832, stacking 81.2485, threshold 79.2134, top_k 39.5760 | 103018496 | – |
| 5 | – | – | 1.8677 | – | backward_elimination 43.4744, best_party 35.1541, cost_aware 45.0083, diversity_selection 42.2900, dynamic_selection 89.8328, equal_weights 83.6014, exhaustive_selection 42.8699, forward_selection 44.6792, learned_weights 90.8778, stacking 92.1785, threshold 45.5396, top_k 43.1793 | 97796096 | – |
| 6 | – | – | 3.3513 | 58.6544 | – | – | – |
| 7 | – | – | 3.4029 | 58.5293 | – | – | – |
| 8 | – | – | 0.3730 | 31.7531 | – | 29241344 | – |
| 9 | – | – | 1.7724 | – | backward_elimination 39.2910, best_party 44.2778, cost_aware 43.0002, diversity_selection 88.6217, dynamic_selection 77.1950, equal_weights 79.2663, exhaustive_selection 41.1601, forward_selection 41.5712, learned_weights 92.3649, stacking 93.9655, threshold 96.7145, top_k 48.4707 | 96456704 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

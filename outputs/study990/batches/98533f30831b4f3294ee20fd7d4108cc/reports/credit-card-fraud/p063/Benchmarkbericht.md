# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.59609 | 0.99882 |
| 2 | credit-card-fraud | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73447 | 0.99909 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77164 | 0.99917 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 4 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 5 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83019 | 0.99933 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 8 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67557 | 0.99896 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.30537 | -0.00074 |
| 2 | – | 8 | paired | -0.03551 | -0.00012 |
| 3 | backward_elimination | 5 | paired | +0.00000 | +0.00000 |
| 3 | best_party | 5 | paired | +0.00000 | +0.00000 |
| 3 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 3 | diversity_selection | 5 | paired | +0.00000 | +0.00000 |
| 3 | dynamic_selection | 5 | paired | -0.16700 | -0.00047 |
| 3 | equal_weights | 5 | paired | -0.12983 | -0.00039 |
| 3 | exhaustive_selection | 5 | paired | +0.00000 | +0.00000 |
| 3 | forward_selection | 5 | paired | +0.00000 | +0.00000 |
| 3 | learned_weights | 5 | paired | +0.00000 | +0.00000 |
| 3 | stacking | 5 | paired | -0.05952 | -0.00019 |
| 3 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 3 | top_k | 5 | paired | +0.00000 | +0.00000 |
| 6 | backward_elimination | 4 | paired | +0.00483 | +0.00002 |
| 6 | best_party | 4 | paired | +0.00483 | +0.00002 |
| 6 | cost_aware | 4 | paired | +0.00483 | +0.00002 |
| 6 | diversity_selection | 4 | paired | +0.00483 | +0.00002 |
| 6 | dynamic_selection | 4 | paired | -0.06169 | -0.00019 |
| 6 | equal_weights | 4 | paired | -0.04421 | -0.00014 |
| 6 | exhaustive_selection | 4 | paired | +0.00483 | +0.00002 |
| 6 | forward_selection | 4 | paired | +0.00483 | +0.00002 |
| 6 | learned_weights | 4 | paired | +0.00483 | +0.00002 |
| 6 | stacking | 4 | paired | -0.00989 | -0.00004 |
| 6 | threshold | 4 | paired | +0.00483 | +0.00002 |
| 6 | top_k | 4 | paired | +0.00483 | +0.00002 |
| 7 | backward_elimination | 8 | paired | -0.04093 | -0.00014 |
| 7 | best_party | 8 | paired | -0.04093 | -0.00014 |
| 7 | cost_aware | 8 | paired | -0.04093 | -0.00014 |
| 7 | diversity_selection | 8 | paired | -0.04093 | -0.00014 |
| 7 | dynamic_selection | 8 | paired | -0.04904 | -0.00016 |
| 7 | equal_weights | 8 | paired | -0.04341 | -0.00014 |
| 7 | exhaustive_selection | 8 | paired | -0.04093 | -0.00014 |
| 7 | forward_selection | 8 | paired | -0.04093 | -0.00014 |
| 7 | learned_weights | 8 | paired | -0.03244 | -0.00011 |
| 7 | stacking | 8 | paired | -0.04341 | -0.00014 |
| 7 | threshold | 8 | paired | -0.04341 | -0.00014 |
| 7 | top_k | 8 | paired | -0.04093 | -0.00014 |
| 9 | – | 4 | paired | -0.21632 | -0.00056 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01203 | -0.00004 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07248 | -0.00022 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01286 | -0.00004 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18573 | -0.00047 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01203 | -0.00004 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01203 | -0.00004 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00921 | -0.00003 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09258 | -0.00028 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01203 | -0.00004 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01203 | -0.00004 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01203 | -0.00004 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03761 | -0.00012 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01203 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0929 | 0.4728 | – | 9023488 | – |
| 2 | – | – | 0.0897 | 0.5878 | – | 11481088 | – |
| 3 | – | – | 147.7368 | – | backward_elimination 0.3487, best_party 0.4599, cost_aware 0.3447, diversity_selection 0.3443, dynamic_selection 0.7503, equal_weights 0.6643, exhaustive_selection 0.3893, forward_selection 0.4245, learned_weights 0.6827, stacking 0.7372, threshold 0.3526, top_k 0.3484 | 11825152 | – |
| 4 | – | – | 122.6644 | 0.4146 | – | – | – |
| 5 | – | – | 121.4810 | 0.4211 | – | – | – |
| 6 | – | – | 152.8666 | – | backward_elimination 0.3504, best_party 0.3383, cost_aware 0.3059, diversity_selection 0.2994, dynamic_selection 0.7210, equal_weights 0.6982, exhaustive_selection 0.4148, forward_selection 0.3411, learned_weights 0.6534, stacking 0.6501, threshold 0.3156, top_k 0.3089 | 10661888 | – |
| 7 | – | – | 169.0370 | – | backward_elimination 0.3947, best_party 0.3427, cost_aware 0.3618, diversity_selection 0.3264, dynamic_selection 0.6567, equal_weights 0.7335, exhaustive_selection 0.3840, forward_selection 0.3797, learned_weights 0.6618, stacking 0.6555, threshold 0.6570, top_k 0.3833 | 11665408 | – |
| 8 | – | – | 151.5390 | 0.4936 | – | – | – |
| 9 | – | – | 0.0754 | 0.5039 | – | 9412608 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

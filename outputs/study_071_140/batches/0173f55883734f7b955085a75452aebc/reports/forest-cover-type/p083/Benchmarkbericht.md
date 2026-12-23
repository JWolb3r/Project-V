# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22720 | 0.54220 |
| 2 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58109 | 0.72641 |
| 2 | forest-cover-type | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58109 | 0.72641 |
| 2 | forest-cover-type | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58109 | 0.72641 |
| 2 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58109 | 0.72641 |
| 2 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52975 | 0.73786 |
| 2 | forest-cover-type | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30568 | 0.68089 |
| 2 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58109 | 0.72641 |
| 2 | forest-cover-type | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58109 | 0.72641 |
| 2 | forest-cover-type | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58109 | 0.72641 |
| 2 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65786 | 0.76181 |
| 2 | forest-cover-type | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58109 | 0.72641 |
| 2 | forest-cover-type | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58109 | 0.72641 |
| 3 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64376 | 0.75764 |
| 3 | forest-cover-type | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64376 | 0.75764 |
| 3 | forest-cover-type | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64376 | 0.75764 |
| 3 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64376 | 0.75764 |
| 3 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.53248 | 0.75591 |
| 3 | forest-cover-type | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.27123 | 0.66715 |
| 3 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64376 | 0.75764 |
| 3 | forest-cover-type | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64376 | 0.75764 |
| 3 | forest-cover-type | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64376 | 0.75764 |
| 3 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72455 | 0.79029 |
| 3 | forest-cover-type | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64376 | 0.75764 |
| 3 | forest-cover-type | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64376 | 0.75764 |
| 4 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.65034 | 0.78514 |
| 5 | forest-cover-type | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.11592 | 0.49038 |
| 6 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.65048 | 0.78245 |
| 7 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65262 | 0.77847 |
| 8 | forest-cover-type | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.21933 | 0.51552 |
| 9 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63510 | 0.75273 |
| 9 | forest-cover-type | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63510 | 0.75273 |
| 9 | forest-cover-type | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63510 | 0.75273 |
| 9 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63510 | 0.75273 |
| 9 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56280 | 0.75620 |
| 9 | forest-cover-type | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.28546 | 0.66565 |
| 9 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63510 | 0.75273 |
| 9 | forest-cover-type | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63510 | 0.75273 |
| 9 | forest-cover-type | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63510 | 0.75273 |
| 9 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71779 | 0.78649 |
| 9 | forest-cover-type | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63510 | 0.75273 |
| 9 | forest-cover-type | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63510 | 0.75273 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.42314 | -0.24295 |
| 2 | backward_elimination | 7 | paired | -0.07153 | -0.05206 |
| 2 | best_party | 7 | paired | -0.07153 | -0.05206 |
| 2 | cost_aware | 7 | paired | -0.07153 | -0.05206 |
| 2 | diversity_selection | 7 | paired | -0.07153 | -0.05206 |
| 2 | dynamic_selection | 7 | paired | -0.12287 | -0.04061 |
| 2 | equal_weights | 7 | paired | -0.34694 | -0.09758 |
| 2 | exhaustive_selection | 7 | paired | -0.07153 | -0.05206 |
| 2 | forward_selection | 7 | paired | -0.07153 | -0.05206 |
| 2 | learned_weights | 7 | paired | -0.07153 | -0.05206 |
| 2 | stacking | 7 | paired | +0.00524 | -0.01665 |
| 2 | threshold | 7 | paired | -0.07153 | -0.05206 |
| 2 | top_k | 7 | paired | -0.07153 | -0.05206 |
| 3 | backward_elimination | 6 | paired | -0.00672 | -0.02481 |
| 3 | best_party | 6 | paired | -0.00672 | -0.02481 |
| 3 | cost_aware | 6 | paired | -0.00672 | -0.02481 |
| 3 | diversity_selection | 6 | paired | -0.00672 | -0.02481 |
| 3 | dynamic_selection | 6 | paired | -0.11801 | -0.02654 |
| 3 | equal_weights | 6 | paired | -0.37925 | -0.11530 |
| 3 | exhaustive_selection | 6 | paired | -0.00672 | -0.02481 |
| 3 | forward_selection | 6 | paired | -0.00672 | -0.02481 |
| 3 | learned_weights | 6 | paired | -0.00672 | -0.02481 |
| 3 | stacking | 6 | paired | +0.07407 | +0.00784 |
| 3 | threshold | 6 | paired | -0.00672 | -0.02481 |
| 3 | top_k | 6 | paired | -0.00672 | -0.02481 |
| 5 | – | 6 | paired | -0.53456 | -0.29207 |
| 8 | – | 7 | paired | -0.43329 | -0.26295 |
| 9 | backward_elimination | 4 | paired | -0.01524 | -0.03242 |
| 9 | best_party | 4 | paired | -0.01524 | -0.03242 |
| 9 | cost_aware | 4 | paired | -0.01524 | -0.03242 |
| 9 | diversity_selection | 4 | paired | -0.01524 | -0.03242 |
| 9 | dynamic_selection | 4 | paired | -0.08754 | -0.02894 |
| 9 | equal_weights | 4 | paired | -0.36487 | -0.11950 |
| 9 | exhaustive_selection | 4 | paired | -0.01524 | -0.03242 |
| 9 | forward_selection | 4 | paired | -0.01524 | -0.03242 |
| 9 | learned_weights | 4 | paired | -0.01524 | -0.03242 |
| 9 | stacking | 4 | paired | +0.06746 | +0.00134 |
| 9 | threshold | 4 | paired | -0.01524 | -0.03242 |
| 9 | top_k | 4 | paired | -0.01524 | -0.03242 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03117 | -0.03643 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03117 | -0.03643 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03117 | -0.03643 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.46366 | -0.26599 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.36369 | -0.11079 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03117 | -0.03643 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03117 | -0.03643 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03117 | -0.03643 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03117 | -0.03643 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10947 | -0.03203 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03117 | -0.03643 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03117 | -0.03643 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04892 | -0.00249 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1240 | 0.8464 | – | – | – |
| 2 | – | – | 80.3022 | – | backward_elimination 1.1263, best_party 1.0273, cost_aware 1.0252, diversity_selection 1.0256, dynamic_selection 4.1971, equal_weights 4.2074, exhaustive_selection 1.0422, forward_selection 1.0891, learned_weights 4.1939, stacking 4.1831, threshold 1.0434, top_k 1.0546 | – | – |
| 3 | – | – | 70.9842 | – | backward_elimination 1.1276, best_party 1.1187, cost_aware 1.1825, diversity_selection 1.0931, dynamic_selection 3.6482, equal_weights 3.6701, exhaustive_selection 1.0695, forward_selection 1.0707, learned_weights 3.5946, stacking 3.6042, threshold 1.0715, top_k 1.1558 | – | – |
| 4 | – | – | 31.6137 | 1.1472 | – | – | – |
| 5 | – | – | 0.0615 | 0.4982 | – | – | – |
| 6 | – | – | 29.2003 | 1.0873 | – | – | – |
| 7 | – | – | 30.1879 | 1.1430 | – | – | – |
| 8 | – | – | 0.1815 | 1.1290 | – | – | – |
| 9 | – | – | 73.3021 | – | backward_elimination 1.0101, best_party 1.0067, cost_aware 1.0084, diversity_selection 0.9965, dynamic_selection 3.9199, equal_weights 3.8400, exhaustive_selection 0.9871, forward_selection 0.9712, learned_weights 3.8393, stacking 3.9001, threshold 1.0090, top_k 0.9652 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

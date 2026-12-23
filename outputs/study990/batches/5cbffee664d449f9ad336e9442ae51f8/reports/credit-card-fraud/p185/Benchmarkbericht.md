# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82482 | 0.99926 |
| 2 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88877 | 0.99951 |
| 3 | credit-card-fraud | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88877 | 0.99951 |
| 3 | credit-card-fraud | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88877 | 0.99951 |
| 3 | credit-card-fraud | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 3 | credit-card-fraud | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 4 | credit-card-fraud | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87486 | 0.99944 |
| 5 | credit-card-fraud | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88877 | 0.99951 |
| 6 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 6 | credit-card-fraud | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 6 | credit-card-fraud | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 6 | credit-card-fraud | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 6 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 6 | credit-card-fraud | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 6 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 6 | credit-card-fraud | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 6 | credit-card-fraud | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99956 |
| 6 | credit-card-fraud | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 6 | credit-card-fraud | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 6 | credit-card-fraud | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 7 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 8 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87487 | 0.99947 |
| 8 | credit-card-fraud | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87486 | 0.99944 |
| 9 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.07351 | -0.00028 |
| 3 | backward_elimination | 2 | paired | -0.00328 | +0.00000 |
| 3 | best_party | 2 | paired | -0.00956 | -0.00004 |
| 3 | cost_aware | 2 | paired | -0.00956 | -0.00004 |
| 3 | diversity_selection | 2 | paired | -0.00328 | +0.00000 |
| 3 | dynamic_selection | 2 | paired | -0.00328 | +0.00000 |
| 3 | equal_weights | 2 | paired | -0.00328 | +0.00000 |
| 3 | exhaustive_selection | 2 | paired | -0.00328 | +0.00000 |
| 3 | forward_selection | 2 | paired | -0.00328 | +0.00000 |
| 3 | learned_weights | 2 | paired | -0.00956 | -0.00004 |
| 3 | stacking | 2 | paired | -0.03406 | -0.00011 |
| 3 | threshold | 2 | paired | -0.00328 | +0.00000 |
| 3 | top_k | 2 | paired | -0.00328 | +0.00000 |
| 4 | – | 9 | paired | -0.02346 | -0.00011 |
| 5 | – | 2 | paired | -0.00956 | -0.00004 |
| 6 | backward_elimination | 7 | paired | -0.02051 | -0.00009 |
| 6 | best_party | 7 | paired | -0.02051 | -0.00009 |
| 6 | cost_aware | 7 | paired | -0.02051 | -0.00009 |
| 6 | diversity_selection | 7 | paired | -0.02051 | -0.00009 |
| 6 | dynamic_selection | 7 | paired | -0.02871 | -0.00009 |
| 6 | equal_weights | 7 | paired | -0.02871 | -0.00009 |
| 6 | exhaustive_selection | 7 | paired | -0.02051 | -0.00009 |
| 6 | forward_selection | 7 | paired | -0.02051 | -0.00009 |
| 6 | learned_weights | 7 | paired | +0.00157 | +0.00002 |
| 6 | stacking | 7 | paired | -0.01829 | -0.00005 |
| 6 | threshold | 7 | paired | -0.02871 | -0.00009 |
| 6 | top_k | 7 | paired | -0.02051 | -0.00009 |
| 8 | backward_elimination | 9 | paired | -0.02346 | -0.00011 |
| 8 | best_party | 9 | paired | -0.02346 | -0.00011 |
| 8 | cost_aware | 9 | paired | -0.02346 | -0.00011 |
| 8 | diversity_selection | 9 | paired | -0.02346 | -0.00011 |
| 8 | dynamic_selection | 9 | paired | -0.05065 | -0.00016 |
| 8 | equal_weights | 9 | paired | -0.05065 | -0.00016 |
| 8 | exhaustive_selection | 9 | paired | -0.02346 | -0.00011 |
| 8 | forward_selection | 9 | paired | -0.02346 | -0.00011 |
| 8 | learned_weights | 9 | paired | -0.02346 | -0.00011 |
| 8 | stacking | 9 | paired | -0.02346 | -0.00007 |
| 8 | threshold | 9 | paired | -0.05065 | -0.00016 |
| 8 | top_k | 9 | paired | -0.02346 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02755 | -0.00008 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01784 | -0.00008 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03551 | -0.00014 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01575 | -0.00006 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01575 | -0.00006 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01575 | -0.00006 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01784 | -0.00008 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02527 | -0.00008 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01575 | -0.00006 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02755 | -0.00008 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02755 | -0.00008 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01048 | -0.00004 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01575 | -0.00006 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7361 | 258.2337 | – | 9449472 | – |
| 2 | – | – | 0.7254 | 45.8449 | – | – | – |
| 3 | – | – | 6.6810 | – | backward_elimination 365.7826, best_party 271.5613, cost_aware 275.1184, diversity_selection 442.9752, dynamic_selection 438.5032, equal_weights 456.8855, exhaustive_selection 432.5124, forward_selection 447.5682, learned_weights 424.6552, stacking 354.9936, threshold 440.1455, top_k 440.6535 | 9838592 | – |
| 4 | – | – | 0.6511 | 139.1166 | – | 8011776 | – |
| 5 | – | – | 0.4079 | 220.1836 | – | 8024064 | – |
| 6 | – | – | 5.7589 | – | backward_elimination 106.1344, best_party 102.8735, cost_aware 103.2692, diversity_selection 106.8036, dynamic_selection 409.0982, equal_weights 402.8139, exhaustive_selection 98.6740, forward_selection 99.5386, learned_weights 400.2072, stacking 416.0160, threshold 427.6314, top_k 109.4445 | 9826304 | – |
| 7 | – | – | 0.5474 | 43.2529 | – | – | – |
| 8 | – | – | 5.8177 | – | backward_elimination 167.7387, best_party 169.4787, cost_aware 171.5330, diversity_selection 169.4679, dynamic_selection 490.2936, equal_weights 450.4699, exhaustive_selection 181.4793, forward_selection 172.3258, learned_weights 416.6464, stacking 397.9533, threshold 393.1374, top_k 156.6680 | 9654272 | – |
| 9 | – | – | 0.5289 | 44.6132 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

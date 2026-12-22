# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82726 | 0.99932 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87692 | 0.99947 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 4 | credit-card-fraud | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90447 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.78552 | 0.99921 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81175 | 0.99928 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90447 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90447 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90447 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90447 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83019 | 0.99933 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90447 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90447 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90614 | 0.99958 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87692 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90447 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90447 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85698 | 0.99937 |
| 8 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.00158 | -0.00002 |
| 3 | backward_elimination | 1 | paired | -0.00158 | -0.00002 |
| 3 | best_party | 1 | paired | -0.00158 | -0.00002 |
| 3 | cost_aware | 1 | paired | -0.00158 | -0.00002 |
| 3 | diversity_selection | 1 | paired | -0.00158 | -0.00002 |
| 3 | dynamic_selection | 1 | paired | -0.09256 | -0.00030 |
| 3 | equal_weights | 1 | paired | -0.07420 | -0.00025 |
| 3 | exhaustive_selection | 1 | paired | -0.00158 | -0.00002 |
| 3 | forward_selection | 1 | paired | -0.00158 | -0.00002 |
| 3 | learned_weights | 1 | paired | -0.00623 | -0.00004 |
| 3 | stacking | 1 | paired | -0.02455 | -0.00009 |
| 3 | threshold | 1 | paired | -0.00158 | -0.00002 |
| 3 | top_k | 1 | paired | -0.00158 | -0.00002 |
| 4 | – | 8 | paired | +0.01259 | +0.00004 |
| 5 | backward_elimination | 9 | paired | -0.02495 | -0.00009 |
| 5 | best_party | 9 | paired | -0.02495 | -0.00009 |
| 5 | cost_aware | 9 | paired | -0.02495 | -0.00009 |
| 5 | diversity_selection | 9 | paired | -0.02495 | -0.00009 |
| 5 | dynamic_selection | 9 | paired | -0.11119 | -0.00033 |
| 5 | equal_weights | 9 | paired | -0.08496 | -0.00026 |
| 5 | exhaustive_selection | 9 | paired | -0.02495 | -0.00009 |
| 5 | forward_selection | 9 | paired | -0.02495 | -0.00009 |
| 5 | learned_weights | 9 | paired | -0.03551 | -0.00012 |
| 5 | stacking | 9 | paired | -0.04093 | -0.00014 |
| 5 | threshold | 9 | paired | -0.03551 | -0.00012 |
| 5 | top_k | 9 | paired | -0.02495 | -0.00009 |
| 6 | backward_elimination | 8 | paired | +0.01259 | +0.00004 |
| 6 | best_party | 8 | paired | +0.01259 | +0.00004 |
| 6 | cost_aware | 8 | paired | +0.01259 | +0.00004 |
| 6 | diversity_selection | 8 | paired | +0.01259 | +0.00004 |
| 6 | dynamic_selection | 8 | paired | -0.05576 | -0.00018 |
| 6 | equal_weights | 8 | paired | -0.06169 | -0.00019 |
| 6 | exhaustive_selection | 8 | paired | +0.01259 | +0.00004 |
| 6 | forward_selection | 8 | paired | +0.01259 | +0.00004 |
| 6 | learned_weights | 8 | paired | +0.01426 | +0.00005 |
| 6 | stacking | 8 | paired | -0.01496 | -0.00005 |
| 6 | threshold | 8 | paired | +0.01259 | +0.00004 |
| 6 | top_k | 8 | paired | +0.01259 | +0.00004 |
| 7 | – | 9 | paired | -0.03973 | -0.00018 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08650 | -0.00027 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00465 | -0.00002 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00817 | -0.00004 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00465 | -0.00002 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02681 | -0.00009 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07362 | -0.00023 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00465 | -0.00002 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00465 | -0.00002 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00465 | -0.00002 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00465 | -0.00002 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00957 | -0.00005 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00465 | -0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 60.4687 | 0.1917 | – | – | – |
| 2 | – | – | 0.0190 | 0.1906 | – | – | – |
| 3 | – | – | 108.5855 | – | backward_elimination 0.1554, best_party 0.1545, cost_aware 0.1521, diversity_selection 0.1512, dynamic_selection 0.4656, equal_weights 0.4546, exhaustive_selection 0.1520, forward_selection 0.1740, learned_weights 0.4670, stacking 0.4604, threshold 0.1767, top_k 0.1514 | – | – |
| 4 | – | – | 0.0194 | 0.2004 | – | – | – |
| 5 | – | – | 98.1650 | – | backward_elimination 0.1605, best_party 0.1435, cost_aware 0.1428, diversity_selection 0.1470, dynamic_selection 0.4449, equal_weights 0.4401, exhaustive_selection 0.1399, forward_selection 0.1369, learned_weights 0.5527, stacking 0.4487, threshold 0.2895, top_k 0.1429 | – | – |
| 6 | – | – | 105.3865 | – | backward_elimination 0.1501, best_party 0.1644, cost_aware 0.1521, diversity_selection 0.1477, dynamic_selection 0.4350, equal_weights 0.4307, exhaustive_selection 0.1494, forward_selection 0.1571, learned_weights 0.4371, stacking 0.4912, threshold 0.1557, top_k 0.1493 | – | – |
| 7 | – | – | 0.0164 | 0.1896 | – | – | – |
| 8 | – | – | 56.5365 | 0.1800 | – | – | – |
| 9 | – | – | 58.0318 | 0.1690 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

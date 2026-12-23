# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84129 | 0.99932 |
| 2 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 3 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87486 | 0.99944 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87486 | 0.99944 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82125 | 0.99930 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84730 | 0.99937 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87486 | 0.99944 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87486 | 0.99944 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87288 | 0.99944 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87486 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86908 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87385 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87385 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87385 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87385 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87385 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87385 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84730 | 0.99937 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86493 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.02779 | -0.00009 |
| 4 | backward_elimination | 6 | paired | +0.00578 | +0.00004 |
| 4 | best_party | 6 | paired | +0.00482 | +0.00002 |
| 4 | cost_aware | 6 | paired | +0.00482 | +0.00002 |
| 4 | diversity_selection | 6 | paired | +0.00578 | +0.00004 |
| 4 | dynamic_selection | 6 | paired | -0.04783 | -0.00011 |
| 4 | equal_weights | 6 | paired | -0.02178 | -0.00004 |
| 4 | exhaustive_selection | 6 | paired | +0.00578 | +0.00004 |
| 4 | forward_selection | 6 | paired | +0.00578 | +0.00004 |
| 4 | learned_weights | 6 | paired | +0.00482 | +0.00002 |
| 4 | stacking | 6 | paired | +0.00379 | +0.00004 |
| 4 | threshold | 6 | paired | +0.00482 | +0.00002 |
| 4 | top_k | 6 | paired | +0.00578 | +0.00004 |
| 5 | – | 2 | paired | +0.00000 | +0.00000 |
| 7 | – | 6 | paired | +0.00482 | +0.00002 |
| 8 | backward_elimination | 3 | paired | +0.00477 | +0.00005 |
| 8 | best_party | 3 | paired | -0.00482 | +0.00004 |
| 8 | cost_aware | 3 | paired | -0.00482 | +0.00004 |
| 8 | diversity_selection | 3 | paired | +0.00477 | +0.00005 |
| 8 | dynamic_selection | 3 | paired | -0.01578 | +0.00000 |
| 8 | equal_weights | 3 | paired | -0.00482 | +0.00004 |
| 8 | exhaustive_selection | 3 | paired | +0.00477 | +0.00005 |
| 8 | forward_selection | 3 | paired | +0.00477 | +0.00005 |
| 8 | learned_weights | 3 | paired | -0.00482 | +0.00004 |
| 8 | stacking | 3 | paired | -0.03296 | -0.00005 |
| 8 | threshold | 3 | paired | +0.00477 | +0.00005 |
| 8 | top_k | 3 | paired | +0.00477 | +0.00005 |
| 9 | backward_elimination | 2 | paired | +0.00982 | +0.00007 |
| 9 | best_party | 2 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 2 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 2 | paired | +0.00982 | +0.00007 |
| 9 | dynamic_selection | 2 | paired | -0.07682 | -0.00018 |
| 9 | equal_weights | 2 | paired | -0.02178 | -0.00004 |
| 9 | exhaustive_selection | 2 | paired | +0.00982 | +0.00007 |
| 9 | forward_selection | 2 | paired | +0.00982 | +0.00007 |
| 9 | learned_weights | 2 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 2 | paired | -0.00415 | +0.00000 |
| 9 | threshold | 2 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 2 | paired | +0.00982 | +0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00679 | +0.00005 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01111 | -0.00001 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00320 | +0.00002 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00002 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00002 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00679 | +0.00005 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00679 | +0.00005 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01613 | -0.00001 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00766 | -0.00002 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00679 | +0.00005 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04681 | -0.00009 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00002 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00679 | +0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0146 | 0.1656 | – | – | – |
| 2 | – | – | 1.9390 | 0.1740 | – | – | – |
| 3 | – | – | 1.8752 | 0.1384 | – | – | – |
| 4 | – | – | 2.3799 | – | backward_elimination 0.1630, best_party 0.0913, cost_aware 0.0900, diversity_selection 0.1809, dynamic_selection 0.2567, equal_weights 0.2585, exhaustive_selection 0.1811, forward_selection 0.1676, learned_weights 0.2887, stacking 0.2504, threshold 0.0865, top_k 0.1666 | – | – |
| 5 | – | – | 0.0130 | 0.1272 | – | – | – |
| 6 | – | – | 1.9332 | 0.1477 | – | – | – |
| 7 | – | – | 0.0146 | 0.1336 | – | – | – |
| 8 | – | – | 2.2412 | – | backward_elimination 0.1631, best_party 0.0840, cost_aware 0.0807, diversity_selection 0.1647, dynamic_selection 0.2487, equal_weights 0.2390, exhaustive_selection 0.2039, forward_selection 0.1635, learned_weights 0.2456, stacking 0.2622, threshold 0.2018, top_k 0.1696 | – | – |
| 9 | – | – | 2.4103 | – | backward_elimination 0.1683, best_party 0.0850, cost_aware 0.0849, diversity_selection 0.1681, dynamic_selection 0.2437, equal_weights 0.2357, exhaustive_selection 0.1616, forward_selection 0.1627, learned_weights 0.2308, stacking 0.2309, threshold 0.0814, top_k 0.1601 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

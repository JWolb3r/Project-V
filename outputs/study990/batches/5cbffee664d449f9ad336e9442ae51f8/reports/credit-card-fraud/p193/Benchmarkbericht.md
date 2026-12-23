# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 1 | credit-card-fraud | knn | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 1 | credit-card-fraud | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 1 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 1 | credit-card-fraud | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 2 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90430 | 0.99954 |
| 2 | credit-card-fraud | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90430 | 0.99954 |
| 2 | credit-card-fraud | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90430 | 0.99954 |
| 2 | credit-card-fraud | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90430 | 0.99954 |
| 2 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82415 | 0.99932 |
| 2 | credit-card-fraud | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83019 | 0.99933 |
| 2 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90430 | 0.99954 |
| 2 | credit-card-fraud | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90430 | 0.99954 |
| 2 | credit-card-fraud | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90430 | 0.99954 |
| 2 | credit-card-fraud | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90430 | 0.99954 |
| 2 | credit-card-fraud | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90430 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 4 | credit-card-fraud | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 5 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 6 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89013 | 0.99953 |
| 6 | credit-card-fraud | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86941 | 0.99937 |
| 6 | credit-card-fraud | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86941 | 0.99937 |
| 6 | credit-card-fraud | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89013 | 0.99953 |
| 6 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 6 | credit-card-fraud | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 6 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89013 | 0.99953 |
| 6 | credit-card-fraud | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89013 | 0.99953 |
| 6 | credit-card-fraud | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 6 | credit-card-fraud | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89013 | 0.99953 |
| 6 | credit-card-fraud | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89013 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 8 | credit-card-fraud | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90430 | 0.99954 |
| 9 | credit-card-fraud | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86941 | 0.99937 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.02871 | -0.00009 |
| 1 | best_party | 5 | paired | +0.01243 | +0.00005 |
| 1 | cost_aware | 5 | paired | +0.01243 | +0.00005 |
| 1 | diversity_selection | 5 | paired | +0.01243 | +0.00005 |
| 1 | dynamic_selection | 5 | paired | -0.03949 | -0.00012 |
| 1 | equal_weights | 5 | paired | -0.02871 | -0.00009 |
| 1 | exhaustive_selection | 5 | paired | +0.01243 | +0.00005 |
| 1 | forward_selection | 5 | paired | +0.01243 | +0.00005 |
| 1 | learned_weights | 5 | paired | +0.01243 | +0.00005 |
| 1 | stacking | 5 | paired | -0.00328 | +0.00000 |
| 1 | threshold | 5 | paired | +0.01243 | +0.00005 |
| 1 | top_k | 5 | paired | +0.01243 | +0.00005 |
| 2 | backward_elimination | 3 | paired | +0.00597 | +0.00000 |
| 2 | best_party | 3 | paired | +0.00597 | +0.00000 |
| 2 | cost_aware | 3 | paired | +0.00597 | +0.00000 |
| 2 | diversity_selection | 3 | paired | +0.00597 | +0.00000 |
| 2 | dynamic_selection | 3 | paired | -0.07417 | -0.00023 |
| 2 | equal_weights | 3 | paired | -0.06813 | -0.00021 |
| 2 | exhaustive_selection | 3 | paired | +0.00597 | +0.00000 |
| 2 | forward_selection | 3 | paired | +0.00597 | +0.00000 |
| 2 | learned_weights | 3 | paired | +0.00597 | +0.00000 |
| 2 | stacking | 3 | paired | +0.00314 | +0.00002 |
| 2 | threshold | 3 | paired | +0.00597 | +0.00000 |
| 2 | top_k | 3 | paired | +0.00597 | +0.00000 |
| 4 | – | 5 | paired | +0.01243 | +0.00005 |
| 6 | backward_elimination | 7 | paired | -0.00820 | -0.00002 |
| 6 | best_party | 7 | paired | -0.02892 | -0.00018 |
| 6 | cost_aware | 7 | paired | -0.02892 | -0.00018 |
| 6 | diversity_selection | 7 | paired | -0.00820 | -0.00002 |
| 6 | dynamic_selection | 7 | paired | -0.03406 | -0.00011 |
| 6 | equal_weights | 7 | paired | -0.03406 | -0.00011 |
| 6 | exhaustive_selection | 7 | paired | -0.00820 | -0.00002 |
| 6 | forward_selection | 7 | paired | -0.00820 | -0.00002 |
| 6 | learned_weights | 7 | paired | -0.01829 | -0.00005 |
| 6 | stacking | 7 | paired | -0.03949 | -0.00012 |
| 6 | threshold | 7 | paired | -0.00820 | -0.00002 |
| 6 | top_k | 7 | paired | -0.00820 | -0.00002 |
| 8 | – | 3 | paired | +0.00597 | +0.00000 |
| 9 | – | 7 | paired | -0.02892 | -0.00018 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01031 | -0.00004 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04363 | -0.00013 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00340 | +0.00001 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00350 | -0.00004 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00350 | -0.00004 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00340 | +0.00001 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00340 | +0.00001 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00340 | +0.00001 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01321 | -0.00004 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00004 | +0.00000 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00350 | -0.00004 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04924 | -0.00015 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00340 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.4579 | – | backward_elimination 94.3995, best_party 32.2562, cost_aware 34.2607, diversity_selection 33.5270, dynamic_selection 133.9829, equal_weights 129.9705, exhaustive_selection 46.4990, forward_selection 45.5720, learned_weights 119.5937, stacking 132.0400, threshold 43.5208, top_k 45.6827 | 9805824 | – |
| 2 | – | – | 6.2832 | – | backward_elimination 32.6265, best_party 28.6199, cost_aware 29.3405, diversity_selection 28.0933, dynamic_selection 143.2948, equal_weights 145.8045, exhaustive_selection 30.8950, forward_selection 28.6866, learned_weights 141.3071, stacking 149.9682, threshold 26.2269, top_k 32.2193 | 10010624 | – |
| 3 | – | – | 0.5919 | 45.9071 | – | – | – |
| 4 | – | – | 0.3175 | 39.6083 | – | 9547776 | – |
| 5 | – | – | 0.7225 | 47.1445 | – | – | – |
| 6 | – | – | 6.8588 | – | backward_elimination 94.8312, best_party 75.8519, cost_aware 68.7305, diversity_selection 107.6881, dynamic_selection 124.6533, equal_weights 119.7257, exhaustive_selection 103.5494, forward_selection 105.4255, learned_weights 121.2661, stacking 136.4110, threshold 101.1377, top_k 101.9910 | 9908224 | – |
| 7 | – | – | 0.5341 | 40.9909 | – | – | – |
| 8 | – | – | 0.2959 | 27.7380 | – | 8146944 | – |
| 9 | – | – | 0.3545 | 58.5740 | – | 6844416 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

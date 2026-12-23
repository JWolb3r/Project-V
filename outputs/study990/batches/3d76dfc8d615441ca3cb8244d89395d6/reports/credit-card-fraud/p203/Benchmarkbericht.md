# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 2 | credit-card-fraud | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86412 | 0.99933 |
| 3 | credit-card-fraud | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83604 | 0.99933 |
| 4 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56708 | 0.99865 |
| 6 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 7 | credit-card-fraud | knn | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91976 | 0.99963 |
| 7 | credit-card-fraud | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91976 | 0.99963 |
| 7 | credit-card-fraud | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91976 | 0.99963 |
| 7 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69330 | 0.99900 |
| 7 | credit-card-fraud | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78552 | 0.99921 |
| 7 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91976 | 0.99963 |
| 7 | credit-card-fraud | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91976 | 0.99963 |
| 7 | credit-card-fraud | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91976 | 0.99963 |
| 7 | credit-card-fraud | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 7 | credit-card-fraud | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91976 | 0.99963 |
| 7 | credit-card-fraud | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91976 | 0.99963 |
| 8 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89013 | 0.99953 |
| 8 | credit-card-fraud | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86412 | 0.99933 |
| 8 | credit-card-fraud | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86412 | 0.99933 |
| 8 | credit-card-fraud | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89013 | 0.99953 |
| 8 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69330 | 0.99900 |
| 8 | credit-card-fraud | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 8 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89013 | 0.99953 |
| 8 | credit-card-fraud | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89013 | 0.99953 |
| 8 | credit-card-fraud | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89832 | 0.99954 |
| 8 | credit-card-fraud | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 8 | credit-card-fraud | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 8 | credit-card-fraud | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89013 | 0.99953 |
| 9 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74978 | 0.99912 |
| 9 | credit-card-fraud | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78552 | 0.99921 |
| 9 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91529 | 0.99961 |
| 9 | credit-card-fraud | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89358 | 0.99953 |
| 9 | credit-card-fraud | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92096 | 0.99963 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.03420 | -0.00021 |
| 3 | – | 4 | paired | -0.06228 | -0.00021 |
| 5 | – | 1 | paired | -0.33125 | -0.00090 |
| 7 | backward_elimination | 4 | paired | -0.04502 | -0.00014 |
| 7 | best_party | 4 | paired | +0.02143 | +0.00009 |
| 7 | cost_aware | 4 | paired | +0.02143 | +0.00009 |
| 7 | diversity_selection | 4 | paired | +0.02143 | +0.00009 |
| 7 | dynamic_selection | 4 | paired | -0.20503 | -0.00054 |
| 7 | equal_weights | 4 | paired | -0.11281 | -0.00033 |
| 7 | exhaustive_selection | 4 | paired | +0.02143 | +0.00009 |
| 7 | forward_selection | 4 | paired | +0.02143 | +0.00009 |
| 7 | learned_weights | 4 | paired | +0.02143 | +0.00009 |
| 7 | stacking | 4 | paired | -0.00328 | +0.00000 |
| 7 | threshold | 4 | paired | +0.02143 | +0.00009 |
| 7 | top_k | 4 | paired | +0.02143 | +0.00009 |
| 8 | backward_elimination | 6 | paired | -0.00820 | -0.00002 |
| 8 | best_party | 6 | paired | -0.03420 | -0.00021 |
| 8 | cost_aware | 6 | paired | -0.03420 | -0.00021 |
| 8 | diversity_selection | 6 | paired | -0.00820 | -0.00002 |
| 8 | dynamic_selection | 6 | paired | -0.20503 | -0.00054 |
| 8 | equal_weights | 6 | paired | -0.10606 | -0.00032 |
| 8 | exhaustive_selection | 6 | paired | -0.00820 | -0.00002 |
| 8 | forward_selection | 6 | paired | -0.00820 | -0.00002 |
| 8 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 6 | paired | -0.00328 | +0.00000 |
| 8 | threshold | 6 | paired | -0.00328 | +0.00000 |
| 8 | top_k | 6 | paired | -0.00820 | -0.00002 |
| 9 | backward_elimination | 1 | paired | +0.02264 | +0.00009 |
| 9 | best_party | 1 | paired | +0.02264 | +0.00009 |
| 9 | cost_aware | 1 | paired | +0.02264 | +0.00009 |
| 9 | diversity_selection | 1 | paired | +0.02264 | +0.00009 |
| 9 | dynamic_selection | 1 | paired | -0.14854 | -0.00042 |
| 9 | equal_weights | 1 | paired | -0.11281 | -0.00033 |
| 9 | exhaustive_selection | 1 | paired | +0.02264 | +0.00009 |
| 9 | forward_selection | 1 | paired | +0.02264 | +0.00009 |
| 9 | learned_weights | 1 | paired | +0.01696 | +0.00007 |
| 9 | stacking | 1 | paired | -0.00161 | +0.00000 |
| 9 | threshold | 1 | paired | -0.00474 | -0.00002 |
| 9 | top_k | 1 | paired | +0.02264 | +0.00009 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01020 | -0.00002 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01196 | +0.00005 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00329 | -0.00001 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00447 | +0.00002 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18620 | -0.00050 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11056 | -0.00033 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01280 | +0.00005 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01196 | +0.00005 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14258 | -0.00044 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01196 | +0.00005 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00329 | -0.00001 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01196 | +0.00005 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00272 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6117 | 45.2631 | – | – | – |
| 2 | – | – | 0.1991 | 4.5652 | – | 6696960 | – |
| 3 | – | – | 0.2833 | 6.2457 | – | 8056832 | – |
| 4 | – | – | 0.5547 | 43.7737 | – | – | – |
| 5 | – | – | 0.2296 | 5.5840 | – | 7995392 | – |
| 6 | – | – | 0.5272 | 44.6466 | – | – | – |
| 7 | – | – | 7.0748 | – | backward_elimination 15.7216, best_party 4.8295, cost_aware 4.9922, diversity_selection 5.4953, dynamic_selection 25.3342, equal_weights 19.4698, exhaustive_selection 5.7055, forward_selection 5.8241, learned_weights 21.0456, stacking 14.5840, threshold 2.8485, top_k 4.5819 | 9891840 | – |
| 8 | – | – | 6.8908 | – | backward_elimination 12.0837, best_party 3.4789, cost_aware 5.3150, diversity_selection 7.8458, dynamic_selection 18.5528, equal_weights 27.7506, exhaustive_selection 10.0884, forward_selection 7.8588, learned_weights 21.6275, stacking 32.0997, threshold 12.2163, top_k 22.0262 | 10665984 | – |
| 9 | – | – | 6.6031 | – | backward_elimination 6.2787, best_party 5.5242, cost_aware 4.7856, diversity_selection 7.0732, dynamic_selection 39.0161, equal_weights 41.5839, exhaustive_selection 6.2007, forward_selection 6.2908, learned_weights 34.6381, stacking 41.7238, threshold 11.0879, top_k 5.4307 | 10002432 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

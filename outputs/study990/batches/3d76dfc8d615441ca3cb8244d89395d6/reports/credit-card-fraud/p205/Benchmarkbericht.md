# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 1 | credit-card-fraud | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84310 | 0.99926 |
| 1 | credit-card-fraud | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 1 | credit-card-fraud | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81514 | 0.99928 |
| 1 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69330 | 0.99900 |
| 1 | credit-card-fraud | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78552 | 0.99921 |
| 1 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 1 | credit-card-fraud | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 1 | credit-card-fraud | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 1 | credit-card-fraud | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86653 | 0.99944 |
| 1 | credit-card-fraud | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81514 | 0.99928 |
| 1 | credit-card-fraud | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 2 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 3 | credit-card-fraud | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85057 | 0.99930 |
| 3 | credit-card-fraud | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85057 | 0.99930 |
| 3 | credit-card-fraud | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 3 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 3 | credit-card-fraud | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83019 | 0.99933 |
| 3 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 3 | credit-card-fraud | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 3 | credit-card-fraud | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 3 | credit-card-fraud | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81175 | 0.99928 |
| 3 | credit-card-fraud | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 4 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.74978 | 0.99912 |
| 6 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |
| 7 | credit-card-fraud | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |
| 7 | credit-card-fraud | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |
| 7 | credit-card-fraud | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |
| 7 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.75721 | 0.99914 |
| 7 | credit-card-fraud | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78552 | 0.99921 |
| 7 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |
| 7 | credit-card-fraud | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |
| 7 | credit-card-fraud | knn | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 7 | credit-card-fraud | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 7 | credit-card-fraud | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 7 | credit-card-fraud | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |
| 8 | credit-card-fraud | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84310 | 0.99926 |
| 9 | credit-card-fraud | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.05365 | -0.00018 |
| 1 | best_party | 4 | paired | -0.05522 | -0.00028 |
| 1 | cost_aware | 4 | paired | -0.05365 | -0.00018 |
| 1 | diversity_selection | 4 | paired | -0.08319 | -0.00026 |
| 1 | dynamic_selection | 4 | paired | -0.20503 | -0.00054 |
| 1 | equal_weights | 4 | paired | -0.11281 | -0.00033 |
| 1 | exhaustive_selection | 4 | paired | -0.05365 | -0.00018 |
| 1 | forward_selection | 4 | paired | -0.05365 | -0.00018 |
| 1 | learned_weights | 4 | paired | -0.04805 | -0.00016 |
| 1 | stacking | 4 | paired | -0.03180 | -0.00011 |
| 1 | threshold | 4 | paired | -0.08319 | -0.00026 |
| 1 | top_k | 4 | paired | -0.05365 | -0.00018 |
| 3 | backward_elimination | 6 | paired | -0.04502 | -0.00014 |
| 3 | best_party | 6 | paired | -0.04775 | -0.00025 |
| 3 | cost_aware | 6 | paired | -0.04775 | -0.00025 |
| 3 | diversity_selection | 6 | paired | -0.04502 | -0.00014 |
| 3 | dynamic_selection | 6 | paired | -0.10606 | -0.00032 |
| 3 | equal_weights | 6 | paired | -0.06813 | -0.00021 |
| 3 | exhaustive_selection | 6 | paired | -0.04502 | -0.00014 |
| 3 | forward_selection | 6 | paired | -0.04502 | -0.00014 |
| 3 | learned_weights | 6 | paired | -0.05065 | -0.00016 |
| 3 | stacking | 6 | paired | -0.03406 | -0.00011 |
| 3 | threshold | 6 | paired | -0.08658 | -0.00026 |
| 3 | top_k | 6 | paired | -0.04502 | -0.00014 |
| 5 | – | 6 | paired | -0.14854 | -0.00042 |
| 7 | backward_elimination | 2 | paired | -0.00309 | -0.00002 |
| 7 | best_party | 2 | paired | -0.00309 | -0.00002 |
| 7 | cost_aware | 2 | paired | -0.00309 | -0.00002 |
| 7 | diversity_selection | 2 | paired | -0.00309 | -0.00002 |
| 7 | dynamic_selection | 2 | paired | -0.14111 | -0.00040 |
| 7 | equal_weights | 2 | paired | -0.11281 | -0.00033 |
| 7 | exhaustive_selection | 2 | paired | -0.00309 | -0.00002 |
| 7 | forward_selection | 2 | paired | -0.00309 | -0.00002 |
| 7 | learned_weights | 2 | paired | +0.01243 | +0.00005 |
| 7 | stacking | 2 | paired | -0.01320 | -0.00004 |
| 7 | threshold | 2 | paired | -0.01829 | -0.00005 |
| 7 | top_k | 2 | paired | -0.00309 | -0.00002 |
| 8 | – | 4 | paired | -0.05522 | -0.00028 |
| 9 | – | 2 | paired | -0.00309 | -0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15073 | -0.00042 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03536 | -0.00018 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03392 | -0.00011 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03392 | -0.00011 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06895 | -0.00024 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02876 | -0.00009 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03392 | -0.00011 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02635 | -0.00008 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03392 | -0.00011 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09792 | -0.00029 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04377 | -0.00014 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03483 | -0.00015 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06268 | -0.00019 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.8651 | – | backward_elimination 10.2713, best_party 4.1797, cost_aware 9.4451, diversity_selection 13.1530, dynamic_selection 27.4962, equal_weights 20.2676, exhaustive_selection 11.3718, forward_selection 11.2422, learned_weights 29.3441, stacking 36.2612, threshold 16.5055, top_k 11.7428 | 10141696 | – |
| 2 | – | – | 0.7498 | 45.1946 | – | – | – |
| 3 | – | – | 6.2566 | – | backward_elimination 18.2390, best_party 4.6365, cost_aware 4.4891, diversity_selection 33.2385, dynamic_selection 48.0116, equal_weights 50.6422, exhaustive_selection 32.7653, forward_selection 34.5282, learned_weights 52.2857, stacking 48.0193, threshold 46.1184, top_k 31.4291 | 9998336 | – |
| 4 | – | – | 0.5365 | 44.2603 | – | – | – |
| 5 | – | – | 0.1467 | 9.7530 | – | 5914624 | – |
| 6 | – | – | 0.5909 | 44.8935 | – | – | – |
| 7 | – | – | 6.0102 | – | backward_elimination 6.5262, best_party 6.8227, cost_aware 6.6334, diversity_selection 9.0908, dynamic_selection 48.0447, equal_weights 35.7744, exhaustive_selection 5.2994, forward_selection 5.8066, learned_weights 41.6354, stacking 33.0853, threshold 13.6482, top_k 7.9393 | 9875456 | – |
| 8 | – | – | 0.2435 | 5.4424 | – | 8306688 | – |
| 9 | – | – | 0.2418 | 6.4466 | – | 6606848 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

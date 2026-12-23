# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 1 | credit-card-fraud | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85057 | 0.99930 |
| 1 | credit-card-fraud | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85057 | 0.99930 |
| 1 | credit-card-fraud | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 1 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 1 | credit-card-fraud | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83019 | 0.99933 |
| 1 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 1 | credit-card-fraud | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 1 | credit-card-fraud | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 1 | credit-card-fraud | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81175 | 0.99928 |
| 1 | credit-card-fraud | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 2 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89523 | 0.99953 |
| 3 | credit-card-fraud | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89523 | 0.99953 |
| 3 | credit-card-fraud | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89523 | 0.99953 |
| 3 | credit-card-fraud | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89523 | 0.99953 |
| 3 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.75721 | 0.99914 |
| 3 | credit-card-fraud | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78552 | 0.99921 |
| 3 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89523 | 0.99953 |
| 3 | credit-card-fraud | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89523 | 0.99953 |
| 3 | credit-card-fraud | knn | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 3 | credit-card-fraud | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 3 | credit-card-fraud | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 3 | credit-card-fraud | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89523 | 0.99953 |
| 4 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84467 | 0.99937 |
| 5 | credit-card-fraud | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84310 | 0.99926 |
| 5 | credit-card-fraud | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84467 | 0.99937 |
| 5 | credit-card-fraud | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81514 | 0.99928 |
| 5 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69330 | 0.99900 |
| 5 | credit-card-fraud | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78552 | 0.99921 |
| 5 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84467 | 0.99937 |
| 5 | credit-card-fraud | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84467 | 0.99937 |
| 5 | credit-card-fraud | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 5 | credit-card-fraud | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86653 | 0.99944 |
| 5 | credit-card-fraud | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81514 | 0.99928 |
| 5 | credit-card-fraud | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84467 | 0.99937 |
| 6 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89523 | 0.99953 |
| 8 | credit-card-fraud | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.74978 | 0.99912 |
| 9 | credit-card-fraud | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84310 | 0.99926 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.04502 | -0.00014 |
| 1 | best_party | 6 | paired | -0.04775 | -0.00025 |
| 1 | cost_aware | 6 | paired | -0.04775 | -0.00025 |
| 1 | diversity_selection | 6 | paired | -0.04502 | -0.00014 |
| 1 | dynamic_selection | 6 | paired | -0.10606 | -0.00032 |
| 1 | equal_weights | 6 | paired | -0.06813 | -0.00021 |
| 1 | exhaustive_selection | 6 | paired | -0.04502 | -0.00014 |
| 1 | forward_selection | 6 | paired | -0.04502 | -0.00014 |
| 1 | learned_weights | 6 | paired | -0.05065 | -0.00016 |
| 1 | stacking | 6 | paired | -0.03406 | -0.00011 |
| 1 | threshold | 6 | paired | -0.08658 | -0.00026 |
| 1 | top_k | 6 | paired | -0.04502 | -0.00014 |
| 3 | backward_elimination | 2 | paired | -0.00309 | -0.00002 |
| 3 | best_party | 2 | paired | -0.00309 | -0.00002 |
| 3 | cost_aware | 2 | paired | -0.00309 | -0.00002 |
| 3 | diversity_selection | 2 | paired | -0.00309 | -0.00002 |
| 3 | dynamic_selection | 2 | paired | -0.14111 | -0.00040 |
| 3 | equal_weights | 2 | paired | -0.11281 | -0.00033 |
| 3 | exhaustive_selection | 2 | paired | -0.00309 | -0.00002 |
| 3 | forward_selection | 2 | paired | -0.00309 | -0.00002 |
| 3 | learned_weights | 2 | paired | +0.01243 | +0.00005 |
| 3 | stacking | 2 | paired | -0.01320 | -0.00004 |
| 3 | threshold | 2 | paired | -0.01829 | -0.00005 |
| 3 | top_k | 2 | paired | -0.00309 | -0.00002 |
| 5 | backward_elimination | 4 | paired | -0.05365 | -0.00018 |
| 5 | best_party | 4 | paired | -0.05522 | -0.00028 |
| 5 | cost_aware | 4 | paired | -0.05365 | -0.00018 |
| 5 | diversity_selection | 4 | paired | -0.08319 | -0.00026 |
| 5 | dynamic_selection | 4 | paired | -0.20503 | -0.00054 |
| 5 | equal_weights | 4 | paired | -0.11281 | -0.00033 |
| 5 | exhaustive_selection | 4 | paired | -0.05365 | -0.00018 |
| 5 | forward_selection | 4 | paired | -0.05365 | -0.00018 |
| 5 | learned_weights | 4 | paired | -0.04805 | -0.00016 |
| 5 | stacking | 4 | paired | -0.03180 | -0.00011 |
| 5 | threshold | 4 | paired | -0.08319 | -0.00026 |
| 5 | top_k | 4 | paired | -0.05365 | -0.00018 |
| 7 | – | 2 | paired | -0.00309 | -0.00002 |
| 8 | – | 6 | paired | -0.14854 | -0.00042 |
| 9 | – | 4 | paired | -0.05522 | -0.00028 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09792 | -0.00029 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06268 | -0.00019 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03392 | -0.00011 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03483 | -0.00015 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03392 | -0.00011 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02876 | -0.00009 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02635 | -0.00008 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03392 | -0.00011 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03392 | -0.00011 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04377 | -0.00014 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03536 | -0.00018 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15073 | -0.00042 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06895 | -0.00024 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.4442 | – | backward_elimination 18.9921, best_party 7.1848, cost_aware 7.0588, diversity_selection 16.7491, dynamic_selection 25.3566, equal_weights 29.0949, exhaustive_selection 16.3409, forward_selection 18.5439, learned_weights 27.6851, stacking 25.5602, threshold 19.0504, top_k 20.3511 | 9666560 | – |
| 2 | – | – | 0.4499 | 44.6412 | – | – | – |
| 3 | – | – | 6.5110 | – | backward_elimination 6.7670, best_party 6.5036, cost_aware 7.5179, diversity_selection 8.2722, dynamic_selection 44.1540, equal_weights 55.6970, exhaustive_selection 8.8802, forward_selection 9.5102, learned_weights 49.8071, stacking 50.0081, threshold 14.0651, top_k 6.8929 | 10137600 | – |
| 4 | – | – | 0.7079 | 45.0349 | – | – | – |
| 5 | – | – | 6.1308 | – | backward_elimination 13.4007, best_party 8.1343, cost_aware 10.4005, diversity_selection 28.0251, dynamic_selection 40.5486, equal_weights 36.6379, exhaustive_selection 11.1064, forward_selection 14.0232, learned_weights 32.7690, stacking 27.7365, threshold 20.5306, top_k 15.3424 | 9949184 | – |
| 6 | – | – | 0.7174 | 46.6903 | – | – | – |
| 7 | – | – | 0.2740 | 6.3657 | – | 8192000 | – |
| 8 | – | – | 0.2068 | 9.1737 | – | 9420800 | – |
| 9 | – | – | 0.2588 | 5.6712 | – | 6578176 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

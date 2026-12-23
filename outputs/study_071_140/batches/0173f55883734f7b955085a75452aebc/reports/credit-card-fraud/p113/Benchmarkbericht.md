# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 2 | credit-card-fraud | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58507 | 0.99881 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82415 | 0.99932 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 5 | credit-card-fraud | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77337 | 0.99916 |
| 6 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51266 | 0.99868 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49967 | 0.99867 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.37520 | -0.00079 |
| 2 | – | 3 | paired | -0.03590 | -0.00012 |
| 4 | backward_elimination | 3 | paired | -0.03590 | -0.00012 |
| 4 | best_party | 3 | paired | -0.03590 | -0.00012 |
| 4 | cost_aware | 3 | paired | -0.03590 | -0.00012 |
| 4 | diversity_selection | 3 | paired | -0.03590 | -0.00012 |
| 4 | dynamic_selection | 3 | paired | -0.37520 | -0.00079 |
| 4 | equal_weights | 3 | paired | -0.28980 | -0.00067 |
| 4 | exhaustive_selection | 3 | paired | -0.03590 | -0.00012 |
| 4 | forward_selection | 3 | paired | -0.03590 | -0.00012 |
| 4 | learned_weights | 3 | paired | -0.03590 | -0.00012 |
| 4 | stacking | 3 | paired | -0.02720 | -0.00009 |
| 4 | threshold | 3 | paired | -0.05072 | -0.00016 |
| 4 | top_k | 3 | paired | -0.03590 | -0.00012 |
| 5 | – | 6 | paired | -0.10149 | -0.00032 |
| 7 | backward_elimination | 9 | paired | -0.01367 | -0.00005 |
| 7 | best_party | 9 | paired | -0.01367 | -0.00005 |
| 7 | cost_aware | 9 | paired | -0.01367 | -0.00005 |
| 7 | diversity_selection | 9 | paired | -0.01367 | -0.00005 |
| 7 | dynamic_selection | 9 | paired | -0.37520 | -0.00079 |
| 7 | equal_weights | 9 | paired | -0.36221 | -0.00079 |
| 7 | exhaustive_selection | 9 | paired | -0.01367 | -0.00005 |
| 7 | forward_selection | 9 | paired | -0.01367 | -0.00005 |
| 7 | learned_weights | 9 | paired | -0.01367 | -0.00005 |
| 7 | stacking | 9 | paired | -0.03020 | -0.00011 |
| 7 | threshold | 9 | paired | -0.01367 | -0.00005 |
| 7 | top_k | 9 | paired | -0.01367 | -0.00005 |
| 8 | backward_elimination | 6 | paired | -0.00526 | -0.00002 |
| 8 | best_party | 6 | paired | -0.00526 | -0.00002 |
| 8 | cost_aware | 6 | paired | -0.00526 | -0.00002 |
| 8 | diversity_selection | 6 | paired | -0.00526 | -0.00002 |
| 8 | dynamic_selection | 6 | paired | -0.37520 | -0.00079 |
| 8 | equal_weights | 6 | paired | -0.37520 | -0.00081 |
| 8 | exhaustive_selection | 6 | paired | -0.00526 | -0.00002 |
| 8 | forward_selection | 6 | paired | -0.00526 | -0.00002 |
| 8 | learned_weights | 6 | paired | -0.00526 | -0.00002 |
| 8 | stacking | 6 | paired | -0.02157 | -0.00007 |
| 8 | threshold | 6 | paired | -0.00526 | -0.00002 |
| 8 | top_k | 6 | paired | -0.00526 | -0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02632 | -0.00009 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02321 | -0.00008 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.34240 | -0.00075 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17086 | -0.00041 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.37520 | -0.00079 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0128 | 0.0827 | – | – | – |
| 2 | – | – | 0.0121 | 0.0778 | – | – | – |
| 3 | – | – | 1.1473 | 0.0869 | – | – | – |
| 4 | – | – | 3.2387 | – | backward_elimination 0.0326, best_party 0.0294, cost_aware 0.0320, diversity_selection 0.0301, dynamic_selection 0.1546, equal_weights 0.1454, exhaustive_selection 0.0315, forward_selection 0.0311, learned_weights 0.1418, stacking 0.1378, threshold 0.0563, top_k 0.0291 | – | – |
| 5 | – | – | 0.0134 | 0.0810 | – | – | – |
| 6 | – | – | 1.2673 | 0.0935 | – | – | – |
| 7 | – | – | 3.2265 | – | backward_elimination 0.0332, best_party 0.0314, cost_aware 0.0311, diversity_selection 0.0325, dynamic_selection 0.1607, equal_weights 0.1435, exhaustive_selection 0.0318, forward_selection 0.0313, learned_weights 0.1462, stacking 0.1360, threshold 0.0291, top_k 0.0311 | – | – |
| 8 | – | – | 3.0935 | – | backward_elimination 0.0310, best_party 0.0287, cost_aware 0.0306, diversity_selection 0.0329, dynamic_selection 0.1564, equal_weights 0.1478, exhaustive_selection 0.0299, forward_selection 0.0287, learned_weights 0.1487, stacking 0.1435, threshold 0.0300, top_k 0.0289 | – | – |
| 9 | – | – | 1.2585 | 0.0972 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51266 | 0.99868 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84467 | 0.99937 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 4 | credit-card-fraud | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 5 | credit-card-fraud | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58507 | 0.99881 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82415 | 0.99932 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77337 | 0.99916 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99867 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.01367 | -0.00005 |
| 2 | best_party | 9 | paired | -0.01367 | -0.00005 |
| 2 | cost_aware | 9 | paired | -0.01367 | -0.00005 |
| 2 | diversity_selection | 9 | paired | -0.01367 | -0.00005 |
| 2 | dynamic_selection | 9 | paired | -0.37520 | -0.00079 |
| 2 | equal_weights | 9 | paired | -0.36221 | -0.00079 |
| 2 | exhaustive_selection | 9 | paired | -0.01367 | -0.00005 |
| 2 | forward_selection | 9 | paired | -0.01367 | -0.00005 |
| 2 | learned_weights | 9 | paired | -0.01367 | -0.00005 |
| 2 | stacking | 9 | paired | -0.03020 | -0.00011 |
| 2 | threshold | 9 | paired | -0.01367 | -0.00005 |
| 2 | top_k | 9 | paired | -0.01367 | -0.00005 |
| 4 | – | 9 | paired | -0.37520 | -0.00079 |
| 5 | – | 1 | paired | -0.03590 | -0.00012 |
| 6 | backward_elimination | 1 | paired | -0.03590 | -0.00012 |
| 6 | best_party | 1 | paired | -0.03590 | -0.00012 |
| 6 | cost_aware | 1 | paired | -0.03590 | -0.00012 |
| 6 | diversity_selection | 1 | paired | -0.03590 | -0.00012 |
| 6 | dynamic_selection | 1 | paired | -0.37520 | -0.00079 |
| 6 | equal_weights | 1 | paired | -0.28980 | -0.00067 |
| 6 | exhaustive_selection | 1 | paired | -0.03590 | -0.00012 |
| 6 | forward_selection | 1 | paired | -0.03590 | -0.00012 |
| 6 | learned_weights | 1 | paired | -0.03590 | -0.00012 |
| 6 | stacking | 1 | paired | -0.02720 | -0.00009 |
| 6 | threshold | 1 | paired | -0.05072 | -0.00016 |
| 6 | top_k | 1 | paired | -0.03590 | -0.00012 |
| 7 | – | 3 | paired | -0.10149 | -0.00032 |
| 8 | backward_elimination | 3 | paired | -0.00526 | -0.00002 |
| 8 | best_party | 3 | paired | -0.00526 | -0.00002 |
| 8 | cost_aware | 3 | paired | -0.00526 | -0.00002 |
| 8 | diversity_selection | 3 | paired | -0.00526 | -0.00002 |
| 8 | dynamic_selection | 3 | paired | -0.37520 | -0.00079 |
| 8 | equal_weights | 3 | paired | -0.37520 | -0.00081 |
| 8 | exhaustive_selection | 3 | paired | -0.00526 | -0.00002 |
| 8 | forward_selection | 3 | paired | -0.00526 | -0.00002 |
| 8 | learned_weights | 3 | paired | -0.00526 | -0.00002 |
| 8 | stacking | 3 | paired | -0.02157 | -0.00007 |
| 8 | threshold | 3 | paired | -0.00526 | -0.00002 |
| 8 | top_k | 3 | paired | -0.00526 | -0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02321 | -0.00008 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02632 | -0.00009 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.37520 | -0.00079 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17086 | -0.00041 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.34240 | -0.00075 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01828 | -0.00006 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2572 | 0.0912 | – | – | – |
| 2 | – | – | 3.3097 | – | backward_elimination 0.0315, best_party 0.0306, cost_aware 0.0287, diversity_selection 0.0352, dynamic_selection 0.1506, equal_weights 0.1379, exhaustive_selection 0.0279, forward_selection 0.0310, learned_weights 0.1475, stacking 0.1453, threshold 0.0321, top_k 0.0329 | – | – |
| 3 | – | – | 1.2974 | 0.0904 | – | – | – |
| 4 | – | – | 0.0144 | 0.0774 | – | – | – |
| 5 | – | – | 0.0122 | 0.0957 | – | – | – |
| 6 | – | – | 3.4926 | – | backward_elimination 0.0324, best_party 0.0296, cost_aware 0.0305, diversity_selection 0.0299, dynamic_selection 0.1576, equal_weights 0.1428, exhaustive_selection 0.0299, forward_selection 0.0308, learned_weights 0.1430, stacking 0.1474, threshold 0.0617, top_k 0.0310 | – | – |
| 7 | – | – | 0.0123 | 0.0839 | – | – | – |
| 8 | – | – | 3.2304 | – | backward_elimination 0.0331, best_party 0.0301, cost_aware 0.0298, diversity_selection 0.0293, dynamic_selection 0.1545, equal_weights 0.1429, exhaustive_selection 0.0294, forward_selection 0.0288, learned_weights 0.1451, stacking 0.1496, threshold 0.0328, top_k 0.0299 | – | – |
| 9 | – | – | 1.2876 | 0.0919 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

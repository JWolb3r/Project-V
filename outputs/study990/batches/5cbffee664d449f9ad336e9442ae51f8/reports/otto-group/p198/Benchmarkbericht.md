# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46103 | 0.57450 |
| 3 | otto-group | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64929 | 0.74604 |
| 3 | otto-group | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.58747 | 0.69126 |
| 3 | otto-group | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64929 | 0.74604 |
| 3 | otto-group | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64929 | 0.74604 |
| 3 | otto-group | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61516 | 0.73505 |
| 3 | otto-group | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64929 | 0.74604 |
| 3 | otto-group | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64929 | 0.74604 |
| 3 | otto-group | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64929 | 0.74604 |
| 3 | otto-group | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63582 | 0.73828 |
| 3 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69147 | 0.76155 |
| 3 | otto-group | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.62206 | 0.72956 |
| 3 | otto-group | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64929 | 0.74604 |
| 4 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 5 | otto-group | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49536 | 0.61789 |
| 6 | otto-group | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65333 | 0.74952 |
| 6 | otto-group | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59504 | 0.68132 |
| 6 | otto-group | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63957 | 0.73101 |
| 6 | otto-group | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65333 | 0.74952 |
| 6 | otto-group | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61729 | 0.73707 |
| 6 | otto-group | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65333 | 0.74952 |
| 6 | otto-group | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65333 | 0.74952 |
| 6 | otto-group | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65333 | 0.74952 |
| 6 | otto-group | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65407 | 0.74596 |
| 6 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69475 | 0.76438 |
| 6 | otto-group | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63957 | 0.73101 |
| 6 | otto-group | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65333 | 0.74952 |
| 7 | otto-group | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48180 | 0.59979 |
| 8 | otto-group | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65383 | 0.74895 |
| 8 | otto-group | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55531 | 0.65910 |
| 8 | otto-group | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64151 | 0.73093 |
| 8 | otto-group | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65383 | 0.74895 |
| 8 | otto-group | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.62043 | 0.73723 |
| 8 | otto-group | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65383 | 0.74895 |
| 8 | otto-group | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65383 | 0.74895 |
| 8 | otto-group | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65383 | 0.74895 |
| 8 | otto-group | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65250 | 0.74725 |
| 8 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68388 | 0.75881 |
| 8 | otto-group | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64151 | 0.73093 |
| 8 | otto-group | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65383 | 0.74895 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.24581 | -0.19279 |
| 3 | backward_elimination | 1 | paired | -0.05756 | -0.02125 |
| 3 | best_party | 1 | paired | -0.11938 | -0.07603 |
| 3 | cost_aware | 1 | paired | -0.05756 | -0.02125 |
| 3 | diversity_selection | 1 | paired | -0.05756 | -0.02125 |
| 3 | dynamic_selection | 1 | paired | -0.09169 | -0.03224 |
| 3 | equal_weights | 1 | paired | -0.05756 | -0.02125 |
| 3 | exhaustive_selection | 1 | paired | -0.05756 | -0.02125 |
| 3 | forward_selection | 1 | paired | -0.05756 | -0.02125 |
| 3 | learned_weights | 1 | paired | -0.07102 | -0.02901 |
| 3 | stacking | 1 | paired | -0.01538 | -0.00574 |
| 3 | threshold | 1 | paired | -0.08478 | -0.03773 |
| 3 | top_k | 1 | paired | -0.05756 | -0.02125 |
| 5 | – | 4 | paired | -0.21277 | -0.14964 |
| 6 | backward_elimination | 9 | paired | -0.05422 | -0.01802 |
| 6 | best_party | 9 | paired | -0.11251 | -0.08622 |
| 6 | cost_aware | 9 | paired | -0.06798 | -0.03652 |
| 6 | diversity_selection | 9 | paired | -0.05422 | -0.01802 |
| 6 | dynamic_selection | 9 | paired | -0.09027 | -0.03046 |
| 6 | equal_weights | 9 | paired | -0.05422 | -0.01802 |
| 6 | exhaustive_selection | 9 | paired | -0.05422 | -0.01802 |
| 6 | forward_selection | 9 | paired | -0.05422 | -0.01802 |
| 6 | learned_weights | 9 | paired | -0.05348 | -0.02157 |
| 6 | stacking | 9 | paired | -0.01280 | -0.00315 |
| 6 | threshold | 9 | paired | -0.06798 | -0.03652 |
| 6 | top_k | 9 | paired | -0.05422 | -0.01802 |
| 7 | – | 9 | paired | -0.22575 | -0.16774 |
| 8 | backward_elimination | 4 | paired | -0.05430 | -0.01858 |
| 8 | best_party | 4 | paired | -0.15282 | -0.10844 |
| 8 | cost_aware | 4 | paired | -0.06661 | -0.03660 |
| 8 | diversity_selection | 4 | paired | -0.05430 | -0.01858 |
| 8 | dynamic_selection | 4 | paired | -0.08769 | -0.03030 |
| 8 | equal_weights | 4 | paired | -0.05430 | -0.01858 |
| 8 | exhaustive_selection | 4 | paired | -0.05430 | -0.01858 |
| 8 | forward_selection | 4 | paired | -0.05430 | -0.01858 |
| 8 | learned_weights | 4 | paired | -0.05563 | -0.02028 |
| 8 | stacking | 4 | paired | -0.02425 | -0.00873 |
| 8 | threshold | 4 | paired | -0.06661 | -0.03660 |
| 8 | top_k | 4 | paired | -0.05430 | -0.01858 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08988 | -0.03100 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07313 | -0.03695 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.12823 | -0.09023 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01747 | -0.00587 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05536 | -0.01928 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06005 | -0.02362 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05536 | -0.01928 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05536 | -0.01928 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.22811 | -0.17006 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05536 | -0.01928 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05536 | -0.01928 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05536 | -0.01928 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06405 | -0.03146 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3285 | 3.9490 | – | – | – |
| 2 | – | – | 0.0602 | 2.9647 | – | 1597440 | – |
| 3 | – | – | 0.6507 | – | backward_elimination 9.9090, best_party 3.1431, cost_aware 7.2407, diversity_selection 6.6326, dynamic_selection 6.5408, equal_weights 6.4119, exhaustive_selection 9.3115, forward_selection 8.8707, learned_weights 8.3778, stacking 8.6086, threshold 5.4414, top_k 10.2969 | 10989568 | – |
| 4 | – | – | 0.4100 | 4.2868 | – | – | – |
| 5 | – | – | 0.0598 | 1.9526 | – | 1609728 | – |
| 6 | – | – | 0.6272 | – | backward_elimination 7.6880, best_party 2.5640, cost_aware 6.0783, diversity_selection 8.7487, dynamic_selection 8.3272, equal_weights 9.4349, exhaustive_selection 8.0167, forward_selection 6.8287, learned_weights 6.2593, stacking 6.4096, threshold 6.2080, top_k 8.8827 | 12361728 | – |
| 7 | – | – | 0.0661 | 2.0680 | – | 1552384 | – |
| 8 | – | – | 0.6381 | – | backward_elimination 7.6294, best_party 1.9724, cost_aware 4.1746, diversity_selection 7.0193, dynamic_selection 6.5121, equal_weights 6.1754, exhaustive_selection 8.7728, forward_selection 9.3692, learned_weights 9.3227, stacking 7.5495, threshold 5.3694, top_k 9.3717 | 11239424 | – |
| 9 | – | – | 0.2947 | 4.4333 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

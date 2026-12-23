# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65383 | 0.74895 |
| 2 | otto-group | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55531 | 0.65910 |
| 2 | otto-group | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64151 | 0.73093 |
| 2 | otto-group | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65383 | 0.74895 |
| 2 | otto-group | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62043 | 0.73723 |
| 2 | otto-group | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65383 | 0.74895 |
| 2 | otto-group | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65383 | 0.74895 |
| 2 | otto-group | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65383 | 0.74895 |
| 2 | otto-group | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65250 | 0.74725 |
| 2 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68388 | 0.75881 |
| 2 | otto-group | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64151 | 0.73093 |
| 2 | otto-group | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65383 | 0.74895 |
| 3 | otto-group | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49536 | 0.61789 |
| 4 | otto-group | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65333 | 0.74952 |
| 4 | otto-group | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59504 | 0.68132 |
| 4 | otto-group | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.63957 | 0.73101 |
| 4 | otto-group | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65333 | 0.74952 |
| 4 | otto-group | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61729 | 0.73707 |
| 4 | otto-group | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65333 | 0.74952 |
| 4 | otto-group | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65333 | 0.74952 |
| 4 | otto-group | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65333 | 0.74952 |
| 4 | otto-group | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65407 | 0.74596 |
| 4 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69475 | 0.76438 |
| 4 | otto-group | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.63957 | 0.73101 |
| 4 | otto-group | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65333 | 0.74952 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48180 | 0.59979 |
| 7 | otto-group | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.46103 | 0.57450 |
| 8 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |
| 9 | otto-group | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64929 | 0.74604 |
| 9 | otto-group | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.58747 | 0.69126 |
| 9 | otto-group | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64929 | 0.74604 |
| 9 | otto-group | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64929 | 0.74604 |
| 9 | otto-group | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61516 | 0.73505 |
| 9 | otto-group | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64929 | 0.74604 |
| 9 | otto-group | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64929 | 0.74604 |
| 9 | otto-group | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64929 | 0.74604 |
| 9 | otto-group | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.63582 | 0.73828 |
| 9 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69147 | 0.76155 |
| 9 | otto-group | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62206 | 0.72956 |
| 9 | otto-group | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64929 | 0.74604 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.05430 | -0.01858 |
| 2 | best_party | 5 | paired | -0.15282 | -0.10844 |
| 2 | cost_aware | 5 | paired | -0.06661 | -0.03660 |
| 2 | diversity_selection | 5 | paired | -0.05430 | -0.01858 |
| 2 | dynamic_selection | 5 | paired | -0.08769 | -0.03030 |
| 2 | equal_weights | 5 | paired | -0.05430 | -0.01858 |
| 2 | exhaustive_selection | 5 | paired | -0.05430 | -0.01858 |
| 2 | forward_selection | 5 | paired | -0.05430 | -0.01858 |
| 2 | learned_weights | 5 | paired | -0.05563 | -0.02028 |
| 2 | stacking | 5 | paired | -0.02425 | -0.00873 |
| 2 | threshold | 5 | paired | -0.06661 | -0.03660 |
| 2 | top_k | 5 | paired | -0.05430 | -0.01858 |
| 3 | – | 5 | paired | -0.21277 | -0.14964 |
| 4 | backward_elimination | 8 | paired | -0.05422 | -0.01802 |
| 4 | best_party | 8 | paired | -0.11251 | -0.08622 |
| 4 | cost_aware | 8 | paired | -0.06798 | -0.03652 |
| 4 | diversity_selection | 8 | paired | -0.05422 | -0.01802 |
| 4 | dynamic_selection | 8 | paired | -0.09027 | -0.03046 |
| 4 | equal_weights | 8 | paired | -0.05422 | -0.01802 |
| 4 | exhaustive_selection | 8 | paired | -0.05422 | -0.01802 |
| 4 | forward_selection | 8 | paired | -0.05422 | -0.01802 |
| 4 | learned_weights | 8 | paired | -0.05348 | -0.02157 |
| 4 | stacking | 8 | paired | -0.01280 | -0.00315 |
| 4 | threshold | 8 | paired | -0.06798 | -0.03652 |
| 4 | top_k | 8 | paired | -0.05422 | -0.01802 |
| 6 | – | 8 | paired | -0.22575 | -0.16774 |
| 7 | – | 1 | paired | -0.24581 | -0.19279 |
| 9 | backward_elimination | 1 | paired | -0.05756 | -0.02125 |
| 9 | best_party | 1 | paired | -0.11938 | -0.07603 |
| 9 | cost_aware | 1 | paired | -0.05756 | -0.02125 |
| 9 | diversity_selection | 1 | paired | -0.05756 | -0.02125 |
| 9 | dynamic_selection | 1 | paired | -0.09169 | -0.03224 |
| 9 | equal_weights | 1 | paired | -0.05756 | -0.02125 |
| 9 | exhaustive_selection | 1 | paired | -0.05756 | -0.02125 |
| 9 | forward_selection | 1 | paired | -0.05756 | -0.02125 |
| 9 | learned_weights | 1 | paired | -0.07102 | -0.02901 |
| 9 | stacking | 1 | paired | -0.01538 | -0.00574 |
| 9 | threshold | 1 | paired | -0.08478 | -0.03773 |
| 9 | top_k | 1 | paired | -0.05756 | -0.02125 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05536 | -0.01928 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05536 | -0.01928 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.12823 | -0.09023 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07313 | -0.03695 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05536 | -0.01928 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06005 | -0.02362 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05536 | -0.01928 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06405 | -0.03146 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05536 | -0.01928 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05536 | -0.01928 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01747 | -0.00587 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.08988 | -0.03100 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.22811 | -0.17006 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4015 | 3.9689 | – | – | – |
| 2 | – | – | 0.6542 | – | backward_elimination 9.9713, best_party 3.1240, cost_aware 6.2235, diversity_selection 9.3626, dynamic_selection 9.0868, equal_weights 8.5553, exhaustive_selection 8.4532, forward_selection 6.7042, learned_weights 7.5530, stacking 6.4515, threshold 4.1679, top_k 6.0743 | 10907648 | – |
| 3 | – | – | 0.0605 | 3.1660 | – | 1499136 | – |
| 4 | – | – | 0.5729 | – | backward_elimination 6.0506, best_party 2.1761, cost_aware 5.2337, diversity_selection 9.1357, dynamic_selection 6.8269, equal_weights 6.7639, exhaustive_selection 8.4581, forward_selection 6.3284, learned_weights 6.0716, stacking 6.4090, threshold 6.2143, top_k 8.5820 | 12726272 | – |
| 5 | – | – | 0.3373 | 4.0862 | – | – | – |
| 6 | – | – | 0.0572 | 3.2790 | – | 1748992 | – |
| 7 | – | – | 0.0580 | 2.1560 | – | 1617920 | – |
| 8 | – | – | 0.3751 | 4.2674 | – | – | – |
| 9 | – | – | 0.6279 | – | backward_elimination 9.1036, best_party 2.6146, cost_aware 7.6912, diversity_selection 7.1685, dynamic_selection 8.0445, equal_weights 6.6635, exhaustive_selection 6.1972, forward_selection 7.6954, learned_weights 7.6354, stacking 7.3135, threshold 5.3517, top_k 6.6451 | 10895360 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67277 | 0.75800 |
| 2 | otto-group | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62696 | 0.70580 |
| 2 | otto-group | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67277 | 0.75800 |
| 2 | otto-group | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67277 | 0.75800 |
| 2 | otto-group | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.63880 | 0.74442 |
| 2 | otto-group | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67277 | 0.75800 |
| 2 | otto-group | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67277 | 0.75800 |
| 2 | otto-group | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67277 | 0.75800 |
| 2 | otto-group | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67826 | 0.75832 |
| 2 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69629 | 0.76438 |
| 2 | otto-group | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67277 | 0.75800 |
| 2 | otto-group | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67277 | 0.75800 |
| 3 | otto-group | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68163 | 0.75986 |
| 3 | otto-group | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.64727 | 0.72988 |
| 3 | otto-group | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.64727 | 0.72988 |
| 3 | otto-group | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68163 | 0.75986 |
| 3 | otto-group | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65249 | 0.75339 |
| 3 | otto-group | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68163 | 0.75986 |
| 3 | otto-group | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68163 | 0.75986 |
| 3 | otto-group | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68163 | 0.75986 |
| 3 | otto-group | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67998 | 0.75671 |
| 3 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70601 | 0.76947 |
| 3 | otto-group | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.64727 | 0.72988 |
| 3 | otto-group | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68163 | 0.75986 |
| 4 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 5 | otto-group | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54769 | 0.64859 |
| 6 | otto-group | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57683 | 0.68205 |
| 7 | otto-group | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67468 | 0.75549 |
| 7 | otto-group | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60355 | 0.69077 |
| 7 | otto-group | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67468 | 0.75549 |
| 7 | otto-group | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67468 | 0.75549 |
| 7 | otto-group | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.64366 | 0.74588 |
| 7 | otto-group | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67468 | 0.75549 |
| 7 | otto-group | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67468 | 0.75549 |
| 7 | otto-group | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67468 | 0.75549 |
| 7 | otto-group | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67427 | 0.75630 |
| 7 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70465 | 0.76907 |
| 7 | otto-group | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67468 | 0.75549 |
| 7 | otto-group | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67468 | 0.75549 |
| 8 | otto-group | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59217 | 0.68302 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.03478 | -0.00953 |
| 2 | best_party | 9 | paired | -0.08059 | -0.06173 |
| 2 | cost_aware | 9 | paired | -0.03478 | -0.00953 |
| 2 | diversity_selection | 9 | paired | -0.03478 | -0.00953 |
| 2 | dynamic_selection | 9 | paired | -0.06875 | -0.02311 |
| 2 | equal_weights | 9 | paired | -0.03478 | -0.00953 |
| 2 | exhaustive_selection | 9 | paired | -0.03478 | -0.00953 |
| 2 | forward_selection | 9 | paired | -0.03478 | -0.00953 |
| 2 | learned_weights | 9 | paired | -0.02929 | -0.00921 |
| 2 | stacking | 9 | paired | -0.01126 | -0.00315 |
| 2 | threshold | 9 | paired | -0.03478 | -0.00953 |
| 2 | top_k | 9 | paired | -0.03478 | -0.00953 |
| 3 | backward_elimination | 4 | paired | -0.02649 | -0.00768 |
| 3 | best_party | 4 | paired | -0.06086 | -0.03765 |
| 3 | cost_aware | 4 | paired | -0.06086 | -0.03765 |
| 3 | diversity_selection | 4 | paired | -0.02649 | -0.00768 |
| 3 | dynamic_selection | 4 | paired | -0.05563 | -0.01414 |
| 3 | equal_weights | 4 | paired | -0.02649 | -0.00768 |
| 3 | exhaustive_selection | 4 | paired | -0.02649 | -0.00768 |
| 3 | forward_selection | 4 | paired | -0.02649 | -0.00768 |
| 3 | learned_weights | 4 | paired | -0.02815 | -0.01083 |
| 3 | stacking | 4 | paired | -0.00211 | +0.00194 |
| 3 | threshold | 4 | paired | -0.06086 | -0.03765 |
| 3 | top_k | 4 | paired | -0.02649 | -0.00768 |
| 5 | – | 4 | paired | -0.16043 | -0.11894 |
| 6 | – | 9 | paired | -0.13072 | -0.08549 |
| 7 | backward_elimination | 1 | paired | -0.03217 | -0.01180 |
| 7 | best_party | 1 | paired | -0.10330 | -0.07652 |
| 7 | cost_aware | 1 | paired | -0.03217 | -0.01180 |
| 7 | diversity_selection | 1 | paired | -0.03217 | -0.01180 |
| 7 | dynamic_selection | 1 | paired | -0.06319 | -0.02141 |
| 7 | equal_weights | 1 | paired | -0.03217 | -0.01180 |
| 7 | exhaustive_selection | 1 | paired | -0.03217 | -0.01180 |
| 7 | forward_selection | 1 | paired | -0.03217 | -0.01180 |
| 7 | learned_weights | 1 | paired | -0.03258 | -0.01099 |
| 7 | stacking | 1 | paired | -0.00220 | +0.00178 |
| 7 | threshold | 1 | paired | -0.03217 | -0.01180 |
| 7 | top_k | 1 | paired | -0.03217 | -0.01180 |
| 8 | – | 1 | paired | -0.11468 | -0.08428 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03115 | -0.00967 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04260 | -0.01966 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03115 | -0.00967 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03001 | -0.01034 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.06252 | -0.01955 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00519 | +0.00019 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03115 | -0.00967 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.13528 | -0.09623 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08158 | -0.05863 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03115 | -0.00967 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04260 | -0.01966 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03115 | -0.00967 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03115 | -0.00967 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4312 | 5.2769 | – | – | – |
| 2 | – | – | 0.6693 | – | backward_elimination 6.1818, best_party 3.2514, cost_aware 5.1846, diversity_selection 7.3882, dynamic_selection 7.5912, equal_weights 6.8768, exhaustive_selection 7.2425, forward_selection 5.0859, learned_weights 5.3669, stacking 5.6820, threshold 5.6474, top_k 6.2788 | 12374016 | – |
| 3 | – | – | 0.6480 | – | backward_elimination 6.3790, best_party 3.8347, cost_aware 3.6365, diversity_selection 5.1626, dynamic_selection 5.6072, equal_weights 5.8121, exhaustive_selection 7.6196, forward_selection 7.4946, learned_weights 7.6267, stacking 6.8516, threshold 3.8405, top_k 6.0152 | 11235328 | – |
| 4 | – | – | 0.4355 | 5.1908 | – | – | – |
| 5 | – | – | 0.1018 | 3.0270 | – | 1359872 | – |
| 6 | – | – | 0.1003 | 2.7988 | – | 1519616 | – |
| 7 | – | – | 0.7798 | – | backward_elimination 6.9089, best_party 3.7475, cost_aware 5.1760, diversity_selection 5.0066, dynamic_selection 6.1952, equal_weights 6.1210, exhaustive_selection 7.0141, forward_selection 6.5135, learned_weights 5.7157, stacking 6.9817, threshold 7.3076, top_k 5.8272 | 10936320 | – |
| 8 | – | – | 0.1343 | 2.8430 | – | 1249280 | – |
| 9 | – | – | 0.3911 | 4.5416 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

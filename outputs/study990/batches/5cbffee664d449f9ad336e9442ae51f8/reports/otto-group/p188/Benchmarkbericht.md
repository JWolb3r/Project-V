# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57683 | 0.68205 |
| 2 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 3 | otto-group | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54769 | 0.64859 |
| 4 | otto-group | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67468 | 0.75549 |
| 4 | otto-group | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60355 | 0.69077 |
| 4 | otto-group | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67468 | 0.75549 |
| 4 | otto-group | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67468 | 0.75549 |
| 4 | otto-group | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.64366 | 0.74588 |
| 4 | otto-group | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67468 | 0.75549 |
| 4 | otto-group | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67468 | 0.75549 |
| 4 | otto-group | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67468 | 0.75549 |
| 4 | otto-group | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67427 | 0.75630 |
| 4 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70465 | 0.76907 |
| 4 | otto-group | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67468 | 0.75549 |
| 4 | otto-group | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67468 | 0.75549 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68163 | 0.75986 |
| 6 | otto-group | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.64727 | 0.72988 |
| 6 | otto-group | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.64727 | 0.72988 |
| 6 | otto-group | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68163 | 0.75986 |
| 6 | otto-group | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65249 | 0.75339 |
| 6 | otto-group | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68163 | 0.75986 |
| 6 | otto-group | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68163 | 0.75986 |
| 6 | otto-group | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68163 | 0.75986 |
| 6 | otto-group | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67998 | 0.75671 |
| 6 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70601 | 0.76947 |
| 6 | otto-group | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.64727 | 0.72988 |
| 6 | otto-group | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68163 | 0.75986 |
| 7 | otto-group | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59217 | 0.68302 |
| 8 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |
| 9 | otto-group | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67277 | 0.75800 |
| 9 | otto-group | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.62696 | 0.70580 |
| 9 | otto-group | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67277 | 0.75800 |
| 9 | otto-group | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67277 | 0.75800 |
| 9 | otto-group | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63880 | 0.74442 |
| 9 | otto-group | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67277 | 0.75800 |
| 9 | otto-group | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67277 | 0.75800 |
| 9 | otto-group | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67277 | 0.75800 |
| 9 | otto-group | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67826 | 0.75832 |
| 9 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69629 | 0.76438 |
| 9 | otto-group | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67277 | 0.75800 |
| 9 | otto-group | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67277 | 0.75800 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.13072 | -0.08549 |
| 3 | – | 5 | paired | -0.16043 | -0.11894 |
| 4 | backward_elimination | 2 | paired | -0.03217 | -0.01180 |
| 4 | best_party | 2 | paired | -0.10330 | -0.07652 |
| 4 | cost_aware | 2 | paired | -0.03217 | -0.01180 |
| 4 | diversity_selection | 2 | paired | -0.03217 | -0.01180 |
| 4 | dynamic_selection | 2 | paired | -0.06319 | -0.02141 |
| 4 | equal_weights | 2 | paired | -0.03217 | -0.01180 |
| 4 | exhaustive_selection | 2 | paired | -0.03217 | -0.01180 |
| 4 | forward_selection | 2 | paired | -0.03217 | -0.01180 |
| 4 | learned_weights | 2 | paired | -0.03258 | -0.01099 |
| 4 | stacking | 2 | paired | -0.00220 | +0.00178 |
| 4 | threshold | 2 | paired | -0.03217 | -0.01180 |
| 4 | top_k | 2 | paired | -0.03217 | -0.01180 |
| 6 | backward_elimination | 5 | paired | -0.02649 | -0.00768 |
| 6 | best_party | 5 | paired | -0.06086 | -0.03765 |
| 6 | cost_aware | 5 | paired | -0.06086 | -0.03765 |
| 6 | diversity_selection | 5 | paired | -0.02649 | -0.00768 |
| 6 | dynamic_selection | 5 | paired | -0.05563 | -0.01414 |
| 6 | equal_weights | 5 | paired | -0.02649 | -0.00768 |
| 6 | exhaustive_selection | 5 | paired | -0.02649 | -0.00768 |
| 6 | forward_selection | 5 | paired | -0.02649 | -0.00768 |
| 6 | learned_weights | 5 | paired | -0.02815 | -0.01083 |
| 6 | stacking | 5 | paired | -0.00211 | +0.00194 |
| 6 | threshold | 5 | paired | -0.06086 | -0.03765 |
| 6 | top_k | 5 | paired | -0.02649 | -0.00768 |
| 7 | – | 2 | paired | -0.11468 | -0.08428 |
| 9 | backward_elimination | 8 | paired | -0.03478 | -0.00953 |
| 9 | best_party | 8 | paired | -0.08059 | -0.06173 |
| 9 | cost_aware | 8 | paired | -0.03478 | -0.00953 |
| 9 | diversity_selection | 8 | paired | -0.03478 | -0.00953 |
| 9 | dynamic_selection | 8 | paired | -0.06875 | -0.02311 |
| 9 | equal_weights | 8 | paired | -0.03478 | -0.00953 |
| 9 | exhaustive_selection | 8 | paired | -0.03478 | -0.00953 |
| 9 | forward_selection | 8 | paired | -0.03478 | -0.00953 |
| 9 | learned_weights | 8 | paired | -0.02929 | -0.00921 |
| 9 | stacking | 8 | paired | -0.01126 | -0.00315 |
| 9 | threshold | 8 | paired | -0.03478 | -0.00953 |
| 9 | top_k | 8 | paired | -0.03478 | -0.00953 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04260 | -0.01966 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03115 | -0.00967 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04260 | -0.01966 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.13528 | -0.09623 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03115 | -0.00967 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03001 | -0.01034 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03115 | -0.00967 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03115 | -0.00967 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08158 | -0.05863 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03115 | -0.00967 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03115 | -0.00967 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06252 | -0.01955 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00519 | +0.00019 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0834 | 3.2518 | – | 1400832 | – |
| 2 | – | – | 0.4856 | 5.1005 | – | – | – |
| 3 | – | – | 0.0936 | 3.8823 | – | 1814528 | – |
| 4 | – | – | 1.6403 | – | backward_elimination 8.0095, best_party 2.8523, cost_aware 5.5362, diversity_selection 7.8681, dynamic_selection 6.8421, equal_weights 6.7985, exhaustive_selection 7.4492, forward_selection 6.4356, learned_weights 7.2079, stacking 6.9739, threshold 7.6409, top_k 5.8645 | 10727424 | – |
| 5 | – | – | 0.4360 | 5.0086 | – | – | – |
| 6 | – | – | 0.5645 | – | backward_elimination 5.3068, best_party 3.3348, cost_aware 2.4300, diversity_selection 6.5699, dynamic_selection 7.5407, equal_weights 7.5215, exhaustive_selection 6.4767, forward_selection 6.2298, learned_weights 5.1402, stacking 6.4393, threshold 2.9930, top_k 7.5494 | 11149312 | – |
| 7 | – | – | 0.1163 | 3.1310 | – | 1290240 | – |
| 8 | – | – | 0.5999 | 4.4483 | – | – | – |
| 9 | – | – | 0.6957 | – | backward_elimination 7.6207, best_party 3.6427, cost_aware 7.5601, diversity_selection 6.3172, dynamic_selection 4.9830, equal_weights 5.9619, exhaustive_selection 7.4299, forward_selection 7.5358, learned_weights 7.2606, stacking 6.1169, threshold 7.0922, top_k 6.1356 | 12021760 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

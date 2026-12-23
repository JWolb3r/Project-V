# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60177 | 0.71954 |
| 2 | otto-group | knn | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49141 | 0.57224 |
| 2 | otto-group | knn | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60177 | 0.71954 |
| 2 | otto-group | knn | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60177 | 0.71954 |
| 2 | otto-group | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56785 | 0.71857 |
| 2 | otto-group | knn | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60014 | 0.72649 |
| 2 | otto-group | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60177 | 0.71954 |
| 2 | otto-group | knn | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60177 | 0.71954 |
| 2 | otto-group | knn | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60790 | 0.73037 |
| 2 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68208 | 0.76034 |
| 2 | otto-group | knn | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49141 | 0.57224 |
| 2 | otto-group | knn | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60177 | 0.71954 |
| 3 | otto-group | knn | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60417 | 0.71429 |
| 3 | otto-group | knn | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48568 | 0.57862 |
| 3 | otto-group | knn | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58979 | 0.69950 |
| 3 | otto-group | knn | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60417 | 0.71429 |
| 3 | otto-group | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56795 | 0.71598 |
| 3 | otto-group | knn | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59239 | 0.71671 |
| 3 | otto-group | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60417 | 0.71429 |
| 3 | otto-group | knn | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60417 | 0.71429 |
| 3 | otto-group | knn | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61370 | 0.72317 |
| 3 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68017 | 0.75307 |
| 3 | otto-group | knn | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57970 | 0.68027 |
| 3 | otto-group | knn | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60417 | 0.71429 |
| 4 | otto-group | knn | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39069 | 0.55527 |
| 5 | otto-group | knn | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59564 | 0.71881 |
| 5 | otto-group | knn | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49552 | 0.61345 |
| 5 | otto-group | knn | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59564 | 0.71881 |
| 5 | otto-group | knn | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59564 | 0.71881 |
| 5 | otto-group | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56350 | 0.71558 |
| 5 | otto-group | knn | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59501 | 0.72059 |
| 5 | otto-group | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59564 | 0.71881 |
| 5 | otto-group | knn | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59564 | 0.71881 |
| 5 | otto-group | knn | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59370 | 0.71889 |
| 5 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68180 | 0.75380 |
| 5 | otto-group | knn | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.55780 | 0.67809 |
| 5 | otto-group | knn | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59564 | 0.71881 |
| 6 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 7 | otto-group | knn | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39075 | 0.53402 |
| 8 | otto-group | knn | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45497 | 0.56416 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.10507 | -0.04775 |
| 2 | best_party | 1 | paired | -0.21544 | -0.19505 |
| 2 | cost_aware | 1 | paired | -0.10507 | -0.04775 |
| 2 | diversity_selection | 1 | paired | -0.10507 | -0.04775 |
| 2 | dynamic_selection | 1 | paired | -0.13900 | -0.04872 |
| 2 | equal_weights | 1 | paired | -0.10671 | -0.04080 |
| 2 | exhaustive_selection | 1 | paired | -0.10507 | -0.04775 |
| 2 | forward_selection | 1 | paired | -0.10507 | -0.04775 |
| 2 | learned_weights | 1 | paired | -0.09894 | -0.03693 |
| 2 | stacking | 1 | paired | -0.02476 | -0.00695 |
| 2 | threshold | 1 | paired | -0.21544 | -0.19505 |
| 2 | top_k | 1 | paired | -0.10507 | -0.04775 |
| 3 | backward_elimination | 9 | paired | -0.10339 | -0.05325 |
| 3 | best_party | 9 | paired | -0.22187 | -0.18891 |
| 3 | cost_aware | 9 | paired | -0.11776 | -0.06803 |
| 3 | diversity_selection | 9 | paired | -0.10339 | -0.05325 |
| 3 | dynamic_selection | 9 | paired | -0.13960 | -0.05155 |
| 3 | equal_weights | 9 | paired | -0.11516 | -0.05082 |
| 3 | exhaustive_selection | 9 | paired | -0.10339 | -0.05325 |
| 3 | forward_selection | 9 | paired | -0.10339 | -0.05325 |
| 3 | learned_weights | 9 | paired | -0.09385 | -0.04436 |
| 3 | stacking | 9 | paired | -0.02738 | -0.01446 |
| 3 | threshold | 9 | paired | -0.12785 | -0.08727 |
| 3 | top_k | 9 | paired | -0.10339 | -0.05325 |
| 4 | – | 1 | paired | -0.31615 | -0.21202 |
| 5 | backward_elimination | 6 | paired | -0.11249 | -0.04872 |
| 5 | best_party | 6 | paired | -0.21261 | -0.15409 |
| 5 | cost_aware | 6 | paired | -0.11249 | -0.04872 |
| 5 | diversity_selection | 6 | paired | -0.11249 | -0.04872 |
| 5 | dynamic_selection | 6 | paired | -0.14463 | -0.05196 |
| 5 | equal_weights | 6 | paired | -0.11312 | -0.04695 |
| 5 | exhaustive_selection | 6 | paired | -0.11249 | -0.04872 |
| 5 | forward_selection | 6 | paired | -0.11249 | -0.04872 |
| 5 | learned_weights | 6 | paired | -0.11443 | -0.04864 |
| 5 | stacking | 6 | paired | -0.02633 | -0.01374 |
| 5 | threshold | 6 | paired | -0.15032 | -0.08945 |
| 5 | top_k | 6 | paired | -0.11249 | -0.04872 |
| 7 | – | 9 | paired | -0.31680 | -0.23352 |
| 8 | – | 6 | paired | -0.25315 | -0.20338 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02616 | -0.01172 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10698 | -0.04991 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14107 | -0.05074 |
| knn | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10698 | -0.04991 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10698 | -0.04991 |
| knn | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21664 | -0.17935 |
| knn | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10241 | -0.04331 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10698 | -0.04991 |
| knn | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16454 | -0.12392 |
| knn | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.29537 | -0.21631 |
| knn | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11166 | -0.04619 |
| knn | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10698 | -0.04991 |
| knn | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11178 | -0.05484 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8594 | 4.7725 | – | – | – |
| 2 | – | – | 1.1836 | – | backward_elimination 11.6113, best_party 2.6693, cost_aware 12.1414, diversity_selection 12.6877, dynamic_selection 18.0334, equal_weights 17.4326, exhaustive_selection 9.2349, forward_selection 12.6792, learned_weights 14.6710, stacking 12.2723, threshold 2.8833, top_k 9.3101 | 11288576 | – |
| 3 | – | – | 0.9168 | – | backward_elimination 13.5711, best_party 3.5710, cost_aware 9.3108, diversity_selection 13.4015, dynamic_selection 17.1761, equal_weights 12.3702, exhaustive_selection 12.1751, forward_selection 13.3092, learned_weights 15.0016, stacking 15.5677, threshold 3.7871, top_k 15.5542 | 11907072 | – |
| 4 | – | – | 0.0754 | 4.0530 | – | 1478656 | – |
| 5 | – | – | 0.9967 | – | backward_elimination 12.6948, best_party 2.6268, cost_aware 12.3425, diversity_selection 9.9027, dynamic_selection 14.4224, equal_weights 12.4040, exhaustive_selection 8.0756, forward_selection 9.9963, learned_weights 13.2049, stacking 9.1881, threshold 5.1501, top_k 12.0725 | 11075584 | – |
| 6 | – | – | 0.3577 | 7.7278 | – | – | – |
| 7 | – | – | 0.0379 | 2.0856 | – | 1499136 | – |
| 8 | – | – | 0.0520 | 3.1087 | – | 1556480 | – |
| 9 | – | – | 0.2882 | 6.1910 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39069 | 0.55527 |
| 3 | otto-group | knn | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60417 | 0.71429 |
| 3 | otto-group | knn | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48568 | 0.57862 |
| 3 | otto-group | knn | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58979 | 0.69950 |
| 3 | otto-group | knn | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60417 | 0.71429 |
| 3 | otto-group | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56795 | 0.71598 |
| 3 | otto-group | knn | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59239 | 0.71671 |
| 3 | otto-group | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60417 | 0.71429 |
| 3 | otto-group | knn | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60417 | 0.71429 |
| 3 | otto-group | knn | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61370 | 0.72317 |
| 3 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68017 | 0.75307 |
| 3 | otto-group | knn | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.57970 | 0.68027 |
| 3 | otto-group | knn | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60417 | 0.71429 |
| 4 | otto-group | knn | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59564 | 0.71881 |
| 4 | otto-group | knn | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49552 | 0.61345 |
| 4 | otto-group | knn | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59564 | 0.71881 |
| 4 | otto-group | knn | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59564 | 0.71881 |
| 4 | otto-group | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56350 | 0.71558 |
| 4 | otto-group | knn | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59501 | 0.72059 |
| 4 | otto-group | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59564 | 0.71881 |
| 4 | otto-group | knn | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59564 | 0.71881 |
| 4 | otto-group | knn | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59370 | 0.71889 |
| 4 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68180 | 0.75380 |
| 4 | otto-group | knn | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.55780 | 0.67809 |
| 4 | otto-group | knn | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59564 | 0.71881 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39075 | 0.53402 |
| 7 | otto-group | knn | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60177 | 0.71954 |
| 7 | otto-group | knn | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49141 | 0.57224 |
| 7 | otto-group | knn | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60177 | 0.71954 |
| 7 | otto-group | knn | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60177 | 0.71954 |
| 7 | otto-group | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56785 | 0.71857 |
| 7 | otto-group | knn | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60014 | 0.72649 |
| 7 | otto-group | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60177 | 0.71954 |
| 7 | otto-group | knn | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60177 | 0.71954 |
| 7 | otto-group | knn | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60790 | 0.73037 |
| 7 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68208 | 0.76034 |
| 7 | otto-group | knn | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49141 | 0.57224 |
| 7 | otto-group | knn | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60177 | 0.71954 |
| 8 | otto-group | knn | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.45497 | 0.56416 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.31615 | -0.21202 |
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
| 4 | backward_elimination | 5 | paired | -0.11249 | -0.04872 |
| 4 | best_party | 5 | paired | -0.21261 | -0.15409 |
| 4 | cost_aware | 5 | paired | -0.11249 | -0.04872 |
| 4 | diversity_selection | 5 | paired | -0.11249 | -0.04872 |
| 4 | dynamic_selection | 5 | paired | -0.14463 | -0.05196 |
| 4 | equal_weights | 5 | paired | -0.11312 | -0.04695 |
| 4 | exhaustive_selection | 5 | paired | -0.11249 | -0.04872 |
| 4 | forward_selection | 5 | paired | -0.11249 | -0.04872 |
| 4 | learned_weights | 5 | paired | -0.11443 | -0.04864 |
| 4 | stacking | 5 | paired | -0.02633 | -0.01374 |
| 4 | threshold | 5 | paired | -0.15032 | -0.08945 |
| 4 | top_k | 5 | paired | -0.11249 | -0.04872 |
| 6 | – | 9 | paired | -0.31680 | -0.23352 |
| 7 | backward_elimination | 1 | paired | -0.10507 | -0.04775 |
| 7 | best_party | 1 | paired | -0.21544 | -0.19505 |
| 7 | cost_aware | 1 | paired | -0.10507 | -0.04775 |
| 7 | diversity_selection | 1 | paired | -0.10507 | -0.04775 |
| 7 | dynamic_selection | 1 | paired | -0.13900 | -0.04872 |
| 7 | equal_weights | 1 | paired | -0.10671 | -0.04080 |
| 7 | exhaustive_selection | 1 | paired | -0.10507 | -0.04775 |
| 7 | forward_selection | 1 | paired | -0.10507 | -0.04775 |
| 7 | learned_weights | 1 | paired | -0.09894 | -0.03693 |
| 7 | stacking | 1 | paired | -0.02476 | -0.00695 |
| 7 | threshold | 1 | paired | -0.21544 | -0.19505 |
| 7 | top_k | 1 | paired | -0.10507 | -0.04775 |
| 8 | – | 5 | paired | -0.25315 | -0.20338 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10698 | -0.04991 |
| knn | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10698 | -0.04991 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10698 | -0.04991 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10698 | -0.04991 |
| knn | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21664 | -0.17935 |
| knn | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.29537 | -0.21631 |
| knn | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02616 | -0.01172 |
| knn | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16454 | -0.12392 |
| knn | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11166 | -0.04619 |
| knn | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10698 | -0.04991 |
| knn | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11178 | -0.05484 |
| knn | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10241 | -0.04331 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14107 | -0.05074 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4593 | 4.1408 | – | – | – |
| 2 | – | – | 0.0807 | 3.8481 | – | 1609728 | – |
| 3 | – | – | 1.0983 | – | backward_elimination 11.6972, best_party 3.0901, cost_aware 10.3231, diversity_selection 11.0129, dynamic_selection 11.0869, equal_weights 14.0859, exhaustive_selection 10.6206, forward_selection 13.7486, learned_weights 14.9897, stacking 14.3640, threshold 5.1103, top_k 9.5307 | 11857920 | – |
| 4 | – | – | 1.2119 | – | backward_elimination 9.0890, best_party 4.0813, cost_aware 12.1620, diversity_selection 12.1826, dynamic_selection 13.7540, equal_weights 10.7693, exhaustive_selection 15.2203, forward_selection 13.9568, learned_weights 14.9633, stacking 14.6634, threshold 3.9583, top_k 12.4426 | 11247616 | – |
| 5 | – | – | 0.4989 | 6.5497 | – | – | – |
| 6 | – | – | 0.0885 | 2.8608 | – | 1601536 | – |
| 7 | – | – | 1.2449 | – | backward_elimination 9.7957, best_party 1.8227, cost_aware 12.1303, diversity_selection 10.6034, dynamic_selection 13.8747, equal_weights 17.0524, exhaustive_selection 11.6504, forward_selection 9.1803, learned_weights 13.2953, stacking 13.0164, threshold 2.6876, top_k 9.1315 | 11034624 | – |
| 8 | – | – | 0.1307 | 2.1685 | – | 1495040 | – |
| 9 | – | – | 0.8312 | 7.5894 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

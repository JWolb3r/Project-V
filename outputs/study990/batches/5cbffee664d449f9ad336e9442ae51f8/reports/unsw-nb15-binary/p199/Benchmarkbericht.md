# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 2 | unsw-nb15-binary | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86211 | 0.87194 |
| 3 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88140 | 0.89013 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88140 | 0.89013 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88140 | 0.89013 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88239 | 0.89139 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89481 | 0.90388 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88239 | 0.89139 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88140 | 0.89013 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88140 | 0.89013 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88281 | 0.89156 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89470 | 0.90353 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86945 | 0.87792 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88140 | 0.89013 |
| 5 | unsw-nb15-binary | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85405 | 0.86410 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84758 | 0.85614 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86854 | 0.87764 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86854 | 0.87764 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84758 | 0.85614 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88448 | 0.89439 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88491 | 0.89470 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84758 | 0.85614 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84758 | 0.85614 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87107 | 0.88018 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88004 | 0.88940 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88491 | 0.89470 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84758 | 0.85614 |
| 7 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 8 | unsw-nb15-binary | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86854 | 0.87764 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86746 | 0.87593 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87576 | 0.88507 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87576 | 0.88507 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89028 | 0.89924 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89989 | 0.90919 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89028 | 0.89924 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86746 | 0.87593 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86746 | 0.87593 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87836 | 0.88745 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89764 | 0.90659 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89028 | 0.89924 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86746 | 0.87593 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.00378 | -0.00305 |
| 4 | backward_elimination | 3 | paired | +0.01574 | +0.01535 |
| 4 | best_party | 3 | paired | +0.01574 | +0.01535 |
| 4 | cost_aware | 3 | paired | +0.01574 | +0.01535 |
| 4 | diversity_selection | 3 | paired | +0.01673 | +0.01661 |
| 4 | dynamic_selection | 3 | paired | +0.02915 | +0.02910 |
| 4 | equal_weights | 3 | paired | +0.01673 | +0.01661 |
| 4 | exhaustive_selection | 3 | paired | +0.01574 | +0.01535 |
| 4 | forward_selection | 3 | paired | +0.01574 | +0.01535 |
| 4 | learned_weights | 3 | paired | +0.01715 | +0.01678 |
| 4 | stacking | 3 | paired | +0.02904 | +0.02876 |
| 4 | threshold | 3 | paired | +0.00379 | +0.00314 |
| 4 | top_k | 3 | paired | +0.01574 | +0.01535 |
| 5 | – | 3 | paired | -0.01161 | -0.01067 |
| 6 | backward_elimination | 1 | paired | -0.01752 | -0.01807 |
| 6 | best_party | 1 | paired | +0.00344 | +0.00343 |
| 6 | cost_aware | 1 | paired | +0.00344 | +0.00343 |
| 6 | diversity_selection | 1 | paired | -0.01752 | -0.01807 |
| 6 | dynamic_selection | 1 | paired | +0.01938 | +0.02018 |
| 6 | equal_weights | 1 | paired | +0.01981 | +0.02049 |
| 6 | exhaustive_selection | 1 | paired | -0.01752 | -0.01807 |
| 6 | forward_selection | 1 | paired | -0.01752 | -0.01807 |
| 6 | learned_weights | 1 | paired | +0.00597 | +0.00597 |
| 6 | stacking | 1 | paired | +0.01494 | +0.01519 |
| 6 | threshold | 1 | paired | +0.01981 | +0.02049 |
| 6 | top_k | 1 | paired | -0.01752 | -0.01807 |
| 8 | – | 1 | paired | +0.00344 | +0.00343 |
| 9 | backward_elimination | 7 | paired | +0.00157 | +0.00094 |
| 9 | best_party | 7 | paired | +0.00987 | +0.01008 |
| 9 | cost_aware | 7 | paired | +0.00987 | +0.01008 |
| 9 | diversity_selection | 7 | paired | +0.02438 | +0.02425 |
| 9 | dynamic_selection | 7 | paired | +0.03400 | +0.03420 |
| 9 | equal_weights | 7 | paired | +0.02438 | +0.02425 |
| 9 | exhaustive_selection | 7 | paired | +0.00157 | +0.00094 |
| 9 | forward_selection | 7 | paired | +0.00157 | +0.00094 |
| 9 | learned_weights | 7 | paired | +0.01247 | +0.01246 |
| 9 | stacking | 7 | paired | +0.03175 | +0.03160 |
| 9 | threshold | 7 | paired | +0.02438 | +0.02425 |
| 9 | top_k | 7 | paired | +0.00157 | +0.00094 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.02031 | +0.02045 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00968 | +0.00962 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.02751 | +0.02783 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00007 | -0.00059 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00007 | -0.00059 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01600 | +0.01596 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00786 | +0.00760 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00968 | +0.00962 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00007 | -0.00059 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01186 | +0.01174 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.02525 | +0.02518 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00007 | -0.00059 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00399 | -0.00343 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7395 | 193.6897 | – | – | – |
| 2 | – | – | 0.1471 | 93.6625 | – | 3969024 | – |
| 3 | – | – | 0.4610 | 203.8098 | – | – | – |
| 4 | – | – | 1.1100 | – | backward_elimination 89.4562, best_party 90.1747, cost_aware 96.1595, diversity_selection 286.6302, dynamic_selection 283.0861, equal_weights 280.9095, exhaustive_selection 83.3472, forward_selection 93.4164, learned_weights 284.8023, stacking 284.2071, threshold 184.6335, top_k 96.2260 | 26038272 | – |
| 5 | – | – | 0.1915 | 89.5891 | – | 3334144 | – |
| 6 | – | – | 1.0668 | – | backward_elimination 177.8065, best_party 94.5844, cost_aware 87.4566, diversity_selection 182.5141, dynamic_selection 242.2509, equal_weights 215.1101, exhaustive_selection 178.5427, forward_selection 183.1708, learned_weights 275.4539, stacking 276.5536, threshold 282.4972, top_k 189.3783 | 24047616 | – |
| 7 | – | – | 0.5934 | 205.1465 | – | – | – |
| 8 | – | – | 0.2340 | 89.9814 | – | 3280896 | – |
| 9 | – | – | 1.1219 | – | backward_elimination 186.7914, best_party 93.9503, cost_aware 94.2286, diversity_selection 288.8845, dynamic_selection 263.8511, equal_weights 276.4431, exhaustive_selection 185.2432, forward_selection 192.3229, learned_weights 276.7624, stacking 277.4636, threshold 288.7019, top_k 192.2843 | 24739840 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

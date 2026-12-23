# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87903 | 0.88773 |
| 1 | unsw-nb15-binary | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83814 | 0.84794 |
| 1 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83814 | 0.84794 |
| 1 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87903 | 0.88773 |
| 1 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88270 | 0.89243 |
| 1 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87903 | 0.88773 |
| 1 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87903 | 0.88773 |
| 1 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87903 | 0.88773 |
| 1 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86486 | 0.87398 |
| 1 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88471 | 0.89361 |
| 1 | unsw-nb15-binary | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87903 | 0.88773 |
| 1 | unsw-nb15-binary | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87903 | 0.88773 |
| 2 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 3 | unsw-nb15-binary | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86660 | 0.87693 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88860 | 0.89737 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84898 | 0.85964 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86811 | 0.87676 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88860 | 0.89737 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88782 | 0.89734 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88860 | 0.89737 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88860 | 0.89737 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88860 | 0.89737 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88156 | 0.89024 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89010 | 0.89891 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88860 | 0.89737 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88860 | 0.89737 |
| 5 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88489 | 0.89341 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84424 | 0.85368 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84424 | 0.85368 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88489 | 0.89341 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88999 | 0.89960 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88489 | 0.89341 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88489 | 0.89341 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88489 | 0.89341 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87034 | 0.87934 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88841 | 0.89726 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88489 | 0.89341 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88489 | 0.89341 |
| 7 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 8 | unsw-nb15-binary | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84424 | 0.85368 |
| 9 | unsw-nb15-binary | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86416 | 0.87406 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.01337 | +0.01296 |
| 1 | best_party | 5 | paired | -0.02752 | -0.02683 |
| 1 | cost_aware | 5 | paired | -0.02752 | -0.02683 |
| 1 | diversity_selection | 5 | paired | +0.01337 | +0.01296 |
| 1 | dynamic_selection | 5 | paired | +0.01704 | +0.01765 |
| 1 | equal_weights | 5 | paired | +0.01337 | +0.01296 |
| 1 | exhaustive_selection | 5 | paired | +0.01337 | +0.01296 |
| 1 | forward_selection | 5 | paired | +0.01337 | +0.01296 |
| 1 | learned_weights | 5 | paired | -0.00080 | -0.00080 |
| 1 | stacking | 5 | paired | +0.01905 | +0.01884 |
| 1 | threshold | 5 | paired | +0.01337 | +0.01296 |
| 1 | top_k | 5 | paired | +0.01337 | +0.01296 |
| 3 | – | 5 | paired | +0.00094 | +0.00216 |
| 4 | backward_elimination | 2 | paired | +0.02350 | +0.02315 |
| 4 | best_party | 2 | paired | -0.01611 | -0.01457 |
| 4 | cost_aware | 2 | paired | +0.00301 | +0.00255 |
| 4 | diversity_selection | 2 | paired | +0.02350 | +0.02315 |
| 4 | dynamic_selection | 2 | paired | +0.02272 | +0.02313 |
| 4 | equal_weights | 2 | paired | +0.02350 | +0.02315 |
| 4 | exhaustive_selection | 2 | paired | +0.02350 | +0.02315 |
| 4 | forward_selection | 2 | paired | +0.02350 | +0.02315 |
| 4 | learned_weights | 2 | paired | +0.01646 | +0.01603 |
| 4 | stacking | 2 | paired | +0.02500 | +0.02469 |
| 4 | threshold | 2 | paired | +0.02350 | +0.02315 |
| 4 | top_k | 2 | paired | +0.02350 | +0.02315 |
| 6 | backward_elimination | 7 | paired | +0.01900 | +0.01842 |
| 6 | best_party | 7 | paired | -0.02166 | -0.02131 |
| 6 | cost_aware | 7 | paired | -0.02166 | -0.02131 |
| 6 | diversity_selection | 7 | paired | +0.01900 | +0.01842 |
| 6 | dynamic_selection | 7 | paired | +0.02410 | +0.02461 |
| 6 | equal_weights | 7 | paired | +0.01900 | +0.01842 |
| 6 | exhaustive_selection | 7 | paired | +0.01900 | +0.01842 |
| 6 | forward_selection | 7 | paired | +0.01900 | +0.01842 |
| 6 | learned_weights | 7 | paired | +0.00445 | +0.00435 |
| 6 | stacking | 7 | paired | +0.02251 | +0.02227 |
| 6 | threshold | 7 | paired | +0.01900 | +0.01842 |
| 6 | top_k | 7 | paired | +0.01900 | +0.01842 |
| 8 | – | 7 | paired | -0.02166 | -0.02131 |
| 9 | – | 2 | paired | -0.00094 | -0.00015 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01862 | +0.01818 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01539 | -0.01520 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01862 | +0.01818 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00722 | -0.00644 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02176 | -0.02090 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02129 | +0.02180 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00670 | +0.00653 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01862 | +0.01818 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01862 | +0.01818 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01862 | +0.01818 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01862 | +0.01818 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02219 | +0.02193 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01862 | +0.01818 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.1848 | – | backward_elimination 220.2608, best_party 34.7605, cost_aware 33.6721, diversity_selection 228.8302, dynamic_selection 228.2196, equal_weights 233.8950, exhaustive_selection 227.6981, forward_selection 229.6018, learned_weights 223.9678, stacking 233.7036, threshold 239.3070, top_k 215.4228 | 27201536 | – |
| 2 | – | – | 0.5605 | 205.9761 | – | – | – |
| 3 | – | – | 0.7595 | 18.8009 | – | 3825664 | – |
| 4 | – | – | 1.8474 | – | backward_elimination 220.0120, best_party 185.6515, cost_aware 204.3738, diversity_selection 230.3523, dynamic_selection 229.0015, equal_weights 199.1507, exhaustive_selection 208.1197, forward_selection 216.2374, learned_weights 212.3935, stacking 237.5254, threshold 226.5611, top_k 223.1158 | 23867392 | – |
| 5 | – | – | 0.5983 | 221.8623 | – | – | – |
| 6 | – | – | 2.0742 | – | backward_elimination 208.2604, best_party 13.3053, cost_aware 17.5553, diversity_selection 205.9007, dynamic_selection 214.3810, equal_weights 217.3941, exhaustive_selection 215.0967, forward_selection 206.8922, learned_weights 207.4911, stacking 219.8797, threshold 209.4909, top_k 220.3922 | 24608768 | – |
| 7 | – | – | 0.6095 | 207.6633 | – | – | – |
| 8 | – | – | 0.1713 | 17.4423 | – | 4022272 | – |
| 9 | – | – | 0.2028 | 14.8160 | – | 3670016 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

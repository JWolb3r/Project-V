# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58862 | 0.70249 |
| 2 | otto-group | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49821 | 0.62500 |
| 2 | otto-group | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58862 | 0.70249 |
| 2 | otto-group | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58862 | 0.70249 |
| 2 | otto-group | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56665 | 0.71097 |
| 2 | otto-group | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56831 | 0.69982 |
| 2 | otto-group | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58862 | 0.70249 |
| 2 | otto-group | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58862 | 0.70249 |
| 2 | otto-group | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58470 | 0.70524 |
| 2 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68048 | 0.75412 |
| 2 | otto-group | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49821 | 0.62500 |
| 2 | otto-group | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58862 | 0.70249 |
| 3 | otto-group | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49338 | 0.62581 |
| 4 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 5 | otto-group | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49821 | 0.62500 |
| 6 | otto-group | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58425 | 0.70200 |
| 6 | otto-group | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49338 | 0.62581 |
| 6 | otto-group | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58579 | 0.68811 |
| 6 | otto-group | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58425 | 0.70200 |
| 6 | otto-group | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56641 | 0.71033 |
| 6 | otto-group | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.57115 | 0.70677 |
| 6 | otto-group | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58425 | 0.70200 |
| 6 | otto-group | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58425 | 0.70200 |
| 6 | otto-group | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58966 | 0.70669 |
| 6 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.67294 | 0.75234 |
| 6 | otto-group | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58579 | 0.68811 |
| 6 | otto-group | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58425 | 0.70200 |
| 7 | otto-group | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58277 | 0.70370 |
| 7 | otto-group | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53447 | 0.64706 |
| 7 | otto-group | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58277 | 0.70370 |
| 7 | otto-group | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58277 | 0.70370 |
| 7 | otto-group | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58052 | 0.71655 |
| 7 | otto-group | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58864 | 0.71461 |
| 7 | otto-group | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58277 | 0.70370 |
| 7 | otto-group | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58277 | 0.70370 |
| 7 | otto-group | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58123 | 0.69295 |
| 7 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.67255 | 0.75388 |
| 7 | otto-group | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53447 | 0.64706 |
| 7 | otto-group | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58864 | 0.71461 |
| 8 | otto-group | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53447 | 0.64706 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.11893 | -0.06505 |
| 2 | best_party | 9 | paired | -0.20935 | -0.14253 |
| 2 | cost_aware | 9 | paired | -0.11893 | -0.06505 |
| 2 | diversity_selection | 9 | paired | -0.11893 | -0.06505 |
| 2 | dynamic_selection | 9 | paired | -0.14090 | -0.05656 |
| 2 | equal_weights | 9 | paired | -0.13924 | -0.06771 |
| 2 | exhaustive_selection | 9 | paired | -0.11893 | -0.06505 |
| 2 | forward_selection | 9 | paired | -0.11893 | -0.06505 |
| 2 | learned_weights | 9 | paired | -0.12285 | -0.06230 |
| 2 | stacking | 9 | paired | -0.02707 | -0.01341 |
| 2 | threshold | 9 | paired | -0.20935 | -0.14253 |
| 2 | top_k | 9 | paired | -0.11893 | -0.06505 |
| 3 | – | 4 | paired | -0.21475 | -0.14173 |
| 5 | – | 9 | paired | -0.20935 | -0.14253 |
| 6 | backward_elimination | 4 | paired | -0.12388 | -0.06553 |
| 6 | best_party | 4 | paired | -0.21475 | -0.14173 |
| 6 | cost_aware | 4 | paired | -0.12234 | -0.07943 |
| 6 | diversity_selection | 4 | paired | -0.12388 | -0.06553 |
| 6 | dynamic_selection | 4 | paired | -0.14172 | -0.05721 |
| 6 | equal_weights | 4 | paired | -0.13698 | -0.06076 |
| 6 | exhaustive_selection | 4 | paired | -0.12388 | -0.06553 |
| 6 | forward_selection | 4 | paired | -0.12388 | -0.06553 |
| 6 | learned_weights | 4 | paired | -0.11847 | -0.06084 |
| 6 | stacking | 4 | paired | -0.03519 | -0.01519 |
| 6 | threshold | 4 | paired | -0.12234 | -0.07943 |
| 6 | top_k | 4 | paired | -0.12388 | -0.06553 |
| 7 | backward_elimination | 1 | paired | -0.12408 | -0.06359 |
| 7 | best_party | 1 | paired | -0.17238 | -0.12023 |
| 7 | cost_aware | 1 | paired | -0.12408 | -0.06359 |
| 7 | diversity_selection | 1 | paired | -0.12408 | -0.06359 |
| 7 | dynamic_selection | 1 | paired | -0.12632 | -0.05074 |
| 7 | equal_weights | 1 | paired | -0.11821 | -0.05268 |
| 7 | exhaustive_selection | 1 | paired | -0.12408 | -0.06359 |
| 7 | forward_selection | 1 | paired | -0.12408 | -0.06359 |
| 7 | learned_weights | 1 | paired | -0.12561 | -0.07434 |
| 7 | stacking | 1 | paired | -0.03430 | -0.01341 |
| 7 | threshold | 1 | paired | -0.17238 | -0.12023 |
| 7 | top_k | 1 | paired | -0.11821 | -0.05268 |
| 8 | – | 1 | paired | -0.17238 | -0.12023 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.19882 | -0.13483 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12231 | -0.06583 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12178 | -0.06935 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12230 | -0.06472 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12230 | -0.06472 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.16802 | -0.11406 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03219 | -0.01401 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12230 | -0.06472 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.19882 | -0.13483 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12034 | -0.06109 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12230 | -0.06472 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.13631 | -0.05484 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.13147 | -0.06039 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4048 | 4.9952 | – | – | – |
| 2 | – | – | 1.0459 | – | backward_elimination 7.5088, best_party 4.1099, cost_aware 10.7053, diversity_selection 5.7710, dynamic_selection 13.8649, equal_weights 15.4786, exhaustive_selection 6.7071, forward_selection 8.0176, learned_weights 17.6370, stacking 17.8486, threshold 2.9958, top_k 9.5942 | 11821056 | – |
| 3 | – | – | 0.0509 | 3.3402 | – | 1212416 | – |
| 4 | – | – | 0.3312 | 7.9279 | – | – | – |
| 5 | – | – | 0.0477 | 1.8906 | – | 1552384 | – |
| 6 | – | – | 0.9967 | – | backward_elimination 5.9516, best_party 2.3823, cost_aware 5.3530, diversity_selection 8.9424, dynamic_selection 15.0359, equal_weights 12.0432, exhaustive_selection 9.6409, forward_selection 10.3012, learned_weights 17.5062, stacking 17.1396, threshold 7.2594, top_k 6.9598 | 11112448 | – |
| 7 | – | – | 1.5881 | – | backward_elimination 8.8345, best_party 2.7323, cost_aware 8.8456, diversity_selection 8.8055, dynamic_selection 14.9011, equal_weights 15.5711, exhaustive_selection 7.3428, forward_selection 7.7365, learned_weights 14.6138, stacking 12.1954, threshold 3.6836, top_k 9.5047 | 10682368 | – |
| 8 | – | – | 0.0541 | 3.2938 | – | 1474560 | – |
| 9 | – | – | 0.4051 | 5.9172 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58425 | 0.70200 |
| 2 | otto-group | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49338 | 0.62581 |
| 2 | otto-group | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58579 | 0.68811 |
| 2 | otto-group | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58425 | 0.70200 |
| 2 | otto-group | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.56641 | 0.71033 |
| 2 | otto-group | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57115 | 0.70677 |
| 2 | otto-group | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58425 | 0.70200 |
| 2 | otto-group | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58425 | 0.70200 |
| 2 | otto-group | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58966 | 0.70669 |
| 2 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67294 | 0.75234 |
| 2 | otto-group | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58579 | 0.68811 |
| 2 | otto-group | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58425 | 0.70200 |
| 3 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 4 | otto-group | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49821 | 0.62500 |
| 5 | otto-group | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58862 | 0.70249 |
| 5 | otto-group | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49821 | 0.62500 |
| 5 | otto-group | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58862 | 0.70249 |
| 5 | otto-group | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58862 | 0.70249 |
| 5 | otto-group | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.56665 | 0.71097 |
| 5 | otto-group | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.56831 | 0.69982 |
| 5 | otto-group | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58862 | 0.70249 |
| 5 | otto-group | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58862 | 0.70249 |
| 5 | otto-group | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58470 | 0.70524 |
| 5 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68048 | 0.75412 |
| 5 | otto-group | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49821 | 0.62500 |
| 5 | otto-group | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58862 | 0.70249 |
| 6 | otto-group | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53447 | 0.64706 |
| 7 | otto-group | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58277 | 0.70370 |
| 7 | otto-group | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53447 | 0.64706 |
| 7 | otto-group | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58277 | 0.70370 |
| 7 | otto-group | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58277 | 0.70370 |
| 7 | otto-group | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58052 | 0.71655 |
| 7 | otto-group | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58864 | 0.71461 |
| 7 | otto-group | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58277 | 0.70370 |
| 7 | otto-group | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58277 | 0.70370 |
| 7 | otto-group | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58123 | 0.69295 |
| 7 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67255 | 0.75388 |
| 7 | otto-group | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53447 | 0.64706 |
| 7 | otto-group | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58864 | 0.71461 |
| 8 | otto-group | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49338 | 0.62581 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.12388 | -0.06553 |
| 2 | best_party | 3 | paired | -0.21475 | -0.14173 |
| 2 | cost_aware | 3 | paired | -0.12234 | -0.07943 |
| 2 | diversity_selection | 3 | paired | -0.12388 | -0.06553 |
| 2 | dynamic_selection | 3 | paired | -0.14172 | -0.05721 |
| 2 | equal_weights | 3 | paired | -0.13698 | -0.06076 |
| 2 | exhaustive_selection | 3 | paired | -0.12388 | -0.06553 |
| 2 | forward_selection | 3 | paired | -0.12388 | -0.06553 |
| 2 | learned_weights | 3 | paired | -0.11847 | -0.06084 |
| 2 | stacking | 3 | paired | -0.03519 | -0.01519 |
| 2 | threshold | 3 | paired | -0.12234 | -0.07943 |
| 2 | top_k | 3 | paired | -0.12388 | -0.06553 |
| 4 | – | 9 | paired | -0.20935 | -0.14253 |
| 5 | backward_elimination | 9 | paired | -0.11893 | -0.06505 |
| 5 | best_party | 9 | paired | -0.20935 | -0.14253 |
| 5 | cost_aware | 9 | paired | -0.11893 | -0.06505 |
| 5 | diversity_selection | 9 | paired | -0.11893 | -0.06505 |
| 5 | dynamic_selection | 9 | paired | -0.14090 | -0.05656 |
| 5 | equal_weights | 9 | paired | -0.13924 | -0.06771 |
| 5 | exhaustive_selection | 9 | paired | -0.11893 | -0.06505 |
| 5 | forward_selection | 9 | paired | -0.11893 | -0.06505 |
| 5 | learned_weights | 9 | paired | -0.12285 | -0.06230 |
| 5 | stacking | 9 | paired | -0.02707 | -0.01341 |
| 5 | threshold | 9 | paired | -0.20935 | -0.14253 |
| 5 | top_k | 9 | paired | -0.11893 | -0.06505 |
| 6 | – | 1 | paired | -0.17238 | -0.12023 |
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
| 8 | – | 3 | paired | -0.21475 | -0.14173 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.19882 | -0.13483 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.16802 | -0.11406 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.13631 | -0.05484 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12034 | -0.06109 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12178 | -0.06935 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12230 | -0.06472 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12230 | -0.06472 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.13147 | -0.06039 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12230 | -0.06472 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.19882 | -0.13483 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12231 | -0.06583 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03219 | -0.01401 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12230 | -0.06472 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6255 | 6.3381 | – | – | – |
| 2 | – | – | 1.5070 | – | backward_elimination 5.5128, best_party 3.3817, cost_aware 6.2704, diversity_selection 8.8051, dynamic_selection 10.9597, equal_weights 14.7660, exhaustive_selection 11.0631, forward_selection 6.9654, learned_weights 16.9539, stacking 10.6531, threshold 3.9269, top_k 9.8303 | 10883072 | – |
| 3 | – | – | 0.6312 | 6.5902 | – | – | – |
| 4 | – | – | 0.0952 | 3.3990 | – | 1314816 | – |
| 5 | – | – | 0.9311 | – | backward_elimination 6.8420, best_party 3.5468, cost_aware 7.9768, diversity_selection 7.4062, dynamic_selection 12.2795, equal_weights 17.4011, exhaustive_selection 6.9835, forward_selection 9.8875, learned_weights 12.8525, stacking 15.3421, threshold 2.1785, top_k 6.7432 | 11571200 | – |
| 6 | – | – | 0.0483 | 3.2095 | – | 1597440 | – |
| 7 | – | – | 0.8890 | – | backward_elimination 7.1438, best_party 3.0951, cost_aware 6.0526, diversity_selection 7.1922, dynamic_selection 15.2223, equal_weights 15.9659, exhaustive_selection 9.6457, forward_selection 7.5647, learned_weights 13.7013, stacking 20.3164, threshold 2.5719, top_k 11.9673 | 11104256 | – |
| 8 | – | – | 0.1049 | 3.6616 | – | 1720320 | – |
| 9 | – | – | 0.4089 | 5.6931 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

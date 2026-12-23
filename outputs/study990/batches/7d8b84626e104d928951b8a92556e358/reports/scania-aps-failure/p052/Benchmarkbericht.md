# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79031 | 0.97250 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78312 | 0.97075 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78312 | 0.97075 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79031 | 0.97250 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79597 | 0.97688 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78723 | 0.97175 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79031 | 0.97250 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79031 | 0.97250 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78800 | 0.97200 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78723 | 0.97175 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79031 | 0.97250 |
| 2 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 3 | scania-aps-failure | naive_bayes | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.76071 | 0.96344 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78169 | 0.97094 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78179 | 0.97088 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78179 | 0.97088 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78169 | 0.97094 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79383 | 0.97569 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78370 | 0.97013 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78169 | 0.97094 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78169 | 0.97094 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78359 | 0.97069 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78370 | 0.97013 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78169 | 0.97094 |
| 5 | scania-aps-failure | naive_bayes | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.75563 | 0.96531 |
| 6 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 7 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 8 | scania-aps-failure | naive_bayes | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.76097 | 0.96400 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77688 | 0.97100 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78571 | 0.97100 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78571 | 0.97100 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77688 | 0.97100 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79399 | 0.97706 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78379 | 0.97031 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77688 | 0.97100 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77688 | 0.97100 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78294 | 0.97181 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78379 | 0.97031 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77688 | 0.97100 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.02294 | +0.00700 |
| 1 | best_party | 6 | paired | +0.01575 | +0.00525 |
| 1 | cost_aware | 6 | paired | +0.01575 | +0.00525 |
| 1 | diversity_selection | 6 | paired | +0.02294 | +0.00700 |
| 1 | dynamic_selection | 6 | paired | +0.02861 | +0.01138 |
| 1 | equal_weights | 6 | paired | +0.01987 | +0.00625 |
| 1 | exhaustive_selection | 6 | paired | +0.02294 | +0.00700 |
| 1 | forward_selection | 6 | paired | +0.02294 | +0.00700 |
| 1 | learned_weights | 6 | paired | +0.02063 | +0.00650 |
| 1 | stacking | 6 | paired | -0.27330 | +0.01106 |
| 1 | threshold | 6 | paired | +0.01987 | +0.00625 |
| 1 | top_k | 6 | paired | +0.02294 | +0.00700 |
| 3 | – | 2 | paired | -0.00182 | -0.00069 |
| 4 | backward_elimination | 7 | paired | +0.02009 | +0.00706 |
| 4 | best_party | 7 | paired | +0.02019 | +0.00700 |
| 4 | cost_aware | 7 | paired | +0.02019 | +0.00700 |
| 4 | diversity_selection | 7 | paired | +0.02009 | +0.00706 |
| 4 | dynamic_selection | 7 | paired | +0.03224 | +0.01181 |
| 4 | equal_weights | 7 | paired | +0.02211 | +0.00625 |
| 4 | exhaustive_selection | 7 | paired | +0.02009 | +0.00706 |
| 4 | forward_selection | 7 | paired | +0.02009 | +0.00706 |
| 4 | learned_weights | 7 | paired | +0.02199 | +0.00681 |
| 4 | stacking | 7 | paired | -0.26753 | +0.01269 |
| 4 | threshold | 7 | paired | +0.02211 | +0.00625 |
| 4 | top_k | 7 | paired | +0.02009 | +0.00706 |
| 5 | – | 6 | paired | -0.01174 | -0.00019 |
| 8 | – | 7 | paired | -0.00063 | +0.00012 |
| 9 | backward_elimination | 2 | paired | +0.01436 | +0.00687 |
| 9 | best_party | 2 | paired | +0.02319 | +0.00687 |
| 9 | cost_aware | 2 | paired | +0.02319 | +0.00687 |
| 9 | diversity_selection | 2 | paired | +0.01436 | +0.00687 |
| 9 | dynamic_selection | 2 | paired | +0.03146 | +0.01294 |
| 9 | equal_weights | 2 | paired | +0.02126 | +0.00619 |
| 9 | exhaustive_selection | 2 | paired | +0.01436 | +0.00687 |
| 9 | forward_selection | 2 | paired | +0.01436 | +0.00687 |
| 9 | learned_weights | 2 | paired | +0.02042 | +0.00769 |
| 9 | stacking | 2 | paired | -0.26845 | +0.01244 |
| 9 | threshold | 2 | paired | +0.02126 | +0.00619 |
| 9 | top_k | 2 | paired | +0.01436 | +0.00687 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01913 | +0.00698 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03077 | +0.01204 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02108 | +0.00623 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02108 | +0.00623 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01913 | +0.00698 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00473 | -0.00025 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01913 | +0.00698 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01971 | +0.00637 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01913 | +0.00698 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01971 | +0.00637 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01913 | +0.00698 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02101 | +0.00700 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8358 | – | backward_elimination 0.2448, best_party 0.1021, cost_aware 0.0961, diversity_selection 0.2400, dynamic_selection 0.3278, equal_weights 0.5063, exhaustive_selection 0.2837, forward_selection 0.2140, learned_weights 0.2962, stacking 0.4066, threshold 0.6505, top_k 0.2536 | 24457216 | – |
| 2 | – | – | 1.5770 | 0.4474 | – | – | – |
| 3 | – | – | 0.0324 | 0.1359 | – | 4370432 | – |
| 4 | – | – | 1.1299 | – | backward_elimination 0.1226, best_party 0.0586, cost_aware 0.1451, diversity_selection 0.1648, dynamic_selection 0.6116, equal_weights 0.3106, exhaustive_selection 0.1199, forward_selection 0.1714, learned_weights 0.3935, stacking 0.4174, threshold 0.3910, top_k 0.1214 | 23420928 | – |
| 5 | – | – | 0.0431 | 0.0968 | – | 5087232 | – |
| 6 | – | – | 1.4026 | 0.4240 | – | – | – |
| 7 | – | – | 1.5454 | 0.2823 | – | – | – |
| 8 | – | – | 0.0317 | 0.1105 | – | 5660672 | – |
| 9 | – | – | 0.9622 | – | backward_elimination 0.1532, best_party 0.0707, cost_aware 0.0777, diversity_selection 0.1380, dynamic_selection 0.5556, equal_weights 0.3203, exhaustive_selection 0.1591, forward_selection 0.1327, learned_weights 0.3309, stacking 0.3291, threshold 0.3284, top_k 0.1571 | 23805952 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

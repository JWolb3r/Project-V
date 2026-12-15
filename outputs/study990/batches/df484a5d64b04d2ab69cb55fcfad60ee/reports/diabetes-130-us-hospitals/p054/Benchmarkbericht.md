# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.06606 | 0.10927 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40136 | 0.47407 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35502 | 0.39577 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35502 | 0.39577 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40136 | 0.47407 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38209 | 0.50719 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.18002 | 0.19079 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40136 | 0.47407 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40136 | 0.47407 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35069 | 0.52789 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33120 | 0.55681 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35936 | 0.40071 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40136 | 0.47407 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31936 | 0.50471 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31936 | 0.50471 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31936 | 0.50471 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31244 | 0.31647 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36544 | 0.44934 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.07486 | 0.11539 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31936 | 0.50471 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31936 | 0.50471 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32056 | 0.50906 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25040 | 0.54267 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31244 | 0.31647 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31936 | 0.50471 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.06606 | 0.10702 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.27651 | 0.52121 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.27651 | 0.52121 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.27651 | 0.52121 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.27503 | 0.27489 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30644 | 0.52288 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.06843 | 0.11089 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.27651 | 0.52121 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.27651 | 0.52121 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.27680 | 0.52017 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25861 | 0.54293 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.27503 | 0.27489 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.27651 | 0.52121 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.09532 | 0.12655 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.13810 | -0.09867 |
| 2 | backward_elimination | 3 | paired | +0.15717 | +0.23116 |
| 2 | best_party | 3 | paired | +0.11082 | +0.15287 |
| 2 | cost_aware | 3 | paired | +0.11082 | +0.15287 |
| 2 | diversity_selection | 3 | paired | +0.15717 | +0.23116 |
| 2 | dynamic_selection | 3 | paired | +0.13790 | +0.26429 |
| 2 | equal_weights | 3 | paired | -0.06418 | -0.05211 |
| 2 | exhaustive_selection | 3 | paired | +0.15717 | +0.23116 |
| 2 | forward_selection | 3 | paired | +0.15717 | +0.23116 |
| 2 | learned_weights | 3 | paired | +0.10650 | +0.28499 |
| 2 | stacking | 3 | paired | +0.08701 | +0.31391 |
| 2 | threshold | 3 | paired | +0.11516 | +0.15781 |
| 2 | top_k | 3 | paired | +0.15717 | +0.23116 |
| 5 | backward_elimination | 8 | paired | +0.10671 | +0.28661 |
| 5 | best_party | 8 | paired | +0.10671 | +0.28661 |
| 5 | cost_aware | 8 | paired | +0.10671 | +0.28661 |
| 5 | diversity_selection | 8 | paired | +0.09979 | +0.09837 |
| 5 | dynamic_selection | 8 | paired | +0.15279 | +0.23123 |
| 5 | equal_weights | 8 | paired | -0.13778 | -0.10271 |
| 5 | exhaustive_selection | 8 | paired | +0.10671 | +0.28661 |
| 5 | forward_selection | 8 | paired | +0.10671 | +0.28661 |
| 5 | learned_weights | 8 | paired | +0.10791 | +0.29095 |
| 5 | stacking | 8 | paired | +0.03776 | +0.32456 |
| 5 | threshold | 8 | paired | +0.09979 | +0.09837 |
| 5 | top_k | 8 | paired | +0.10671 | +0.28661 |
| 6 | – | 3 | paired | -0.17814 | -0.13589 |
| 7 | backward_elimination | 4 | paired | +0.07236 | +0.31327 |
| 7 | best_party | 4 | paired | +0.07236 | +0.31327 |
| 7 | cost_aware | 4 | paired | +0.07236 | +0.31327 |
| 7 | diversity_selection | 4 | paired | +0.07087 | +0.06695 |
| 7 | dynamic_selection | 4 | paired | +0.10228 | +0.31494 |
| 7 | equal_weights | 4 | paired | -0.13573 | -0.09705 |
| 7 | exhaustive_selection | 4 | paired | +0.07236 | +0.31327 |
| 7 | forward_selection | 4 | paired | +0.07236 | +0.31327 |
| 7 | learned_weights | 4 | paired | +0.07264 | +0.31223 |
| 7 | stacking | 4 | paired | +0.05445 | +0.33499 |
| 7 | threshold | 4 | paired | +0.07087 | +0.06695 |
| 7 | top_k | 4 | paired | +0.07236 | +0.31327 |
| 9 | – | 8 | paired | -0.11732 | -0.09156 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09527 | +0.10771 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11256 | -0.08396 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10927 | +0.13216 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11208 | +0.27701 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09663 | +0.25091 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11208 | +0.27701 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09568 | +0.29606 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09663 | +0.25091 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.13099 | +0.27015 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05974 | +0.32449 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11208 | +0.27701 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11208 | +0.27701 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14452 | -0.10871 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0284 | 0.1448 | – | 12574720 | – |
| 2 | – | – | 2.3041 | – | backward_elimination 1.1350, best_party 0.8669, cost_aware 1.0907, diversity_selection 1.3871, dynamic_selection 1.2878, equal_weights 1.1719, exhaustive_selection 0.8859, forward_selection 1.1346, learned_weights 1.4464, stacking 1.2951, threshold 1.3816, top_k 1.2987 | 98701312 | – |
| 3 | – | – | 5.3786 | 0.8802 | – | – | – |
| 4 | – | – | 5.1080 | 1.3132 | – | – | – |
| 5 | – | – | 2.2609 | – | backward_elimination 0.1335, best_party 0.1228, cost_aware 0.1302, diversity_selection 0.8582, dynamic_selection 1.4267, equal_weights 1.1591, exhaustive_selection 0.1203, forward_selection 0.1048, learned_weights 1.2541, stacking 1.3630, threshold 0.7916, top_k 0.1152 | 93622272 | – |
| 6 | – | – | 0.0299 | 0.2035 | – | 11993088 | – |
| 7 | – | – | 2.0766 | – | backward_elimination 0.1212, best_party 0.1075, cost_aware 0.1310, diversity_selection 0.9106, dynamic_selection 1.2247, equal_weights 1.5632, exhaustive_selection 0.0888, forward_selection 0.0945, learned_weights 1.6069, stacking 1.5272, threshold 0.9852, top_k 0.1008 | 93511680 | – |
| 8 | – | – | 5.0997 | 1.3053 | – | – | – |
| 9 | – | – | 0.0299 | 0.1549 | – | 13127680 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

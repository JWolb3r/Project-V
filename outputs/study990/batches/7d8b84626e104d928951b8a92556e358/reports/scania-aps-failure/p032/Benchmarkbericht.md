# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 2 | scania-aps-failure | naive_bayes | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78071 | 0.96900 |
| 3 | scania-aps-failure | naive_bayes | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76947 | 0.96725 |
| 4 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 5 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78071 | 0.96900 |
| 5 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78071 | 0.96900 |
| 5 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78071 | 0.96900 |
| 5 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78071 | 0.96900 |
| 5 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78674 | 0.97131 |
| 5 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78078 | 0.96919 |
| 5 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78071 | 0.96900 |
| 5 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78071 | 0.96900 |
| 5 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78045 | 0.96894 |
| 5 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 5 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78078 | 0.96919 |
| 5 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78071 | 0.96900 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76947 | 0.96725 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76947 | 0.96725 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76947 | 0.96725 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76947 | 0.96725 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78516 | 0.97137 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.77614 | 0.96825 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76947 | 0.96725 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76947 | 0.96725 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76896 | 0.96713 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.77614 | 0.96825 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76947 | 0.96725 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.77043 | 0.96675 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.77043 | 0.96675 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.77043 | 0.96675 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.77043 | 0.96675 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78239 | 0.97050 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.77369 | 0.96756 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.77043 | 0.96675 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.77043 | 0.96675 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.77043 | 0.96675 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.77369 | 0.96756 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.77043 | 0.96675 |
| 8 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 9 | scania-aps-failure | naive_bayes | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.77043 | 0.96675 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | +0.01335 | +0.00350 |
| 3 | – | 1 | paired | +0.00694 | +0.00313 |
| 5 | backward_elimination | 4 | paired | +0.01335 | +0.00350 |
| 5 | best_party | 4 | paired | +0.01335 | +0.00350 |
| 5 | cost_aware | 4 | paired | +0.01335 | +0.00350 |
| 5 | diversity_selection | 4 | paired | +0.01335 | +0.00350 |
| 5 | dynamic_selection | 4 | paired | +0.01937 | +0.00581 |
| 5 | equal_weights | 4 | paired | +0.01341 | +0.00369 |
| 5 | exhaustive_selection | 4 | paired | +0.01335 | +0.00350 |
| 5 | forward_selection | 4 | paired | +0.01335 | +0.00350 |
| 5 | learned_weights | 4 | paired | +0.01308 | +0.00344 |
| 5 | stacking | 4 | paired | -0.27330 | +0.01106 |
| 5 | threshold | 4 | paired | +0.01341 | +0.00369 |
| 5 | top_k | 4 | paired | +0.01335 | +0.00350 |
| 6 | backward_elimination | 1 | paired | +0.00694 | +0.00313 |
| 6 | best_party | 1 | paired | +0.00694 | +0.00313 |
| 6 | cost_aware | 1 | paired | +0.00694 | +0.00313 |
| 6 | diversity_selection | 1 | paired | +0.00694 | +0.00313 |
| 6 | dynamic_selection | 1 | paired | +0.02264 | +0.00725 |
| 6 | equal_weights | 1 | paired | +0.01362 | +0.00413 |
| 6 | exhaustive_selection | 1 | paired | +0.00694 | +0.00313 |
| 6 | forward_selection | 1 | paired | +0.00694 | +0.00313 |
| 6 | learned_weights | 1 | paired | +0.00644 | +0.00300 |
| 6 | stacking | 1 | paired | -0.26845 | +0.01244 |
| 6 | threshold | 1 | paired | +0.01362 | +0.00413 |
| 6 | top_k | 1 | paired | +0.00694 | +0.00313 |
| 7 | backward_elimination | 8 | paired | +0.00884 | +0.00287 |
| 7 | best_party | 8 | paired | +0.00884 | +0.00287 |
| 7 | cost_aware | 8 | paired | +0.00884 | +0.00287 |
| 7 | diversity_selection | 8 | paired | +0.00884 | +0.00287 |
| 7 | dynamic_selection | 8 | paired | +0.02080 | +0.00662 |
| 7 | equal_weights | 8 | paired | +0.01210 | +0.00369 |
| 7 | exhaustive_selection | 8 | paired | +0.00884 | +0.00287 |
| 7 | forward_selection | 8 | paired | +0.00884 | +0.00287 |
| 7 | learned_weights | 8 | paired | +0.00884 | +0.00287 |
| 7 | stacking | 8 | paired | -0.26753 | +0.01269 |
| 7 | threshold | 8 | paired | +0.01210 | +0.00369 |
| 7 | top_k | 8 | paired | +0.00884 | +0.00287 |
| 9 | – | 8 | paired | +0.00884 | +0.00287 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00945 | +0.00310 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01304 | +0.00383 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01304 | +0.00383 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02094 | +0.00656 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.7858 | 0.3805 | – | – | – |
| 2 | – | – | 0.0564 | 0.2098 | – | 4268032 | – |
| 3 | – | – | 0.0375 | 0.1777 | – | 3461120 | – |
| 4 | – | – | 1.5536 | 0.3184 | – | – | – |
| 5 | – | – | 0.6483 | – | backward_elimination 0.4297, best_party 0.1554, cost_aware 0.1999, diversity_selection 0.1762, dynamic_selection 0.3674, equal_weights 0.3701, exhaustive_selection 0.2177, forward_selection 0.1996, learned_weights 0.3539, stacking 0.3080, threshold 0.3100, top_k 0.1468 | 24985600 | – |
| 6 | – | – | 0.6466 | – | backward_elimination 0.1847, best_party 0.1403, cost_aware 0.3172, diversity_selection 0.2246, dynamic_selection 0.3901, equal_weights 0.2684, exhaustive_selection 0.1471, forward_selection 0.1565, learned_weights 0.2877, stacking 0.3193, threshold 0.3117, top_k 0.1789 | 24256512 | – |
| 7 | – | – | 0.5746 | – | backward_elimination 0.1740, best_party 0.2331, cost_aware 0.1627, diversity_selection 0.1433, dynamic_selection 0.2541, equal_weights 0.2637, exhaustive_selection 0.1739, forward_selection 0.1542, learned_weights 0.2832, stacking 0.3022, threshold 0.3176, top_k 0.1841 | 23040000 | – |
| 8 | – | – | 1.8703 | 0.4137 | – | – | – |
| 9 | – | – | 0.0399 | 0.1832 | – | 5062656 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

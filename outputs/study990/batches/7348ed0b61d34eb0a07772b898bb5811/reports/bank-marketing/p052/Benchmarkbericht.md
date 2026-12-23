# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49829 | 0.87261 |
| 3 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 4 | bank-marketing | naive_bayes | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51706 | 0.84917 |
| 5 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66101 | 0.88234 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61786 | 0.87217 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66101 | 0.88234 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66101 | 0.88234 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48031 | 0.88389 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56703 | 0.88676 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66101 | 0.88234 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66101 | 0.88234 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56397 | 0.88621 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56546 | 0.88776 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58715 | 0.88555 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66101 | 0.88234 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62224 | 0.84640 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60309 | 0.87969 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / cost_aware (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65348 | 0.86830 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65348 | 0.86830 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47448 | 0.88289 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56045 | 0.88588 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65348 | 0.86830 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65348 | 0.86830 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57433 | 0.88311 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56686 | 0.88466 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65348 | 0.86830 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65348 | 0.86830 |
| 8 | bank-marketing | naive_bayes | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60309 | 0.87969 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65627 | 0.86697 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.64852 | 0.87239 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.64852 | 0.87239 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65142 | 0.87504 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48258 | 0.88278 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54559 | 0.88245 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65627 | 0.86697 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65627 | 0.86697 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.64303 | 0.88278 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62644 | 0.88676 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.64852 | 0.87239 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65142 | 0.87504 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.15864 | +0.02831 |
| 4 | – | 5 | paired | -0.14572 | +0.00088 |
| 6 | backward_elimination | 5 | paired | -0.00177 | +0.03406 |
| 6 | best_party | 5 | paired | -0.04492 | +0.02389 |
| 6 | cost_aware | 5 | paired | -0.00177 | +0.03406 |
| 6 | diversity_selection | 5 | paired | -0.00177 | +0.03406 |
| 6 | dynamic_selection | 5 | paired | -0.18247 | +0.03561 |
| 6 | equal_weights | 5 | paired | -0.09575 | +0.03848 |
| 6 | exhaustive_selection | 5 | paired | -0.00177 | +0.03406 |
| 6 | forward_selection | 5 | paired | -0.00177 | +0.03406 |
| 6 | learned_weights | 5 | paired | -0.09881 | +0.03793 |
| 6 | stacking | 5 | paired | -0.09732 | +0.03948 |
| 6 | threshold | 5 | paired | -0.07563 | +0.03727 |
| 6 | top_k | 5 | paired | -0.00177 | +0.03406 |
| 7 | backward_elimination | 3 | paired | -0.02611 | +0.00851 |
| 7 | best_party | 3 | paired | -0.04526 | +0.04180 |
| 7 | cost_aware | 3 | paired | +0.00513 | +0.03041 |
| 7 | diversity_selection | 3 | paired | +0.00513 | +0.03041 |
| 7 | dynamic_selection | 3 | paired | -0.17387 | +0.04501 |
| 7 | equal_weights | 3 | paired | -0.08790 | +0.04799 |
| 7 | exhaustive_selection | 3 | paired | +0.00513 | +0.03041 |
| 7 | forward_selection | 3 | paired | +0.00513 | +0.03041 |
| 7 | learned_weights | 3 | paired | -0.07402 | +0.04523 |
| 7 | stacking | 3 | paired | -0.08149 | +0.04678 |
| 7 | threshold | 3 | paired | +0.00513 | +0.03041 |
| 7 | top_k | 3 | paired | +0.00513 | +0.03041 |
| 8 | – | 3 | paired | -0.04526 | +0.04180 |
| 9 | backward_elimination | 1 | paired | -0.00065 | +0.02267 |
| 9 | best_party | 1 | paired | -0.00841 | +0.02809 |
| 9 | cost_aware | 1 | paired | -0.00841 | +0.02809 |
| 9 | diversity_selection | 1 | paired | -0.00551 | +0.03074 |
| 9 | dynamic_selection | 1 | paired | -0.17435 | +0.03848 |
| 9 | equal_weights | 1 | paired | -0.11134 | +0.03815 |
| 9 | exhaustive_selection | 1 | paired | -0.00065 | +0.02267 |
| 9 | forward_selection | 1 | paired | -0.00065 | +0.02267 |
| 9 | learned_weights | 1 | paired | -0.01389 | +0.03848 |
| 9 | stacking | 1 | paired | -0.03049 | +0.04246 |
| 9 | threshold | 1 | paired | -0.00841 | +0.02809 |
| 9 | top_k | 1 | paired | -0.00551 | +0.03074 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09833 | +0.04154 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06977 | +0.04291 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03286 | +0.03126 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00168 | +0.03085 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17690 | +0.03970 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00951 | +0.02175 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11654 | +0.02366 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00090 | +0.02905 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06224 | +0.04055 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00072 | +0.03174 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00090 | +0.02905 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02630 | +0.03192 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00072 | +0.03174 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3288 | 0.1392 | – | – | – |
| 2 | – | – | 0.0237 | 0.0359 | – | 475136 | – |
| 3 | – | – | 0.2105 | 0.1203 | – | – | – |
| 4 | – | – | 0.0192 | 0.0298 | – | 32768 | – |
| 5 | – | – | 0.3013 | 0.1318 | – | – | – |
| 6 | – | – | 0.3951 | – | backward_elimination 0.0762, best_party 0.0325, cost_aware 0.1849, diversity_selection 0.1946, dynamic_selection 0.2286, equal_weights 0.2209, exhaustive_selection 0.0913, forward_selection 0.0911, learned_weights 0.4177, stacking 0.1706, threshold 0.0895, top_k 0.0795 | 7577600 | – |
| 7 | – | – | 0.4215 | – | backward_elimination 0.0519, best_party 0.0219, cost_aware 0.1020, diversity_selection 0.0543, dynamic_selection 0.1531, equal_weights 0.2457, exhaustive_selection 0.0868, forward_selection 0.0869, learned_weights 0.2130, stacking 0.2293, threshold 0.1097, top_k 0.1176 | 5783552 | – |
| 8 | – | – | 0.0452 | 0.0336 | – | 28672 | – |
| 9 | – | – | 0.4731 | – | backward_elimination 0.0823, best_party 0.0422, cost_aware 0.0495, diversity_selection 0.1050, dynamic_selection 0.2281, equal_weights 0.2497, exhaustive_selection 0.0766, forward_selection 0.0912, learned_weights 0.1676, stacking 0.1625, threshold 0.0237, top_k 0.0649 | 5685248 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

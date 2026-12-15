# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65080 | 0.86100 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61526 | 0.85558 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65080 | 0.86100 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65080 | 0.86100 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54324 | 0.88123 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59577 | 0.87427 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65080 | 0.86100 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65080 | 0.86100 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59634 | 0.87570 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55599 | 0.88455 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59577 | 0.87427 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65080 | 0.86100 |
| 3 | bank-marketing | naive_bayes | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55134 | 0.81300 |
| 4 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65751 | 0.86244 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60990 | 0.82041 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65751 | 0.86244 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65751 | 0.86244 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54510 | 0.88267 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62966 | 0.87139 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65751 | 0.86244 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65751 | 0.86244 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59994 | 0.87161 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54121 | 0.88289 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62966 | 0.87139 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65751 | 0.86244 |
| 6 | bank-marketing | naive_bayes | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55436 | 0.86830 |
| 7 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66414 | 0.87924 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60497 | 0.82052 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66414 | 0.87924 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66414 | 0.87924 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53379 | 0.88510 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60258 | 0.87836 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66414 | 0.87924 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66414 | 0.87924 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61800 | 0.88090 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55686 | 0.88621 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60258 | 0.87836 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66414 | 0.87924 |
| 9 | bank-marketing | naive_bayes | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60990 | 0.82041 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | +0.00245 | +0.02311 |
| 2 | best_party | 4 | paired | -0.03309 | +0.01769 |
| 2 | cost_aware | 4 | paired | +0.00245 | +0.02311 |
| 2 | diversity_selection | 4 | paired | +0.00245 | +0.02311 |
| 2 | dynamic_selection | 4 | paired | -0.10511 | +0.04335 |
| 2 | equal_weights | 4 | paired | -0.05258 | +0.03638 |
| 2 | exhaustive_selection | 4 | paired | +0.00245 | +0.02311 |
| 2 | forward_selection | 4 | paired | +0.00245 | +0.02311 |
| 2 | learned_weights | 4 | paired | -0.05201 | +0.03782 |
| 2 | stacking | 4 | paired | -0.09236 | +0.04667 |
| 2 | threshold | 4 | paired | -0.05258 | +0.03638 |
| 2 | top_k | 4 | paired | +0.00245 | +0.02311 |
| 3 | – | 7 | paired | -0.11144 | -0.03528 |
| 5 | backward_elimination | 1 | paired | +0.00058 | +0.01814 |
| 5 | best_party | 1 | paired | -0.04703 | -0.02389 |
| 5 | cost_aware | 1 | paired | +0.00058 | +0.01814 |
| 5 | diversity_selection | 1 | paired | +0.00058 | +0.01814 |
| 5 | dynamic_selection | 1 | paired | -0.11183 | +0.03837 |
| 5 | equal_weights | 1 | paired | -0.02727 | +0.02709 |
| 5 | exhaustive_selection | 1 | paired | +0.00058 | +0.01814 |
| 5 | forward_selection | 1 | paired | +0.00058 | +0.01814 |
| 5 | learned_weights | 1 | paired | -0.05699 | +0.02731 |
| 5 | stacking | 1 | paired | -0.11572 | +0.03859 |
| 5 | threshold | 1 | paired | -0.02727 | +0.02709 |
| 5 | top_k | 1 | paired | +0.00058 | +0.01814 |
| 6 | – | 4 | paired | -0.09399 | +0.03041 |
| 8 | backward_elimination | 7 | paired | +0.00136 | +0.03096 |
| 8 | best_party | 7 | paired | -0.05781 | -0.02776 |
| 8 | cost_aware | 7 | paired | +0.00136 | +0.03096 |
| 8 | diversity_selection | 7 | paired | +0.00136 | +0.03096 |
| 8 | dynamic_selection | 7 | paired | -0.12899 | +0.03682 |
| 8 | equal_weights | 7 | paired | -0.06020 | +0.03008 |
| 8 | exhaustive_selection | 7 | paired | +0.00136 | +0.03096 |
| 8 | forward_selection | 7 | paired | +0.00136 | +0.03096 |
| 8 | learned_weights | 7 | paired | -0.04478 | +0.03262 |
| 8 | stacking | 7 | paired | -0.10592 | +0.03793 |
| 8 | threshold | 7 | paired | -0.06020 | +0.03008 |
| 8 | top_k | 7 | paired | +0.00136 | +0.03096 |
| 9 | – | 1 | paired | -0.04703 | -0.02389 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00146 | +0.02407 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08415 | -0.00958 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04598 | -0.01132 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04668 | +0.03118 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11531 | +0.03951 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10467 | +0.04106 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00146 | +0.02407 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00146 | +0.02407 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05126 | +0.03259 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00146 | +0.02407 |
| naive_bayes | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00146 | +0.02407 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00146 | +0.02407 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04668 | +0.03118 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2113 | 0.1139 | – | – | – |
| 2 | – | – | 0.3187 | – | backward_elimination 0.1014, best_party 0.0387, cost_aware 0.0629, diversity_selection 0.0656, dynamic_selection 0.1616, equal_weights 0.1684, exhaustive_selection 0.1587, forward_selection 0.1140, learned_weights 0.1085, stacking 0.1038, threshold 0.1265, top_k 0.1002 | 7241728 | – |
| 3 | – | – | 0.0204 | 0.0463 | – | 1921024 | – |
| 4 | – | – | 0.3212 | 0.1022 | – | – | – |
| 5 | – | – | 0.2453 | – | backward_elimination 0.0662, best_party 0.0419, cost_aware 0.0802, diversity_selection 0.0586, dynamic_selection 0.1044, equal_weights 0.0979, exhaustive_selection 0.0642, forward_selection 0.0658, learned_weights 0.1124, stacking 0.0791, threshold 0.0792, top_k 0.0602 | 5521408 | – |
| 6 | – | – | 0.0236 | 0.0433 | – | 98304 | – |
| 7 | – | – | 0.2502 | 0.1121 | – | – | – |
| 8 | – | – | 0.2910 | – | backward_elimination 0.0727, best_party 0.0260, cost_aware 0.0682, diversity_selection 0.0456, dynamic_selection 0.0813, equal_weights 0.1135, exhaustive_selection 0.0542, forward_selection 0.0599, learned_weights 0.0866, stacking 0.0926, threshold 0.0715, top_k 0.0675 | 5976064 | – |
| 9 | – | – | 0.0244 | 0.0590 | – | 192512 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

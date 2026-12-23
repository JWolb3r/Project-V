# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76794 | 0.82413 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76794 | 0.82413 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76794 | 0.82413 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62079 | 0.62089 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78036 | 0.83140 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62079 | 0.62089 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76794 | 0.82413 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76794 | 0.82413 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78260 | 0.83201 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78620 | 0.83413 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62079 | 0.62089 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76794 | 0.82413 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62103 | 0.62113 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61564 | 0.61581 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82645 | 0.85436 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82645 | 0.85436 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82645 | 0.85436 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82645 | 0.85436 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85407 | 0.87450 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61796 | 0.61809 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82645 | 0.85436 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82645 | 0.85436 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84845 | 0.86910 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85360 | 0.87400 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82645 | 0.85436 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82645 | 0.85436 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76794 | 0.82413 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73623 | 0.74266 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73623 | 0.74266 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73623 | 0.74266 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73623 | 0.74266 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.74640 | 0.75339 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61305 | 0.61327 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73623 | 0.74266 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73623 | 0.74266 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73621 | 0.74259 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.74667 | 0.75378 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73623 | 0.74266 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73623 | 0.74266 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.14622 | +0.20233 |
| 1 | best_party | 8 | paired | +0.14622 | +0.20233 |
| 1 | cost_aware | 8 | paired | +0.14622 | +0.20233 |
| 1 | diversity_selection | 8 | paired | -0.00092 | -0.00091 |
| 1 | dynamic_selection | 8 | paired | +0.15864 | +0.20960 |
| 1 | equal_weights | 8 | paired | -0.00092 | -0.00091 |
| 1 | exhaustive_selection | 8 | paired | +0.14622 | +0.20233 |
| 1 | forward_selection | 8 | paired | +0.14622 | +0.20233 |
| 1 | learned_weights | 8 | paired | +0.16089 | +0.21021 |
| 1 | stacking | 8 | paired | +0.16449 | +0.21233 |
| 1 | threshold | 8 | paired | -0.00092 | -0.00091 |
| 1 | top_k | 8 | paired | +0.14622 | +0.20233 |
| 3 | – | 2 | paired | -0.00103 | -0.00102 |
| 4 | – | 9 | paired | -0.00610 | -0.00601 |
| 5 | backward_elimination | 2 | paired | +0.20439 | +0.23222 |
| 5 | best_party | 2 | paired | +0.20439 | +0.23222 |
| 5 | cost_aware | 2 | paired | +0.20439 | +0.23222 |
| 5 | diversity_selection | 2 | paired | +0.20439 | +0.23222 |
| 5 | dynamic_selection | 2 | paired | +0.23201 | +0.25236 |
| 5 | equal_weights | 2 | paired | -0.00410 | -0.00405 |
| 5 | exhaustive_selection | 2 | paired | +0.20439 | +0.23222 |
| 5 | forward_selection | 2 | paired | +0.20439 | +0.23222 |
| 5 | learned_weights | 2 | paired | +0.22639 | +0.24695 |
| 5 | stacking | 2 | paired | +0.23154 | +0.25186 |
| 5 | threshold | 2 | paired | +0.20439 | +0.23222 |
| 5 | top_k | 2 | paired | +0.20439 | +0.23222 |
| 6 | – | 8 | paired | +0.14622 | +0.20233 |
| 7 | backward_elimination | 9 | paired | +0.11450 | +0.12084 |
| 7 | best_party | 9 | paired | +0.11450 | +0.12084 |
| 7 | cost_aware | 9 | paired | +0.11450 | +0.12084 |
| 7 | diversity_selection | 9 | paired | +0.11450 | +0.12084 |
| 7 | dynamic_selection | 9 | paired | +0.12467 | +0.13158 |
| 7 | equal_weights | 9 | paired | -0.00868 | -0.00855 |
| 7 | exhaustive_selection | 9 | paired | +0.11450 | +0.12084 |
| 7 | forward_selection | 9 | paired | +0.11450 | +0.12084 |
| 7 | learned_weights | 9 | paired | +0.11448 | +0.12077 |
| 7 | stacking | 9 | paired | +0.12493 | +0.13196 |
| 7 | threshold | 9 | paired | +0.11450 | +0.12084 |
| 7 | top_k | 9 | paired | +0.11450 | +0.12084 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16725 | +0.19265 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15504 | +0.18513 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10599 | +0.11738 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15504 | +0.18513 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15504 | +0.18513 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15504 | +0.18513 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10599 | +0.11738 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04637 | +0.06510 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00457 | -0.00450 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15504 | +0.18513 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17365 | +0.19872 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17177 | +0.19785 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15504 | +0.18513 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8729 | – | backward_elimination 0.6300, best_party 0.6584, cost_aware 0.6042, diversity_selection 3.1158, dynamic_selection 2.9776, equal_weights 3.8309, exhaustive_selection 0.4943, forward_selection 0.5998, learned_weights 2.9088, stacking 2.9101, threshold 2.9777, top_k 0.5455 | 24571904 | – |
| 2 | – | – | 1.0881 | 3.7807 | – | – | – |
| 3 | – | – | 0.0685 | 2.4497 | – | 4395008 | – |
| 4 | – | – | 0.0534 | 2.2678 | – | 4640768 | – |
| 5 | – | – | 0.7380 | – | backward_elimination 0.8785, best_party 0.5715, cost_aware 0.6599, diversity_selection 0.9069, dynamic_selection 3.5057, equal_weights 2.9173, exhaustive_selection 0.6459, forward_selection 0.8326, learned_weights 2.9284, stacking 3.1023, threshold 0.5253, top_k 0.5732 | 24412160 | – |
| 6 | – | – | 0.0394 | 0.6837 | – | 4747264 | – |
| 7 | – | – | 0.8657 | – | backward_elimination 0.6741, best_party 0.7666, cost_aware 0.9435, diversity_selection 0.6166, dynamic_selection 3.4116, equal_weights 2.9757, exhaustive_selection 0.6543, forward_selection 0.6801, learned_weights 2.7763, stacking 2.7368, threshold 0.8477, top_k 0.7083 | 26148864 | – |
| 8 | – | – | 0.9353 | 3.0668 | – | – | – |
| 9 | – | – | 1.1515 | 3.4300 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

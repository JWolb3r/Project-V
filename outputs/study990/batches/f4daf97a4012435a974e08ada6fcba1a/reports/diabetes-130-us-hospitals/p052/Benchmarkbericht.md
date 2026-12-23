# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30768 | 0.32975 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27965 | 0.34238 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30768 | 0.32975 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30768 | 0.32975 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35189 | 0.41104 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.09507 | 0.12788 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30768 | 0.32975 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30768 | 0.32975 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.15886 | 0.16677 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23881 | 0.54390 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27965 | 0.34238 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30768 | 0.32975 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.12385 | 0.15518 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35365 | 0.42562 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35365 | 0.42562 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35365 | 0.42562 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35365 | 0.42562 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37571 | 0.47054 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.17356 | 0.17474 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35365 | 0.42562 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35365 | 0.42562 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33798 | 0.40644 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27895 | 0.54140 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35365 | 0.42562 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35365 | 0.42562 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35365 | 0.42562 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.17362 | 0.18336 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33066 | 0.43495 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32517 | 0.42046 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32517 | 0.42046 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33066 | 0.43495 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.34058 | 0.49495 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.15657 | 0.18390 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33066 | 0.43495 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33066 | 0.43495 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29664 | 0.51820 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29006 | 0.54308 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32517 | 0.42046 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33066 | 0.43495 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | +0.09503 | +0.11164 |
| 2 | best_party | 4 | paired | +0.06701 | +0.12428 |
| 2 | cost_aware | 4 | paired | +0.09503 | +0.11164 |
| 2 | diversity_selection | 4 | paired | +0.09503 | +0.11164 |
| 2 | dynamic_selection | 4 | paired | +0.13924 | +0.19293 |
| 2 | equal_weights | 4 | paired | -0.11757 | -0.09022 |
| 2 | exhaustive_selection | 4 | paired | +0.09503 | +0.11164 |
| 2 | forward_selection | 4 | paired | +0.09503 | +0.11164 |
| 2 | learned_weights | 4 | paired | -0.05379 | -0.05133 |
| 2 | stacking | 4 | paired | +0.02616 | +0.32580 |
| 2 | threshold | 4 | paired | +0.06701 | +0.12428 |
| 2 | top_k | 4 | paired | +0.09503 | +0.11164 |
| 3 | – | 9 | paired | -0.08031 | -0.05276 |
| 5 | backward_elimination | 1 | paired | +0.10945 | +0.18272 |
| 5 | best_party | 1 | paired | +0.10945 | +0.18272 |
| 5 | cost_aware | 1 | paired | +0.10945 | +0.18272 |
| 5 | diversity_selection | 1 | paired | +0.10945 | +0.18272 |
| 5 | dynamic_selection | 1 | paired | +0.13152 | +0.22764 |
| 5 | equal_weights | 1 | paired | -0.07064 | -0.06816 |
| 5 | exhaustive_selection | 1 | paired | +0.10945 | +0.18272 |
| 5 | forward_selection | 1 | paired | +0.10945 | +0.18272 |
| 5 | learned_weights | 1 | paired | +0.09378 | +0.16353 |
| 5 | stacking | 1 | paired | +0.03475 | +0.29849 |
| 5 | threshold | 1 | paired | +0.10945 | +0.18272 |
| 5 | top_k | 1 | paired | +0.10945 | +0.18272 |
| 6 | – | 1 | paired | +0.10945 | +0.18272 |
| 7 | – | 4 | paired | -0.03903 | -0.03475 |
| 8 | backward_elimination | 9 | paired | +0.12650 | +0.22701 |
| 8 | best_party | 9 | paired | +0.12101 | +0.21252 |
| 8 | cost_aware | 9 | paired | +0.12101 | +0.21252 |
| 8 | diversity_selection | 9 | paired | +0.12650 | +0.22701 |
| 8 | dynamic_selection | 9 | paired | +0.13642 | +0.28701 |
| 8 | equal_weights | 9 | paired | -0.04759 | -0.02404 |
| 8 | exhaustive_selection | 9 | paired | +0.12650 | +0.22701 |
| 8 | forward_selection | 9 | paired | +0.12650 | +0.22701 |
| 8 | learned_weights | 9 | paired | +0.09248 | +0.31026 |
| 8 | stacking | 9 | paired | +0.08590 | +0.33514 |
| 8 | threshold | 9 | paired | +0.12101 | +0.21252 |
| 8 | top_k | 9 | paired | +0.12650 | +0.22701 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11033 | +0.17379 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07860 | -0.06081 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11033 | +0.17379 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11033 | +0.17379 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11033 | +0.17379 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10850 | +0.16896 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04894 | +0.31981 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.13573 | +0.23586 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04416 | +0.14082 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00330 | +0.03174 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09916 | +0.17317 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11033 | +0.17379 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09916 | +0.17317 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.7208 | 1.1217 | – | – | – |
| 2 | – | – | 1.8678 | – | backward_elimination 0.6708, best_party 0.4856, cost_aware 0.6284, diversity_selection 0.5460, dynamic_selection 1.2461, equal_weights 1.1845, exhaustive_selection 0.5666, forward_selection 0.5859, learned_weights 1.1887, stacking 1.1866, threshold 0.3307, top_k 0.6153 | 97034240 | – |
| 3 | – | – | 0.0428 | 0.3514 | – | 14901248 | – |
| 4 | – | – | 4.3959 | 1.1675 | – | – | – |
| 5 | – | – | 2.1141 | – | backward_elimination 0.2993, best_party 0.2430, cost_aware 0.3209, diversity_selection 0.2946, dynamic_selection 1.2598, equal_weights 1.2082, exhaustive_selection 0.2704, forward_selection 0.2945, learned_weights 1.2223, stacking 1.5553, threshold 0.2588, top_k 0.3263 | 98926592 | – |
| 6 | – | – | 0.0621 | 0.2968 | – | 12496896 | – |
| 7 | – | – | 0.0352 | 0.2883 | – | 11722752 | – |
| 8 | – | – | 2.1222 | – | backward_elimination 0.4653, best_party 0.3708, cost_aware 0.3235, diversity_selection 0.4184, dynamic_selection 1.3540, equal_weights 1.2262, exhaustive_selection 0.3516, forward_selection 0.4408, learned_weights 1.2921, stacking 1.2122, threshold 0.3550, top_k 0.3856 | 97808384 | – |
| 9 | – | – | 3.8035 | 0.9721 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

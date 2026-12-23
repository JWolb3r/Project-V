# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74641 | 0.99863 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74641 | 0.99863 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74641 | 0.99863 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74641 | 0.99863 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74641 | 0.99863 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49961 | 0.99846 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57423 | 0.99219 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74641 | 0.99863 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74641 | 0.99863 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74481 | 0.99861 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.76025 | 0.99900 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74641 | 0.99863 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74641 | 0.99863 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72558 | 0.99758 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70687 | 0.99703 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72558 | 0.99758 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72558 | 0.99758 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49965 | 0.99860 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57722 | 0.99289 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72558 | 0.99758 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72558 | 0.99758 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71949 | 0.99737 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77598 | 0.99917 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70687 | 0.99703 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72558 | 0.99758 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62830 | 0.99419 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62584 | 0.99384 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62584 | 0.99384 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62830 | 0.99419 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50564 | 0.99726 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.53603 | 0.99150 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62830 | 0.99419 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62830 | 0.99419 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62496 | 0.99480 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84730 | 0.99937 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62830 | 0.99419 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62830 | 0.99419 |
| 5 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 6 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 7 | credit-card-fraud | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49822 | 0.97760 |
| 8 | credit-card-fraud | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70687 | 0.99703 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.20593 | +0.01954 |
| 2 | backward_elimination | 5 | paired | +0.20593 | +0.01954 |
| 2 | best_party | 5 | paired | +0.20593 | +0.01954 |
| 2 | cost_aware | 5 | paired | +0.20593 | +0.01954 |
| 2 | diversity_selection | 5 | paired | +0.20593 | +0.01954 |
| 2 | dynamic_selection | 5 | paired | -0.04087 | +0.01936 |
| 2 | equal_weights | 5 | paired | +0.03375 | +0.01310 |
| 2 | exhaustive_selection | 5 | paired | +0.20593 | +0.01954 |
| 2 | forward_selection | 5 | paired | +0.20593 | +0.01954 |
| 2 | learned_weights | 5 | paired | +0.20434 | +0.01952 |
| 2 | stacking | 5 | paired | +0.21978 | +0.01991 |
| 2 | threshold | 5 | paired | +0.20593 | +0.01954 |
| 2 | top_k | 5 | paired | +0.20593 | +0.01954 |
| 3 | backward_elimination | 6 | paired | +0.18510 | +0.01849 |
| 3 | best_party | 6 | paired | +0.16639 | +0.01794 |
| 3 | cost_aware | 6 | paired | +0.18510 | +0.01849 |
| 3 | diversity_selection | 6 | paired | +0.18510 | +0.01849 |
| 3 | dynamic_selection | 6 | paired | -0.04083 | +0.01950 |
| 3 | equal_weights | 6 | paired | +0.03674 | +0.01380 |
| 3 | exhaustive_selection | 6 | paired | +0.18510 | +0.01849 |
| 3 | forward_selection | 6 | paired | +0.18510 | +0.01849 |
| 3 | learned_weights | 6 | paired | +0.17901 | +0.01828 |
| 3 | stacking | 6 | paired | +0.23551 | +0.02008 |
| 3 | threshold | 6 | paired | +0.16639 | +0.01794 |
| 3 | top_k | 6 | paired | +0.18510 | +0.01849 |
| 4 | backward_elimination | 9 | paired | +0.08782 | +0.01510 |
| 4 | best_party | 9 | paired | +0.08536 | +0.01475 |
| 4 | cost_aware | 9 | paired | +0.08536 | +0.01475 |
| 4 | diversity_selection | 9 | paired | +0.08782 | +0.01510 |
| 4 | dynamic_selection | 9 | paired | -0.03484 | +0.01817 |
| 4 | equal_weights | 9 | paired | -0.00444 | +0.01241 |
| 4 | exhaustive_selection | 9 | paired | +0.08782 | +0.01510 |
| 4 | forward_selection | 9 | paired | +0.08782 | +0.01510 |
| 4 | learned_weights | 9 | paired | +0.08448 | +0.01571 |
| 4 | stacking | 9 | paired | +0.30682 | +0.02028 |
| 4 | threshold | 9 | paired | +0.08782 | +0.01510 |
| 4 | top_k | 9 | paired | +0.08782 | +0.01510 |
| 7 | – | 9 | paired | -0.04225 | -0.00149 |
| 8 | – | 6 | paired | +0.16639 | +0.01794 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15962 | +0.01771 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15338 | +0.01753 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15256 | +0.01741 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15962 | +0.01771 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15962 | +0.01771 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.25403 | +0.02009 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15594 | +0.01784 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02201 | +0.01310 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15880 | +0.01759 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03884 | +0.01901 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15962 | +0.01771 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15962 | +0.01771 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11002 | +0.01200 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0489 | 0.2472 | – | 7938048 | – |
| 2 | – | – | 1.6120 | – | backward_elimination 0.1295, best_party 0.0947, cost_aware 0.0803, diversity_selection 0.0778, dynamic_selection 0.4376, equal_weights 0.3743, exhaustive_selection 0.0921, forward_selection 0.0856, learned_weights 0.4719, stacking 0.4589, threshold 0.0904, top_k 0.0903 | 9961472 | – |
| 3 | – | – | 1.4120 | – | backward_elimination 0.2099, best_party 0.1196, cost_aware 0.2210, diversity_selection 0.2055, dynamic_selection 0.4576, equal_weights 0.4599, exhaustive_selection 0.1482, forward_selection 0.2049, learned_weights 0.4690, stacking 0.4162, threshold 0.0828, top_k 0.1549 | 10719232 | – |
| 4 | – | – | 1.9214 | – | backward_elimination 0.2220, best_party 0.0879, cost_aware 0.0865, diversity_selection 0.3202, dynamic_selection 0.4379, equal_weights 0.4515, exhaustive_selection 0.1940, forward_selection 0.2187, learned_weights 0.4355, stacking 0.3986, threshold 0.2177, top_k 0.2085 | 10907648 | – |
| 5 | – | – | 0.8249 | 0.2908 | – | – | – |
| 6 | – | – | 0.7658 | 0.3160 | – | – | – |
| 7 | – | – | 0.0779 | 0.2050 | – | 8536064 | – |
| 8 | – | – | 0.0457 | 0.2473 | – | 10330112 | – |
| 9 | – | – | 0.8491 | 0.3859 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

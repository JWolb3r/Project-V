# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35872 | 0.57047 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35872 | 0.57047 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35872 | 0.57047 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35872 | 0.57047 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26194 | 0.54983 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27495 | 0.55490 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35872 | 0.57047 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35872 | 0.57047 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32729 | 0.56963 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38860 | 0.58904 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35872 | 0.57047 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35872 | 0.57047 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24605 | 0.54081 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35740 | 0.56868 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35740 | 0.56868 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35740 | 0.56868 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35740 | 0.56868 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26406 | 0.55195 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27755 | 0.55688 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35740 | 0.56868 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35740 | 0.56868 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33391 | 0.57184 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38215 | 0.58625 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35740 | 0.56868 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35740 | 0.56868 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23796 | 0.54313 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35740 | 0.56868 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35784 | 0.56929 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35784 | 0.56929 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35784 | 0.56929 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35784 | 0.56929 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26256 | 0.54839 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26978 | 0.55206 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35784 | 0.56929 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35784 | 0.56929 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32975 | 0.56934 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38385 | 0.58612 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35784 | 0.56929 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35784 | 0.56929 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.06241 | +0.00862 |
| 1 | best_party | 2 | paired | +0.06241 | +0.00862 |
| 1 | cost_aware | 2 | paired | +0.06241 | +0.00862 |
| 1 | diversity_selection | 2 | paired | +0.06241 | +0.00862 |
| 1 | dynamic_selection | 2 | paired | -0.03437 | -0.01202 |
| 1 | equal_weights | 2 | paired | -0.02136 | -0.00695 |
| 1 | exhaustive_selection | 2 | paired | +0.06241 | +0.00862 |
| 1 | forward_selection | 2 | paired | +0.06241 | +0.00862 |
| 1 | learned_weights | 2 | paired | +0.03098 | +0.00778 |
| 1 | stacking | 2 | paired | +0.09230 | +0.02719 |
| 1 | threshold | 2 | paired | +0.06241 | +0.00862 |
| 1 | top_k | 2 | paired | +0.06241 | +0.00862 |
| 3 | – | 9 | paired | -0.06035 | -0.02373 |
| 4 | backward_elimination | 6 | paired | +0.04496 | -0.00128 |
| 4 | best_party | 6 | paired | +0.04496 | -0.00128 |
| 4 | cost_aware | 6 | paired | +0.04496 | -0.00128 |
| 4 | diversity_selection | 6 | paired | +0.04496 | -0.00128 |
| 4 | dynamic_selection | 6 | paired | -0.04838 | -0.01801 |
| 4 | equal_weights | 6 | paired | -0.03489 | -0.01308 |
| 4 | exhaustive_selection | 6 | paired | +0.04496 | -0.00128 |
| 4 | forward_selection | 6 | paired | +0.04496 | -0.00128 |
| 4 | learned_weights | 6 | paired | +0.02147 | +0.00188 |
| 4 | stacking | 6 | paired | +0.06971 | +0.01629 |
| 4 | threshold | 6 | paired | +0.04496 | -0.00128 |
| 4 | top_k | 6 | paired | +0.04496 | -0.00128 |
| 5 | – | 2 | paired | -0.05835 | -0.01872 |
| 7 | – | 6 | paired | +0.04496 | -0.00128 |
| 8 | backward_elimination | 9 | paired | +0.05143 | +0.00475 |
| 8 | best_party | 9 | paired | +0.05143 | +0.00475 |
| 8 | cost_aware | 9 | paired | +0.05143 | +0.00475 |
| 8 | diversity_selection | 9 | paired | +0.05143 | +0.00475 |
| 8 | dynamic_selection | 9 | paired | -0.04384 | -0.01615 |
| 8 | equal_weights | 9 | paired | -0.03662 | -0.01248 |
| 8 | exhaustive_selection | 9 | paired | +0.05143 | +0.00475 |
| 8 | forward_selection | 9 | paired | +0.05143 | +0.00475 |
| 8 | learned_weights | 9 | paired | +0.02335 | +0.00480 |
| 8 | stacking | 9 | paired | +0.07745 | +0.02158 |
| 8 | threshold | 9 | paired | +0.05143 | +0.00475 |
| 8 | top_k | 9 | paired | +0.05143 | +0.00475 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02526 | +0.00482 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05293 | +0.00403 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05293 | +0.00403 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05293 | +0.00403 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02458 | -0.01458 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07982 | +0.02169 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05293 | +0.00403 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05293 | +0.00403 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03096 | -0.01083 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05293 | +0.00403 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05293 | +0.00403 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05293 | +0.00403 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04220 | -0.01539 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.9529 | – | backward_elimination 0.1512, best_party 0.1505, cost_aware 0.1755, diversity_selection 0.1705, dynamic_selection 0.6704, equal_weights 0.6381, exhaustive_selection 0.1566, forward_selection 0.1538, learned_weights 0.6472, stacking 0.6679, threshold 0.1611, top_k 0.1628 | – | – |
| 2 | – | – | 7.7770 | 0.4644 | – | – | – |
| 3 | – | – | 0.0551 | 0.2525 | – | – | – |
| 4 | – | – | 10.0951 | – | backward_elimination 0.1941, best_party 0.1931, cost_aware 0.1940, diversity_selection 0.1944, dynamic_selection 0.7003, equal_weights 0.6842, exhaustive_selection 0.1973, forward_selection 0.2004, learned_weights 0.7221, stacking 0.7178, threshold 0.1905, top_k 0.1909 | – | – |
| 5 | – | – | 0.0415 | 0.2577 | – | – | – |
| 6 | – | – | 8.3493 | 0.4302 | – | – | – |
| 7 | – | – | 0.0336 | 0.1913 | – | – | – |
| 8 | – | – | 10.5306 | – | backward_elimination 0.1916, best_party 0.1865, cost_aware 0.1946, diversity_selection 0.1842, dynamic_selection 0.6412, equal_weights 0.6330, exhaustive_selection 0.1712, forward_selection 0.1697, learned_weights 0.5979, stacking 0.6068, threshold 0.1735, top_k 0.1739 | – | – |
| 9 | – | – | 9.3764 | 0.4759 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78781 | 0.97106 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.77592 | 0.97088 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78923 | 0.97219 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78923 | 0.97219 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79086 | 0.97681 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78781 | 0.97106 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78923 | 0.97219 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78923 | 0.97219 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78583 | 0.97194 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78781 | 0.97106 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78923 | 0.97219 |
| 2 | scania-aps-failure | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.76623 | 0.96625 |
| 3 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79018 | 0.97288 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78544 | 0.97169 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78544 | 0.97169 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79018 | 0.97288 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79707 | 0.97700 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78795 | 0.97150 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79018 | 0.97288 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79018 | 0.97288 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78959 | 0.97275 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49407 | 0.97656 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78795 | 0.97150 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78797 | 0.97175 |
| 5 | scania-aps-failure | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.73528 | 0.95519 |
| 6 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78034 | 0.97037 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.77187 | 0.96775 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.77187 | 0.96775 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78034 | 0.97037 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79866 | 0.97637 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.77897 | 0.96962 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78034 | 0.97037 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78034 | 0.97037 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78137 | 0.97044 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49407 | 0.97656 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.77897 | 0.96962 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78034 | 0.97037 |
| 8 | scania-aps-failure | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78544 | 0.97169 |
| 9 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.02529 | +0.00694 |
| 1 | best_party | 3 | paired | +0.01340 | +0.00675 |
| 1 | cost_aware | 3 | paired | +0.02671 | +0.00806 |
| 1 | diversity_selection | 3 | paired | +0.02671 | +0.00806 |
| 1 | dynamic_selection | 3 | paired | +0.02833 | +0.01269 |
| 1 | equal_weights | 3 | paired | +0.02529 | +0.00694 |
| 1 | exhaustive_selection | 3 | paired | +0.02671 | +0.00806 |
| 1 | forward_selection | 3 | paired | +0.02671 | +0.00806 |
| 1 | learned_weights | 3 | paired | +0.02330 | +0.00781 |
| 1 | stacking | 3 | paired | -0.26845 | +0.01244 |
| 1 | threshold | 3 | paired | +0.02529 | +0.00694 |
| 1 | top_k | 3 | paired | +0.02671 | +0.00806 |
| 2 | – | 3 | paired | +0.00371 | +0.00213 |
| 4 | backward_elimination | 6 | paired | +0.02281 | +0.00738 |
| 4 | best_party | 6 | paired | +0.01808 | +0.00619 |
| 4 | cost_aware | 6 | paired | +0.01808 | +0.00619 |
| 4 | diversity_selection | 6 | paired | +0.02281 | +0.00738 |
| 4 | dynamic_selection | 6 | paired | +0.02971 | +0.01150 |
| 4 | equal_weights | 6 | paired | +0.02058 | +0.00600 |
| 4 | exhaustive_selection | 6 | paired | +0.02281 | +0.00738 |
| 4 | forward_selection | 6 | paired | +0.02281 | +0.00738 |
| 4 | learned_weights | 6 | paired | +0.02223 | +0.00725 |
| 4 | stacking | 6 | paired | -0.27330 | +0.01106 |
| 4 | threshold | 6 | paired | +0.02058 | +0.00600 |
| 4 | top_k | 6 | paired | +0.02061 | +0.00625 |
| 5 | – | 9 | paired | -0.02632 | -0.00869 |
| 7 | backward_elimination | 9 | paired | +0.01874 | +0.00650 |
| 7 | best_party | 9 | paired | +0.01027 | +0.00387 |
| 7 | cost_aware | 9 | paired | +0.01027 | +0.00387 |
| 7 | diversity_selection | 9 | paired | +0.01874 | +0.00650 |
| 7 | dynamic_selection | 9 | paired | +0.03707 | +0.01250 |
| 7 | equal_weights | 9 | paired | +0.01737 | +0.00575 |
| 7 | exhaustive_selection | 9 | paired | +0.01874 | +0.00650 |
| 7 | forward_selection | 9 | paired | +0.01874 | +0.00650 |
| 7 | learned_weights | 9 | paired | +0.01977 | +0.00656 |
| 7 | stacking | 9 | paired | -0.26753 | +0.01269 |
| 7 | threshold | 9 | paired | +0.01737 | +0.00575 |
| 7 | top_k | 9 | paired | +0.01874 | +0.00650 |
| 8 | – | 6 | paired | +0.01808 | +0.00619 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02202 | +0.00694 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02276 | +0.00731 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.03170 | +0.01223 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00151 | -0.00013 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02108 | +0.00623 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02276 | +0.00731 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02228 | +0.00694 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02108 | +0.00623 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02177 | +0.00721 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01835 | +0.00604 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01392 | +0.00560 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02276 | +0.00731 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2101 | – | backward_elimination 0.4224, best_party 0.1253, cost_aware 0.2529, diversity_selection 0.1889, dynamic_selection 0.4425, equal_weights 0.3883, exhaustive_selection 0.2311, forward_selection 0.1673, learned_weights 0.4513, stacking 0.4748, threshold 0.3600, top_k 0.1654 | 24780800 | – |
| 2 | – | – | 0.0699 | 0.1574 | – | 5398528 | – |
| 3 | – | – | 2.0445 | 0.4158 | – | – | – |
| 4 | – | – | 1.1400 | – | backward_elimination 0.3572, best_party 0.0920, cost_aware 0.0890, diversity_selection 0.1946, dynamic_selection 0.3067, equal_weights 0.2939, exhaustive_selection 0.2198, forward_selection 0.2374, learned_weights 0.3682, stacking 0.3459, threshold 0.3980, top_k 0.2763 | 25006080 | – |
| 5 | – | – | 0.0435 | 0.1431 | – | 5320704 | – |
| 6 | – | – | 2.1571 | 0.3235 | – | – | – |
| 7 | – | – | 1.2392 | – | backward_elimination 0.2035, best_party 0.0594, cost_aware 0.0598, diversity_selection 0.1793, dynamic_selection 0.3127, equal_weights 0.3607, exhaustive_selection 0.2349, forward_selection 0.2064, learned_weights 0.3511, stacking 0.3451, threshold 0.4044, top_k 0.2191 | 23023616 | – |
| 8 | – | – | 0.0485 | 0.0975 | – | 4358144 | – |
| 9 | – | – | 1.8824 | 0.4554 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

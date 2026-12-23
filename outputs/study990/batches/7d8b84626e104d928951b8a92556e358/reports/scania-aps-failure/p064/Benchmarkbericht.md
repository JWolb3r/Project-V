# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88946 | 0.99119 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88946 | 0.99119 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88946 | 0.99119 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88946 | 0.99119 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83790 | 0.98850 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86101 | 0.98969 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88946 | 0.99119 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88946 | 0.99119 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88652 | 0.99106 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89977 | 0.99194 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86101 | 0.98969 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88946 | 0.99119 |
| 3 | scania-aps-failure | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.82258 | 0.98756 |
| 4 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89448 | 0.99156 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89448 | 0.99156 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89448 | 0.99156 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89448 | 0.99156 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.82194 | 0.98762 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84242 | 0.98869 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89448 | 0.99156 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89448 | 0.99156 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88555 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90191 | 0.99206 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84242 | 0.98869 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89448 | 0.99156 |
| 6 | scania-aps-failure | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88879 | 0.99119 |
| 7 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88873 | 0.99125 |
| 8 | scania-aps-failure | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.80802 | 0.98675 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88879 | 0.99119 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88879 | 0.99119 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88879 | 0.99119 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88879 | 0.99119 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83960 | 0.98856 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85887 | 0.98956 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88879 | 0.99119 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88879 | 0.99119 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88783 | 0.99113 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88755 | 0.99106 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85887 | 0.98956 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88879 | 0.99119 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | +0.00072 | -0.00006 |
| 2 | best_party | 7 | paired | +0.00072 | -0.00006 |
| 2 | cost_aware | 7 | paired | +0.00072 | -0.00006 |
| 2 | diversity_selection | 7 | paired | +0.00072 | -0.00006 |
| 2 | dynamic_selection | 7 | paired | -0.05083 | -0.00275 |
| 2 | equal_weights | 7 | paired | -0.02772 | -0.00156 |
| 2 | exhaustive_selection | 7 | paired | +0.00072 | -0.00006 |
| 2 | forward_selection | 7 | paired | +0.00072 | -0.00006 |
| 2 | learned_weights | 7 | paired | -0.00221 | -0.00019 |
| 2 | stacking | 7 | paired | +0.01104 | +0.00069 |
| 2 | threshold | 7 | paired | -0.02772 | -0.00156 |
| 2 | top_k | 7 | paired | +0.00072 | -0.00006 |
| 3 | – | 7 | paired | -0.06616 | -0.00369 |
| 5 | backward_elimination | 4 | paired | +0.00823 | +0.00056 |
| 5 | best_party | 4 | paired | +0.00823 | +0.00056 |
| 5 | cost_aware | 4 | paired | +0.00823 | +0.00056 |
| 5 | diversity_selection | 4 | paired | +0.00823 | +0.00056 |
| 5 | dynamic_selection | 4 | paired | -0.06431 | -0.00338 |
| 5 | equal_weights | 4 | paired | -0.04383 | -0.00231 |
| 5 | exhaustive_selection | 4 | paired | +0.00823 | +0.00056 |
| 5 | forward_selection | 4 | paired | +0.00823 | +0.00056 |
| 5 | learned_weights | 4 | paired | -0.00069 | +0.00000 |
| 5 | stacking | 4 | paired | +0.01566 | +0.00106 |
| 5 | threshold | 4 | paired | -0.04383 | -0.00231 |
| 5 | top_k | 4 | paired | +0.00823 | +0.00056 |
| 6 | – | 1 | paired | -0.00062 | -0.00006 |
| 8 | – | 4 | paired | -0.07823 | -0.00425 |
| 9 | backward_elimination | 1 | paired | -0.00062 | -0.00006 |
| 9 | best_party | 1 | paired | -0.00062 | -0.00006 |
| 9 | cost_aware | 1 | paired | -0.00062 | -0.00006 |
| 9 | diversity_selection | 1 | paired | -0.00062 | -0.00006 |
| 9 | dynamic_selection | 1 | paired | -0.04981 | -0.00269 |
| 9 | equal_weights | 1 | paired | -0.03054 | -0.00169 |
| 9 | exhaustive_selection | 1 | paired | -0.00062 | -0.00006 |
| 9 | forward_selection | 1 | paired | -0.00062 | -0.00006 |
| 9 | learned_weights | 1 | paired | -0.00158 | -0.00012 |
| 9 | stacking | 1 | paired | -0.00186 | -0.00019 |
| 9 | threshold | 1 | paired | -0.03054 | -0.00169 |
| 9 | top_k | 1 | paired | -0.00062 | -0.00006 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00278 | +0.00015 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03403 | -0.00185 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00278 | +0.00015 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00278 | +0.00015 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00278 | +0.00015 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00278 | +0.00015 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00278 | +0.00015 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00278 | +0.00015 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00828 | +0.00052 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05498 | -0.00294 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00150 | -0.00010 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03403 | -0.00185 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04834 | -0.00267 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 38.1331 | 0.3428 | – | – | – |
| 2 | – | – | 51.9148 | – | backward_elimination 0.1758, best_party 0.1724, cost_aware 0.1656, diversity_selection 0.1797, dynamic_selection 0.3561, equal_weights 0.3369, exhaustive_selection 0.2340, forward_selection 0.1553, learned_weights 0.3282, stacking 0.3478, threshold 0.3181, top_k 0.1583 | 24797184 | – |
| 3 | – | – | 0.0768 | 0.1871 | – | 4272128 | – |
| 4 | – | – | 37.5927 | 0.3261 | – | – | – |
| 5 | – | – | 50.0571 | – | backward_elimination 0.2531, best_party 0.1859, cost_aware 0.2276, diversity_selection 0.1672, dynamic_selection 0.3617, equal_weights 0.3772, exhaustive_selection 0.2638, forward_selection 0.1693, learned_weights 0.3867, stacking 0.3616, threshold 0.3254, top_k 0.1738 | 23396352 | – |
| 6 | – | – | 0.0778 | 0.1964 | – | 4542464 | – |
| 7 | – | – | 43.9154 | 0.3366 | – | – | – |
| 8 | – | – | 0.1124 | 0.2346 | – | 5816320 | – |
| 9 | – | – | 51.7593 | – | backward_elimination 0.1692, best_party 0.2156, cost_aware 0.1688, diversity_selection 0.1756, dynamic_selection 0.3453, equal_weights 0.3955, exhaustive_selection 0.1952, forward_selection 0.1729, learned_weights 0.3904, stacking 0.3867, threshold 0.3033, top_k 0.1619 | 25214976 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

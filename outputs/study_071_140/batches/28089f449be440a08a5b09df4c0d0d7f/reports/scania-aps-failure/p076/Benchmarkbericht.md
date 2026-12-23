# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87931 | 0.99062 |
| 4 | scania-aps-failure | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88352 | 0.99094 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87426 | 0.99019 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87426 | 0.99019 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87426 | 0.99019 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87426 | 0.99019 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87907 | 0.99056 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88042 | 0.99062 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87426 | 0.99019 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87426 | 0.99019 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88042 | 0.99062 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89200 | 0.99131 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88042 | 0.99062 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87426 | 0.99019 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87510 | 0.99031 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88352 | 0.99094 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88352 | 0.99094 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87510 | 0.99031 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87067 | 0.99006 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87671 | 0.99044 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87510 | 0.99031 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87510 | 0.99031 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88253 | 0.99087 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90458 | 0.99219 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87671 | 0.99044 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87510 | 0.99031 |
| 7 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88212 | 0.99069 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88212 | 0.99069 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88212 | 0.99069 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88212 | 0.99069 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87578 | 0.99050 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88352 | 0.99094 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88212 | 0.99069 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88212 | 0.99069 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88352 | 0.99094 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89012 | 0.99119 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88352 | 0.99094 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88212 | 0.99069 |
| 9 | scania-aps-failure | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86658 | 0.98981 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 7 | paired | -0.01010 | -0.00062 |
| 4 | – | 2 | paired | -0.00618 | -0.00038 |
| 5 | backward_elimination | 7 | paired | -0.01515 | -0.00106 |
| 5 | best_party | 7 | paired | -0.01515 | -0.00106 |
| 5 | cost_aware | 7 | paired | -0.01515 | -0.00106 |
| 5 | diversity_selection | 7 | paired | -0.01515 | -0.00106 |
| 5 | dynamic_selection | 7 | paired | -0.01034 | -0.00069 |
| 5 | equal_weights | 7 | paired | -0.00899 | -0.00062 |
| 5 | exhaustive_selection | 7 | paired | -0.01515 | -0.00106 |
| 5 | forward_selection | 7 | paired | -0.01515 | -0.00106 |
| 5 | learned_weights | 7 | paired | -0.00899 | -0.00062 |
| 5 | stacking | 7 | paired | +0.00259 | +0.00006 |
| 5 | threshold | 7 | paired | -0.00899 | -0.00062 |
| 5 | top_k | 7 | paired | -0.01515 | -0.00106 |
| 6 | backward_elimination | 2 | paired | -0.01460 | -0.00100 |
| 6 | best_party | 2 | paired | -0.00618 | -0.00038 |
| 6 | cost_aware | 2 | paired | -0.00618 | -0.00038 |
| 6 | diversity_selection | 2 | paired | -0.01460 | -0.00100 |
| 6 | dynamic_selection | 2 | paired | -0.01902 | -0.00125 |
| 6 | equal_weights | 2 | paired | -0.01299 | -0.00088 |
| 6 | exhaustive_selection | 2 | paired | -0.01460 | -0.00100 |
| 6 | forward_selection | 2 | paired | -0.01460 | -0.00100 |
| 6 | learned_weights | 2 | paired | -0.00717 | -0.00044 |
| 6 | stacking | 2 | paired | +0.01489 | +0.00087 |
| 6 | threshold | 2 | paired | -0.01299 | -0.00088 |
| 6 | top_k | 2 | paired | -0.01460 | -0.00100 |
| 8 | backward_elimination | 1 | paired | -0.00413 | -0.00031 |
| 8 | best_party | 1 | paired | -0.00413 | -0.00031 |
| 8 | cost_aware | 1 | paired | -0.00413 | -0.00031 |
| 8 | diversity_selection | 1 | paired | -0.00413 | -0.00031 |
| 8 | dynamic_selection | 1 | paired | -0.01047 | -0.00050 |
| 8 | equal_weights | 1 | paired | -0.00273 | -0.00006 |
| 8 | exhaustive_selection | 1 | paired | -0.00413 | -0.00031 |
| 8 | forward_selection | 1 | paired | -0.00413 | -0.00031 |
| 8 | learned_weights | 1 | paired | -0.00273 | -0.00006 |
| 8 | stacking | 1 | paired | +0.00387 | +0.00019 |
| 8 | threshold | 1 | paired | -0.00273 | -0.00006 |
| 8 | top_k | 1 | paired | -0.00413 | -0.00031 |
| 9 | – | 1 | paired | -0.01966 | -0.00119 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00848 | -0.00058 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01129 | -0.00079 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01198 | -0.00073 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00824 | -0.00052 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01129 | -0.00079 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00824 | -0.00052 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01129 | -0.00079 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00848 | -0.00058 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00711 | +0.00038 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00630 | -0.00038 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01328 | -0.00081 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01129 | -0.00079 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01129 | -0.00079 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.8875 | 0.0790 | – | – | – |
| 2 | – | – | 19.6799 | 0.0774 | – | – | – |
| 3 | – | – | 0.0191 | 0.0572 | – | – | – |
| 4 | – | – | 0.0178 | 0.0543 | – | – | – |
| 5 | – | – | 35.0917 | – | backward_elimination 0.0557, best_party 0.0542, cost_aware 0.0538, diversity_selection 0.0492, dynamic_selection 0.2055, equal_weights 0.1475, exhaustive_selection 0.0722, forward_selection 0.0566, learned_weights 0.1579, stacking 0.1448, threshold 0.1721, top_k 0.0748 | – | – |
| 6 | – | – | 31.7279 | – | backward_elimination 0.1098, best_party 0.0525, cost_aware 0.0506, diversity_selection 0.1001, dynamic_selection 0.1523, equal_weights 0.1516, exhaustive_selection 0.1153, forward_selection 0.1334, learned_weights 0.1646, stacking 0.1612, threshold 0.1573, top_k 0.1033 | – | – |
| 7 | – | – | 19.9025 | 0.0764 | – | – | – |
| 8 | – | – | 31.4108 | – | backward_elimination 0.0550, best_party 0.0529, cost_aware 0.0527, diversity_selection 0.0711, dynamic_selection 0.1662, equal_weights 0.1477, exhaustive_selection 0.0580, forward_selection 0.0491, learned_weights 0.1436, stacking 0.1423, threshold 0.1381, top_k 0.0444 | – | – |
| 9 | – | – | 0.0204 | 0.0544 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

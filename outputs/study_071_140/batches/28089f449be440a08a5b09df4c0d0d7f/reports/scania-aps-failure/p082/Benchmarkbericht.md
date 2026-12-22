# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87273 | 0.99031 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86483 | 0.98950 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86483 | 0.98950 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86483 | 0.98950 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86190 | 0.98969 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87088 | 0.99013 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87273 | 0.99031 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86483 | 0.98950 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87313 | 0.99031 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89788 | 0.99169 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87088 | 0.99013 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86483 | 0.98950 |
| 4 | scania-aps-failure | random_forest | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85447 | 0.98906 |
| 5 | scania-aps-failure | random_forest | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85599 | 0.98913 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88378 | 0.99100 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86904 | 0.98994 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88378 | 0.99100 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88378 | 0.99100 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86279 | 0.98969 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86780 | 0.98994 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88378 | 0.99100 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88378 | 0.99100 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88279 | 0.99094 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90033 | 0.99187 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86780 | 0.98994 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88378 | 0.99100 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86574 | 0.98981 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86579 | 0.98969 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86579 | 0.98969 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87555 | 0.99044 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85271 | 0.98913 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86409 | 0.98969 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87555 | 0.99044 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87555 | 0.99044 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87006 | 0.99013 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89941 | 0.99181 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86409 | 0.98969 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87555 | 0.99044 |
| 8 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 9 | scania-aps-failure | random_forest | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84646 | 0.98831 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 1 | paired | -0.01352 | -0.00069 |
| 3 | best_party | 1 | paired | -0.02142 | -0.00150 |
| 3 | cost_aware | 1 | paired | -0.02142 | -0.00150 |
| 3 | diversity_selection | 1 | paired | -0.02142 | -0.00150 |
| 3 | dynamic_selection | 1 | paired | -0.02434 | -0.00131 |
| 3 | equal_weights | 1 | paired | -0.01537 | -0.00087 |
| 3 | exhaustive_selection | 1 | paired | -0.01352 | -0.00069 |
| 3 | forward_selection | 1 | paired | -0.02142 | -0.00150 |
| 3 | learned_weights | 1 | paired | -0.01312 | -0.00069 |
| 3 | stacking | 1 | paired | +0.01163 | +0.00069 |
| 3 | threshold | 1 | paired | -0.01537 | -0.00087 |
| 3 | top_k | 1 | paired | -0.02142 | -0.00150 |
| 4 | – | 1 | paired | -0.03178 | -0.00194 |
| 5 | – | 8 | paired | -0.03341 | -0.00212 |
| 6 | backward_elimination | 8 | paired | -0.00563 | -0.00025 |
| 6 | best_party | 8 | paired | -0.02036 | -0.00131 |
| 6 | cost_aware | 8 | paired | -0.00563 | -0.00025 |
| 6 | diversity_selection | 8 | paired | -0.00563 | -0.00025 |
| 6 | dynamic_selection | 8 | paired | -0.02662 | -0.00156 |
| 6 | equal_weights | 8 | paired | -0.02160 | -0.00131 |
| 6 | exhaustive_selection | 8 | paired | -0.00563 | -0.00025 |
| 6 | forward_selection | 8 | paired | -0.00563 | -0.00025 |
| 6 | learned_weights | 8 | paired | -0.00662 | -0.00031 |
| 6 | stacking | 8 | paired | +0.01092 | +0.00062 |
| 6 | threshold | 8 | paired | -0.02160 | -0.00131 |
| 6 | top_k | 8 | paired | -0.00563 | -0.00025 |
| 7 | backward_elimination | 2 | paired | -0.02396 | -0.00150 |
| 7 | best_party | 2 | paired | -0.02391 | -0.00162 |
| 7 | cost_aware | 2 | paired | -0.02391 | -0.00162 |
| 7 | diversity_selection | 2 | paired | -0.01414 | -0.00088 |
| 7 | dynamic_selection | 2 | paired | -0.03699 | -0.00219 |
| 7 | equal_weights | 2 | paired | -0.02560 | -0.00162 |
| 7 | exhaustive_selection | 2 | paired | -0.01414 | -0.00088 |
| 7 | forward_selection | 2 | paired | -0.01414 | -0.00088 |
| 7 | learned_weights | 2 | paired | -0.01963 | -0.00119 |
| 7 | stacking | 2 | paired | +0.00972 | +0.00050 |
| 7 | threshold | 2 | paired | -0.02560 | -0.00162 |
| 7 | top_k | 2 | paired | -0.01414 | -0.00088 |
| 9 | – | 2 | paired | -0.04324 | -0.00300 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01312 | -0.00073 |
| random_forest | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03614 | -0.00235 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01110 | -0.00060 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01373 | -0.00087 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02086 | -0.00127 |
| random_forest | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02190 | -0.00148 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02932 | -0.00169 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01437 | -0.00081 |
| random_forest | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02086 | -0.00127 |
| random_forest | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01698 | -0.00112 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01373 | -0.00087 |
| random_forest | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01373 | -0.00087 |
| random_forest | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01076 | +0.00060 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.7319 | 0.0785 | – | – | – |
| 2 | – | – | 21.9877 | 0.0782 | – | – | – |
| 3 | – | – | 39.6203 | – | backward_elimination 0.1026, best_party 0.0454, cost_aware 0.0447, diversity_selection 0.0457, dynamic_selection 0.2243, equal_weights 0.2216, exhaustive_selection 0.0875, forward_selection 0.0450, learned_weights 0.2228, stacking 0.2433, threshold 0.2185, top_k 0.0456 | – | – |
| 4 | – | – | 0.0194 | 0.0553 | – | – | – |
| 5 | – | – | 0.0419 | 0.0986 | – | – | – |
| 6 | – | – | 42.5659 | – | backward_elimination 0.0901, best_party 0.0447, cost_aware 0.0897, diversity_selection 0.0909, dynamic_selection 0.2160, equal_weights 0.2117, exhaustive_selection 0.0883, forward_selection 0.0901, learned_weights 0.2225, stacking 0.2469, threshold 0.2212, top_k 0.0912 | – | – |
| 7 | – | – | 42.8334 | – | backward_elimination 0.1739, best_party 0.0476, cost_aware 0.0476, diversity_selection 0.1333, dynamic_selection 0.2643, equal_weights 0.2570, exhaustive_selection 0.1842, forward_selection 0.1632, learned_weights 0.2494, stacking 0.3028, threshold 0.3547, top_k 0.2420 | – | – |
| 8 | – | – | 21.8930 | 0.0880 | – | – | – |
| 9 | – | – | 0.0209 | 0.0618 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

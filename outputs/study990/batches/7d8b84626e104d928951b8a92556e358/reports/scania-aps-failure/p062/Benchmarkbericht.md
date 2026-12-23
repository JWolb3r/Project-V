# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 2 | scania-aps-failure | random_forest | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88202 | 0.99075 |
| 3 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88253 | 0.99087 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88253 | 0.99087 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88253 | 0.99087 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88253 | 0.99087 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87415 | 0.99038 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88714 | 0.99113 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88253 | 0.99087 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88253 | 0.99087 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88714 | 0.99113 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89294 | 0.99138 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88714 | 0.99113 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88253 | 0.99087 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88659 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88659 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88659 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88659 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87415 | 0.99038 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88325 | 0.99087 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88659 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88659 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88299 | 0.99081 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90003 | 0.99187 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88325 | 0.99087 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88659 | 0.99100 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99062 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99062 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99062 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99062 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87454 | 0.99038 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88227 | 0.99081 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99062 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99062 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88005 | 0.99062 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89200 | 0.99131 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88227 | 0.99081 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99062 |
| 7 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88873 | 0.99125 |
| 8 | scania-aps-failure | random_forest | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99062 |
| 9 | scania-aps-failure | random_forest | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87348 | 0.99019 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.00423 | -0.00025 |
| 4 | backward_elimination | 3 | paired | -0.00372 | -0.00013 |
| 4 | best_party | 3 | paired | -0.00372 | -0.00013 |
| 4 | cost_aware | 3 | paired | -0.00372 | -0.00013 |
| 4 | diversity_selection | 3 | paired | -0.00372 | -0.00013 |
| 4 | dynamic_selection | 3 | paired | -0.01210 | -0.00062 |
| 4 | equal_weights | 3 | paired | +0.00090 | +0.00013 |
| 4 | exhaustive_selection | 3 | paired | -0.00372 | -0.00013 |
| 4 | forward_selection | 3 | paired | -0.00372 | -0.00013 |
| 4 | learned_weights | 3 | paired | +0.00090 | +0.00013 |
| 4 | stacking | 3 | paired | +0.00669 | +0.00038 |
| 4 | threshold | 3 | paired | +0.00090 | +0.00013 |
| 4 | top_k | 3 | paired | -0.00372 | -0.00013 |
| 5 | backward_elimination | 7 | paired | -0.00214 | -0.00025 |
| 5 | best_party | 7 | paired | -0.00214 | -0.00025 |
| 5 | cost_aware | 7 | paired | -0.00214 | -0.00025 |
| 5 | diversity_selection | 7 | paired | -0.00214 | -0.00025 |
| 5 | dynamic_selection | 7 | paired | -0.01458 | -0.00087 |
| 5 | equal_weights | 7 | paired | -0.00548 | -0.00038 |
| 5 | exhaustive_selection | 7 | paired | -0.00214 | -0.00025 |
| 5 | forward_selection | 7 | paired | -0.00214 | -0.00025 |
| 5 | learned_weights | 7 | paired | -0.00574 | -0.00044 |
| 5 | stacking | 7 | paired | +0.01130 | +0.00062 |
| 5 | threshold | 7 | paired | -0.00548 | -0.00038 |
| 5 | top_k | 7 | paired | -0.00214 | -0.00025 |
| 6 | backward_elimination | 1 | paired | -0.00826 | -0.00062 |
| 6 | best_party | 1 | paired | -0.00826 | -0.00062 |
| 6 | cost_aware | 1 | paired | -0.00826 | -0.00062 |
| 6 | diversity_selection | 1 | paired | -0.00826 | -0.00062 |
| 6 | dynamic_selection | 1 | paired | -0.01487 | -0.00087 |
| 6 | equal_weights | 1 | paired | -0.00714 | -0.00044 |
| 6 | exhaustive_selection | 1 | paired | -0.00826 | -0.00062 |
| 6 | forward_selection | 1 | paired | -0.00826 | -0.00062 |
| 6 | learned_weights | 1 | paired | -0.00935 | -0.00062 |
| 6 | stacking | 1 | paired | +0.00259 | +0.00006 |
| 6 | threshold | 1 | paired | -0.00714 | -0.00044 |
| 6 | top_k | 1 | paired | -0.00826 | -0.00062 |
| 8 | – | 1 | paired | -0.00826 | -0.00062 |
| 9 | – | 7 | paired | -0.01525 | -0.00106 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00471 | -0.00033 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01385 | -0.00079 |
| random_forest | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00686 | +0.00035 |
| random_forest | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00471 | -0.00033 |
| random_forest | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00391 | -0.00023 |
| random_forest | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00473 | -0.00031 |
| random_forest | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00471 | -0.00033 |
| random_forest | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00471 | -0.00033 |
| random_forest | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00391 | -0.00023 |
| random_forest | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00471 | -0.00033 |
| random_forest | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00471 | -0.00033 |
| random_forest | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00925 | -0.00065 |
| random_forest | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00471 | -0.00033 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 37.4334 | 0.3416 | – | – | – |
| 2 | – | – | 0.0709 | 0.2081 | – | 4243456 | – |
| 3 | – | – | 37.7108 | 0.2676 | – | – | – |
| 4 | – | – | 49.9630 | – | backward_elimination 0.1781, best_party 0.2336, cost_aware 0.2314, diversity_selection 0.1497, dynamic_selection 0.3984, equal_weights 0.3568, exhaustive_selection 0.2466, forward_selection 0.1591, learned_weights 0.4057, stacking 0.3899, threshold 0.3673, top_k 0.3130 | 23752704 | – |
| 5 | – | – | 54.7190 | – | backward_elimination 0.1907, best_party 0.1635, cost_aware 0.2163, diversity_selection 0.1597, dynamic_selection 0.4336, equal_weights 0.3021, exhaustive_selection 0.1750, forward_selection 0.1938, learned_weights 0.2977, stacking 0.4340, threshold 0.3765, top_k 0.2268 | 25149440 | – |
| 6 | – | – | 51.7478 | – | backward_elimination 0.1477, best_party 0.2956, cost_aware 0.2517, diversity_selection 0.1885, dynamic_selection 0.3521, equal_weights 0.3914, exhaustive_selection 0.1884, forward_selection 0.1616, learned_weights 0.3116, stacking 0.3588, threshold 0.3322, top_k 0.1848 | 24444928 | – |
| 7 | – | – | 44.1226 | 0.3555 | – | – | – |
| 8 | – | – | 0.0772 | 0.1623 | – | 3973120 | – |
| 9 | – | – | 0.0763 | 0.1700 | – | 3964928 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

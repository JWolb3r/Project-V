# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 2 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87981 | 0.99056 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87981 | 0.99056 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87981 | 0.99056 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87981 | 0.99056 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87818 | 0.99062 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88907 | 0.99125 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87981 | 0.99056 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87981 | 0.99056 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88714 | 0.99113 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89573 | 0.99156 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88907 | 0.99125 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87981 | 0.99056 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88727 | 0.99100 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88727 | 0.99100 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88727 | 0.99100 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88727 | 0.99100 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87398 | 0.99044 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88352 | 0.99094 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88727 | 0.99100 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88727 | 0.99100 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88458 | 0.99094 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89325 | 0.99138 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88352 | 0.99094 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88727 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88227 | 0.99081 |
| 6 | scania-aps-failure | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88727 | 0.99100 |
| 7 | scania-aps-failure | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87981 | 0.99056 |
| 8 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88873 | 0.99125 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88352 | 0.99094 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88227 | 0.99081 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88227 | 0.99081 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88352 | 0.99094 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87398 | 0.99044 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88352 | 0.99094 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88352 | 0.99094 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88352 | 0.99094 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88315 | 0.99094 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90368 | 0.99213 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88352 | 0.99094 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88352 | 0.99094 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 1 | paired | -0.00960 | -0.00069 |
| 3 | best_party | 1 | paired | -0.00960 | -0.00069 |
| 3 | cost_aware | 1 | paired | -0.00960 | -0.00069 |
| 3 | diversity_selection | 1 | paired | -0.00960 | -0.00069 |
| 3 | dynamic_selection | 1 | paired | -0.01123 | -0.00062 |
| 3 | equal_weights | 1 | paired | -0.00034 | +0.00000 |
| 3 | exhaustive_selection | 1 | paired | -0.00960 | -0.00069 |
| 3 | forward_selection | 1 | paired | -0.00960 | -0.00069 |
| 3 | learned_weights | 1 | paired | -0.00226 | -0.00012 |
| 3 | stacking | 1 | paired | +0.00632 | +0.00031 |
| 3 | threshold | 1 | paired | -0.00034 | +0.00000 |
| 3 | top_k | 1 | paired | -0.00960 | -0.00069 |
| 4 | backward_elimination | 2 | paired | +0.00103 | +0.00000 |
| 4 | best_party | 2 | paired | +0.00103 | +0.00000 |
| 4 | cost_aware | 2 | paired | +0.00103 | +0.00000 |
| 4 | diversity_selection | 2 | paired | +0.00103 | +0.00000 |
| 4 | dynamic_selection | 2 | paired | -0.01227 | -0.00056 |
| 4 | equal_weights | 2 | paired | -0.00273 | -0.00006 |
| 4 | exhaustive_selection | 2 | paired | +0.00103 | +0.00000 |
| 4 | forward_selection | 2 | paired | +0.00103 | +0.00000 |
| 4 | learned_weights | 2 | paired | -0.00166 | -0.00006 |
| 4 | stacking | 2 | paired | +0.00700 | +0.00038 |
| 4 | threshold | 2 | paired | -0.00273 | -0.00006 |
| 4 | top_k | 2 | paired | +0.00103 | +0.00000 |
| 5 | – | 8 | paired | -0.00646 | -0.00044 |
| 6 | – | 2 | paired | +0.00103 | +0.00000 |
| 7 | – | 1 | paired | -0.00960 | -0.00069 |
| 9 | backward_elimination | 8 | paired | -0.00522 | -0.00031 |
| 9 | best_party | 8 | paired | -0.00646 | -0.00044 |
| 9 | cost_aware | 8 | paired | -0.00646 | -0.00044 |
| 9 | diversity_selection | 8 | paired | -0.00522 | -0.00031 |
| 9 | dynamic_selection | 8 | paired | -0.01476 | -0.00081 |
| 9 | equal_weights | 8 | paired | -0.00522 | -0.00031 |
| 9 | exhaustive_selection | 8 | paired | -0.00522 | -0.00031 |
| 9 | forward_selection | 8 | paired | -0.00522 | -0.00031 |
| 9 | learned_weights | 8 | paired | -0.00558 | -0.00031 |
| 9 | stacking | 8 | paired | +0.01494 | +0.00088 |
| 9 | threshold | 8 | paired | -0.00522 | -0.00031 |
| 9 | top_k | 8 | paired | -0.00522 | -0.00031 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01275 | -0.00067 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00501 | -0.00037 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00460 | -0.00033 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00276 | -0.00012 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00276 | -0.00012 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00460 | -0.00033 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00460 | -0.00033 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00501 | -0.00037 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00317 | -0.00017 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00460 | -0.00033 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00460 | -0.00033 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00942 | +0.00052 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00501 | -0.00037 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 38.3621 | 0.4486 | – | – | – |
| 2 | – | – | 36.7636 | 0.2599 | – | – | – |
| 3 | – | – | 52.3356 | – | backward_elimination 0.1670, best_party 0.1674, cost_aware 0.1459, diversity_selection 0.1399, dynamic_selection 0.3498, equal_weights 0.2899, exhaustive_selection 0.1492, forward_selection 0.1541, learned_weights 0.2936, stacking 0.2981, threshold 0.3267, top_k 0.1453 | 24412160 | – |
| 4 | – | – | 50.9696 | – | backward_elimination 0.1438, best_party 0.1510, cost_aware 0.1428, diversity_selection 0.1429, dynamic_selection 0.3631, equal_weights 0.3605, exhaustive_selection 0.1457, forward_selection 0.1429, learned_weights 0.3100, stacking 0.3294, threshold 0.3322, top_k 0.1414 | 22724608 | – |
| 5 | – | – | 0.0881 | 0.1818 | – | 4173824 | – |
| 6 | – | – | 0.0874 | 0.2036 | – | 4509696 | – |
| 7 | – | – | 0.0798 | 0.1897 | – | 4481024 | – |
| 8 | – | – | 42.2785 | 0.2751 | – | – | – |
| 9 | – | – | 49.9309 | – | backward_elimination 0.2763, best_party 0.1939, cost_aware 0.1280, diversity_selection 0.2338, dynamic_selection 0.2509, equal_weights 0.2521, exhaustive_selection 0.2520, forward_selection 0.2562, learned_weights 0.3300, stacking 0.3194, threshold 0.2603, top_k 0.2582 | 25538560 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

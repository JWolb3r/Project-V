# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87426 | 0.99019 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84723 | 0.98881 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87471 | 0.99031 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87471 | 0.99031 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87471 | 0.99031 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83834 | 0.98838 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84723 | 0.98881 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87471 | 0.99031 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87471 | 0.99031 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87230 | 0.99019 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89666 | 0.99169 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84723 | 0.98881 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87471 | 0.99031 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88625 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88625 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88625 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88625 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85440 | 0.98925 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85642 | 0.98931 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88625 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88625 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87370 | 0.99025 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89197 | 0.99138 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85642 | 0.98931 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88625 | 0.99100 |
| 6 | scania-aps-failure | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87471 | 0.99031 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87415 | 0.99038 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86555 | 0.98975 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86555 | 0.98975 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87415 | 0.99038 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84174 | 0.98856 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85978 | 0.98956 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87415 | 0.99038 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87415 | 0.99038 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86820 | 0.99006 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89573 | 0.99156 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85978 | 0.98956 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87415 | 0.99038 |
| 8 | scania-aps-failure | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88625 | 0.99100 |
| 9 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.01543 | -0.00113 |
| 4 | backward_elimination | 9 | paired | -0.04217 | -0.00244 |
| 4 | best_party | 9 | paired | -0.01470 | -0.00094 |
| 4 | cost_aware | 9 | paired | -0.01470 | -0.00094 |
| 4 | diversity_selection | 9 | paired | -0.01470 | -0.00094 |
| 4 | dynamic_selection | 9 | paired | -0.05107 | -0.00287 |
| 4 | equal_weights | 9 | paired | -0.04217 | -0.00244 |
| 4 | exhaustive_selection | 9 | paired | -0.01470 | -0.00094 |
| 4 | forward_selection | 9 | paired | -0.01470 | -0.00094 |
| 4 | learned_weights | 9 | paired | -0.01711 | -0.00106 |
| 4 | stacking | 9 | paired | +0.00725 | +0.00044 |
| 4 | threshold | 9 | paired | -0.04217 | -0.00244 |
| 4 | top_k | 9 | paired | -0.01470 | -0.00094 |
| 5 | backward_elimination | 1 | paired | +0.00000 | +0.00000 |
| 5 | best_party | 1 | paired | +0.00000 | +0.00000 |
| 5 | cost_aware | 1 | paired | +0.00000 | +0.00000 |
| 5 | diversity_selection | 1 | paired | +0.00000 | +0.00000 |
| 5 | dynamic_selection | 1 | paired | -0.03184 | -0.00175 |
| 5 | equal_weights | 1 | paired | -0.02983 | -0.00169 |
| 5 | exhaustive_selection | 1 | paired | +0.00000 | +0.00000 |
| 5 | forward_selection | 1 | paired | +0.00000 | +0.00000 |
| 5 | learned_weights | 1 | paired | -0.01254 | -0.00075 |
| 5 | stacking | 1 | paired | +0.00572 | +0.00038 |
| 5 | threshold | 1 | paired | -0.02983 | -0.00169 |
| 5 | top_k | 1 | paired | +0.00000 | +0.00000 |
| 6 | – | 9 | paired | -0.01470 | -0.00094 |
| 7 | backward_elimination | 2 | paired | -0.01555 | -0.00094 |
| 7 | best_party | 2 | paired | -0.02414 | -0.00156 |
| 7 | cost_aware | 2 | paired | -0.02414 | -0.00156 |
| 7 | diversity_selection | 2 | paired | -0.01555 | -0.00094 |
| 7 | dynamic_selection | 2 | paired | -0.04796 | -0.00275 |
| 7 | equal_weights | 2 | paired | -0.02992 | -0.00175 |
| 7 | exhaustive_selection | 2 | paired | -0.01555 | -0.00094 |
| 7 | forward_selection | 2 | paired | -0.01555 | -0.00094 |
| 7 | learned_weights | 2 | paired | -0.02150 | -0.00125 |
| 7 | stacking | 2 | paired | +0.00603 | +0.00025 |
| 7 | threshold | 2 | paired | -0.02992 | -0.00175 |
| 7 | top_k | 2 | paired | -0.01555 | -0.00094 |
| 8 | – | 1 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.04362 | -0.00246 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01008 | -0.00062 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03397 | -0.00196 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01705 | -0.00102 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01008 | -0.00062 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01295 | -0.00083 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01924 | -0.00113 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01008 | -0.00062 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01295 | -0.00083 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03397 | -0.00196 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00634 | +0.00035 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01008 | -0.00062 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01004 | -0.00069 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 22.4877 | 0.0771 | – | – | – |
| 2 | – | – | 20.8105 | 0.0793 | – | – | – |
| 3 | – | – | 0.0206 | 0.0658 | – | – | – |
| 4 | – | – | 33.6602 | – | backward_elimination 0.1716, best_party 0.0581, cost_aware 0.0581, diversity_selection 0.0569, dynamic_selection 0.1651, equal_weights 0.1577, exhaustive_selection 0.0522, forward_selection 0.0523, learned_weights 0.1464, stacking 0.1743, threshold 0.1534, top_k 0.0581 | – | – |
| 5 | – | – | 33.8914 | – | backward_elimination 0.0532, best_party 0.0536, cost_aware 0.0554, diversity_selection 0.0519, dynamic_selection 0.1438, equal_weights 0.1422, exhaustive_selection 0.0648, forward_selection 0.0724, learned_weights 0.1534, stacking 0.1614, threshold 0.1574, top_k 0.0514 | – | – |
| 6 | – | – | 0.0229 | 0.0963 | – | – | – |
| 7 | – | – | 33.3758 | – | backward_elimination 0.1105, best_party 0.0490, cost_aware 0.0649, diversity_selection 0.1036, dynamic_selection 0.1525, equal_weights 0.1490, exhaustive_selection 0.1115, forward_selection 0.1135, learned_weights 0.1625, stacking 0.1685, threshold 0.1503, top_k 0.1049 | – | – |
| 8 | – | – | 0.0264 | 0.0685 | – | – | – |
| 9 | – | – | 20.9608 | 0.0929 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

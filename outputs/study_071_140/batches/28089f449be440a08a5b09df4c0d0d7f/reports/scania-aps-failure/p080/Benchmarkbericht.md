# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87415 | 0.99038 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86555 | 0.98975 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86555 | 0.98975 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87415 | 0.99038 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84174 | 0.98856 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85978 | 0.98956 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87415 | 0.99038 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87415 | 0.99038 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86820 | 0.99006 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89573 | 0.99156 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85978 | 0.98956 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87415 | 0.99038 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84723 | 0.98881 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87471 | 0.99031 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87471 | 0.99031 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87471 | 0.99031 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83834 | 0.98838 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84723 | 0.98881 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87471 | 0.99031 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87471 | 0.99031 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87230 | 0.99019 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89666 | 0.99169 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84723 | 0.98881 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87471 | 0.99031 |
| 5 | scania-aps-failure | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87471 | 0.99031 |
| 6 | scania-aps-failure | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87426 | 0.99019 |
| 7 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 8 | scania-aps-failure | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88625 | 0.99100 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88625 | 0.99100 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88625 | 0.99100 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88625 | 0.99100 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88625 | 0.99100 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85440 | 0.98925 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85642 | 0.98931 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88625 | 0.99100 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88625 | 0.99100 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87370 | 0.99025 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89197 | 0.99138 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85642 | 0.98931 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88625 | 0.99100 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.01555 | -0.00094 |
| 3 | best_party | 2 | paired | -0.02414 | -0.00156 |
| 3 | cost_aware | 2 | paired | -0.02414 | -0.00156 |
| 3 | diversity_selection | 2 | paired | -0.01555 | -0.00094 |
| 3 | dynamic_selection | 2 | paired | -0.04796 | -0.00275 |
| 3 | equal_weights | 2 | paired | -0.02992 | -0.00175 |
| 3 | exhaustive_selection | 2 | paired | -0.01555 | -0.00094 |
| 3 | forward_selection | 2 | paired | -0.01555 | -0.00094 |
| 3 | learned_weights | 2 | paired | -0.02150 | -0.00125 |
| 3 | stacking | 2 | paired | +0.00603 | +0.00025 |
| 3 | threshold | 2 | paired | -0.02992 | -0.00175 |
| 3 | top_k | 2 | paired | -0.01555 | -0.00094 |
| 4 | backward_elimination | 7 | paired | -0.04217 | -0.00244 |
| 4 | best_party | 7 | paired | -0.01470 | -0.00094 |
| 4 | cost_aware | 7 | paired | -0.01470 | -0.00094 |
| 4 | diversity_selection | 7 | paired | -0.01470 | -0.00094 |
| 4 | dynamic_selection | 7 | paired | -0.05107 | -0.00287 |
| 4 | equal_weights | 7 | paired | -0.04217 | -0.00244 |
| 4 | exhaustive_selection | 7 | paired | -0.01470 | -0.00094 |
| 4 | forward_selection | 7 | paired | -0.01470 | -0.00094 |
| 4 | learned_weights | 7 | paired | -0.01711 | -0.00106 |
| 4 | stacking | 7 | paired | +0.00725 | +0.00044 |
| 4 | threshold | 7 | paired | -0.04217 | -0.00244 |
| 4 | top_k | 7 | paired | -0.01470 | -0.00094 |
| 5 | – | 7 | paired | -0.01470 | -0.00094 |
| 6 | – | 2 | paired | -0.01543 | -0.00113 |
| 8 | – | 1 | paired | +0.00000 | +0.00000 |
| 9 | backward_elimination | 1 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 1 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 1 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 1 | paired | -0.03184 | -0.00175 |
| 9 | equal_weights | 1 | paired | -0.02983 | -0.00169 |
| 9 | exhaustive_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 1 | paired | -0.01254 | -0.00075 |
| 9 | stacking | 1 | paired | +0.00572 | +0.00038 |
| 9 | threshold | 1 | paired | -0.02983 | -0.00169 |
| 9 | top_k | 1 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01008 | -0.00062 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01924 | -0.00113 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01705 | -0.00102 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01295 | -0.00083 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03397 | -0.00196 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00634 | +0.00035 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01008 | -0.00062 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03397 | -0.00196 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01004 | -0.00069 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01008 | -0.00062 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04362 | -0.00246 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01295 | -0.00083 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01008 | -0.00062 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 22.3979 | 0.0792 | – | – | – |
| 2 | – | – | 20.7770 | 0.0809 | – | – | – |
| 3 | – | – | 33.4240 | – | backward_elimination 0.1077, best_party 0.0503, cost_aware 0.0516, diversity_selection 0.1149, dynamic_selection 0.1587, equal_weights 0.1577, exhaustive_selection 0.1024, forward_selection 0.0999, learned_weights 0.1426, stacking 0.1670, threshold 0.1462, top_k 0.1057 | – | – |
| 4 | – | – | 33.6671 | – | backward_elimination 0.1547, best_party 0.0562, cost_aware 0.0553, diversity_selection 0.0518, dynamic_selection 0.1469, equal_weights 0.1739, exhaustive_selection 0.0537, forward_selection 0.0551, learned_weights 0.1603, stacking 0.1581, threshold 0.1629, top_k 0.0608 | – | – |
| 5 | – | – | 0.0233 | 0.1011 | – | – | – |
| 6 | – | – | 0.0208 | 0.0647 | – | – | – |
| 7 | – | – | 21.0163 | 0.0898 | – | – | – |
| 8 | – | – | 0.0249 | 0.0687 | – | – | – |
| 9 | – | – | 33.8582 | – | backward_elimination 0.0534, best_party 0.0573, cost_aware 0.0500, diversity_selection 0.0562, dynamic_selection 0.1594, equal_weights 0.1578, exhaustive_selection 0.0623, forward_selection 0.0557, learned_weights 0.1521, stacking 0.1432, threshold 0.1445, top_k 0.0516 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

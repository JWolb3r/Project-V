# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86695 | 0.98844 |
| 2 | scania-aps-failure | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87489 | 0.98919 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90868 | 0.99225 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87489 | 0.98919 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87489 | 0.98919 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87489 | 0.98919 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82554 | 0.98787 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90868 | 0.99225 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90868 | 0.99225 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87489 | 0.98919 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90868 | 0.99225 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89232 | 0.99131 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90868 | 0.99225 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90868 | 0.99225 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89329 | 0.99125 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87565 | 0.98962 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87565 | 0.98962 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87565 | 0.98962 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84855 | 0.98900 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89329 | 0.99125 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89329 | 0.99125 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87565 | 0.98962 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89272 | 0.99106 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88927 | 0.99100 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89329 | 0.99125 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89329 | 0.99125 |
| 5 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 6 | scania-aps-failure | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 7 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 8 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87592 | 0.98919 |
| 8 | scania-aps-failure | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87592 | 0.98919 |
| 8 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87592 | 0.98919 |
| 8 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87592 | 0.98919 |
| 8 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 8 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 8 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87592 | 0.98919 |
| 8 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87592 | 0.98919 |
| 8 | scania-aps-failure | neural_network | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87289 | 0.98900 |
| 8 | scania-aps-failure | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87219 | 0.98900 |
| 8 | scania-aps-failure | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87592 | 0.98919 |
| 8 | scania-aps-failure | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87592 | 0.98919 |
| 9 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01654 | -0.00156 |
| 2 | – | 5 | paired | -0.00014 | +0.00006 |
| 3 | backward_elimination | 5 | paired | +0.03365 | +0.00312 |
| 3 | best_party | 5 | paired | -0.00014 | +0.00006 |
| 3 | cost_aware | 5 | paired | -0.00014 | +0.00006 |
| 3 | diversity_selection | 5 | paired | -0.00014 | +0.00006 |
| 3 | dynamic_selection | 5 | paired | -0.04949 | -0.00125 |
| 3 | equal_weights | 5 | paired | +0.03365 | +0.00312 |
| 3 | exhaustive_selection | 5 | paired | +0.03365 | +0.00312 |
| 3 | forward_selection | 5 | paired | -0.00014 | +0.00006 |
| 3 | learned_weights | 5 | paired | +0.03365 | +0.00312 |
| 3 | stacking | 5 | paired | +0.01729 | +0.00219 |
| 3 | threshold | 5 | paired | +0.03365 | +0.00312 |
| 3 | top_k | 5 | paired | +0.03365 | +0.00312 |
| 4 | backward_elimination | 7 | paired | +0.00980 | +0.00125 |
| 4 | best_party | 7 | paired | -0.00783 | -0.00038 |
| 4 | cost_aware | 7 | paired | -0.00783 | -0.00038 |
| 4 | diversity_selection | 7 | paired | -0.00783 | -0.00038 |
| 4 | dynamic_selection | 7 | paired | -0.03493 | -0.00100 |
| 4 | equal_weights | 7 | paired | +0.00980 | +0.00125 |
| 4 | exhaustive_selection | 7 | paired | +0.00980 | +0.00125 |
| 4 | forward_selection | 7 | paired | -0.00783 | -0.00038 |
| 4 | learned_weights | 7 | paired | +0.00924 | +0.00106 |
| 4 | stacking | 7 | paired | +0.00578 | +0.00100 |
| 4 | threshold | 7 | paired | +0.00980 | +0.00125 |
| 4 | top_k | 7 | paired | +0.00980 | +0.00125 |
| 6 | – | 9 | paired | -0.38559 | -0.01275 |
| 8 | backward_elimination | 9 | paired | -0.00374 | -0.00013 |
| 8 | best_party | 9 | paired | -0.00374 | -0.00013 |
| 8 | cost_aware | 9 | paired | -0.00374 | -0.00013 |
| 8 | diversity_selection | 9 | paired | -0.00374 | -0.00013 |
| 8 | dynamic_selection | 9 | paired | -0.38559 | -0.01275 |
| 8 | equal_weights | 9 | paired | -0.38559 | -0.01275 |
| 8 | exhaustive_selection | 9 | paired | -0.00374 | -0.00013 |
| 8 | forward_selection | 9 | paired | -0.00374 | -0.00013 |
| 8 | learned_weights | 9 | paired | -0.00677 | -0.00031 |
| 8 | stacking | 9 | paired | -0.00747 | -0.00031 |
| 8 | threshold | 9 | paired | -0.00374 | -0.00013 |
| 8 | top_k | 9 | paired | -0.00374 | -0.00013 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00520 | +0.00096 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15667 | -0.00500 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01324 | +0.00142 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00391 | -0.00015 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01324 | +0.00142 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01204 | +0.00129 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00391 | -0.00015 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00391 | -0.00015 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11404 | -0.00279 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13409 | -0.00475 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01324 | +0.00142 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00391 | -0.00015 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01324 | +0.00142 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0753 | 0.1815 | – | 3833856 | – |
| 2 | – | – | 0.0487 | 0.1265 | – | 3260416 | – |
| 3 | – | – | 200.0688 | – | backward_elimination 0.2837, best_party 0.0857, cost_aware 0.1922, diversity_selection 0.0869, dynamic_selection 0.2737, equal_weights 0.2824, exhaustive_selection 0.2523, forward_selection 0.0899, learned_weights 0.2538, stacking 0.2535, threshold 0.2480, top_k 0.1966 | 23146496 | – |
| 4 | – | – | 283.9559 | – | backward_elimination 0.2669, best_party 0.0895, cost_aware 0.0869, diversity_selection 0.0882, dynamic_selection 0.2704, equal_weights 0.2643, exhaustive_selection 0.2676, forward_selection 0.0880, learned_weights 0.2158, stacking 0.2042, threshold 0.3046, top_k 0.2191 | 24272896 | – |
| 5 | – | – | 46.9243 | 0.5160 | – | – | – |
| 6 | – | – | 0.0555 | 0.1561 | – | 3829760 | – |
| 7 | – | – | 120.5273 | 0.4676 | – | – | – |
| 8 | – | – | 89.6881 | – | backward_elimination 0.0673, best_party 0.0554, cost_aware 0.0883, diversity_selection 0.0848, dynamic_selection 0.2432, equal_weights 0.2706, exhaustive_selection 0.0849, forward_selection 0.0699, learned_weights 0.1905, stacking 0.2923, threshold 0.0576, top_k 0.0551 | 24563712 | – |
| 9 | – | – | 141.0005 | 0.3261 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

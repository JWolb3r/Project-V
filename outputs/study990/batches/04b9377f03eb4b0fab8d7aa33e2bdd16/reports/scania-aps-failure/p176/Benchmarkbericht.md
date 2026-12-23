# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83855 | 0.98638 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88936 | 0.99087 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87126 | 0.98881 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87126 | 0.98881 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87126 | 0.98881 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86845 | 0.98975 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89455 | 0.99094 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88936 | 0.99087 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87126 | 0.98881 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88828 | 0.99062 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88515 | 0.99050 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89455 | 0.99094 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88170 | 0.98987 |
| 3 | scania-aps-failure | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87126 | 0.98881 |
| 4 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89807 | 0.99131 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85292 | 0.98694 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85292 | 0.98694 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89807 | 0.99131 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83894 | 0.98844 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88567 | 0.99062 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89807 | 0.99131 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89807 | 0.99131 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88972 | 0.99081 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87956 | 0.99050 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88567 | 0.99062 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89807 | 0.99131 |
| 6 | scania-aps-failure | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83060 | 0.98556 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90262 | 0.99187 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88139 | 0.98944 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / cost_aware (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89073 | 0.99069 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89073 | 0.99069 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86986 | 0.99019 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90262 | 0.99187 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89073 | 0.99069 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89073 | 0.99069 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89965 | 0.99169 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89818 | 0.99169 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90262 | 0.99187 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89073 | 0.99069 |
| 8 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 9 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.04494 | -0.00362 |
| 2 | backward_elimination | 4 | paired | +0.01433 | +0.00175 |
| 2 | best_party | 4 | paired | -0.00377 | -0.00031 |
| 2 | cost_aware | 4 | paired | -0.00377 | -0.00031 |
| 2 | diversity_selection | 4 | paired | -0.00377 | -0.00031 |
| 2 | dynamic_selection | 4 | paired | -0.00657 | +0.00062 |
| 2 | equal_weights | 4 | paired | +0.01953 | +0.00181 |
| 2 | exhaustive_selection | 4 | paired | +0.01433 | +0.00175 |
| 2 | forward_selection | 4 | paired | -0.00377 | -0.00031 |
| 2 | learned_weights | 4 | paired | +0.01325 | +0.00150 |
| 2 | stacking | 4 | paired | +0.01012 | +0.00138 |
| 2 | threshold | 4 | paired | +0.01953 | +0.00181 |
| 2 | top_k | 4 | paired | +0.00667 | +0.00075 |
| 3 | – | 4 | paired | -0.00377 | -0.00031 |
| 5 | backward_elimination | 9 | paired | +0.01841 | +0.00200 |
| 5 | best_party | 9 | paired | -0.02674 | -0.00238 |
| 5 | cost_aware | 9 | paired | -0.02674 | -0.00238 |
| 5 | diversity_selection | 9 | paired | +0.01841 | +0.00200 |
| 5 | dynamic_selection | 9 | paired | -0.04072 | -0.00088 |
| 5 | equal_weights | 9 | paired | +0.00601 | +0.00131 |
| 5 | exhaustive_selection | 9 | paired | +0.01841 | +0.00200 |
| 5 | forward_selection | 9 | paired | +0.01841 | +0.00200 |
| 5 | learned_weights | 9 | paired | +0.01006 | +0.00150 |
| 5 | stacking | 9 | paired | -0.00010 | +0.00119 |
| 5 | threshold | 9 | paired | +0.00601 | +0.00131 |
| 5 | top_k | 9 | paired | +0.01841 | +0.00200 |
| 6 | – | 9 | paired | -0.04906 | -0.00375 |
| 7 | backward_elimination | 8 | paired | +0.01913 | +0.00187 |
| 7 | best_party | 8 | paired | -0.00210 | -0.00056 |
| 7 | cost_aware | 8 | paired | +0.00725 | +0.00069 |
| 7 | diversity_selection | 8 | paired | +0.00725 | +0.00069 |
| 7 | dynamic_selection | 8 | paired | -0.01363 | +0.00019 |
| 7 | equal_weights | 8 | paired | +0.01913 | +0.00187 |
| 7 | exhaustive_selection | 8 | paired | +0.00725 | +0.00069 |
| 7 | forward_selection | 8 | paired | +0.00725 | +0.00069 |
| 7 | learned_weights | 8 | paired | +0.01617 | +0.00169 |
| 7 | stacking | 8 | paired | +0.01469 | +0.00169 |
| 7 | threshold | 8 | paired | +0.01913 | +0.00187 |
| 7 | top_k | 8 | paired | +0.00725 | +0.00069 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02031 | -0.00002 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01078 | +0.00115 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00824 | +0.00142 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01489 | +0.00167 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01316 | +0.00156 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01489 | +0.00167 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00775 | -0.00067 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00730 | +0.00079 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01729 | +0.00187 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01333 | +0.00148 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03259 | -0.00256 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00730 | +0.00079 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01087 | -0.00108 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0443 | 0.1240 | – | 4153344 | – |
| 2 | – | – | 392.9470 | – | backward_elimination 0.3048, best_party 0.1847, cost_aware 0.1030, diversity_selection 0.0824, dynamic_selection 0.3804, equal_weights 0.2922, exhaustive_selection 0.1721, forward_selection 0.0433, learned_weights 0.2614, stacking 0.2586, threshold 0.3107, top_k 0.2063 | 23912448 | – |
| 3 | – | – | 0.0708 | 0.1460 | – | 4227072 | – |
| 4 | – | – | 37.0598 | 0.3461 | – | – | – |
| 5 | – | – | 378.1062 | – | backward_elimination 0.2896, best_party 0.0667, cost_aware 0.0728, diversity_selection 0.2735, dynamic_selection 0.2536, equal_weights 0.2442, exhaustive_selection 0.2214, forward_selection 0.3259, learned_weights 0.2246, stacking 0.6390, threshold 0.1984, top_k 0.1607 | 23449600 | – |
| 6 | – | – | 0.0727 | 0.1437 | – | 4165632 | – |
| 7 | – | – | 381.9499 | – | backward_elimination 0.2330, best_party 0.0417, cost_aware 0.1598, diversity_selection 0.2647, dynamic_selection 0.5712, equal_weights 0.5240, exhaustive_selection 0.3128, forward_selection 0.2127, learned_weights 0.6644, stacking 0.6928, threshold 0.5564, top_k 0.1778 | 23183360 | – |
| 8 | – | – | 98.5838 | 0.2365 | – | – | – |
| 9 | – | – | 127.4909 | 0.4652 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

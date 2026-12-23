# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.34595 | 0.53802 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33695 | 0.53630 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33695 | 0.53630 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33695 | 0.53630 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32414 | 0.55412 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23976 | 0.54504 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.25034 | 0.54746 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33695 | 0.53630 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33695 | 0.53630 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31232 | 0.56167 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35148 | 0.56661 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30771 | 0.55940 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33695 | 0.53630 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31470 | 0.52525 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31470 | 0.52525 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31470 | 0.52525 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31470 | 0.52525 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23448 | 0.54254 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23469 | 0.54264 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31470 | 0.52525 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31470 | 0.52525 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27593 | 0.54471 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31176 | 0.54584 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29656 | 0.54057 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31470 | 0.52525 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37431 | 0.57511 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37431 | 0.57511 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37431 | 0.57511 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37431 | 0.57511 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.25590 | 0.54575 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.28711 | 0.55525 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37431 | 0.57511 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37431 | 0.57511 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.36449 | 0.57913 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.38496 | 0.58343 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35662 | 0.57335 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37431 | 0.57511 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29446 | 0.54515 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.15210 | -0.03746 |
| 3 | – | 4 | paired | +0.11234 | -0.00142 |
| 5 | backward_elimination | 9 | paired | -0.04983 | -0.04442 |
| 5 | best_party | 9 | paired | -0.04983 | -0.04442 |
| 5 | cost_aware | 9 | paired | -0.04983 | -0.04442 |
| 5 | diversity_selection | 9 | paired | -0.06263 | -0.02660 |
| 5 | dynamic_selection | 9 | paired | -0.14702 | -0.03568 |
| 5 | equal_weights | 9 | paired | -0.13643 | -0.03327 |
| 5 | exhaustive_selection | 9 | paired | -0.04983 | -0.04442 |
| 5 | forward_selection | 9 | paired | -0.04983 | -0.04442 |
| 5 | learned_weights | 9 | paired | -0.07446 | -0.01905 |
| 5 | stacking | 9 | paired | -0.03529 | -0.01412 |
| 5 | threshold | 9 | paired | -0.07907 | -0.02132 |
| 5 | top_k | 9 | paired | -0.04983 | -0.04442 |
| 6 | backward_elimination | 1 | paired | +0.08022 | -0.01729 |
| 6 | best_party | 1 | paired | +0.08022 | -0.01729 |
| 6 | cost_aware | 1 | paired | +0.08022 | -0.01729 |
| 6 | diversity_selection | 1 | paired | +0.08022 | -0.01729 |
| 6 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 6 | equal_weights | 1 | paired | +0.00021 | +0.00010 |
| 6 | exhaustive_selection | 1 | paired | +0.08022 | -0.01729 |
| 6 | forward_selection | 1 | paired | +0.08022 | -0.01729 |
| 6 | learned_weights | 1 | paired | +0.04145 | +0.00217 |
| 6 | stacking | 1 | paired | +0.07728 | +0.00330 |
| 6 | threshold | 1 | paired | +0.06208 | -0.00197 |
| 6 | top_k | 1 | paired | +0.08022 | -0.01729 |
| 7 | backward_elimination | 4 | paired | +0.14070 | +0.03567 |
| 7 | best_party | 4 | paired | +0.14070 | +0.03567 |
| 7 | cost_aware | 4 | paired | +0.14070 | +0.03567 |
| 7 | diversity_selection | 4 | paired | +0.14070 | +0.03567 |
| 7 | dynamic_selection | 4 | paired | +0.02229 | +0.00631 |
| 7 | equal_weights | 4 | paired | +0.05351 | +0.01581 |
| 7 | exhaustive_selection | 4 | paired | +0.14070 | +0.03567 |
| 7 | forward_selection | 4 | paired | +0.14070 | +0.03567 |
| 7 | learned_weights | 4 | paired | +0.13088 | +0.03968 |
| 7 | stacking | 4 | paired | +0.15136 | +0.04399 |
| 7 | threshold | 4 | paired | +0.12301 | +0.03391 |
| 7 | top_k | 4 | paired | +0.14070 | +0.03567 |
| 8 | – | 1 | paired | +0.05998 | +0.00261 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02757 | -0.00579 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05703 | -0.00868 |
| neural_network | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05703 | -0.00868 |
| neural_network | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05703 | -0.00868 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05703 | -0.00868 |
| neural_network | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06445 | +0.01106 |
| neural_network | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03534 | +0.00354 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03262 | +0.00760 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05703 | -0.00868 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05703 | -0.00868 |
| neural_network | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00674 | -0.01209 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05276 | -0.00274 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04158 | -0.00979 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.3956 | 0.6029 | – | – | – |
| 2 | – | – | 0.0410 | 0.2657 | – | 13213696 | – |
| 3 | – | – | 0.0308 | 0.1623 | – | 12218368 | – |
| 4 | – | – | 6.3984 | 0.5883 | – | – | – |
| 5 | – | – | 342.8069 | – | backward_elimination 0.1511, best_party 0.1459, cost_aware 0.1508, diversity_selection 0.2710, dynamic_selection 0.6321, equal_weights 0.6334, exhaustive_selection 0.1476, forward_selection 0.1311, learned_weights 0.7101, stacking 0.8029, threshold 0.3562, top_k 0.1415 | 93577216 | – |
| 6 | – | – | 219.1143 | – | backward_elimination 0.1468, best_party 0.1221, cost_aware 0.1259, diversity_selection 0.1303, dynamic_selection 0.6608, equal_weights 0.7620, exhaustive_selection 0.1504, forward_selection 0.1415, learned_weights 0.7960, stacking 0.6905, threshold 0.2748, top_k 0.1301 | 96567296 | – |
| 7 | – | – | 521.0344 | – | backward_elimination 0.1801, best_party 0.1605, cost_aware 0.1754, diversity_selection 0.1823, dynamic_selection 0.6770, equal_weights 0.7084, exhaustive_selection 0.1771, forward_selection 0.1971, learned_weights 0.6381, stacking 0.6385, threshold 0.2695, top_k 0.1472 | 99729408 | – |
| 8 | – | – | 0.0367 | 0.2096 | – | 13348864 | – |
| 9 | – | – | 284.6523 | 0.6104 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

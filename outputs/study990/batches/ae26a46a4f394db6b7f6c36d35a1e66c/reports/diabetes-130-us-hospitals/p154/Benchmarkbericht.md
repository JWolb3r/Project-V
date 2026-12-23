# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36764 | 0.57115 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36229 | 0.57120 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36229 | 0.57120 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36764 | 0.57115 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32029 | 0.56582 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36764 | 0.57115 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36764 | 0.57115 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36764 | 0.57115 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36598 | 0.58045 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37947 | 0.58172 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36764 | 0.57115 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36764 | 0.57115 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35709 | 0.57008 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35709 | 0.57008 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35709 | 0.57008 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35709 | 0.57008 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35709 | 0.57008 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29971 | 0.56160 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35709 | 0.57008 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35709 | 0.57008 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35153 | 0.56998 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35747 | 0.57037 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35709 | 0.57008 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35709 | 0.57008 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36182 | 0.54086 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.15210 | -0.03746 |
| 3 | backward_elimination | 4 | paired | +0.13403 | +0.03171 |
| 3 | best_party | 4 | paired | +0.12868 | +0.03176 |
| 3 | cost_aware | 4 | paired | +0.12868 | +0.03176 |
| 3 | diversity_selection | 4 | paired | +0.13403 | +0.03171 |
| 3 | dynamic_selection | 4 | paired | +0.08668 | +0.02638 |
| 3 | equal_weights | 4 | paired | +0.13403 | +0.03171 |
| 3 | exhaustive_selection | 4 | paired | +0.13403 | +0.03171 |
| 3 | forward_selection | 4 | paired | +0.13403 | +0.03171 |
| 3 | learned_weights | 4 | paired | +0.13237 | +0.04101 |
| 3 | stacking | 4 | paired | +0.14586 | +0.04228 |
| 3 | threshold | 4 | paired | +0.13403 | +0.03171 |
| 3 | top_k | 4 | paired | +0.13403 | +0.03171 |
| 5 | – | 1 | paired | +0.12261 | +0.02754 |
| 6 | backward_elimination | 7 | paired | -0.15210 | -0.03746 |
| 6 | best_party | 7 | paired | -0.15210 | -0.03746 |
| 6 | cost_aware | 7 | paired | -0.15210 | -0.03746 |
| 6 | diversity_selection | 7 | paired | -0.15210 | -0.03746 |
| 6 | dynamic_selection | 7 | paired | -0.15210 | -0.03746 |
| 6 | equal_weights | 7 | paired | -0.15210 | -0.03746 |
| 6 | exhaustive_selection | 7 | paired | -0.15210 | -0.03746 |
| 6 | forward_selection | 7 | paired | -0.15210 | -0.03746 |
| 6 | learned_weights | 7 | paired | -0.15210 | -0.03746 |
| 6 | stacking | 7 | paired | -0.15210 | -0.03746 |
| 6 | threshold | 7 | paired | -0.15210 | -0.03746 |
| 6 | top_k | 7 | paired | -0.15210 | -0.03746 |
| 8 | backward_elimination | 1 | paired | +0.12261 | +0.02754 |
| 8 | best_party | 1 | paired | +0.12261 | +0.02754 |
| 8 | cost_aware | 1 | paired | +0.12261 | +0.02754 |
| 8 | diversity_selection | 1 | paired | +0.12261 | +0.02754 |
| 8 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 1 | paired | +0.06523 | +0.01906 |
| 8 | exhaustive_selection | 1 | paired | +0.12261 | +0.02754 |
| 8 | forward_selection | 1 | paired | +0.12261 | +0.02754 |
| 8 | learned_weights | 1 | paired | +0.11705 | +0.02744 |
| 8 | stacking | 1 | paired | +0.12299 | +0.02783 |
| 8 | threshold | 1 | paired | +0.12261 | +0.02754 |
| 8 | top_k | 1 | paired | +0.12261 | +0.02754 |
| 9 | – | 4 | paired | +0.12821 | +0.00142 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03306 | +0.00728 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03485 | +0.00726 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03485 | +0.00726 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03244 | +0.01033 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03485 | +0.00726 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03306 | +0.00728 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03485 | +0.00726 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01572 | +0.00444 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03291 | -0.00283 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02181 | -0.00370 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03485 | +0.00726 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03892 | +0.01088 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03485 | +0.00726 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.3713 | 0.7381 | – | – | – |
| 2 | – | – | 0.0479 | 0.1918 | – | 11169792 | – |
| 3 | – | – | 305.4449 | – | backward_elimination 0.4850, best_party 0.1081, cost_aware 0.1116, diversity_selection 0.5282, dynamic_selection 0.5397, equal_weights 0.5709, exhaustive_selection 0.6045, forward_selection 0.6962, learned_weights 0.5000, stacking 0.5582, threshold 0.6964, top_k 0.7601 | 99581952 | – |
| 4 | – | – | 5.3038 | 0.5478 | – | – | – |
| 5 | – | – | 0.0416 | 0.1913 | – | 12865536 | – |
| 6 | – | – | 5.2645 | – | backward_elimination 0.1240, best_party 0.1483, cost_aware 0.1359, diversity_selection 0.1107, dynamic_selection 0.4697, equal_weights 0.4839, exhaustive_selection 0.1362, forward_selection 0.1480, learned_weights 0.5093, stacking 0.5498, threshold 0.4129, top_k 0.0994 | 95576064 | – |
| 7 | – | – | 267.9201 | 0.6285 | – | – | – |
| 8 | – | – | 88.2386 | – | backward_elimination 0.1226, best_party 0.1088, cost_aware 0.1207, diversity_selection 0.1159, dynamic_selection 0.4563, equal_weights 0.4477, exhaustive_selection 0.2528, forward_selection 0.2562, learned_weights 0.7232, stacking 0.4443, threshold 0.0931, top_k 0.1016 | 98721792 | – |
| 9 | – | – | 0.0484 | 0.5143 | – | 13389824 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

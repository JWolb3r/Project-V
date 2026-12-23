# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36011 | 0.57110 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36011 | 0.57110 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36011 | 0.57110 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36919 | 0.55006 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32038 | 0.56303 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35619 | 0.56777 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36011 | 0.57110 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36011 | 0.57110 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36119 | 0.57707 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37632 | 0.58035 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36919 | 0.55006 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36011 | 0.57110 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36515 | 0.56128 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36515 | 0.56128 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36515 | 0.56128 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36515 | 0.56128 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30011 | 0.56320 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32649 | 0.57154 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36515 | 0.56128 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36515 | 0.56128 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.34995 | 0.57860 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37926 | 0.58556 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35035 | 0.57899 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36515 | 0.56128 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23448 | 0.54254 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30865 | 0.53505 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30865 | 0.53505 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30865 | 0.53505 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30865 | 0.53505 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23465 | 0.54254 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23663 | 0.54264 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30865 | 0.53505 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30865 | 0.53505 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26748 | 0.54259 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27097 | 0.54200 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30865 | 0.53505 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30865 | 0.53505 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29690 | 0.53342 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.34778 | 0.56991 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.12650 | +0.03166 |
| 1 | best_party | 6 | paired | +0.12650 | +0.03166 |
| 1 | cost_aware | 6 | paired | +0.12650 | +0.03166 |
| 1 | diversity_selection | 6 | paired | +0.13558 | +0.01062 |
| 1 | dynamic_selection | 6 | paired | +0.08677 | +0.02359 |
| 1 | equal_weights | 6 | paired | +0.12258 | +0.02833 |
| 1 | exhaustive_selection | 6 | paired | +0.12650 | +0.03166 |
| 1 | forward_selection | 6 | paired | +0.12650 | +0.03166 |
| 1 | learned_weights | 6 | paired | +0.12758 | +0.03763 |
| 1 | stacking | 6 | paired | +0.14271 | +0.04091 |
| 1 | threshold | 6 | paired | +0.13558 | +0.01062 |
| 1 | top_k | 6 | paired | +0.12650 | +0.03166 |
| 3 | backward_elimination | 9 | paired | -0.02162 | -0.01945 |
| 3 | best_party | 9 | paired | -0.02162 | -0.01945 |
| 3 | cost_aware | 9 | paired | -0.02162 | -0.01945 |
| 3 | diversity_selection | 9 | paired | -0.02162 | -0.01945 |
| 3 | dynamic_selection | 9 | paired | -0.08667 | -0.01752 |
| 3 | equal_weights | 9 | paired | -0.06029 | -0.00918 |
| 3 | exhaustive_selection | 9 | paired | -0.02162 | -0.01945 |
| 3 | forward_selection | 9 | paired | -0.02162 | -0.01945 |
| 3 | learned_weights | 9 | paired | -0.03683 | -0.00212 |
| 3 | stacking | 9 | paired | -0.00752 | +0.00484 |
| 3 | threshold | 9 | paired | -0.03643 | -0.00173 |
| 3 | top_k | 9 | paired | -0.02162 | -0.01945 |
| 4 | – | 2 | paired | +0.00000 | +0.00000 |
| 5 | backward_elimination | 2 | paired | +0.07417 | -0.00749 |
| 5 | best_party | 2 | paired | +0.07417 | -0.00749 |
| 5 | cost_aware | 2 | paired | +0.07417 | -0.00749 |
| 5 | diversity_selection | 2 | paired | +0.07417 | -0.00749 |
| 5 | dynamic_selection | 2 | paired | +0.00018 | +0.00000 |
| 5 | equal_weights | 2 | paired | +0.00215 | +0.00010 |
| 5 | exhaustive_selection | 2 | paired | +0.07417 | -0.00749 |
| 5 | forward_selection | 2 | paired | +0.07417 | -0.00749 |
| 5 | learned_weights | 2 | paired | +0.03300 | +0.00005 |
| 5 | stacking | 2 | paired | +0.03649 | -0.00054 |
| 5 | threshold | 2 | paired | +0.07417 | -0.00749 |
| 5 | top_k | 2 | paired | +0.07417 | -0.00749 |
| 7 | – | 6 | paired | +0.06329 | -0.00602 |
| 8 | – | 9 | paired | -0.03900 | -0.01081 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02148 | +0.00642 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05968 | +0.00158 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05968 | +0.00158 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05968 | +0.00158 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05723 | +0.01507 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04125 | +0.01185 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00009 | +0.00202 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05968 | +0.00158 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00810 | -0.00561 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05968 | +0.00158 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05968 | +0.00158 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05777 | +0.00047 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06271 | -0.00544 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 385.7300 | – | backward_elimination 0.1121, best_party 0.1132, cost_aware 0.1093, diversity_selection 0.4158, dynamic_selection 0.5866, equal_weights 0.5863, exhaustive_selection 0.0984, forward_selection 0.0956, learned_weights 0.5757, stacking 0.6050, threshold 0.4988, top_k 0.0798 | 101011456 | – |
| 2 | – | – | 6.9423 | 0.5956 | – | – | – |
| 3 | – | – | 411.9064 | – | backward_elimination 0.4083, best_party 0.3544, cost_aware 0.3129, diversity_selection 0.3189, dynamic_selection 0.4875, equal_weights 0.5815, exhaustive_selection 0.4341, forward_selection 0.3423, learned_weights 0.5791, stacking 0.5492, threshold 0.4292, top_k 0.3334 | 93265920 | – |
| 4 | – | – | 0.0422 | 0.4237 | – | 14331904 | – |
| 5 | – | – | 87.2446 | – | backward_elimination 0.0928, best_party 0.0835, cost_aware 0.0948, diversity_selection 0.0918, dynamic_selection 0.5289, equal_weights 0.4889, exhaustive_selection 0.0820, forward_selection 0.0839, learned_weights 0.5682, stacking 0.5619, threshold 0.1078, top_k 0.1135 | 97988608 | – |
| 6 | – | – | 5.8842 | 0.5801 | – | – | – |
| 7 | – | – | 0.0309 | 0.1746 | – | 13340672 | – |
| 8 | – | – | 0.0413 | 0.2093 | – | 13328384 | – |
| 9 | – | – | 266.1468 | 0.7156 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

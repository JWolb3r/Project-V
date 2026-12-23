# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34799 | 0.54610 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34799 | 0.54610 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34799 | 0.54610 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34799 | 0.54610 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.23390 | 0.53954 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.31395 | 0.54947 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34799 | 0.54610 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34799 | 0.54610 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.31420 | 0.54918 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32136 | 0.54981 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34799 | 0.54610 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34799 | 0.54610 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34799 | 0.54610 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36654 | 0.56540 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36654 | 0.56540 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36654 | 0.56540 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36654 | 0.56540 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36654 | 0.56540 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.24362 | 0.54505 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30308 | 0.55889 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36654 | 0.56540 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36654 | 0.56540 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36245 | 0.56456 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36525 | 0.56505 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36654 | 0.56540 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36654 | 0.56540 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37904 | 0.57811 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37904 | 0.57811 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37904 | 0.57811 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37904 | 0.57811 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.24108 | 0.54425 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32407 | 0.57090 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37904 | 0.57811 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37904 | 0.57811 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37258 | 0.57806 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37327 | 0.57677 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37904 | 0.57811 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37904 | 0.57811 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.11438 | +0.00665 |
| 1 | best_party | 4 | paired | +0.11438 | +0.00665 |
| 1 | cost_aware | 4 | paired | +0.11438 | +0.00665 |
| 1 | diversity_selection | 4 | paired | +0.11438 | +0.00665 |
| 1 | dynamic_selection | 4 | paired | +0.00029 | +0.00010 |
| 1 | equal_weights | 4 | paired | +0.08034 | +0.01003 |
| 1 | exhaustive_selection | 4 | paired | +0.11438 | +0.00665 |
| 1 | forward_selection | 4 | paired | +0.11438 | +0.00665 |
| 1 | learned_weights | 4 | paired | +0.08060 | +0.00974 |
| 1 | stacking | 4 | paired | +0.08775 | +0.01037 |
| 1 | threshold | 4 | paired | +0.11438 | +0.00665 |
| 1 | top_k | 4 | paired | +0.11438 | +0.00665 |
| 3 | – | 4 | paired | +0.11438 | +0.00665 |
| 5 | – | 7 | paired | -0.15210 | -0.03746 |
| 6 | – | 2 | paired | +0.13206 | +0.02286 |
| 8 | backward_elimination | 2 | paired | +0.13206 | +0.02286 |
| 8 | best_party | 2 | paired | +0.13206 | +0.02286 |
| 8 | cost_aware | 2 | paired | +0.13206 | +0.02286 |
| 8 | diversity_selection | 2 | paired | +0.13206 | +0.02286 |
| 8 | dynamic_selection | 2 | paired | +0.00914 | +0.00251 |
| 8 | equal_weights | 2 | paired | +0.06860 | +0.01636 |
| 8 | exhaustive_selection | 2 | paired | +0.13206 | +0.02286 |
| 8 | forward_selection | 2 | paired | +0.13206 | +0.02286 |
| 8 | learned_weights | 2 | paired | +0.12797 | +0.02202 |
| 8 | stacking | 2 | paired | +0.13077 | +0.02251 |
| 8 | threshold | 2 | paired | +0.13206 | +0.02286 |
| 8 | top_k | 2 | paired | +0.13206 | +0.02286 |
| 9 | backward_elimination | 7 | paired | -0.00774 | -0.00262 |
| 9 | best_party | 7 | paired | -0.00774 | -0.00262 |
| 9 | cost_aware | 7 | paired | -0.00774 | -0.00262 |
| 9 | diversity_selection | 7 | paired | -0.00774 | -0.00262 |
| 9 | dynamic_selection | 7 | paired | -0.14570 | -0.03647 |
| 9 | equal_weights | 7 | paired | -0.06271 | -0.00982 |
| 9 | exhaustive_selection | 7 | paired | -0.00774 | -0.00262 |
| 9 | forward_selection | 7 | paired | -0.00774 | -0.00262 |
| 9 | learned_weights | 7 | paired | -0.01419 | -0.00267 |
| 9 | stacking | 7 | paired | -0.01351 | -0.00395 |
| 9 | threshold | 7 | paired | -0.00774 | -0.00262 |
| 9 | top_k | 7 | paired | -0.00774 | -0.00262 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07957 | +0.00897 |
| neural_network | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07957 | +0.00897 |
| neural_network | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07957 | +0.00897 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04542 | -0.01129 |
| neural_network | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06834 | +0.00965 |
| neural_network | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03145 | -0.00265 |
| neural_network | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07957 | +0.00897 |
| neural_network | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06479 | +0.00970 |
| neural_network | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02875 | +0.00552 |
| neural_network | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07957 | +0.00897 |
| neural_network | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07957 | +0.00897 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07957 | +0.00897 |
| neural_network | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07957 | +0.00897 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 150.9652 | – | backward_elimination 0.3602, best_party 0.3593, cost_aware 0.3740, diversity_selection 0.3148, dynamic_selection 0.5493, equal_weights 0.5888, exhaustive_selection 0.3660, forward_selection 0.3043, learned_weights 0.7074, stacking 0.6504, threshold 0.3008, top_k 0.3368 | 99639296 | – |
| 2 | – | – | 7.8676 | 0.6737 | – | – | – |
| 3 | – | – | 0.0492 | 0.3873 | – | 13852672 | – |
| 4 | – | – | 5.4333 | 0.4179 | – | – | – |
| 5 | – | – | 0.0336 | 0.4652 | – | 12423168 | – |
| 6 | – | – | 0.0360 | 0.4267 | – | 13877248 | – |
| 7 | – | – | 256.8423 | 0.6716 | – | – | – |
| 8 | – | – | 195.8590 | – | backward_elimination 0.2953, best_party 0.3385, cost_aware 0.3107, diversity_selection 0.3170, dynamic_selection 0.5178, equal_weights 0.4209, exhaustive_selection 0.3338, forward_selection 0.3121, learned_weights 0.5439, stacking 0.5744, threshold 0.3490, top_k 0.3455 | 92954624 | – |
| 9 | – | – | 147.2104 | – | backward_elimination 0.3322, best_party 0.3020, cost_aware 0.3042, diversity_selection 0.3723, dynamic_selection 0.5800, equal_weights 0.5948, exhaustive_selection 0.2161, forward_selection 0.1782, learned_weights 0.5525, stacking 0.5747, threshold 0.2144, top_k 0.2491 | 92635136 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

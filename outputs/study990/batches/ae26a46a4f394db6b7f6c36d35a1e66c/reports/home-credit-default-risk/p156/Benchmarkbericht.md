# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50488 | 0.91500 |
| 2 | home-credit-default-risk | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50488 | 0.91500 |
| 2 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50488 | 0.91500 |
| 2 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50488 | 0.91500 |
| 2 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50488 | 0.91500 |
| 2 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50488 | 0.91500 |
| 2 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49609 | 0.91703 |
| 2 | home-credit-default-risk | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50488 | 0.91500 |
| 3 | home-credit-default-risk | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50488 | 0.91500 |
| 4 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51884 | 0.91573 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51884 | 0.91573 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51884 | 0.91573 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51884 | 0.91573 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48367 | 0.91904 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51884 | 0.91573 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51884 | 0.91573 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50620 | 0.91696 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50963 | 0.91691 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48367 | 0.91904 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51884 | 0.91573 |
| 6 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 7 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51884 | 0.91573 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.02870 | +0.00332 |
| 2 | backward_elimination | 7 | paired | -0.00117 | -0.00320 |
| 2 | best_party | 7 | paired | -0.00117 | -0.00320 |
| 2 | cost_aware | 7 | paired | -0.00117 | -0.00320 |
| 2 | diversity_selection | 7 | paired | -0.00117 | -0.00320 |
| 2 | dynamic_selection | 7 | paired | -0.02708 | +0.00107 |
| 2 | equal_weights | 7 | paired | -0.02708 | +0.00107 |
| 2 | exhaustive_selection | 7 | paired | -0.00117 | -0.00320 |
| 2 | forward_selection | 7 | paired | -0.00117 | -0.00320 |
| 2 | learned_weights | 7 | paired | -0.02708 | +0.00107 |
| 2 | stacking | 7 | paired | -0.00996 | -0.00117 |
| 2 | threshold | 7 | paired | -0.02708 | +0.00107 |
| 2 | top_k | 7 | paired | -0.00117 | -0.00320 |
| 3 | – | 7 | paired | -0.00117 | -0.00320 |
| 5 | backward_elimination | 4 | paired | +0.01079 | -0.00171 |
| 5 | best_party | 4 | paired | +0.01079 | -0.00171 |
| 5 | cost_aware | 4 | paired | +0.01079 | -0.00171 |
| 5 | diversity_selection | 4 | paired | +0.01079 | -0.00171 |
| 5 | dynamic_selection | 4 | paired | -0.02908 | +0.00184 |
| 5 | equal_weights | 4 | paired | -0.02438 | +0.00161 |
| 5 | exhaustive_selection | 4 | paired | +0.01079 | -0.00171 |
| 5 | forward_selection | 4 | paired | +0.01079 | -0.00171 |
| 5 | learned_weights | 4 | paired | -0.00185 | -0.00047 |
| 5 | stacking | 4 | paired | +0.00158 | -0.00052 |
| 5 | threshold | 4 | paired | -0.02438 | +0.00161 |
| 5 | top_k | 4 | paired | +0.01079 | -0.00171 |
| 8 | backward_elimination | 6 | paired | -0.02870 | +0.00332 |
| 8 | best_party | 6 | paired | -0.02870 | +0.00332 |
| 8 | cost_aware | 6 | paired | -0.02870 | +0.00332 |
| 8 | diversity_selection | 6 | paired | -0.02870 | +0.00332 |
| 8 | dynamic_selection | 6 | paired | -0.02870 | +0.00332 |
| 8 | equal_weights | 6 | paired | -0.02870 | +0.00332 |
| 8 | exhaustive_selection | 6 | paired | -0.02870 | +0.00332 |
| 8 | forward_selection | 6 | paired | -0.02870 | +0.00332 |
| 8 | learned_weights | 6 | paired | -0.02870 | +0.00332 |
| 8 | stacking | 6 | paired | -0.02870 | +0.00332 |
| 8 | threshold | 6 | paired | -0.02870 | +0.00332 |
| 8 | top_k | 6 | paired | -0.02870 | +0.00332 |
| 9 | – | 4 | paired | +0.01079 | -0.00171 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00636 | -0.00053 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00636 | -0.00053 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00636 | -0.00053 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00636 | -0.00053 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00636 | -0.00053 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00636 | -0.00053 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01921 | +0.00131 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01236 | +0.00054 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02672 | +0.00200 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00636 | -0.00053 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02672 | +0.00200 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00636 | -0.00053 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1988 | 1.4231 | – | 7528448 | – |
| 2 | – | – | 334.5751 | – | backward_elimination 0.5091, best_party 0.8716, cost_aware 0.4975, diversity_selection 0.4024, dynamic_selection 1.3513, equal_weights 1.6546, exhaustive_selection 0.5732, forward_selection 0.5590, learned_weights 1.4462, stacking 0.9804, threshold 1.0309, top_k 0.9334 | 35385344 | – |
| 3 | – | – | 0.0806 | 0.6164 | – | 7372800 | – |
| 4 | – | – | 534.5064 | 2.0986 | – | – | – |
| 5 | – | – | 672.0918 | – | backward_elimination 0.9471, best_party 0.8628, cost_aware 0.8635, diversity_selection 0.4820, dynamic_selection 1.5174, equal_weights 1.2202, exhaustive_selection 1.0656, forward_selection 0.7190, learned_weights 1.1983, stacking 1.0686, threshold 0.8204, top_k 0.5560 | 21716992 | – |
| 6 | – | – | 487.6909 | 1.5556 | – | – | – |
| 7 | – | – | 588.1888 | 1.4858 | – | – | – |
| 8 | – | – | 381.8550 | – | backward_elimination 0.8946, best_party 0.9023, cost_aware 0.5792, diversity_selection 0.7505, dynamic_selection 1.5595, equal_weights 1.2312, exhaustive_selection 0.7216, forward_selection 0.7338, learned_weights 1.8254, stacking 1.4746, threshold 1.5524, top_k 0.4167 | 35565568 | – |
| 9 | – | – | 0.0904 | 0.7132 | – | 8204288 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

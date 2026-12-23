# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 1 | bank-marketing | neural_network | 456 | party_local / best_party (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62694 | 0.89273 |
| 1 | bank-marketing | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62694 | 0.89273 |
| 1 | bank-marketing | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62694 | 0.89273 |
| 1 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 1 | bank-marketing | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 1 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62694 | 0.89273 |
| 1 | bank-marketing | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62694 | 0.89273 |
| 1 | bank-marketing | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62694 | 0.89273 |
| 1 | bank-marketing | neural_network | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62694 | 0.89273 |
| 1 | bank-marketing | neural_network | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62694 | 0.89273 |
| 1 | bank-marketing | neural_network | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62694 | 0.89273 |
| 2 | bank-marketing | neural_network | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59032 | 0.88743 |
| 4 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 5 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59338 | 0.89119 |
| 6 | bank-marketing | neural_network | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59338 | 0.89119 |
| 6 | bank-marketing | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59338 | 0.89119 |
| 6 | bank-marketing | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59338 | 0.89119 |
| 6 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59338 | 0.89119 |
| 6 | bank-marketing | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59338 | 0.89119 |
| 6 | bank-marketing | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55321 | 0.88809 |
| 6 | bank-marketing | neural_network | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59173 | 0.89074 |
| 6 | bank-marketing | neural_network | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53407 | 0.88831 |
| 6 | bank-marketing | neural_network | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59338 | 0.89119 |
| 7 | bank-marketing | neural_network | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59032 | 0.88743 |
| 7 | bank-marketing | neural_network | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59032 | 0.88743 |
| 7 | bank-marketing | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59032 | 0.88743 |
| 7 | bank-marketing | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59032 | 0.88743 |
| 7 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48686 | 0.88455 |
| 7 | bank-marketing | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51159 | 0.88632 |
| 7 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59032 | 0.88743 |
| 7 | bank-marketing | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59032 | 0.88743 |
| 7 | bank-marketing | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54370 | 0.88842 |
| 7 | bank-marketing | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60697 | 0.89008 |
| 7 | bank-marketing | neural_network | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59032 | 0.88743 |
| 7 | bank-marketing | neural_network | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59032 | 0.88743 |
| 8 | bank-marketing | neural_network | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 9 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.00000 | +0.00000 |
| 1 | best_party | 5 | paired | +0.15801 | +0.00973 |
| 1 | cost_aware | 5 | paired | +0.15801 | +0.00973 |
| 1 | diversity_selection | 5 | paired | +0.15801 | +0.00973 |
| 1 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 1 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 1 | exhaustive_selection | 5 | paired | +0.15801 | +0.00973 |
| 1 | forward_selection | 5 | paired | +0.15801 | +0.00973 |
| 1 | learned_weights | 5 | paired | +0.15801 | +0.00973 |
| 1 | stacking | 5 | paired | +0.15801 | +0.00973 |
| 1 | threshold | 5 | paired | +0.15801 | +0.00973 |
| 1 | top_k | 5 | paired | +0.15801 | +0.00973 |
| 2 | – | 5 | paired | +0.00000 | +0.00000 |
| 3 | – | 9 | paired | -0.04353 | +0.01051 |
| 6 | backward_elimination | 4 | paired | -0.04428 | +0.01305 |
| 6 | best_party | 4 | paired | -0.04428 | +0.01305 |
| 6 | cost_aware | 4 | paired | -0.04428 | +0.01305 |
| 6 | diversity_selection | 4 | paired | -0.04428 | +0.01305 |
| 6 | dynamic_selection | 4 | paired | -0.16873 | +0.00487 |
| 6 | equal_weights | 4 | paired | -0.16873 | +0.00487 |
| 6 | exhaustive_selection | 4 | paired | -0.04428 | +0.01305 |
| 6 | forward_selection | 4 | paired | -0.04428 | +0.01305 |
| 6 | learned_weights | 4 | paired | -0.08446 | +0.00995 |
| 6 | stacking | 4 | paired | -0.04593 | +0.01261 |
| 6 | threshold | 4 | paired | -0.10359 | +0.01017 |
| 6 | top_k | 4 | paired | -0.04428 | +0.01305 |
| 7 | backward_elimination | 9 | paired | -0.04353 | +0.01051 |
| 7 | best_party | 9 | paired | -0.04353 | +0.01051 |
| 7 | cost_aware | 9 | paired | -0.04353 | +0.01051 |
| 7 | diversity_selection | 9 | paired | -0.04353 | +0.01051 |
| 7 | dynamic_selection | 9 | paired | -0.14699 | +0.00763 |
| 7 | equal_weights | 9 | paired | -0.12226 | +0.00940 |
| 7 | exhaustive_selection | 9 | paired | -0.04353 | +0.01051 |
| 7 | forward_selection | 9 | paired | -0.04353 | +0.01051 |
| 7 | learned_weights | 9 | paired | -0.09016 | +0.01150 |
| 7 | stacking | 9 | paired | -0.02688 | +0.01316 |
| 7 | threshold | 9 | paired | -0.04353 | +0.01051 |
| 7 | top_k | 9 | paired | -0.04353 | +0.01051 |
| 8 | – | 4 | paired | -0.16873 | +0.00487 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02340 | +0.01110 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02340 | +0.01110 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02927 | +0.00785 |
| neural_network | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02340 | +0.01110 |
| neural_network | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02840 | +0.01183 |
| neural_network | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07076 | +0.00512 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02340 | +0.01110 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00553 | +0.01039 |
| neural_network | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02340 | +0.01110 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09700 | +0.00476 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10524 | +0.00417 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02340 | +0.01110 |
| neural_network | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00363 | +0.01014 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.1911 | – | backward_elimination 0.0330, best_party 0.0280, cost_aware 0.0195, diversity_selection 0.0339, dynamic_selection 0.0818, equal_weights 0.0838, exhaustive_selection 0.0305, forward_selection 0.0288, learned_weights 0.0689, stacking 0.0776, threshold 0.0272, top_k 0.0360 | 5472256 | – |
| 2 | – | – | 0.0158 | 0.0309 | – | 1077248 | – |
| 3 | – | – | 0.0162 | 0.0331 | – | 69632 | – |
| 4 | – | – | 21.7048 | 0.0467 | – | – | – |
| 5 | – | – | 0.2928 | 0.0464 | – | – | – |
| 6 | – | – | 39.5825 | – | backward_elimination 0.0321, best_party 0.0320, cost_aware 0.0246, diversity_selection 0.0436, dynamic_selection 0.0980, equal_weights 0.0885, exhaustive_selection 0.0286, forward_selection 0.0315, learned_weights 0.0884, stacking 0.0801, threshold 0.0575, top_k 0.0304 | 5730304 | – |
| 7 | – | – | 56.3083 | – | backward_elimination 0.0357, best_party 0.0330, cost_aware 0.0290, diversity_selection 0.0303, dynamic_selection 0.0791, equal_weights 0.0803, exhaustive_selection 0.0280, forward_selection 0.0298, learned_weights 0.0725, stacking 0.0753, threshold 0.0312, top_k 0.0348 | 5431296 | – |
| 8 | – | – | 0.0163 | 0.0303 | – | 81920 | – |
| 9 | – | – | 21.5013 | 0.0566 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

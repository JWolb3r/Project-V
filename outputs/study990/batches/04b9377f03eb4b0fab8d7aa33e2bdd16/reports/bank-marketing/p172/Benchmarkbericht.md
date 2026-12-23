# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 456 | party_local / best_party (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57217 | 0.88212 |
| 2 | bank-marketing | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57217 | 0.88212 |
| 2 | bank-marketing | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57217 | 0.88212 |
| 2 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57217 | 0.88212 |
| 2 | bank-marketing | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57217 | 0.88212 |
| 2 | bank-marketing | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49141 | 0.88300 |
| 2 | bank-marketing | neural_network | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.55328 | 0.88444 |
| 2 | bank-marketing | neural_network | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57217 | 0.88212 |
| 2 | bank-marketing | neural_network | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57217 | 0.88212 |
| 3 | bank-marketing | neural_network | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50633 | 0.88157 |
| 4 | bank-marketing | neural_network | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 6 | bank-marketing | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62059 | 0.89041 |
| 6 | bank-marketing | neural_network | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62059 | 0.89041 |
| 6 | bank-marketing | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62059 | 0.89041 |
| 6 | bank-marketing | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62059 | 0.89041 |
| 6 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62059 | 0.89041 |
| 6 | bank-marketing | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62059 | 0.89041 |
| 6 | bank-marketing | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58728 | 0.89041 |
| 6 | bank-marketing | neural_network | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61198 | 0.88909 |
| 6 | bank-marketing | neural_network | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62059 | 0.89041 |
| 6 | bank-marketing | neural_network | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62059 | 0.89041 |
| 7 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 9 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.00000 | +0.00000 |
| 2 | backward_elimination | 7 | paired | +0.00000 | +0.00000 |
| 2 | best_party | 7 | paired | +0.10324 | -0.00088 |
| 2 | cost_aware | 7 | paired | +0.10324 | -0.00088 |
| 2 | diversity_selection | 7 | paired | +0.10324 | -0.00088 |
| 2 | dynamic_selection | 7 | paired | +0.00000 | +0.00000 |
| 2 | equal_weights | 7 | paired | +0.00000 | +0.00000 |
| 2 | exhaustive_selection | 7 | paired | +0.10324 | -0.00088 |
| 2 | forward_selection | 7 | paired | +0.10324 | -0.00088 |
| 2 | learned_weights | 7 | paired | +0.02247 | +0.00000 |
| 2 | stacking | 7 | paired | +0.08435 | +0.00144 |
| 2 | threshold | 7 | paired | +0.10324 | -0.00088 |
| 2 | top_k | 7 | paired | +0.10324 | -0.00088 |
| 3 | – | 5 | paired | -0.16873 | +0.00487 |
| 4 | backward_elimination | 5 | paired | -0.16873 | +0.00487 |
| 4 | best_party | 5 | paired | -0.16873 | +0.00487 |
| 4 | cost_aware | 5 | paired | -0.16873 | +0.00487 |
| 4 | diversity_selection | 5 | paired | -0.16873 | +0.00487 |
| 4 | dynamic_selection | 5 | paired | -0.16873 | +0.00487 |
| 4 | equal_weights | 5 | paired | -0.16873 | +0.00487 |
| 4 | exhaustive_selection | 5 | paired | -0.16873 | +0.00487 |
| 4 | forward_selection | 5 | paired | -0.16873 | +0.00487 |
| 4 | learned_weights | 5 | paired | -0.16873 | +0.00487 |
| 4 | stacking | 5 | paired | -0.13134 | +0.00343 |
| 4 | threshold | 5 | paired | -0.16873 | +0.00487 |
| 4 | top_k | 5 | paired | -0.16873 | +0.00487 |
| 6 | backward_elimination | 9 | paired | -0.01326 | +0.01349 |
| 6 | best_party | 9 | paired | -0.01326 | +0.01349 |
| 6 | cost_aware | 9 | paired | -0.01326 | +0.01349 |
| 6 | diversity_selection | 9 | paired | -0.01326 | +0.01349 |
| 6 | dynamic_selection | 9 | paired | -0.16492 | +0.00608 |
| 6 | equal_weights | 9 | paired | -0.16492 | +0.00608 |
| 6 | exhaustive_selection | 9 | paired | -0.01326 | +0.01349 |
| 6 | forward_selection | 9 | paired | -0.01326 | +0.01349 |
| 6 | learned_weights | 9 | paired | -0.04657 | +0.01349 |
| 6 | stacking | 9 | paired | -0.02187 | +0.01216 |
| 6 | threshold | 9 | paired | -0.01326 | +0.01349 |
| 6 | top_k | 9 | paired | -0.01326 | +0.01349 |
| 8 | – | 9 | paired | -0.16492 | +0.00608 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06428 | +0.00612 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02625 | +0.00582 |
| neural_network | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02625 | +0.00582 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02625 | +0.00582 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11122 | +0.00365 |
| neural_network | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11122 | +0.00365 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11122 | +0.00365 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06066 | +0.00612 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02625 | +0.00582 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02625 | +0.00582 |
| neural_network | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02295 | +0.00568 |
| neural_network | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02625 | +0.00582 |
| neural_network | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02625 | +0.00582 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0154 | 0.0290 | – | 28672 | – |
| 2 | – | – | 37.3274 | – | backward_elimination 0.0312, best_party 0.0167, cost_aware 0.0156, diversity_selection 0.0154, dynamic_selection 0.0884, equal_weights 0.1093, exhaustive_selection 0.0303, forward_selection 0.0216, learned_weights 0.1126, stacking 0.0876, threshold 0.0145, top_k 0.0137 | 6643712 | – |
| 3 | – | – | 0.0187 | 0.0330 | – | 425984 | – |
| 4 | – | – | 73.9627 | – | backward_elimination 0.0191, best_party 0.0222, cost_aware 0.0265, diversity_selection 0.0167, dynamic_selection 0.0906, equal_weights 0.0958, exhaustive_selection 0.0226, forward_selection 0.0161, learned_weights 0.0955, stacking 0.1171, threshold 0.1128, top_k 0.0174 | 5537792 | – |
| 5 | – | – | 29.4801 | 0.0695 | – | – | – |
| 6 | – | – | 52.1241 | – | backward_elimination 0.0198, best_party 0.0407, cost_aware 0.0286, diversity_selection 0.0174, dynamic_selection 0.0875, equal_weights 0.1120, exhaustive_selection 0.0239, forward_selection 0.0297, learned_weights 0.1114, stacking 0.1197, threshold 0.0193, top_k 0.0174 | 5283840 | – |
| 7 | – | – | 0.3859 | 0.0625 | – | – | – |
| 8 | – | – | 0.0169 | 0.0298 | – | 991232 | – |
| 9 | – | – | 26.2553 | 0.0647 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

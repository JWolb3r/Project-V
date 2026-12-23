# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31920 | 0.67306 |
| 1 | forest-cover-type | linear_svm | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31920 | 0.67306 |
| 1 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31920 | 0.67306 |
| 1 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30660 | 0.67257 |
| 1 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31492 | 0.67290 |
| 1 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27825 | 0.65405 |
| 1 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31920 | 0.67306 |
| 1 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31920 | 0.67306 |
| 1 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31498 | 0.67331 |
| 1 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49657 | 0.70547 |
| 1 | forest-cover-type | linear_svm | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31920 | 0.67306 |
| 1 | forest-cover-type | linear_svm | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31920 | 0.67306 |
| 2 | forest-cover-type | linear_svm | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31920 | 0.67306 |
| 3 | forest-cover-type | linear_svm | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30898 | 0.61141 |
| 4 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 5 | forest-cover-type | linear_svm | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.25722 | 0.54825 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37790 | 0.68953 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37790 | 0.68953 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37790 | 0.68953 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37790 | 0.68953 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30054 | 0.67244 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28881 | 0.66213 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37790 | 0.68953 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37790 | 0.68953 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37786 | 0.68956 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49599 | 0.70515 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37790 | 0.68953 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37790 | 0.68953 |
| 7 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35232 | 0.67436 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35232 | 0.67436 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35232 | 0.67436 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35232 | 0.67436 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29999 | 0.66065 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27129 | 0.63969 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35232 | 0.67436 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35232 | 0.67436 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32583 | 0.68047 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48290 | 0.71685 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35232 | 0.67436 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35232 | 0.67436 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.17792 | -0.04115 |
| 1 | best_party | 4 | paired | -0.17792 | -0.04115 |
| 1 | cost_aware | 4 | paired | -0.17792 | -0.04115 |
| 1 | diversity_selection | 4 | paired | -0.19052 | -0.04164 |
| 1 | dynamic_selection | 4 | paired | -0.18220 | -0.04132 |
| 1 | equal_weights | 4 | paired | -0.21888 | -0.06016 |
| 1 | exhaustive_selection | 4 | paired | -0.17792 | -0.04115 |
| 1 | forward_selection | 4 | paired | -0.17792 | -0.04115 |
| 1 | learned_weights | 4 | paired | -0.18214 | -0.04090 |
| 1 | stacking | 4 | paired | -0.00056 | -0.00874 |
| 1 | threshold | 4 | paired | -0.17792 | -0.04115 |
| 1 | top_k | 4 | paired | -0.17792 | -0.04115 |
| 2 | – | 4 | paired | -0.17792 | -0.04115 |
| 3 | – | 9 | paired | -0.18576 | -0.10350 |
| 5 | – | 7 | paired | -0.24380 | -0.16391 |
| 6 | backward_elimination | 7 | paired | -0.12313 | -0.02263 |
| 6 | best_party | 7 | paired | -0.12313 | -0.02263 |
| 6 | cost_aware | 7 | paired | -0.12313 | -0.02263 |
| 6 | diversity_selection | 7 | paired | -0.12313 | -0.02263 |
| 6 | dynamic_selection | 7 | paired | -0.20049 | -0.03972 |
| 6 | equal_weights | 7 | paired | -0.21221 | -0.05003 |
| 6 | exhaustive_selection | 7 | paired | -0.12313 | -0.02263 |
| 6 | forward_selection | 7 | paired | -0.12313 | -0.02263 |
| 6 | learned_weights | 7 | paired | -0.12316 | -0.02260 |
| 6 | stacking | 7 | paired | -0.00503 | -0.00701 |
| 6 | threshold | 7 | paired | -0.12313 | -0.02263 |
| 6 | top_k | 7 | paired | -0.12313 | -0.02263 |
| 8 | backward_elimination | 9 | paired | -0.14243 | -0.04055 |
| 8 | best_party | 9 | paired | -0.14243 | -0.04055 |
| 8 | cost_aware | 9 | paired | -0.14243 | -0.04055 |
| 8 | diversity_selection | 9 | paired | -0.14243 | -0.04055 |
| 8 | dynamic_selection | 9 | paired | -0.19475 | -0.05427 |
| 8 | equal_weights | 9 | paired | -0.22345 | -0.07522 |
| 8 | exhaustive_selection | 9 | paired | -0.14243 | -0.04055 |
| 8 | forward_selection | 9 | paired | -0.14243 | -0.04055 |
| 8 | learned_weights | 9 | paired | -0.16891 | -0.03444 |
| 8 | stacking | 9 | paired | -0.01184 | +0.00194 |
| 8 | threshold | 9 | paired | -0.14243 | -0.04055 |
| 8 | top_k | 9 | paired | -0.14243 | -0.04055 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14782 | -0.03478 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14782 | -0.03478 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14782 | -0.03478 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14782 | -0.03478 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.21818 | -0.06181 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14782 | -0.03478 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00581 | -0.00461 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14782 | -0.03478 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15203 | -0.03494 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15807 | -0.03265 |
| linear_svm | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20249 | -0.10285 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19248 | -0.04510 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14782 | -0.03478 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 53.7784 | – | backward_elimination 0.0911, best_party 0.0822, cost_aware 0.0807, diversity_selection 0.1495, dynamic_selection 0.2371, equal_weights 0.2183, exhaustive_selection 0.0783, forward_selection 0.0780, learned_weights 0.2190, stacking 0.2259, threshold 0.0787, top_k 0.0812 | – | – |
| 2 | – | – | 0.0337 | 0.1575 | – | – | – |
| 3 | – | – | 0.0417 | 0.1632 | – | – | – |
| 4 | – | – | 106.8219 | 0.1829 | – | – | – |
| 5 | – | – | 0.0340 | 0.1611 | – | – | – |
| 6 | – | – | 49.0557 | – | backward_elimination 0.0848, best_party 0.0781, cost_aware 0.0779, diversity_selection 0.0780, dynamic_selection 0.2461, equal_weights 0.2311, exhaustive_selection 0.0786, forward_selection 0.0793, learned_weights 0.2381, stacking 0.2417, threshold 0.0799, top_k 0.0995 | – | – |
| 7 | – | – | 113.0261 | 0.2111 | – | – | – |
| 8 | – | – | 46.2526 | – | backward_elimination 0.0851, best_party 0.0786, cost_aware 0.0776, diversity_selection 0.0786, dynamic_selection 0.2342, equal_weights 0.2240, exhaustive_selection 0.0800, forward_selection 0.0792, learned_weights 0.2236, stacking 0.2229, threshold 0.0778, top_k 0.0825 | – | – |
| 9 | – | – | 110.8408 | 0.1873 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

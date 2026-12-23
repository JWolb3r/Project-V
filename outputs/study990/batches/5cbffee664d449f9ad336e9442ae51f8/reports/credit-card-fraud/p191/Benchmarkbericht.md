# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88570 | 0.99949 |
| 1 | credit-card-fraud | knn | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88570 | 0.99949 |
| 1 | credit-card-fraud | knn | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88570 | 0.99949 |
| 1 | credit-card-fraud | knn | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88570 | 0.99949 |
| 1 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80537 | 0.99926 |
| 1 | credit-card-fraud | knn | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88570 | 0.99949 |
| 1 | credit-card-fraud | knn | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88570 | 0.99949 |
| 1 | credit-card-fraud | knn | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | knn | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89013 | 0.99953 |
| 1 | credit-card-fraud | knn | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87487 | 0.99947 |
| 1 | credit-card-fraud | knn | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88570 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88570 | 0.99949 |
| 3 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 4 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 6 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 6 | credit-card-fraud | knn | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 6 | credit-card-fraud | knn | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 6 | credit-card-fraud | knn | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 6 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83019 | 0.99933 |
| 6 | credit-card-fraud | knn | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 6 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 6 | credit-card-fraud | knn | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 6 | credit-card-fraud | knn | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 6 | credit-card-fraud | knn | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 6 | credit-card-fraud | knn | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | knn | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | knn | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.78282 | 0.99919 |
| 9 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 9 | credit-card-fraud | knn | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.01262 | -0.00005 |
| 1 | best_party | 4 | paired | -0.01262 | -0.00005 |
| 1 | cost_aware | 4 | paired | -0.01262 | -0.00005 |
| 1 | diversity_selection | 4 | paired | -0.01262 | -0.00005 |
| 1 | dynamic_selection | 4 | paired | -0.09295 | -0.00028 |
| 1 | equal_weights | 4 | paired | -0.05638 | -0.00018 |
| 1 | exhaustive_selection | 4 | paired | -0.01262 | -0.00005 |
| 1 | forward_selection | 4 | paired | -0.01262 | -0.00005 |
| 1 | learned_weights | 4 | paired | +0.00314 | +0.00002 |
| 1 | stacking | 4 | paired | -0.00820 | -0.00002 |
| 1 | threshold | 4 | paired | -0.02346 | -0.00007 |
| 1 | top_k | 4 | paired | -0.01262 | -0.00005 |
| 2 | – | 4 | paired | -0.01262 | -0.00005 |
| 6 | backward_elimination | 3 | paired | +0.00156 | +0.00000 |
| 6 | best_party | 3 | paired | +0.00156 | +0.00000 |
| 6 | cost_aware | 3 | paired | +0.00156 | +0.00000 |
| 6 | diversity_selection | 3 | paired | +0.00156 | +0.00000 |
| 6 | dynamic_selection | 3 | paired | -0.06813 | -0.00021 |
| 6 | equal_weights | 3 | paired | -0.01320 | -0.00004 |
| 6 | exhaustive_selection | 3 | paired | +0.00156 | +0.00000 |
| 6 | forward_selection | 3 | paired | +0.00156 | +0.00000 |
| 6 | learned_weights | 3 | paired | +0.01243 | +0.00005 |
| 6 | stacking | 3 | paired | -0.01320 | -0.00004 |
| 6 | threshold | 3 | paired | +0.00314 | +0.00002 |
| 6 | top_k | 3 | paired | +0.00156 | +0.00000 |
| 7 | – | 5 | paired | -0.03712 | -0.00012 |
| 8 | – | 3 | paired | -0.11551 | -0.00035 |
| 9 | backward_elimination | 5 | paired | -0.03712 | -0.00012 |
| 9 | best_party | 5 | paired | -0.03712 | -0.00012 |
| 9 | cost_aware | 5 | paired | -0.03712 | -0.00012 |
| 9 | diversity_selection | 5 | paired | -0.03712 | -0.00012 |
| 9 | dynamic_selection | 5 | paired | -0.05065 | -0.00016 |
| 9 | equal_weights | 5 | paired | -0.03406 | -0.00011 |
| 9 | exhaustive_selection | 5 | paired | -0.03712 | -0.00012 |
| 9 | forward_selection | 5 | paired | -0.03712 | -0.00012 |
| 9 | learned_weights | 5 | paired | -0.03406 | -0.00011 |
| 9 | stacking | 5 | paired | -0.03949 | -0.00012 |
| 9 | threshold | 5 | paired | -0.03406 | -0.00011 |
| 9 | top_k | 5 | paired | -0.03712 | -0.00012 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02030 | -0.00006 |
| knn | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05508 | -0.00018 |
| knn | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03454 | -0.00011 |
| knn | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01812 | -0.00005 |
| knn | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01606 | -0.00006 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01606 | -0.00006 |
| knn | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01606 | -0.00006 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01606 | -0.00006 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07058 | -0.00022 |
| knn | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01606 | -0.00006 |
| knn | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00616 | -0.00001 |
| knn | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01606 | -0.00006 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01606 | -0.00006 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.0138 | – | backward_elimination 29.5932, best_party 27.0061, cost_aware 25.6640, diversity_selection 28.4372, dynamic_selection 180.4965, equal_weights 198.4936, exhaustive_selection 43.1094, forward_selection 44.3679, learned_weights 201.8408, stacking 197.0177, threshold 123.0990, top_k 42.8816 | 10059776 | – |
| 2 | – | – | 0.3471 | 35.6613 | – | 6053888 | – |
| 3 | – | – | 0.6421 | 45.6855 | – | – | – |
| 4 | – | – | 0.7263 | 45.7116 | – | – | – |
| 5 | – | – | 0.5891 | 44.4211 | – | – | – |
| 6 | – | – | 6.5866 | – | backward_elimination 56.1583, best_party 56.2443, cost_aware 63.4836, diversity_selection 53.2823, dynamic_selection 161.1296, equal_weights 157.6716, exhaustive_selection 55.4123, forward_selection 57.1764, learned_weights 174.0311, stacking 172.7083, threshold 127.8136, top_k 59.1935 | 9146368 | – |
| 7 | – | – | 0.3002 | 35.2556 | – | 5861376 | – |
| 8 | – | – | 0.2924 | 27.4194 | – | 9449472 | – |
| 9 | – | – | 6.0496 | – | backward_elimination 68.0432, best_party 61.1141, cost_aware 59.5524, diversity_selection 56.5565, dynamic_selection 160.9098, equal_weights 160.4882, exhaustive_selection 58.9495, forward_selection 67.2759, learned_weights 167.0978, stacking 158.3509, threshold 150.8221, top_k 53.7814 | 9777152 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

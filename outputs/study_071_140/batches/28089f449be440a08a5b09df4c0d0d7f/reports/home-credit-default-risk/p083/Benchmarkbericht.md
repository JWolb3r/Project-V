# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | random_forest | 42 | central | identity / 1 | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49983 | 0.91867 |
| 2 | home-credit-default-risk | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | random_forest | 456 | central | identity / 1 | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | random_forest | 123 | central | identity / 1 | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50360 | 0.91955 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 9 | home-credit-default-risk | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50831 | 0.91900 |
| 9 | home-credit-default-risk | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00000 | +0.00000 |
| 2 | best_party | 1 | paired | +0.00000 | +0.00000 |
| 2 | cost_aware | 1 | paired | +0.00000 | +0.00000 |
| 2 | diversity_selection | 1 | paired | +0.00000 | +0.00000 |
| 2 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 2 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 2 | exhaustive_selection | 1 | paired | +0.00000 | +0.00000 |
| 2 | forward_selection | 1 | paired | +0.00000 | +0.00000 |
| 2 | learned_weights | 1 | paired | +0.00000 | +0.00000 |
| 2 | stacking | 1 | paired | +0.02086 | -0.00060 |
| 2 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 2 | top_k | 1 | paired | +0.00000 | +0.00000 |
| 3 | – | 6 | paired | +0.00000 | +0.00000 |
| 4 | – | 5 | paired | +0.00000 | +0.00000 |
| 7 | backward_elimination | 5 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 5 | paired | +0.00000 | +0.00000 |
| 7 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 7 | diversity_selection | 5 | paired | +0.00000 | +0.00000 |
| 7 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 7 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 7 | exhaustive_selection | 5 | paired | +0.00000 | +0.00000 |
| 7 | forward_selection | 5 | paired | +0.00000 | +0.00000 |
| 7 | learned_weights | 5 | paired | +0.00000 | +0.00000 |
| 7 | stacking | 5 | paired | +0.02463 | +0.00028 |
| 7 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 7 | top_k | 5 | paired | +0.00000 | +0.00000 |
| 8 | – | 1 | paired | -0.00000 | -0.00002 |
| 9 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 6 | paired | +0.02934 | -0.00028 |
| 9 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 6 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02494 | -0.00020 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00000 | -0.00001 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.3111 | 0.5984 | – | – | – |
| 2 | – | – | 42.5832 | – | backward_elimination 0.3318, best_party 0.3204, cost_aware 0.3135, diversity_selection 0.3224, dynamic_selection 1.6489, equal_weights 1.5884, exhaustive_selection 0.3077, forward_selection 0.3113, learned_weights 1.6008, stacking 1.5893, threshold 1.5711, top_k 0.3079 | – | – |
| 3 | – | – | 0.0261 | 0.2684 | – | – | – |
| 4 | – | – | 0.0284 | 0.3178 | – | – | – |
| 5 | – | – | 21.5233 | 0.6273 | – | – | – |
| 6 | – | – | 21.3187 | 0.6106 | – | – | – |
| 7 | – | – | 43.5381 | – | backward_elimination 0.2626, best_party 0.2601, cost_aware 0.2575, diversity_selection 0.2530, dynamic_selection 1.6036, equal_weights 1.6051, exhaustive_selection 0.2562, forward_selection 0.2462, learned_weights 1.6285, stacking 1.6150, threshold 1.5934, top_k 0.2588 | – | – |
| 8 | – | – | 0.0325 | 0.3512 | – | – | – |
| 9 | – | – | 42.7149 | – | backward_elimination 0.2008, best_party 0.1990, cost_aware 0.2053, diversity_selection 0.4871, dynamic_selection 1.5720, equal_weights 1.5636, exhaustive_selection 0.2034, forward_selection 0.2071, learned_weights 1.6044, stacking 1.5878, threshold 1.5648, top_k 0.2054 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

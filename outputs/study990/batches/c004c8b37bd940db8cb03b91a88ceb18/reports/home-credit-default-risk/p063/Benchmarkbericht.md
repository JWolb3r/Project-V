# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | random_forest | 123 | central | identity / 1 | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49983 | 0.91903 |
| 3 | home-credit-default-risk | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | random_forest | 42 | central | identity / 1 | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50432 | 0.91955 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | random_forest | 456 | central | identity / 1 | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50283 | 0.91916 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | +0.00000 | +0.00000 |
| 3 | backward_elimination | 1 | paired | +0.00000 | +0.00000 |
| 3 | best_party | 1 | paired | +0.00000 | +0.00000 |
| 3 | cost_aware | 1 | paired | +0.00000 | +0.00000 |
| 3 | diversity_selection | 1 | paired | +0.00000 | +0.00000 |
| 3 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 3 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 3 | exhaustive_selection | 1 | paired | +0.00000 | +0.00000 |
| 3 | forward_selection | 1 | paired | +0.00000 | +0.00000 |
| 3 | learned_weights | 1 | paired | +0.00000 | +0.00000 |
| 3 | stacking | 1 | paired | +0.02086 | -0.00024 |
| 3 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 3 | top_k | 1 | paired | +0.00000 | +0.00000 |
| 4 | – | 5 | paired | +0.00000 | +0.00000 |
| 6 | – | 1 | paired | -0.00000 | -0.00002 |
| 7 | backward_elimination | 8 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 8 | paired | +0.00000 | +0.00000 |
| 7 | cost_aware | 8 | paired | +0.00000 | +0.00000 |
| 7 | diversity_selection | 8 | paired | +0.00000 | +0.00000 |
| 7 | dynamic_selection | 8 | paired | +0.00000 | +0.00000 |
| 7 | equal_weights | 8 | paired | +0.00000 | +0.00000 |
| 7 | exhaustive_selection | 8 | paired | +0.00000 | +0.00000 |
| 7 | forward_selection | 8 | paired | +0.00000 | +0.00000 |
| 7 | learned_weights | 8 | paired | +0.00000 | +0.00000 |
| 7 | stacking | 8 | paired | +0.02535 | +0.00028 |
| 7 | threshold | 8 | paired | +0.00000 | +0.00000 |
| 7 | top_k | 8 | paired | +0.00000 | +0.00000 |
| 9 | backward_elimination | 5 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 5 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 5 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 5 | paired | +0.02386 | -0.00011 |
| 9 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 5 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00000 | -0.00001 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02336 | -0.00003 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 59.3007 | 2.0236 | – | – | – |
| 2 | – | – | 0.2185 | 1.7198 | – | 5701632 | – |
| 3 | – | – | 75.5293 | – | backward_elimination 1.4255, best_party 1.4307, cost_aware 1.3298, diversity_selection 2.7275, dynamic_selection 2.7173, equal_weights 2.7202, exhaustive_selection 1.3928, forward_selection 1.3948, learned_weights 2.6377, stacking 2.7473, threshold 2.8289, top_k 1.3010 | 32923648 | – |
| 4 | – | – | 0.2404 | 1.6902 | – | 7946240 | – |
| 5 | – | – | 69.0063 | 2.6838 | – | – | – |
| 6 | – | – | 0.2095 | 1.4898 | – | 5816320 | – |
| 7 | – | – | 80.8698 | – | backward_elimination 1.3460, best_party 1.3506, cost_aware 1.3964, diversity_selection 1.4725, dynamic_selection 2.7777, equal_weights 2.6881, exhaustive_selection 1.3832, forward_selection 1.3792, learned_weights 2.5580, stacking 2.7735, threshold 2.7450, top_k 1.4405 | 29409280 | – |
| 8 | – | – | 57.7962 | 2.1680 | – | – | – |
| 9 | – | – | 86.3079 | – | backward_elimination 1.3031, best_party 1.3229, cost_aware 1.2579, diversity_selection 1.2939, dynamic_selection 2.6527, equal_weights 2.6252, exhaustive_selection 1.4331, forward_selection 1.3273, learned_weights 2.7027, stacking 2.5861, threshold 2.5819, top_k 1.2614 | 18944000 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

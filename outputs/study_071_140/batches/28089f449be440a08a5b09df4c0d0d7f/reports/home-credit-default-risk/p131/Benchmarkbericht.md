# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48017 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48137 | 0.91926 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48137 | 0.91926 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48137 | 0.91926 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48137 | 0.91926 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48137 | 0.91926 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51139 | 0.91887 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48137 | 0.91926 |
| 3 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48832 | 0.91947 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48832 | 0.91947 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48832 | 0.91947 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48832 | 0.91947 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48832 | 0.91947 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48832 | 0.91947 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48242 | 0.91945 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51791 | 0.91906 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48832 | 0.91947 |
| 5 | home-credit-default-risk | xgboost | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 6 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 7 | home-credit-default-risk | xgboost | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48964 | 0.91939 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48964 | 0.91939 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48964 | 0.91939 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48964 | 0.91939 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48964 | 0.91939 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48241 | 0.91942 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51823 | 0.91880 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48964 | 0.91939 |
| 9 | home-credit-default-risk | xgboost | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.01687 | -0.00011 |
| 2 | best_party | 6 | paired | -0.01568 | -0.00013 |
| 2 | cost_aware | 6 | paired | -0.01568 | -0.00013 |
| 2 | diversity_selection | 6 | paired | -0.01568 | -0.00013 |
| 2 | dynamic_selection | 6 | paired | -0.01808 | -0.00011 |
| 2 | equal_weights | 6 | paired | -0.01808 | -0.00011 |
| 2 | exhaustive_selection | 6 | paired | -0.01568 | -0.00013 |
| 2 | forward_selection | 6 | paired | -0.01568 | -0.00013 |
| 2 | learned_weights | 6 | paired | -0.01808 | -0.00011 |
| 2 | stacking | 6 | paired | +0.01435 | -0.00052 |
| 2 | threshold | 6 | paired | -0.01808 | -0.00011 |
| 2 | top_k | 6 | paired | -0.01568 | -0.00013 |
| 4 | backward_elimination | 1 | paired | -0.00702 | -0.00028 |
| 4 | best_party | 1 | paired | -0.00702 | -0.00028 |
| 4 | cost_aware | 1 | paired | -0.00702 | -0.00028 |
| 4 | diversity_selection | 1 | paired | -0.00702 | -0.00028 |
| 4 | dynamic_selection | 1 | paired | -0.01637 | -0.00047 |
| 4 | equal_weights | 1 | paired | -0.01637 | -0.00047 |
| 4 | exhaustive_selection | 1 | paired | -0.00702 | -0.00028 |
| 4 | forward_selection | 1 | paired | -0.00702 | -0.00028 |
| 4 | learned_weights | 1 | paired | -0.01292 | -0.00029 |
| 4 | stacking | 1 | paired | +0.02257 | -0.00068 |
| 4 | threshold | 1 | paired | -0.01637 | -0.00047 |
| 4 | top_k | 1 | paired | -0.00702 | -0.00028 |
| 5 | – | 3 | paired | -0.01702 | -0.00031 |
| 7 | – | 6 | paired | -0.01767 | -0.00010 |
| 8 | backward_elimination | 3 | paired | -0.01702 | -0.00031 |
| 8 | best_party | 3 | paired | -0.00676 | -0.00021 |
| 8 | cost_aware | 3 | paired | -0.00676 | -0.00021 |
| 8 | diversity_selection | 3 | paired | -0.00676 | -0.00021 |
| 8 | dynamic_selection | 3 | paired | -0.01743 | -0.00033 |
| 8 | equal_weights | 3 | paired | -0.01743 | -0.00033 |
| 8 | exhaustive_selection | 3 | paired | -0.00676 | -0.00021 |
| 8 | forward_selection | 3 | paired | -0.00676 | -0.00021 |
| 8 | learned_weights | 3 | paired | -0.01399 | -0.00018 |
| 8 | stacking | 3 | paired | +0.02183 | -0.00080 |
| 8 | threshold | 3 | paired | -0.01743 | -0.00033 |
| 8 | top_k | 3 | paired | -0.00676 | -0.00021 |
| 9 | – | 1 | paired | -0.01637 | -0.00049 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01959 | -0.00067 |
| xgboost | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00982 | -0.00021 |
| xgboost | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01702 | -0.00030 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01364 | -0.00023 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00982 | -0.00021 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00982 | -0.00021 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01499 | -0.00020 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00982 | -0.00021 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00982 | -0.00021 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00982 | -0.00021 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.6386 | 0.4442 | – | – | – |
| 2 | – | – | 7.2284 | – | backward_elimination 0.2214, best_party 0.2189, cost_aware 0.1941, diversity_selection 0.1943, dynamic_selection 0.5610, equal_weights 0.5412, exhaustive_selection 0.1941, forward_selection 0.1840, learned_weights 0.5328, stacking 0.6009, threshold 0.5468, top_k 0.1832 | – | – |
| 3 | – | – | 9.7653 | 0.4100 | – | – | – |
| 4 | – | – | 7.0939 | – | backward_elimination 0.1896, best_party 0.1884, cost_aware 0.1955, diversity_selection 0.1854, dynamic_selection 0.5609, equal_weights 0.5936, exhaustive_selection 0.1925, forward_selection 0.1859, learned_weights 0.5678, stacking 0.5567, threshold 0.5736, top_k 0.2071 | – | – |
| 5 | – | – | 0.0187 | 0.3450 | – | – | – |
| 6 | – | – | 10.0423 | 0.4074 | – | – | – |
| 7 | – | – | 0.0186 | 0.2400 | – | – | – |
| 8 | – | – | 7.0747 | – | backward_elimination 0.1909, best_party 0.1931, cost_aware 0.2010, diversity_selection 0.1945, dynamic_selection 0.5694, equal_weights 0.5638, exhaustive_selection 0.1929, forward_selection 0.1962, learned_weights 0.5590, stacking 0.5338, threshold 0.5573, top_k 0.1970 | – | – |
| 9 | – | – | 0.0210 | 0.2972 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

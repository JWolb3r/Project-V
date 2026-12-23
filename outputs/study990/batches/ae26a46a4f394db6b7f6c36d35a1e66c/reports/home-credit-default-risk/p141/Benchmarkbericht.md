# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48306 | 0.91896 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48306 | 0.91896 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48306 | 0.91896 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48306 | 0.91896 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48306 | 0.91896 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48306 | 0.91896 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91922 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50681 | 0.91828 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48306 | 0.91896 |
| 2 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 3 | home-credit-default-risk | xgboost | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 5 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48218 | 0.91930 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48218 | 0.91930 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48218 | 0.91930 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48218 | 0.91930 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48218 | 0.91930 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48218 | 0.91930 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50865 | 0.91898 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48218 | 0.91930 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48434 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48434 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48434 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48434 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48434 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48434 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47979 | 0.91934 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51217 | 0.91926 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48434 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.01399 | -0.00042 |
| 1 | best_party | 5 | paired | -0.01399 | -0.00042 |
| 1 | cost_aware | 5 | paired | -0.01399 | -0.00042 |
| 1 | diversity_selection | 5 | paired | -0.01399 | -0.00042 |
| 1 | dynamic_selection | 5 | paired | -0.01808 | -0.00011 |
| 1 | equal_weights | 5 | paired | -0.01808 | -0.00011 |
| 1 | exhaustive_selection | 5 | paired | -0.01399 | -0.00042 |
| 1 | forward_selection | 5 | paired | -0.01399 | -0.00042 |
| 1 | learned_weights | 5 | paired | -0.01809 | -0.00016 |
| 1 | stacking | 5 | paired | +0.00976 | -0.00111 |
| 1 | threshold | 5 | paired | -0.01808 | -0.00011 |
| 1 | top_k | 5 | paired | -0.01399 | -0.00042 |
| 3 | – | 5 | paired | -0.01768 | -0.00011 |
| 6 | backward_elimination | 2 | paired | -0.01316 | -0.00044 |
| 6 | best_party | 2 | paired | -0.01316 | -0.00044 |
| 6 | cost_aware | 2 | paired | -0.01316 | -0.00044 |
| 6 | diversity_selection | 2 | paired | -0.01316 | -0.00044 |
| 6 | dynamic_selection | 2 | paired | -0.01637 | -0.00047 |
| 6 | equal_weights | 2 | paired | -0.01637 | -0.00047 |
| 6 | exhaustive_selection | 2 | paired | -0.01316 | -0.00044 |
| 6 | forward_selection | 2 | paired | -0.01316 | -0.00044 |
| 6 | learned_weights | 2 | paired | -0.01637 | -0.00047 |
| 6 | stacking | 2 | paired | +0.01331 | -0.00076 |
| 6 | threshold | 2 | paired | -0.01637 | -0.00047 |
| 6 | top_k | 2 | paired | -0.01316 | -0.00044 |
| 7 | backward_elimination | 4 | paired | -0.01206 | -0.00033 |
| 7 | best_party | 4 | paired | -0.01206 | -0.00033 |
| 7 | cost_aware | 4 | paired | -0.01206 | -0.00033 |
| 7 | diversity_selection | 4 | paired | -0.01206 | -0.00033 |
| 7 | dynamic_selection | 4 | paired | -0.01743 | -0.00033 |
| 7 | equal_weights | 4 | paired | -0.01743 | -0.00033 |
| 7 | exhaustive_selection | 4 | paired | -0.01206 | -0.00033 |
| 7 | forward_selection | 4 | paired | -0.01206 | -0.00033 |
| 7 | learned_weights | 4 | paired | -0.01661 | -0.00026 |
| 7 | stacking | 4 | paired | +0.01577 | -0.00034 |
| 7 | threshold | 4 | paired | -0.01743 | -0.00033 |
| 7 | top_k | 4 | paired | -0.01206 | -0.00033 |
| 8 | – | 2 | paired | -0.01637 | -0.00047 |
| 9 | – | 4 | paired | -0.01743 | -0.00034 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01295 | -0.00074 |
| xgboost | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01307 | -0.00040 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01307 | -0.00040 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01307 | -0.00040 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01307 | -0.00040 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01702 | -0.00030 |
| xgboost | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01307 | -0.00040 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01307 | -0.00040 |
| xgboost | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01716 | -0.00031 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01307 | -0.00040 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 17.7669 | – | backward_elimination 0.5767, best_party 0.5337, cost_aware 0.7323, diversity_selection 0.5454, dynamic_selection 3.5646, equal_weights 3.6064, exhaustive_selection 0.7954, forward_selection 1.2060, learned_weights 3.4412, stacking 3.8189, threshold 3.5939, top_k 0.5331 | 15847424 | – |
| 2 | – | – | 20.2382 | 1.2854 | – | – | – |
| 3 | – | – | 0.0855 | 0.6778 | – | 7401472 | – |
| 4 | – | – | 18.0398 | 1.1954 | – | – | – |
| 5 | – | – | 17.8860 | 1.3469 | – | – | – |
| 6 | – | – | 21.8731 | – | backward_elimination 0.9341, best_party 0.8823, cost_aware 0.7926, diversity_selection 0.6519, dynamic_selection 4.7432, equal_weights 3.0706, exhaustive_selection 1.0070, forward_selection 0.5901, learned_weights 4.3850, stacking 4.4399, threshold 4.0082, top_k 0.6331 | 30228480 | – |
| 7 | – | – | 15.1325 | – | backward_elimination 0.5414, best_party 0.4639, cost_aware 0.9227, diversity_selection 0.5265, dynamic_selection 3.1915, equal_weights 2.9000, exhaustive_selection 0.6228, forward_selection 0.6115, learned_weights 3.1993, stacking 2.5298, threshold 2.5228, top_k 0.4475 | 34738176 | – |
| 8 | – | – | 0.1694 | 1.2429 | – | 7372800 | – |
| 9 | – | – | 0.0868 | 0.6918 | – | 7483392 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

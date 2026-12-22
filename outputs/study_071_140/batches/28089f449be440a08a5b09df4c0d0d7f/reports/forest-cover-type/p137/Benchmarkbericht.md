# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 2 | forest-cover-type | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48033 | 0.63727 |
| 3 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56478 | 0.70261 |
| 3 | forest-cover-type | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48033 | 0.63727 |
| 3 | forest-cover-type | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56478 | 0.70261 |
| 3 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56478 | 0.70261 |
| 3 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54383 | 0.74447 |
| 3 | forest-cover-type | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50049 | 0.73761 |
| 3 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56478 | 0.70261 |
| 3 | forest-cover-type | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56478 | 0.70261 |
| 3 | forest-cover-type | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41806 | 0.71172 |
| 3 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67428 | 0.76182 |
| 3 | forest-cover-type | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56478 | 0.70261 |
| 3 | forest-cover-type | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56478 | 0.70261 |
| 4 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 5 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59754 | 0.70817 |
| 5 | forest-cover-type | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51899 | 0.63339 |
| 5 | forest-cover-type | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59754 | 0.70817 |
| 5 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59754 | 0.70817 |
| 5 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.58203 | 0.74008 |
| 5 | forest-cover-type | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.52710 | 0.73002 |
| 5 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59754 | 0.70817 |
| 5 | forest-cover-type | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59754 | 0.70817 |
| 5 | forest-cover-type | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41156 | 0.71355 |
| 5 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69329 | 0.76236 |
| 5 | forest-cover-type | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51899 | 0.63339 |
| 5 | forest-cover-type | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59754 | 0.70817 |
| 6 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 7 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53441 | 0.67978 |
| 7 | forest-cover-type | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53441 | 0.67978 |
| 7 | forest-cover-type | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53441 | 0.67978 |
| 7 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53372 | 0.69836 |
| 7 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54286 | 0.74807 |
| 7 | forest-cover-type | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49980 | 0.73598 |
| 7 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53441 | 0.67978 |
| 7 | forest-cover-type | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53441 | 0.67978 |
| 7 | forest-cover-type | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49401 | 0.72978 |
| 7 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68424 | 0.76313 |
| 7 | forest-cover-type | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53441 | 0.67978 |
| 7 | forest-cover-type | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53441 | 0.67978 |
| 8 | forest-cover-type | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.45904 | 0.65821 |
| 9 | forest-cover-type | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53441 | 0.67978 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.26752 | -0.17546 |
| 3 | backward_elimination | 1 | paired | -0.18307 | -0.11013 |
| 3 | best_party | 1 | paired | -0.26752 | -0.17546 |
| 3 | cost_aware | 1 | paired | -0.18307 | -0.11013 |
| 3 | diversity_selection | 1 | paired | -0.18307 | -0.11013 |
| 3 | dynamic_selection | 1 | paired | -0.20403 | -0.06826 |
| 3 | equal_weights | 1 | paired | -0.24737 | -0.07513 |
| 3 | exhaustive_selection | 1 | paired | -0.18307 | -0.11013 |
| 3 | forward_selection | 1 | paired | -0.18307 | -0.11013 |
| 3 | learned_weights | 1 | paired | -0.32980 | -0.10101 |
| 3 | stacking | 1 | paired | -0.07357 | -0.05091 |
| 3 | threshold | 1 | paired | -0.18307 | -0.11013 |
| 3 | top_k | 1 | paired | -0.18307 | -0.11013 |
| 5 | backward_elimination | 4 | paired | -0.15503 | -0.10026 |
| 5 | best_party | 4 | paired | -0.23358 | -0.17503 |
| 5 | cost_aware | 4 | paired | -0.15503 | -0.10026 |
| 5 | diversity_selection | 4 | paired | -0.15503 | -0.10026 |
| 5 | dynamic_selection | 4 | paired | -0.17054 | -0.06835 |
| 5 | equal_weights | 4 | paired | -0.22547 | -0.07840 |
| 5 | exhaustive_selection | 4 | paired | -0.15503 | -0.10026 |
| 5 | forward_selection | 4 | paired | -0.15503 | -0.10026 |
| 5 | learned_weights | 4 | paired | -0.34101 | -0.09487 |
| 5 | stacking | 4 | paired | -0.05927 | -0.04607 |
| 5 | threshold | 4 | paired | -0.23358 | -0.17503 |
| 5 | top_k | 4 | paired | -0.15503 | -0.10026 |
| 7 | backward_elimination | 6 | paired | -0.21643 | -0.13130 |
| 7 | best_party | 6 | paired | -0.21643 | -0.13130 |
| 7 | cost_aware | 6 | paired | -0.21643 | -0.13130 |
| 7 | diversity_selection | 6 | paired | -0.21712 | -0.11272 |
| 7 | dynamic_selection | 6 | paired | -0.20798 | -0.06301 |
| 7 | equal_weights | 6 | paired | -0.25104 | -0.07510 |
| 7 | exhaustive_selection | 6 | paired | -0.21643 | -0.13130 |
| 7 | forward_selection | 6 | paired | -0.21643 | -0.13130 |
| 7 | learned_weights | 6 | paired | -0.25683 | -0.08130 |
| 7 | stacking | 6 | paired | -0.06660 | -0.04795 |
| 7 | threshold | 6 | paired | -0.21643 | -0.13130 |
| 7 | top_k | 6 | paired | -0.21643 | -0.13130 |
| 8 | – | 4 | paired | -0.29353 | -0.15021 |
| 9 | – | 6 | paired | -0.21643 | -0.13130 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18484 | -0.11390 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.19418 | -0.06654 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18484 | -0.11390 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.21103 | -0.13882 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18484 | -0.11390 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.23918 | -0.16060 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06648 | -0.04831 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.25916 | -0.15233 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.30921 | -0.09239 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18507 | -0.10770 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18484 | -0.11390 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.24129 | -0.07621 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18484 | -0.11390 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.6546 | 0.6558 | – | – | – |
| 2 | – | – | 0.0306 | 0.5866 | – | – | – |
| 3 | – | – | 18.6668 | – | backward_elimination 1.0771, best_party 0.5439, cost_aware 1.0817, diversity_selection 1.0640, dynamic_selection 1.6196, equal_weights 1.6152, exhaustive_selection 1.0602, forward_selection 1.0619, learned_weights 1.5447, stacking 1.5393, threshold 1.0538, top_k 1.0448 | – | – |
| 4 | – | – | 13.0907 | 0.6286 | – | – | – |
| 5 | – | – | 19.0542 | – | backward_elimination 1.0108, best_party 0.5124, cost_aware 1.0158, diversity_selection 1.0228, dynamic_selection 1.5400, equal_weights 1.5343, exhaustive_selection 1.0004, forward_selection 0.9995, learned_weights 1.4839, stacking 1.4972, threshold 0.5097, top_k 1.0198 | – | – |
| 6 | – | – | 13.7533 | 0.6705 | – | – | – |
| 7 | – | – | 18.4378 | – | backward_elimination 0.8007, best_party 0.5767, cost_aware 1.0940, diversity_selection 1.1645, dynamic_selection 1.7259, equal_weights 1.7976, exhaustive_selection 0.5712, forward_selection 0.5632, learned_weights 1.7050, stacking 1.6819, threshold 0.5870, top_k 0.5787 | – | – |
| 8 | – | – | 0.0387 | 0.5808 | – | – | – |
| 9 | – | – | 0.0430 | 0.6066 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

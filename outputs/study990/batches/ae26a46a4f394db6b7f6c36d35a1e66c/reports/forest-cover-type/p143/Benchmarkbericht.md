# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 2 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56320 | 0.71609 |
| 2 | forest-cover-type | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56320 | 0.71609 |
| 2 | forest-cover-type | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56320 | 0.71609 |
| 2 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56320 | 0.71609 |
| 2 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49936 | 0.72488 |
| 2 | forest-cover-type | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30540 | 0.67533 |
| 2 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56320 | 0.71609 |
| 2 | forest-cover-type | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56320 | 0.71609 |
| 2 | forest-cover-type | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56320 | 0.71609 |
| 2 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64728 | 0.75437 |
| 2 | forest-cover-type | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56320 | 0.71609 |
| 2 | forest-cover-type | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56320 | 0.71609 |
| 3 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 4 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62272 | 0.74099 |
| 4 | forest-cover-type | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62272 | 0.74099 |
| 4 | forest-cover-type | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62272 | 0.74099 |
| 4 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62272 | 0.74099 |
| 4 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54686 | 0.74120 |
| 4 | forest-cover-type | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31523 | 0.66719 |
| 4 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62272 | 0.74099 |
| 4 | forest-cover-type | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62272 | 0.74099 |
| 4 | forest-cover-type | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62272 | 0.74099 |
| 4 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68667 | 0.77492 |
| 4 | forest-cover-type | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62272 | 0.74099 |
| 4 | forest-cover-type | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62272 | 0.74099 |
| 5 | forest-cover-type | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22691 | 0.54230 |
| 6 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 7 | forest-cover-type | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22531 | 0.51482 |
| 8 | forest-cover-type | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.11592 | 0.49038 |
| 9 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63611 | 0.74956 |
| 9 | forest-cover-type | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63611 | 0.74956 |
| 9 | forest-cover-type | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63611 | 0.74956 |
| 9 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63611 | 0.74956 |
| 9 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56723 | 0.75048 |
| 9 | forest-cover-type | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29519 | 0.67262 |
| 9 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63611 | 0.74956 |
| 9 | forest-cover-type | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63611 | 0.74956 |
| 9 | forest-cover-type | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63611 | 0.74956 |
| 9 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69357 | 0.77903 |
| 9 | forest-cover-type | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63611 | 0.74956 |
| 9 | forest-cover-type | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63611 | 0.74956 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.18937 | -0.09233 |
| 2 | best_party | 3 | paired | -0.18937 | -0.09233 |
| 2 | cost_aware | 3 | paired | -0.18937 | -0.09233 |
| 2 | diversity_selection | 3 | paired | -0.18937 | -0.09233 |
| 2 | dynamic_selection | 3 | paired | -0.25321 | -0.08354 |
| 2 | equal_weights | 3 | paired | -0.44717 | -0.13309 |
| 2 | exhaustive_selection | 3 | paired | -0.18937 | -0.09233 |
| 2 | forward_selection | 3 | paired | -0.18937 | -0.09233 |
| 2 | learned_weights | 3 | paired | -0.18937 | -0.09233 |
| 2 | stacking | 3 | paired | -0.10529 | -0.05405 |
| 2 | threshold | 3 | paired | -0.18937 | -0.09233 |
| 2 | top_k | 3 | paired | -0.18937 | -0.09233 |
| 4 | backward_elimination | 1 | paired | -0.12513 | -0.07175 |
| 4 | best_party | 1 | paired | -0.12513 | -0.07175 |
| 4 | cost_aware | 1 | paired | -0.12513 | -0.07175 |
| 4 | diversity_selection | 1 | paired | -0.12513 | -0.07175 |
| 4 | dynamic_selection | 1 | paired | -0.20099 | -0.07153 |
| 4 | equal_weights | 1 | paired | -0.43263 | -0.14555 |
| 4 | exhaustive_selection | 1 | paired | -0.12513 | -0.07175 |
| 4 | forward_selection | 1 | paired | -0.12513 | -0.07175 |
| 4 | learned_weights | 1 | paired | -0.12513 | -0.07175 |
| 4 | stacking | 1 | paired | -0.06119 | -0.03781 |
| 4 | threshold | 1 | paired | -0.12513 | -0.07175 |
| 4 | top_k | 1 | paired | -0.12513 | -0.07175 |
| 5 | – | 1 | paired | -0.52095 | -0.27043 |
| 7 | – | 3 | paired | -0.52726 | -0.29360 |
| 8 | – | 6 | paired | -0.63491 | -0.32070 |
| 9 | backward_elimination | 6 | paired | -0.11473 | -0.06152 |
| 9 | best_party | 6 | paired | -0.11473 | -0.06152 |
| 9 | cost_aware | 6 | paired | -0.11473 | -0.06152 |
| 9 | diversity_selection | 6 | paired | -0.11473 | -0.06152 |
| 9 | dynamic_selection | 6 | paired | -0.18361 | -0.06060 |
| 9 | equal_weights | 6 | paired | -0.45564 | -0.13846 |
| 9 | exhaustive_selection | 6 | paired | -0.11473 | -0.06152 |
| 9 | forward_selection | 6 | paired | -0.11473 | -0.06152 |
| 9 | learned_weights | 6 | paired | -0.11473 | -0.06152 |
| 9 | stacking | 6 | paired | -0.05727 | -0.03205 |
| 9 | threshold | 6 | paired | -0.11473 | -0.06152 |
| 9 | top_k | 6 | paired | -0.11473 | -0.06152 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07458 | -0.04130 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21261 | -0.07189 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.44515 | -0.13903 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.56104 | -0.29491 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 45.6625 | 2.2834 | – | – | – |
| 2 | – | – | 98.4966 | – | backward_elimination 1.5790, best_party 1.5618, cost_aware 1.8709, diversity_selection 1.4273, dynamic_selection 7.0323, equal_weights 7.5268, exhaustive_selection 1.4720, forward_selection 1.4722, learned_weights 7.3260, stacking 5.7268, threshold 1.3717, top_k 1.5359 | 19062784 | – |
| 3 | – | – | 40.6332 | 1.8453 | – | – | – |
| 4 | – | – | 113.2333 | – | backward_elimination 1.8851, best_party 1.5479, cost_aware 1.5867, diversity_selection 2.0859, dynamic_selection 7.0126, equal_weights 6.5520, exhaustive_selection 1.4356, forward_selection 1.6092, learned_weights 7.2293, stacking 7.1583, threshold 1.4792, top_k 1.3581 | 18550784 | – |
| 5 | – | – | 0.2342 | 1.7253 | – | 15187968 | – |
| 6 | – | – | 42.7843 | 2.4954 | – | – | – |
| 7 | – | – | 0.1748 | 1.6718 | – | 15495168 | – |
| 8 | – | – | 0.2205 | 1.4005 | – | 16347136 | – |
| 9 | – | – | 111.6411 | – | backward_elimination 1.4712, best_party 1.3184, cost_aware 1.2559, diversity_selection 1.5460, dynamic_selection 6.3872, equal_weights 6.4281, exhaustive_selection 1.5064, forward_selection 1.2891, learned_weights 6.7784, stacking 6.1040, threshold 1.3399, top_k 1.2929 | 19169280 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

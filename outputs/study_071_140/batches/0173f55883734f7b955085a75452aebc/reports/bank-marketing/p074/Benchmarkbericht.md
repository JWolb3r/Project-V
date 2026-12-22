# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 2 | bank-marketing | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62067 | 0.89285 |
| 2 | bank-marketing | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62067 | 0.89285 |
| 2 | bank-marketing | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62067 | 0.89285 |
| 2 | bank-marketing | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62067 | 0.89285 |
| 2 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48508 | 0.88455 |
| 2 | bank-marketing | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49402 | 0.88488 |
| 2 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62067 | 0.89285 |
| 2 | bank-marketing | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62067 | 0.89285 |
| 2 | bank-marketing | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.59795 | 0.89218 |
| 2 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61958 | 0.89119 |
| 2 | bank-marketing | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62067 | 0.89285 |
| 2 | bank-marketing | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62067 | 0.89285 |
| 3 | bank-marketing | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61422 | 0.89218 |
| 4 | bank-marketing | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49300 | 0.88101 |
| 5 | bank-marketing | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62204 | 0.89196 |
| 5 | bank-marketing | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62204 | 0.89196 |
| 5 | bank-marketing | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62204 | 0.89196 |
| 5 | bank-marketing | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62204 | 0.89196 |
| 5 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48216 | 0.88400 |
| 5 | bank-marketing | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49136 | 0.88477 |
| 5 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62204 | 0.89196 |
| 5 | bank-marketing | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62204 | 0.89196 |
| 5 | bank-marketing | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.60409 | 0.89218 |
| 5 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62139 | 0.89262 |
| 5 | bank-marketing | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62204 | 0.89196 |
| 5 | bank-marketing | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62204 | 0.89196 |
| 6 | bank-marketing | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49848 | 0.88201 |
| 7 | bank-marketing | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61422 | 0.89218 |
| 7 | bank-marketing | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61422 | 0.89218 |
| 7 | bank-marketing | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61422 | 0.89218 |
| 7 | bank-marketing | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61422 | 0.89218 |
| 7 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46987 | 0.88300 |
| 7 | bank-marketing | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47370 | 0.88334 |
| 7 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61422 | 0.89218 |
| 7 | bank-marketing | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61422 | 0.89218 |
| 7 | bank-marketing | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58780 | 0.89196 |
| 7 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61154 | 0.89041 |
| 7 | bank-marketing | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61422 | 0.89218 |
| 7 | bank-marketing | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61422 | 0.89218 |
| 8 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | +0.02018 | +0.00232 |
| 2 | best_party | 8 | paired | +0.02018 | +0.00232 |
| 2 | cost_aware | 8 | paired | +0.02018 | +0.00232 |
| 2 | diversity_selection | 8 | paired | +0.02018 | +0.00232 |
| 2 | dynamic_selection | 8 | paired | -0.11541 | -0.00597 |
| 2 | equal_weights | 8 | paired | -0.10647 | -0.00564 |
| 2 | exhaustive_selection | 8 | paired | +0.02018 | +0.00232 |
| 2 | forward_selection | 8 | paired | +0.02018 | +0.00232 |
| 2 | learned_weights | 8 | paired | -0.00253 | +0.00166 |
| 2 | stacking | 8 | paired | +0.01909 | +0.00066 |
| 2 | threshold | 8 | paired | +0.02018 | +0.00232 |
| 2 | top_k | 8 | paired | +0.02018 | +0.00232 |
| 3 | – | 1 | paired | +0.00633 | +0.00000 |
| 4 | – | 9 | paired | -0.12686 | -0.01360 |
| 5 | backward_elimination | 9 | paired | +0.00218 | -0.00265 |
| 5 | best_party | 9 | paired | +0.00218 | -0.00265 |
| 5 | cost_aware | 9 | paired | +0.00218 | -0.00265 |
| 5 | diversity_selection | 9 | paired | +0.00218 | -0.00265 |
| 5 | dynamic_selection | 9 | paired | -0.13770 | -0.01062 |
| 5 | equal_weights | 9 | paired | -0.12850 | -0.00984 |
| 5 | exhaustive_selection | 9 | paired | +0.00218 | -0.00265 |
| 5 | forward_selection | 9 | paired | +0.00218 | -0.00265 |
| 5 | learned_weights | 9 | paired | -0.01577 | -0.00243 |
| 5 | stacking | 9 | paired | +0.00153 | -0.00199 |
| 5 | threshold | 9 | paired | +0.00218 | -0.00265 |
| 5 | top_k | 9 | paired | +0.00218 | -0.00265 |
| 6 | – | 8 | paired | -0.10201 | -0.00851 |
| 7 | backward_elimination | 1 | paired | +0.00633 | +0.00000 |
| 7 | best_party | 1 | paired | +0.00633 | +0.00000 |
| 7 | cost_aware | 1 | paired | +0.00633 | +0.00000 |
| 7 | diversity_selection | 1 | paired | +0.00633 | +0.00000 |
| 7 | dynamic_selection | 1 | paired | -0.13802 | -0.00918 |
| 7 | equal_weights | 1 | paired | -0.13419 | -0.00885 |
| 7 | exhaustive_selection | 1 | paired | +0.00633 | +0.00000 |
| 7 | forward_selection | 1 | paired | +0.00633 | +0.00000 |
| 7 | learned_weights | 1 | paired | -0.02009 | -0.00022 |
| 7 | stacking | 1 | paired | +0.00365 | -0.00177 |
| 7 | threshold | 1 | paired | +0.00633 | +0.00000 |
| 7 | top_k | 1 | paired | +0.00633 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00956 | -0.00011 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00956 | -0.00011 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00956 | -0.00011 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00956 | -0.00011 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00956 | -0.00011 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00956 | -0.00011 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07418 | -0.00737 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00956 | -0.00011 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00809 | -0.00103 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01280 | -0.00033 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00956 | -0.00011 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12305 | -0.00811 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13037 | -0.00859 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9055 | 0.0588 | – | – | – |
| 2 | – | – | 1.7948 | – | backward_elimination 0.0397, best_party 0.0383, cost_aware 0.0383, diversity_selection 0.0383, dynamic_selection 0.1398, equal_weights 0.1398, exhaustive_selection 0.0385, forward_selection 0.0378, learned_weights 0.1392, stacking 0.1442, threshold 0.0399, top_k 0.0392 | – | – |
| 3 | – | – | 0.0141 | 0.0372 | – | – | – |
| 4 | – | – | 0.0228 | 0.0565 | – | – | – |
| 5 | – | – | 1.7691 | – | backward_elimination 0.0393, best_party 0.0386, cost_aware 0.0379, diversity_selection 0.0378, dynamic_selection 0.1387, equal_weights 0.1369, exhaustive_selection 0.0378, forward_selection 0.0380, learned_weights 0.1387, stacking 0.1377, threshold 0.0380, top_k 0.0386 | – | – |
| 6 | – | – | 0.0233 | 0.0581 | – | – | – |
| 7 | – | – | 1.7243 | – | backward_elimination 0.0337, best_party 0.0341, cost_aware 0.0337, diversity_selection 0.0332, dynamic_selection 0.1411, equal_weights 0.1393, exhaustive_selection 0.0344, forward_selection 0.0348, learned_weights 0.1509, stacking 0.1427, threshold 0.0369, top_k 0.0375 | – | – |
| 8 | – | – | 0.9312 | 0.0571 | – | – | – |
| 9 | – | – | 0.9039 | 0.0548 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

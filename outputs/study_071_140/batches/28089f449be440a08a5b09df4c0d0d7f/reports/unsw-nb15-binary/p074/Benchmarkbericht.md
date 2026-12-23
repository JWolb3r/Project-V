# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87560 | 0.88517 |
| 2 | unsw-nb15-binary | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87324 | 0.88207 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88511 | 0.89336 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87324 | 0.88207 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87324 | 0.88207 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88511 | 0.89336 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89838 | 0.90767 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89576 | 0.90463 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88511 | 0.89336 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88511 | 0.89336 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87324 | 0.88207 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89921 | 0.90776 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89576 | 0.90463 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88511 | 0.89336 |
| 4 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89095 | 0.89932 |
| 4 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88421 | 0.89280 |
| 4 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88421 | 0.89280 |
| 4 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89095 | 0.89932 |
| 4 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89270 | 0.90094 |
| 4 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89244 | 0.90067 |
| 4 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89095 | 0.89932 |
| 4 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89095 | 0.89932 |
| 4 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88423 | 0.89283 |
| 4 | unsw-nb15-binary | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89328 | 0.90157 |
| 4 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89244 | 0.90067 |
| 4 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89244 | 0.90067 |
| 5 | unsw-nb15-binary | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88421 | 0.89280 |
| 6 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 7 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89019 | 0.89855 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88051 | 0.88929 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88051 | 0.88929 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89019 | 0.89855 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89381 | 0.90206 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89019 | 0.89855 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89019 | 0.89855 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89019 | 0.89855 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88358 | 0.89220 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89294 | 0.90131 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89019 | 0.89855 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89019 | 0.89855 |
| 9 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01748 | -0.01609 |
| 2 | – | 9 | paired | -0.01972 | -0.01908 |
| 3 | backward_elimination | 9 | paired | -0.00785 | -0.00779 |
| 3 | best_party | 9 | paired | -0.01972 | -0.01908 |
| 3 | cost_aware | 9 | paired | -0.01972 | -0.01908 |
| 3 | diversity_selection | 9 | paired | -0.00785 | -0.00779 |
| 3 | dynamic_selection | 9 | paired | +0.00542 | +0.00652 |
| 3 | equal_weights | 9 | paired | +0.00280 | +0.00347 |
| 3 | exhaustive_selection | 9 | paired | -0.00785 | -0.00779 |
| 3 | forward_selection | 9 | paired | -0.00785 | -0.00779 |
| 3 | learned_weights | 9 | paired | -0.01972 | -0.01908 |
| 3 | stacking | 9 | paired | +0.00626 | +0.00661 |
| 3 | threshold | 9 | paired | +0.00280 | +0.00347 |
| 3 | top_k | 9 | paired | -0.00785 | -0.00779 |
| 4 | backward_elimination | 6 | paired | -0.00124 | -0.00102 |
| 4 | best_party | 6 | paired | -0.00799 | -0.00754 |
| 4 | cost_aware | 6 | paired | -0.00799 | -0.00754 |
| 4 | diversity_selection | 6 | paired | -0.00124 | -0.00102 |
| 4 | dynamic_selection | 6 | paired | +0.00051 | +0.00060 |
| 4 | equal_weights | 6 | paired | +0.00025 | +0.00033 |
| 4 | exhaustive_selection | 6 | paired | -0.00124 | -0.00102 |
| 4 | forward_selection | 6 | paired | -0.00124 | -0.00102 |
| 4 | learned_weights | 6 | paired | -0.00796 | -0.00751 |
| 4 | stacking | 6 | paired | +0.00108 | +0.00124 |
| 4 | threshold | 6 | paired | +0.00025 | +0.00033 |
| 4 | top_k | 6 | paired | +0.00025 | +0.00033 |
| 5 | – | 6 | paired | -0.00799 | -0.00754 |
| 8 | backward_elimination | 7 | paired | -0.00289 | -0.00272 |
| 8 | best_party | 7 | paired | -0.01256 | -0.01198 |
| 8 | cost_aware | 7 | paired | -0.01256 | -0.01198 |
| 8 | diversity_selection | 7 | paired | -0.00289 | -0.00272 |
| 8 | dynamic_selection | 7 | paired | +0.00074 | +0.00079 |
| 8 | equal_weights | 7 | paired | -0.00289 | -0.00272 |
| 8 | exhaustive_selection | 7 | paired | -0.00289 | -0.00272 |
| 8 | forward_selection | 7 | paired | -0.00289 | -0.00272 |
| 8 | learned_weights | 7 | paired | -0.00949 | -0.00906 |
| 8 | stacking | 7 | paired | -0.00014 | +0.00005 |
| 8 | threshold | 7 | paired | -0.00289 | -0.00272 |
| 8 | top_k | 7 | paired | -0.00289 | -0.00272 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00399 | -0.00384 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00222 | +0.00264 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00350 | -0.00339 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00005 | +0.00036 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00399 | -0.00384 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01342 | -0.01287 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00399 | -0.00384 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01506 | -0.01424 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00240 | +0.00263 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01342 | -0.01287 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00399 | -0.00384 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01239 | -0.01189 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00005 | +0.00036 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0217 | 0.6183 | – | – | – |
| 2 | – | – | 0.0237 | 0.5914 | – | – | – |
| 3 | – | – | 8.2064 | – | backward_elimination 1.3942, best_party 0.5661, cost_aware 0.5466, diversity_selection 1.2893, dynamic_selection 2.0033, equal_weights 1.8970, exhaustive_selection 1.2952, forward_selection 1.3139, learned_weights 1.8987, stacking 1.9092, threshold 2.6784, top_k 1.3262 | – | – |
| 4 | – | – | 8.5630 | – | backward_elimination 1.3662, best_party 0.7112, cost_aware 0.7041, diversity_selection 1.3038, dynamic_selection 2.0070, equal_weights 1.8854, exhaustive_selection 1.2466, forward_selection 1.2585, learned_weights 1.9296, stacking 1.8784, threshold 1.9056, top_k 1.8746 | – | – |
| 5 | – | – | 0.0276 | 0.6704 | – | – | – |
| 6 | – | – | 3.7807 | 0.7973 | – | – | – |
| 7 | – | – | 3.6920 | 0.8205 | – | – | – |
| 8 | – | – | 8.7426 | – | backward_elimination 1.9516, best_party 0.6855, cost_aware 0.6726, diversity_selection 1.8899, dynamic_selection 1.9716, equal_weights 1.9056, exhaustive_selection 1.9631, forward_selection 1.8719, learned_weights 1.8698, stacking 1.8656, threshold 1.9167, top_k 1.9222 | – | – |
| 9 | – | – | 3.6712 | 0.7881 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

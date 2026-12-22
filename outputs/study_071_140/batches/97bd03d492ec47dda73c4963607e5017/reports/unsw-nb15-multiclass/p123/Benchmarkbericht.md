# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.05255 | 0.32259 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52013 | 0.76098 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52013 | 0.76098 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52013 | 0.76098 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52013 | 0.76098 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52013 | 0.76098 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50342 | 0.74278 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46996 | 0.75852 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52013 | 0.76098 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52013 | 0.76098 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52013 | 0.76098 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46841 | 0.76402 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52013 | 0.76098 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52013 | 0.76098 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51668 | 0.75970 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51668 | 0.75970 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51668 | 0.75970 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51668 | 0.75970 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49946 | 0.74057 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48520 | 0.75521 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51668 | 0.75970 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51668 | 0.75970 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51668 | 0.75970 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47334 | 0.76496 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51668 | 0.75970 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51668 | 0.75970 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51628 | 0.76258 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51628 | 0.76258 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51628 | 0.76258 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51628 | 0.76258 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50691 | 0.75086 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47431 | 0.76077 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51628 | 0.76258 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51628 | 0.76258 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51628 | 0.76258 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46471 | 0.76434 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51628 | 0.76258 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51628 | 0.76258 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.05282 | 0.32158 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.46880 | -0.43867 |
| 2 | – | 4 | paired | -0.00039 | +0.00008 |
| 3 | backward_elimination | 4 | paired | -0.00039 | +0.00008 |
| 3 | best_party | 4 | paired | -0.00039 | +0.00008 |
| 3 | cost_aware | 4 | paired | -0.00039 | +0.00008 |
| 3 | diversity_selection | 4 | paired | -0.00039 | +0.00008 |
| 3 | dynamic_selection | 4 | paired | -0.01710 | -0.01812 |
| 3 | equal_weights | 4 | paired | -0.05056 | -0.00238 |
| 3 | exhaustive_selection | 4 | paired | -0.00039 | +0.00008 |
| 3 | forward_selection | 4 | paired | -0.00039 | +0.00008 |
| 3 | learned_weights | 4 | paired | -0.00039 | +0.00008 |
| 3 | stacking | 4 | paired | -0.05211 | +0.00312 |
| 3 | threshold | 4 | paired | -0.00039 | +0.00008 |
| 3 | top_k | 4 | paired | -0.00039 | +0.00008 |
| 5 | backward_elimination | 7 | paired | -0.00468 | -0.00156 |
| 5 | best_party | 7 | paired | -0.00468 | -0.00156 |
| 5 | cost_aware | 7 | paired | -0.00468 | -0.00156 |
| 5 | diversity_selection | 7 | paired | -0.00468 | -0.00156 |
| 5 | dynamic_selection | 7 | paired | -0.02189 | -0.02069 |
| 5 | equal_weights | 7 | paired | -0.03615 | -0.00605 |
| 5 | exhaustive_selection | 7 | paired | -0.00468 | -0.00156 |
| 5 | forward_selection | 7 | paired | -0.00468 | -0.00156 |
| 5 | learned_weights | 7 | paired | -0.00468 | -0.00156 |
| 5 | stacking | 7 | paired | -0.04802 | +0.00370 |
| 5 | threshold | 7 | paired | -0.00468 | -0.00156 |
| 5 | top_k | 7 | paired | -0.00468 | -0.00156 |
| 6 | backward_elimination | 8 | paired | +0.00111 | +0.00051 |
| 6 | best_party | 8 | paired | +0.00111 | +0.00051 |
| 6 | cost_aware | 8 | paired | +0.00111 | +0.00051 |
| 6 | diversity_selection | 8 | paired | +0.00111 | +0.00051 |
| 6 | dynamic_selection | 8 | paired | -0.00826 | -0.01121 |
| 6 | equal_weights | 8 | paired | -0.04086 | -0.00129 |
| 6 | exhaustive_selection | 8 | paired | +0.00111 | +0.00051 |
| 6 | forward_selection | 8 | paired | +0.00111 | +0.00051 |
| 6 | learned_weights | 8 | paired | +0.00111 | +0.00051 |
| 6 | stacking | 8 | paired | -0.05046 | +0.00228 |
| 6 | threshold | 8 | paired | +0.00111 | +0.00051 |
| 6 | top_k | 8 | paired | +0.00111 | +0.00051 |
| 9 | – | 8 | paired | -0.46235 | -0.44048 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04252 | -0.00324 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00132 | -0.00032 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00132 | -0.00032 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00132 | -0.00032 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05020 | +0.00303 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00132 | -0.00032 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00132 | -0.00032 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.31051 | -0.29302 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00132 | -0.00032 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00132 | -0.00032 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00132 | -0.00032 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00132 | -0.00032 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01575 | -0.01667 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0176 | 1.4276 | – | – | – |
| 2 | – | – | 0.0217 | 1.9145 | – | – | – |
| 3 | – | – | 14.8160 | – | backward_elimination 2.0540, best_party 1.9616, cost_aware 1.9111, diversity_selection 1.8750, dynamic_selection 3.2871, equal_weights 3.2374, exhaustive_selection 1.9088, forward_selection 1.9650, learned_weights 3.3458, stacking 3.2635, threshold 1.9206, top_k 1.9145 | – | – |
| 4 | – | – | 18.2539 | 1.9387 | – | – | – |
| 5 | – | – | 16.2128 | – | backward_elimination 1.9349, best_party 1.8287, cost_aware 1.8383, diversity_selection 1.9938, dynamic_selection 3.2736, equal_weights 3.1835, exhaustive_selection 1.8969, forward_selection 1.8894, learned_weights 3.1226, stacking 3.1788, threshold 1.8400, top_k 1.8099 | – | – |
| 6 | – | – | 14.8205 | – | backward_elimination 1.8729, best_party 1.8059, cost_aware 1.8080, diversity_selection 1.7670, dynamic_selection 2.9751, equal_weights 2.9304, exhaustive_selection 1.8408, forward_selection 1.7746, learned_weights 2.9859, stacking 3.0347, threshold 1.8038, top_k 1.7791 | – | – |
| 7 | – | – | 18.8175 | 1.9895 | – | – | – |
| 8 | – | – | 18.2332 | 1.9674 | – | – | – |
| 9 | – | – | 0.0148 | 1.2703 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

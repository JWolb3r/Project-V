# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89681 | 0.90492 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89252 | 0.90092 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89252 | 0.90092 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89681 | 0.90492 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90028 | 0.90826 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90006 | 0.90809 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89681 | 0.90492 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89681 | 0.90492 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89403 | 0.90230 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90098 | 0.90921 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90006 | 0.90809 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89681 | 0.90492 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89531 | 0.90335 |
| 4 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 5 | unsw-nb15-binary | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88679 | 0.89584 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89531 | 0.90335 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89531 | 0.90335 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89531 | 0.90335 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90150 | 0.90951 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90222 | 0.91025 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90165 | 0.90972 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89531 | 0.90335 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89531 | 0.90335 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89539 | 0.90343 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90187 | 0.90994 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90165 | 0.90972 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89531 | 0.90335 |
| 7 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 8 | unsw-nb15-binary | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89292 | 0.90130 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89672 | 0.90487 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89292 | 0.90130 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89292 | 0.90130 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89672 | 0.90487 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89811 | 0.90628 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89927 | 0.90735 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89672 | 0.90487 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89672 | 0.90487 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89291 | 0.90128 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89941 | 0.90761 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89927 | 0.90735 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89636 | 0.90461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.00686 | +0.00676 |
| 1 | best_party | 7 | paired | +0.00258 | +0.00276 |
| 1 | cost_aware | 7 | paired | +0.00258 | +0.00276 |
| 1 | diversity_selection | 7 | paired | +0.00686 | +0.00676 |
| 1 | dynamic_selection | 7 | paired | +0.01033 | +0.01010 |
| 1 | equal_weights | 7 | paired | +0.01012 | +0.00993 |
| 1 | exhaustive_selection | 7 | paired | +0.00686 | +0.00676 |
| 1 | forward_selection | 7 | paired | +0.00686 | +0.00676 |
| 1 | learned_weights | 7 | paired | +0.00408 | +0.00414 |
| 1 | stacking | 7 | paired | +0.01103 | +0.01105 |
| 1 | threshold | 7 | paired | +0.01012 | +0.00993 |
| 1 | top_k | 7 | paired | +0.00686 | +0.00676 |
| 3 | – | 2 | paired | +0.00449 | +0.00439 |
| 5 | – | 7 | paired | -0.00315 | -0.00233 |
| 6 | backward_elimination | 2 | paired | +0.00449 | +0.00439 |
| 6 | best_party | 2 | paired | +0.00449 | +0.00439 |
| 6 | cost_aware | 2 | paired | +0.00449 | +0.00439 |
| 6 | diversity_selection | 2 | paired | +0.01068 | +0.01055 |
| 6 | dynamic_selection | 2 | paired | +0.01140 | +0.01129 |
| 6 | equal_weights | 2 | paired | +0.01084 | +0.01076 |
| 6 | exhaustive_selection | 2 | paired | +0.00449 | +0.00439 |
| 6 | forward_selection | 2 | paired | +0.00449 | +0.00439 |
| 6 | learned_weights | 2 | paired | +0.00457 | +0.00447 |
| 6 | stacking | 2 | paired | +0.01106 | +0.01097 |
| 6 | threshold | 2 | paired | +0.01084 | +0.01076 |
| 6 | top_k | 2 | paired | +0.00449 | +0.00439 |
| 8 | – | 4 | paired | +0.00264 | +0.00281 |
| 9 | backward_elimination | 4 | paired | +0.00643 | +0.00638 |
| 9 | best_party | 4 | paired | +0.00264 | +0.00281 |
| 9 | cost_aware | 4 | paired | +0.00264 | +0.00281 |
| 9 | diversity_selection | 4 | paired | +0.00643 | +0.00638 |
| 9 | dynamic_selection | 4 | paired | +0.00782 | +0.00778 |
| 9 | equal_weights | 4 | paired | +0.00898 | +0.00886 |
| 9 | exhaustive_selection | 4 | paired | +0.00643 | +0.00638 |
| 9 | forward_selection | 4 | paired | +0.00643 | +0.00638 |
| 9 | learned_weights | 4 | paired | +0.00262 | +0.00278 |
| 9 | stacking | 4 | paired | +0.00912 | +0.00911 |
| 9 | threshold | 4 | paired | +0.00898 | +0.00886 |
| 9 | top_k | 4 | paired | +0.00608 | +0.00611 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00324 | +0.00332 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00998 | +0.00985 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01040 | +0.01038 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00581 | +0.00575 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00985 | +0.00973 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00376 | +0.00380 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00593 | +0.00584 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00133 | +0.00162 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00593 | +0.00584 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00998 | +0.00985 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00799 | +0.00790 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00324 | +0.00332 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00593 | +0.00584 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2279 | – | backward_elimination 0.8565, best_party 0.4070, cost_aware 0.4791, diversity_selection 0.7866, dynamic_selection 1.2247, equal_weights 1.2748, exhaustive_selection 0.8850, forward_selection 0.8225, learned_weights 1.1873, stacking 1.2319, threshold 1.2462, top_k 0.8264 | – | – |
| 2 | – | – | 2.3436 | 0.5214 | – | – | – |
| 3 | – | – | 0.0099 | 0.4935 | – | – | – |
| 4 | – | – | 2.3370 | 0.5855 | – | – | – |
| 5 | – | – | 0.0089 | 0.4859 | – | – | – |
| 6 | – | – | 2.2248 | – | backward_elimination 0.3969, best_party 0.4067, cost_aware 0.3917, diversity_selection 0.8214, dynamic_selection 1.2449, equal_weights 1.1780, exhaustive_selection 0.4004, forward_selection 0.3893, learned_weights 1.1995, stacking 1.1980, threshold 1.2444, top_k 0.4006 | – | – |
| 7 | – | – | 2.4088 | 0.5554 | – | – | – |
| 8 | – | – | 0.0101 | 0.4962 | – | – | – |
| 9 | – | – | 2.2691 | – | backward_elimination 0.8155, best_party 0.3974, cost_aware 0.4090, diversity_selection 0.8282, dynamic_selection 1.2675, equal_weights 1.1990, exhaustive_selection 0.8021, forward_selection 0.8093, learned_weights 1.1744, stacking 1.1790, threshold 1.1916, top_k 0.8031 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

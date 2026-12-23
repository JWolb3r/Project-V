# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.84943 | 0.99935 |
| 2 | credit-card-fraud | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87106 | 0.99940 |
| 3 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88268 | 0.99947 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89050 | 0.99951 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89050 | 0.99951 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88268 | 0.99947 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.73447 | 0.99909 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88268 | 0.99947 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88268 | 0.99947 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89358 | 0.99953 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87385 | 0.99946 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89050 | 0.99951 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88268 | 0.99947 |
| 6 | credit-card-fraud | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64511 | 0.99863 |
| 7 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68453 | 0.99898 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77164 | 0.99917 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89382 | 0.99951 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86653 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87106 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87106 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74220 | 0.99910 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87288 | 0.99944 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86871 | 0.99944 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.01965 | -0.00005 |
| 2 | – | 4 | paired | +0.00198 | +0.00000 |
| 5 | backward_elimination | 7 | paired | +0.01360 | +0.00007 |
| 5 | best_party | 7 | paired | +0.02142 | +0.00011 |
| 5 | cost_aware | 7 | paired | +0.02142 | +0.00011 |
| 5 | diversity_selection | 7 | paired | +0.01360 | +0.00007 |
| 5 | dynamic_selection | 7 | paired | -0.13462 | -0.00032 |
| 5 | equal_weights | 7 | paired | -0.07682 | -0.00018 |
| 5 | exhaustive_selection | 7 | paired | +0.01360 | +0.00007 |
| 5 | forward_selection | 7 | paired | +0.01360 | +0.00007 |
| 5 | learned_weights | 7 | paired | +0.02450 | +0.00012 |
| 5 | stacking | 7 | paired | +0.00477 | +0.00005 |
| 5 | threshold | 7 | paired | +0.02142 | +0.00011 |
| 5 | top_k | 7 | paired | +0.01360 | +0.00007 |
| 6 | – | 7 | paired | -0.22397 | -0.00077 |
| 8 | backward_elimination | 3 | paired | +0.02177 | +0.00009 |
| 8 | best_party | 3 | paired | +0.02177 | +0.00009 |
| 8 | cost_aware | 3 | paired | +0.02177 | +0.00009 |
| 8 | diversity_selection | 3 | paired | +0.02177 | +0.00009 |
| 8 | dynamic_selection | 3 | paired | -0.18455 | -0.00042 |
| 8 | equal_weights | 3 | paired | -0.09744 | -0.00023 |
| 8 | exhaustive_selection | 3 | paired | +0.02177 | +0.00009 |
| 8 | forward_selection | 3 | paired | +0.02177 | +0.00009 |
| 8 | learned_weights | 3 | paired | +0.02473 | +0.00011 |
| 8 | stacking | 3 | paired | -0.00256 | +0.00004 |
| 8 | threshold | 3 | paired | +0.00982 | +0.00007 |
| 8 | top_k | 3 | paired | +0.02177 | +0.00009 |
| 9 | backward_elimination | 4 | paired | +0.00287 | +0.00002 |
| 9 | best_party | 4 | paired | +0.00198 | +0.00000 |
| 9 | cost_aware | 4 | paired | +0.00198 | +0.00000 |
| 9 | diversity_selection | 4 | paired | +0.00287 | +0.00002 |
| 9 | dynamic_selection | 4 | paired | -0.12688 | -0.00030 |
| 9 | equal_weights | 4 | paired | -0.06017 | -0.00014 |
| 9 | exhaustive_selection | 4 | paired | +0.00287 | +0.00002 |
| 9 | forward_selection | 4 | paired | +0.00287 | +0.00002 |
| 9 | learned_weights | 4 | paired | +0.00379 | +0.00004 |
| 9 | stacking | 4 | paired | -0.00037 | +0.00004 |
| 9 | threshold | 4 | paired | +0.00287 | +0.00002 |
| 9 | top_k | 4 | paired | +0.00287 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01274 | +0.00006 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00061 | +0.00004 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01274 | +0.00006 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01768 | +0.00009 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01137 | +0.00006 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01506 | +0.00006 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14868 | -0.00035 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01274 | +0.00006 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08055 | -0.00028 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01274 | +0.00006 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01274 | +0.00006 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07815 | -0.00018 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01506 | +0.00006 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0420 | 0.2612 | – | 6389760 | – |
| 2 | – | – | 0.0393 | 0.2503 | – | 5615616 | – |
| 3 | – | – | 3.7973 | 0.3063 | – | – | – |
| 4 | – | – | 3.3397 | 0.2022 | – | – | – |
| 5 | – | – | 6.7951 | – | backward_elimination 0.3215, best_party 0.1534, cost_aware 0.1469, diversity_selection 0.3078, dynamic_selection 0.7438, equal_weights 0.6945, exhaustive_selection 0.2888, forward_selection 0.2924, learned_weights 0.6138, stacking 0.7467, threshold 0.1569, top_k 0.2341 | 11702272 | – |
| 6 | – | – | 0.0435 | 0.3142 | – | 6385664 | – |
| 7 | – | – | 4.1884 | 0.3171 | – | – | – |
| 8 | – | – | 7.1563 | – | backward_elimination 0.1182, best_party 0.1969, cost_aware 0.1474, diversity_selection 0.1188, dynamic_selection 0.7068, equal_weights 0.7365, exhaustive_selection 0.1395, forward_selection 0.1114, learned_weights 0.7023, stacking 0.6762, threshold 0.2607, top_k 0.1352 | 10850304 | – |
| 9 | – | – | 6.9111 | – | backward_elimination 0.2314, best_party 0.1148, cost_aware 0.1222, diversity_selection 0.2352, dynamic_selection 0.7105, equal_weights 0.6997, exhaustive_selection 0.2715, forward_selection 0.3129, learned_weights 0.9711, stacking 0.6745, threshold 0.2929, top_k 0.3241 | 7053312 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

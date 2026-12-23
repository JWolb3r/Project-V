# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88962 | 0.89776 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88869 | 0.89703 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88869 | 0.89703 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88869 | 0.89703 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89417 | 0.90248 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89435 | 0.90274 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89417 | 0.90248 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88869 | 0.89703 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88869 | 0.89703 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88869 | 0.89703 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89300 | 0.90135 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89417 | 0.90248 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88869 | 0.89703 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88962 | 0.89776 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88962 | 0.89776 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88962 | 0.89776 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89766 | 0.90563 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89882 | 0.90682 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89766 | 0.90563 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88962 | 0.89776 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88962 | 0.89776 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88962 | 0.89776 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89629 | 0.90439 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89766 | 0.90563 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88962 | 0.89776 |
| 5 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89232 | 0.90066 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89232 | 0.90066 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89232 | 0.90066 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89808 | 0.90621 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90002 | 0.90816 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89808 | 0.90621 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89232 | 0.90066 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89232 | 0.90066 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89232 | 0.90066 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89997 | 0.90823 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89808 | 0.90621 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89232 | 0.90066 |
| 7 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 8 | unsw-nb15-binary | xgboost | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88869 | 0.89703 |
| 9 | unsw-nb15-binary | xgboost | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89232 | 0.90066 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00066 | -0.00074 |
| 3 | backward_elimination | 2 | paired | -0.00213 | -0.00193 |
| 3 | best_party | 2 | paired | -0.00213 | -0.00193 |
| 3 | cost_aware | 2 | paired | -0.00213 | -0.00193 |
| 3 | diversity_selection | 2 | paired | +0.00336 | +0.00351 |
| 3 | dynamic_selection | 2 | paired | +0.00353 | +0.00378 |
| 3 | equal_weights | 2 | paired | +0.00336 | +0.00351 |
| 3 | exhaustive_selection | 2 | paired | -0.00213 | -0.00193 |
| 3 | forward_selection | 2 | paired | -0.00213 | -0.00193 |
| 3 | learned_weights | 2 | paired | -0.00213 | -0.00193 |
| 3 | stacking | 2 | paired | +0.00218 | +0.00239 |
| 3 | threshold | 2 | paired | +0.00336 | +0.00351 |
| 3 | top_k | 2 | paired | -0.00213 | -0.00193 |
| 4 | backward_elimination | 5 | paired | -0.00066 | -0.00074 |
| 4 | best_party | 5 | paired | -0.00066 | -0.00074 |
| 4 | cost_aware | 5 | paired | -0.00066 | -0.00074 |
| 4 | diversity_selection | 5 | paired | +0.00738 | +0.00713 |
| 4 | dynamic_selection | 5 | paired | +0.00853 | +0.00832 |
| 4 | equal_weights | 5 | paired | +0.00738 | +0.00713 |
| 4 | exhaustive_selection | 5 | paired | -0.00066 | -0.00074 |
| 4 | forward_selection | 5 | paired | -0.00066 | -0.00074 |
| 4 | learned_weights | 5 | paired | -0.00066 | -0.00074 |
| 4 | stacking | 5 | paired | +0.00601 | +0.00589 |
| 4 | threshold | 5 | paired | +0.00738 | +0.00713 |
| 4 | top_k | 5 | paired | -0.00066 | -0.00074 |
| 6 | backward_elimination | 7 | paired | +0.00238 | +0.00249 |
| 6 | best_party | 7 | paired | +0.00238 | +0.00249 |
| 6 | cost_aware | 7 | paired | +0.00238 | +0.00249 |
| 6 | diversity_selection | 7 | paired | +0.00814 | +0.00804 |
| 6 | dynamic_selection | 7 | paired | +0.01008 | +0.00999 |
| 6 | equal_weights | 7 | paired | +0.00814 | +0.00804 |
| 6 | exhaustive_selection | 7 | paired | +0.00238 | +0.00249 |
| 6 | forward_selection | 7 | paired | +0.00238 | +0.00249 |
| 6 | learned_weights | 7 | paired | +0.00238 | +0.00249 |
| 6 | stacking | 7 | paired | +0.01002 | +0.01007 |
| 6 | threshold | 7 | paired | +0.00814 | +0.00804 |
| 6 | top_k | 7 | paired | +0.00238 | +0.00249 |
| 8 | – | 2 | paired | -0.00213 | -0.00193 |
| 9 | – | 7 | paired | +0.00238 | +0.00249 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00014 | -0.00006 |
| xgboost | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00014 | -0.00006 |
| xgboost | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00014 | -0.00006 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00014 | -0.00006 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00014 | -0.00006 |
| xgboost | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00629 | +0.00623 |
| xgboost | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00607 | +0.00612 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00629 | +0.00623 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00014 | -0.00006 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00014 | -0.00006 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00738 | +0.00736 |
| xgboost | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00014 | -0.00006 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00629 | +0.00623 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0097 | 0.2802 | – | – | – |
| 2 | – | – | 2.3551 | 0.5805 | – | – | – |
| 3 | – | – | 2.4116 | – | backward_elimination 0.4303, best_party 0.4170, cost_aware 0.4130, diversity_selection 0.6578, dynamic_selection 0.7038, equal_weights 0.6753, exhaustive_selection 0.4152, forward_selection 0.4235, learned_weights 0.6709, stacking 0.6708, threshold 0.6816, top_k 0.4004 | – | – |
| 4 | – | – | 2.2298 | – | backward_elimination 0.2637, best_party 0.2439, cost_aware 0.2630, diversity_selection 0.6947, dynamic_selection 0.7022, equal_weights 0.6705, exhaustive_selection 0.2396, forward_selection 0.2443, learned_weights 0.6739, stacking 0.6701, threshold 0.6582, top_k 0.2399 | – | – |
| 5 | – | – | 2.3507 | 0.5309 | – | – | – |
| 6 | – | – | 2.2429 | – | backward_elimination 0.4102, best_party 0.3950, cost_aware 0.3893, diversity_selection 0.7125, dynamic_selection 0.6939, equal_weights 0.6658, exhaustive_selection 0.4138, forward_selection 0.4134, learned_weights 0.6897, stacking 0.6680, threshold 0.6540, top_k 0.3950 | – | – |
| 7 | – | – | 2.3652 | 0.5259 | – | – | – |
| 8 | – | – | 0.0101 | 0.4621 | – | – | – |
| 9 | – | – | 0.0103 | 0.5007 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

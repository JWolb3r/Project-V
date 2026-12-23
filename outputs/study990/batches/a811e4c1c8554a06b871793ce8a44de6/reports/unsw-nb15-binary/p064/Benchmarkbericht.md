# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88634 | 0.89556 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89420 | 0.90249 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89145 | 0.89995 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89145 | 0.89995 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89420 | 0.90249 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89703 | 0.90539 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89420 | 0.90249 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89420 | 0.90249 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89420 | 0.90249 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89127 | 0.89959 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89869 | 0.90710 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89420 | 0.90249 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89420 | 0.90249 |
| 3 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89298 | 0.90116 |
| 4 | unsw-nb15-binary | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89109 | 0.89966 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89221 | 0.90051 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89163 | 0.90014 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89163 | 0.90014 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89221 | 0.90051 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89524 | 0.90358 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89221 | 0.90051 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89221 | 0.90051 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89221 | 0.90051 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88800 | 0.89654 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89889 | 0.90735 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89221 | 0.90051 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89221 | 0.90051 |
| 6 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89240 | 0.90054 |
| 7 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89281 | 0.90101 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89299 | 0.90121 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89059 | 0.89911 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89059 | 0.89911 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89299 | 0.90121 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89573 | 0.90401 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89299 | 0.90121 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89299 | 0.90121 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89299 | 0.90121 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89113 | 0.89942 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89983 | 0.90817 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89299 | 0.90121 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89299 | 0.90121 |
| 9 | unsw-nb15-binary | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89059 | 0.89911 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.00646 | -0.00545 |
| 2 | backward_elimination | 3 | paired | +0.00122 | +0.00133 |
| 2 | best_party | 3 | paired | -0.00154 | -0.00121 |
| 2 | cost_aware | 3 | paired | -0.00154 | -0.00121 |
| 2 | diversity_selection | 3 | paired | +0.00122 | +0.00133 |
| 2 | dynamic_selection | 3 | paired | +0.00405 | +0.00423 |
| 2 | equal_weights | 3 | paired | +0.00122 | +0.00133 |
| 2 | exhaustive_selection | 3 | paired | +0.00122 | +0.00133 |
| 2 | forward_selection | 3 | paired | +0.00122 | +0.00133 |
| 2 | learned_weights | 3 | paired | -0.00172 | -0.00157 |
| 2 | stacking | 3 | paired | +0.00570 | +0.00594 |
| 2 | threshold | 3 | paired | +0.00122 | +0.00133 |
| 2 | top_k | 3 | paired | +0.00122 | +0.00133 |
| 4 | – | 3 | paired | -0.00189 | -0.00150 |
| 5 | backward_elimination | 7 | paired | -0.00060 | -0.00050 |
| 5 | best_party | 7 | paired | -0.00118 | -0.00087 |
| 5 | cost_aware | 7 | paired | -0.00118 | -0.00087 |
| 5 | diversity_selection | 7 | paired | -0.00060 | -0.00050 |
| 5 | dynamic_selection | 7 | paired | +0.00243 | +0.00257 |
| 5 | equal_weights | 7 | paired | -0.00060 | -0.00050 |
| 5 | exhaustive_selection | 7 | paired | -0.00060 | -0.00050 |
| 5 | forward_selection | 7 | paired | -0.00060 | -0.00050 |
| 5 | learned_weights | 7 | paired | -0.00481 | -0.00447 |
| 5 | stacking | 7 | paired | +0.00608 | +0.00634 |
| 5 | threshold | 7 | paired | -0.00060 | -0.00050 |
| 5 | top_k | 7 | paired | -0.00060 | -0.00050 |
| 8 | backward_elimination | 6 | paired | +0.00059 | +0.00067 |
| 8 | best_party | 6 | paired | -0.00181 | -0.00143 |
| 8 | cost_aware | 6 | paired | -0.00181 | -0.00143 |
| 8 | diversity_selection | 6 | paired | +0.00059 | +0.00067 |
| 8 | dynamic_selection | 6 | paired | +0.00334 | +0.00347 |
| 8 | equal_weights | 6 | paired | +0.00059 | +0.00067 |
| 8 | exhaustive_selection | 6 | paired | +0.00059 | +0.00067 |
| 8 | forward_selection | 6 | paired | +0.00059 | +0.00067 |
| 8 | learned_weights | 6 | paired | -0.00127 | -0.00112 |
| 8 | stacking | 6 | paired | +0.00743 | +0.00764 |
| 8 | threshold | 6 | paired | +0.00059 | +0.00067 |
| 8 | top_k | 6 | paired | +0.00059 | +0.00067 |
| 9 | – | 6 | paired | -0.00181 | -0.00143 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00040 | +0.00050 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00040 | +0.00050 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00040 | +0.00050 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00151 | -0.00117 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00040 | +0.00050 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00040 | +0.00050 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00040 | +0.00050 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00151 | -0.00117 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00327 | +0.00342 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00339 | -0.00279 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00641 | +0.00664 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00260 | -0.00239 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00040 | +0.00050 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1376 | 2.0443 | – | 3489792 | – |
| 2 | – | – | 16.5007 | – | backward_elimination 4.1574, best_party 2.4963, cost_aware 2.4342, diversity_selection 4.0646, dynamic_selection 4.0523, equal_weights 3.9444, exhaustive_selection 4.1478, forward_selection 3.8310, learned_weights 3.7717, stacking 3.5013, threshold 3.7451, top_k 4.1987 | 25915392 | – |
| 3 | – | – | 11.0950 | 3.9049 | – | – | – |
| 4 | – | – | 0.1926 | 2.2471 | – | 3842048 | – |
| 5 | – | – | 18.8331 | – | backward_elimination 3.9219, best_party 2.2624, cost_aware 2.4113, diversity_selection 3.8191, dynamic_selection 3.6113, equal_weights 4.0932, exhaustive_selection 3.6460, forward_selection 3.4089, learned_weights 3.7498, stacking 3.4897, threshold 3.5013, top_k 3.6155 | 25026560 | – |
| 6 | – | – | 10.8588 | 3.2243 | – | – | – |
| 7 | – | – | 11.1425 | 3.9330 | – | – | – |
| 8 | – | – | 16.6338 | – | backward_elimination 3.5153, best_party 2.0662, cost_aware 2.1007, diversity_selection 3.4807, dynamic_selection 3.8062, equal_weights 3.4889, exhaustive_selection 3.4983, forward_selection 3.6225, learned_weights 3.5425, stacking 3.2850, threshold 3.0389, top_k 3.1163 | 25534464 | – |
| 9 | – | – | 0.1589 | 4.3345 | – | 4997120 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

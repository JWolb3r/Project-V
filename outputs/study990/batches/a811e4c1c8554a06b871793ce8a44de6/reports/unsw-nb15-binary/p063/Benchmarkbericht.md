# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89167 | 0.89978 |
| 2 | unsw-nb15-binary | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89167 | 0.89978 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89167 | 0.89978 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89167 | 0.89978 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89677 | 0.90502 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89167 | 0.89978 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89677 | 0.90502 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89167 | 0.89978 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89167 | 0.89978 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89167 | 0.89978 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89523 | 0.90344 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89167 | 0.89978 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89167 | 0.89978 |
| 4 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89298 | 0.90116 |
| 5 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89134 | 0.89949 |
| 5 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89134 | 0.89949 |
| 5 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89134 | 0.89949 |
| 5 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89637 | 0.90468 |
| 5 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89159 | 0.89973 |
| 5 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89637 | 0.90468 |
| 5 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89134 | 0.89949 |
| 5 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89134 | 0.89949 |
| 5 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89134 | 0.89949 |
| 5 | unsw-nb15-binary | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89479 | 0.90306 |
| 5 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89134 | 0.89949 |
| 5 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89134 | 0.89949 |
| 6 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89240 | 0.90054 |
| 7 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89281 | 0.90101 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89235 | 0.90050 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89235 | 0.90050 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89235 | 0.90050 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89706 | 0.90538 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89235 | 0.90050 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89706 | 0.90538 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89235 | 0.90050 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89235 | 0.90050 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89235 | 0.90050 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89607 | 0.90435 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89235 | 0.90050 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89235 | 0.90050 |
| 9 | unsw-nb15-binary | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89134 | 0.89949 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.00073 | -0.00075 |
| 2 | – | 7 | paired | -0.48783 | -0.22039 |
| 3 | backward_elimination | 6 | paired | -0.00073 | -0.00075 |
| 3 | best_party | 6 | paired | -0.00073 | -0.00075 |
| 3 | cost_aware | 6 | paired | -0.00073 | -0.00075 |
| 3 | diversity_selection | 6 | paired | +0.00437 | +0.00448 |
| 3 | dynamic_selection | 6 | paired | -0.00073 | -0.00075 |
| 3 | equal_weights | 6 | paired | +0.00437 | +0.00448 |
| 3 | exhaustive_selection | 6 | paired | -0.00073 | -0.00075 |
| 3 | forward_selection | 6 | paired | -0.00073 | -0.00075 |
| 3 | learned_weights | 6 | paired | -0.00073 | -0.00075 |
| 3 | stacking | 6 | paired | +0.00283 | +0.00290 |
| 3 | threshold | 6 | paired | -0.00073 | -0.00075 |
| 3 | top_k | 6 | paired | -0.00073 | -0.00075 |
| 5 | backward_elimination | 4 | paired | -0.00164 | -0.00168 |
| 5 | best_party | 4 | paired | -0.00164 | -0.00168 |
| 5 | cost_aware | 4 | paired | -0.00164 | -0.00168 |
| 5 | diversity_selection | 4 | paired | +0.00339 | +0.00351 |
| 5 | dynamic_selection | 4 | paired | -0.00139 | -0.00143 |
| 5 | equal_weights | 4 | paired | +0.00339 | +0.00351 |
| 5 | exhaustive_selection | 4 | paired | -0.00164 | -0.00168 |
| 5 | forward_selection | 4 | paired | -0.00164 | -0.00168 |
| 5 | learned_weights | 4 | paired | -0.00164 | -0.00168 |
| 5 | stacking | 4 | paired | +0.00181 | +0.00189 |
| 5 | threshold | 4 | paired | -0.00164 | -0.00168 |
| 5 | top_k | 4 | paired | -0.00164 | -0.00168 |
| 8 | backward_elimination | 7 | paired | -0.00046 | -0.00051 |
| 8 | best_party | 7 | paired | -0.00046 | -0.00051 |
| 8 | cost_aware | 7 | paired | -0.00046 | -0.00051 |
| 8 | diversity_selection | 7 | paired | +0.00425 | +0.00437 |
| 8 | dynamic_selection | 7 | paired | -0.00046 | -0.00051 |
| 8 | equal_weights | 7 | paired | +0.00425 | +0.00437 |
| 8 | exhaustive_selection | 7 | paired | -0.00046 | -0.00051 |
| 8 | forward_selection | 7 | paired | -0.00046 | -0.00051 |
| 8 | learned_weights | 7 | paired | -0.00046 | -0.00051 |
| 8 | stacking | 7 | paired | +0.00326 | +0.00334 |
| 8 | threshold | 7 | paired | -0.00046 | -0.00051 |
| 8 | top_k | 7 | paired | -0.00046 | -0.00051 |
| 9 | – | 4 | paired | -0.00164 | -0.00168 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00400 | +0.00412 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00094 | -0.00098 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00086 | -0.00090 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00094 | -0.00098 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00094 | -0.00098 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00263 | +0.00271 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16340 | -0.07427 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00094 | -0.00098 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00400 | +0.00412 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00094 | -0.00098 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00094 | -0.00098 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00094 | -0.00098 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00094 | -0.00098 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1356 | 3.4367 | – | 4075520 | – |
| 2 | – | – | 0.0989 | 2.8562 | – | 2531328 | – |
| 3 | – | – | 13.0233 | – | backward_elimination 2.5495, best_party 2.7704, cost_aware 2.1734, diversity_selection 4.1395, dynamic_selection 4.7602, equal_weights 4.5528, exhaustive_selection 2.3371, forward_selection 2.3223, learned_weights 3.7606, stacking 3.8691, threshold 2.3091, top_k 2.3520 | 24969216 | – |
| 4 | – | – | 11.1509 | 3.0245 | – | – | – |
| 5 | – | – | 13.4380 | – | backward_elimination 2.3181, best_party 3.0832, cost_aware 2.3392, diversity_selection 3.8833, dynamic_selection 4.0012, equal_weights 3.8474, exhaustive_selection 2.3061, forward_selection 2.4430, learned_weights 3.7100, stacking 3.5492, threshold 2.2855, top_k 2.2365 | 24567808 | – |
| 6 | – | – | 10.7310 | 4.0951 | – | – | – |
| 7 | – | – | 11.2584 | 3.2788 | – | – | – |
| 8 | – | – | 13.6942 | – | backward_elimination 2.1704, best_party 2.2155, cost_aware 2.1780, diversity_selection 3.7077, dynamic_selection 3.5702, equal_weights 3.5340, exhaustive_selection 2.1557, forward_selection 2.1372, learned_weights 3.8568, stacking 3.5618, threshold 2.1283, top_k 2.2960 | 26165248 | – |
| 9 | – | – | 0.1395 | 3.5523 | – | 2744320 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

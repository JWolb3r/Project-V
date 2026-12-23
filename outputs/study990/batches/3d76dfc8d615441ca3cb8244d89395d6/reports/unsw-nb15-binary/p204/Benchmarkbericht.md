# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77638 | 0.78648 |
| 2 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89133 | 0.89990 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79808 | 0.80785 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82264 | 0.83043 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88941 | 0.89828 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89252 | 0.90114 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89133 | 0.89990 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88941 | 0.89828 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88941 | 0.89828 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82083 | 0.82999 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89442 | 0.90309 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88498 | 0.89355 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89133 | 0.89990 |
| 4 | unsw-nb15-binary | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82181 | 0.83282 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85587 | 0.86401 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82181 | 0.83282 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85587 | 0.86401 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85587 | 0.86401 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89078 | 0.89922 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88703 | 0.89544 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85587 | 0.86401 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85587 | 0.86401 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86357 | 0.87216 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89232 | 0.90080 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88279 | 0.89138 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85587 | 0.86401 |
| 6 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88404 | 0.89271 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88030 | 0.89034 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82738 | 0.83510 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88404 | 0.89271 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89084 | 0.89969 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88749 | 0.89621 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88404 | 0.89271 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88404 | 0.89271 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87949 | 0.88846 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89008 | 0.89884 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88749 | 0.89621 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88749 | 0.89621 |
| 8 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 9 | unsw-nb15-binary | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85637 | 0.86878 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.08951 | -0.08850 |
| 3 | backward_elimination | 6 | paired | +0.02567 | +0.02512 |
| 3 | best_party | 6 | paired | -0.06757 | -0.06692 |
| 3 | cost_aware | 6 | paired | -0.04302 | -0.04434 |
| 3 | diversity_selection | 6 | paired | +0.02376 | +0.02351 |
| 3 | dynamic_selection | 6 | paired | +0.02686 | +0.02636 |
| 3 | equal_weights | 6 | paired | +0.02567 | +0.02512 |
| 3 | exhaustive_selection | 6 | paired | +0.02376 | +0.02351 |
| 3 | forward_selection | 6 | paired | +0.02376 | +0.02351 |
| 3 | learned_weights | 6 | paired | -0.04483 | -0.04479 |
| 3 | stacking | 6 | paired | +0.02876 | +0.02832 |
| 3 | threshold | 6 | paired | +0.01932 | +0.01877 |
| 3 | top_k | 6 | paired | +0.02567 | +0.02512 |
| 4 | – | 2 | paired | -0.04329 | -0.04139 |
| 5 | backward_elimination | 2 | paired | -0.00923 | -0.01020 |
| 5 | best_party | 2 | paired | -0.04329 | -0.04139 |
| 5 | cost_aware | 2 | paired | -0.00923 | -0.01020 |
| 5 | diversity_selection | 2 | paired | -0.00923 | -0.01020 |
| 5 | dynamic_selection | 2 | paired | +0.02568 | +0.02501 |
| 5 | equal_weights | 2 | paired | +0.02193 | +0.02123 |
| 5 | exhaustive_selection | 2 | paired | -0.00923 | -0.01020 |
| 5 | forward_selection | 2 | paired | -0.00923 | -0.01020 |
| 5 | learned_weights | 2 | paired | -0.00152 | -0.00205 |
| 5 | stacking | 2 | paired | +0.02722 | +0.02659 |
| 5 | threshold | 2 | paired | +0.01769 | +0.01717 |
| 5 | top_k | 2 | paired | -0.00923 | -0.01020 |
| 7 | backward_elimination | 8 | paired | +0.01815 | +0.01773 |
| 7 | best_party | 8 | paired | +0.01440 | +0.01535 |
| 7 | cost_aware | 8 | paired | -0.03851 | -0.03989 |
| 7 | diversity_selection | 8 | paired | +0.01815 | +0.01773 |
| 7 | dynamic_selection | 8 | paired | +0.02495 | +0.02470 |
| 7 | equal_weights | 8 | paired | +0.02160 | +0.02122 |
| 7 | exhaustive_selection | 8 | paired | +0.01815 | +0.01773 |
| 7 | forward_selection | 8 | paired | +0.01815 | +0.01773 |
| 7 | learned_weights | 8 | paired | +0.01360 | +0.01347 |
| 7 | stacking | 8 | paired | +0.02419 | +0.02386 |
| 7 | threshold | 8 | paired | +0.02160 | +0.02122 |
| 7 | top_k | 8 | paired | +0.02160 | +0.02122 |
| 9 | – | 6 | paired | -0.00928 | -0.00599 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02307 | +0.02252 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04736 | -0.04529 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01954 | +0.01905 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02672 | +0.02625 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01268 | +0.01205 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01092 | -0.01112 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01089 | +0.01035 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03025 | -0.03148 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03215 | -0.03099 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02583 | +0.02536 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01153 | +0.01088 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01089 | +0.01035 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01089 | +0.01035 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1259 | 13.5644 | – | 3497984 | – |
| 2 | – | – | 0.6404 | 230.7189 | – | – | – |
| 3 | – | – | 2.8455 | – | backward_elimination 250.9367, best_party 2.4636, cost_aware 34.1975, diversity_selection 41.9909, dynamic_selection 241.0277, equal_weights 352.6737, exhaustive_selection 74.5252, forward_selection 84.9522, learned_weights 319.9344, stacking 332.8333, threshold 91.5026, top_k 239.5283 | 27488256 | – |
| 4 | – | – | 0.1242 | 10.9307 | – | 2703360 | – |
| 5 | – | – | 2.7245 | – | backward_elimination 16.5754, best_party 9.8301, cost_aware 16.3546, diversity_selection 18.8441, dynamic_selection 306.8509, equal_weights 312.9365, exhaustive_selection 15.9861, forward_selection 14.0285, learned_weights 323.2029, stacking 301.8346, threshold 74.4112, top_k 17.0381 | 24059904 | – |
| 6 | – | – | 0.9057 | 256.2033 | – | – | – |
| 7 | – | – | 2.5373 | – | backward_elimination 315.3883, best_party 13.7227, cost_aware 29.6868, diversity_selection 317.0456, dynamic_selection 302.5398, equal_weights 321.8871, exhaustive_selection 286.9615, forward_selection 286.8835, learned_weights 298.4596, stacking 318.8992, threshold 340.4270, top_k 327.2617 | 24637440 | – |
| 8 | – | – | 0.5962 | 257.9860 | – | – | – |
| 9 | – | – | 0.1173 | 12.5100 | – | 2523136 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

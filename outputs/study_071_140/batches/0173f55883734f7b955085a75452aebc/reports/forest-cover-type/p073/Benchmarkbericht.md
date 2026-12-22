# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.14440 | 0.51176 |
| 2 | forest-cover-type | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.18157 | 0.51425 |
| 3 | forest-cover-type | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.16510 | 0.50995 |
| 4 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52708 | 0.71527 |
| 4 | forest-cover-type | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52708 | 0.71527 |
| 4 | forest-cover-type | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52708 | 0.71527 |
| 4 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52708 | 0.71527 |
| 4 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48374 | 0.75063 |
| 4 | forest-cover-type | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38478 | 0.73582 |
| 4 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52708 | 0.71527 |
| 4 | forest-cover-type | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52708 | 0.71527 |
| 4 | forest-cover-type | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49704 | 0.73043 |
| 4 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68263 | 0.77549 |
| 4 | forest-cover-type | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52708 | 0.71527 |
| 4 | forest-cover-type | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52708 | 0.71527 |
| 5 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52953 | 0.71422 |
| 5 | forest-cover-type | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52953 | 0.71422 |
| 5 | forest-cover-type | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52953 | 0.71422 |
| 5 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52953 | 0.71422 |
| 5 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.50179 | 0.74749 |
| 5 | forest-cover-type | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.40364 | 0.73032 |
| 5 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52953 | 0.71422 |
| 5 | forest-cover-type | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52953 | 0.71422 |
| 5 | forest-cover-type | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51086 | 0.73030 |
| 5 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68492 | 0.77312 |
| 5 | forest-cover-type | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52953 | 0.71422 |
| 5 | forest-cover-type | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52953 | 0.71422 |
| 6 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.65034 | 0.78514 |
| 7 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.65048 | 0.78245 |
| 8 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65262 | 0.77847 |
| 9 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56836 | 0.74749 |
| 9 | forest-cover-type | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56836 | 0.74749 |
| 9 | forest-cover-type | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56836 | 0.74749 |
| 9 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56836 | 0.74749 |
| 9 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53207 | 0.76690 |
| 9 | forest-cover-type | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42826 | 0.74687 |
| 9 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56836 | 0.74749 |
| 9 | forest-cover-type | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56836 | 0.74749 |
| 9 | forest-cover-type | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56088 | 0.75138 |
| 9 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71070 | 0.79126 |
| 9 | forest-cover-type | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56836 | 0.74749 |
| 9 | forest-cover-type | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56836 | 0.74749 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.50594 | -0.27338 |
| 2 | – | 7 | paired | -0.46891 | -0.26820 |
| 3 | – | 8 | paired | -0.48752 | -0.26851 |
| 4 | backward_elimination | 7 | paired | -0.12341 | -0.06718 |
| 4 | best_party | 7 | paired | -0.12341 | -0.06718 |
| 4 | cost_aware | 7 | paired | -0.12341 | -0.06718 |
| 4 | diversity_selection | 7 | paired | -0.12341 | -0.06718 |
| 4 | dynamic_selection | 7 | paired | -0.16674 | -0.03182 |
| 4 | equal_weights | 7 | paired | -0.26570 | -0.04663 |
| 4 | exhaustive_selection | 7 | paired | -0.12341 | -0.06718 |
| 4 | forward_selection | 7 | paired | -0.12341 | -0.06718 |
| 4 | learned_weights | 7 | paired | -0.15344 | -0.05202 |
| 4 | stacking | 7 | paired | +0.03215 | -0.00696 |
| 4 | threshold | 7 | paired | -0.12341 | -0.06718 |
| 4 | top_k | 7 | paired | -0.12341 | -0.06718 |
| 5 | backward_elimination | 8 | paired | -0.12309 | -0.06424 |
| 5 | best_party | 8 | paired | -0.12309 | -0.06424 |
| 5 | cost_aware | 8 | paired | -0.12309 | -0.06424 |
| 5 | diversity_selection | 8 | paired | -0.12309 | -0.06424 |
| 5 | dynamic_selection | 8 | paired | -0.15083 | -0.03098 |
| 5 | equal_weights | 8 | paired | -0.24898 | -0.04815 |
| 5 | exhaustive_selection | 8 | paired | -0.12309 | -0.06424 |
| 5 | forward_selection | 8 | paired | -0.12309 | -0.06424 |
| 5 | learned_weights | 8 | paired | -0.14176 | -0.04817 |
| 5 | stacking | 8 | paired | +0.03230 | -0.00534 |
| 5 | threshold | 8 | paired | -0.12309 | -0.06424 |
| 5 | top_k | 8 | paired | -0.12309 | -0.06424 |
| 9 | backward_elimination | 6 | paired | -0.08198 | -0.03766 |
| 9 | best_party | 6 | paired | -0.08198 | -0.03766 |
| 9 | cost_aware | 6 | paired | -0.08198 | -0.03766 |
| 9 | diversity_selection | 6 | paired | -0.08198 | -0.03766 |
| 9 | dynamic_selection | 6 | paired | -0.11827 | -0.01824 |
| 9 | equal_weights | 6 | paired | -0.22208 | -0.03828 |
| 9 | exhaustive_selection | 6 | paired | -0.08198 | -0.03766 |
| 9 | forward_selection | 6 | paired | -0.08198 | -0.03766 |
| 9 | learned_weights | 6 | paired | -0.08946 | -0.03376 |
| 9 | stacking | 6 | paired | +0.06036 | +0.00612 |
| 9 | threshold | 6 | paired | -0.08198 | -0.03766 |
| 9 | top_k | 6 | paired | -0.08198 | -0.03766 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10949 | -0.05636 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10949 | -0.05636 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.48746 | -0.27003 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10949 | -0.05636 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14528 | -0.02702 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04160 | -0.00206 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10949 | -0.05636 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10949 | -0.05636 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.24559 | -0.04435 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12822 | -0.04465 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10949 | -0.05636 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10949 | -0.05636 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10949 | -0.05636 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0735 | 0.5381 | – | – | – |
| 2 | – | – | 0.0793 | 0.7631 | – | – | – |
| 3 | – | – | 0.0804 | 0.7160 | – | – | – |
| 4 | – | – | 82.2255 | – | backward_elimination 0.9749, best_party 0.9329, cost_aware 0.9596, diversity_selection 0.9320, dynamic_selection 2.4468, equal_weights 2.5648, exhaustive_selection 0.8986, forward_selection 0.9106, learned_weights 2.4304, stacking 2.4311, threshold 0.9018, top_k 0.9110 | – | – |
| 5 | – | – | 55.0451 | – | backward_elimination 0.9128, best_party 0.8981, cost_aware 0.9149, diversity_selection 0.9095, dynamic_selection 2.3852, equal_weights 2.3695, exhaustive_selection 0.9213, forward_selection 0.9068, learned_weights 2.3798, stacking 2.4325, threshold 0.9022, top_k 0.8974 | – | – |
| 6 | – | – | 29.2013 | 1.0910 | – | – | – |
| 7 | – | – | 36.2490 | 1.3952 | – | – | – |
| 8 | – | – | 28.9270 | 1.1173 | – | – | – |
| 9 | – | – | 55.5765 | – | backward_elimination 0.9585, best_party 0.9402, cost_aware 0.9550, diversity_selection 0.9437, dynamic_selection 2.1833, equal_weights 2.1454, exhaustive_selection 0.9474, forward_selection 0.9284, learned_weights 2.1460, stacking 2.1588, threshold 0.9502, top_k 0.9456 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

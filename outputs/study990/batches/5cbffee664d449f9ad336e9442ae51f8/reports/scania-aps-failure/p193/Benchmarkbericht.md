# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82083 | 0.98738 |
| 3 | scania-aps-failure | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83218 | 0.98713 |
| 3 | scania-aps-failure | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83218 | 0.98713 |
| 3 | scania-aps-failure | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82083 | 0.98738 |
| 3 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.76805 | 0.98500 |
| 3 | scania-aps-failure | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82083 | 0.98738 |
| 3 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82083 | 0.98738 |
| 3 | scania-aps-failure | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83218 | 0.98713 |
| 3 | scania-aps-failure | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84072 | 0.98813 |
| 3 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87212 | 0.98944 |
| 3 | scania-aps-failure | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82444 | 0.98731 |
| 3 | scania-aps-failure | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82083 | 0.98738 |
| 4 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 5 | scania-aps-failure | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82283 | 0.98681 |
| 6 | scania-aps-failure | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81937 | 0.98675 |
| 7 | scania-aps-failure | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81910 | 0.98719 |
| 7 | scania-aps-failure | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84837 | 0.98831 |
| 7 | scania-aps-failure | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84837 | 0.98831 |
| 7 | scania-aps-failure | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84837 | 0.98831 |
| 7 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.76646 | 0.98481 |
| 7 | scania-aps-failure | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81910 | 0.98719 |
| 7 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84837 | 0.98831 |
| 7 | scania-aps-failure | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84837 | 0.98831 |
| 7 | scania-aps-failure | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85268 | 0.98887 |
| 7 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86330 | 0.98925 |
| 7 | scania-aps-failure | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82732 | 0.98744 |
| 7 | scania-aps-failure | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84837 | 0.98831 |
| 8 | scania-aps-failure | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82616 | 0.98756 |
| 8 | scania-aps-failure | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82283 | 0.98681 |
| 8 | scania-aps-failure | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82283 | 0.98681 |
| 8 | scania-aps-failure | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82616 | 0.98756 |
| 8 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.78582 | 0.98581 |
| 8 | scania-aps-failure | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82616 | 0.98756 |
| 8 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82616 | 0.98756 |
| 8 | scania-aps-failure | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82616 | 0.98756 |
| 8 | scania-aps-failure | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84634 | 0.98856 |
| 8 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86237 | 0.98938 |
| 8 | scania-aps-failure | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82616 | 0.98756 |
| 8 | scania-aps-failure | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82616 | 0.98756 |
| 9 | scania-aps-failure | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.74788 | 0.98281 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 4 | paired | -0.01199 | +0.00000 |
| 3 | best_party | 4 | paired | -0.00064 | -0.00025 |
| 3 | cost_aware | 4 | paired | -0.00064 | -0.00025 |
| 3 | diversity_selection | 4 | paired | -0.01199 | +0.00000 |
| 3 | dynamic_selection | 4 | paired | -0.06477 | -0.00238 |
| 3 | equal_weights | 4 | paired | -0.01199 | +0.00000 |
| 3 | exhaustive_selection | 4 | paired | -0.01199 | +0.00000 |
| 3 | forward_selection | 4 | paired | -0.00064 | -0.00025 |
| 3 | learned_weights | 4 | paired | +0.00790 | +0.00075 |
| 3 | stacking | 4 | paired | +0.03930 | +0.00206 |
| 3 | threshold | 4 | paired | -0.00838 | -0.00006 |
| 3 | top_k | 4 | paired | -0.01199 | +0.00000 |
| 5 | – | 2 | paired | -0.01286 | -0.00094 |
| 6 | – | 1 | paired | -0.01276 | -0.00025 |
| 7 | backward_elimination | 1 | paired | -0.01303 | +0.00019 |
| 7 | best_party | 1 | paired | +0.01624 | +0.00131 |
| 7 | cost_aware | 1 | paired | +0.01624 | +0.00131 |
| 7 | diversity_selection | 1 | paired | +0.01624 | +0.00131 |
| 7 | dynamic_selection | 1 | paired | -0.06567 | -0.00219 |
| 7 | equal_weights | 1 | paired | -0.01303 | +0.00019 |
| 7 | exhaustive_selection | 1 | paired | +0.01624 | +0.00131 |
| 7 | forward_selection | 1 | paired | +0.01624 | +0.00131 |
| 7 | learned_weights | 1 | paired | +0.02056 | +0.00187 |
| 7 | stacking | 1 | paired | +0.03117 | +0.00225 |
| 7 | threshold | 1 | paired | -0.00480 | +0.00044 |
| 7 | top_k | 1 | paired | +0.01624 | +0.00131 |
| 8 | backward_elimination | 2 | paired | -0.00953 | -0.00019 |
| 8 | best_party | 2 | paired | -0.01286 | -0.00094 |
| 8 | cost_aware | 2 | paired | -0.01286 | -0.00094 |
| 8 | diversity_selection | 2 | paired | -0.00953 | -0.00019 |
| 8 | dynamic_selection | 2 | paired | -0.04988 | -0.00194 |
| 8 | equal_weights | 2 | paired | -0.00953 | -0.00019 |
| 8 | exhaustive_selection | 2 | paired | -0.00953 | -0.00019 |
| 8 | forward_selection | 2 | paired | -0.00953 | -0.00019 |
| 8 | learned_weights | 2 | paired | +0.01065 | +0.00081 |
| 8 | stacking | 2 | paired | +0.02668 | +0.00162 |
| 8 | threshold | 2 | paired | -0.00953 | -0.00019 |
| 8 | top_k | 2 | paired | -0.00953 | -0.00019 |
| 9 | – | 4 | paired | -0.08494 | -0.00456 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00176 | +0.00038 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00202 | +0.00029 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06010 | -0.00217 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03238 | +0.00198 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00176 | +0.00038 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00091 | +0.00004 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00757 | +0.00006 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.00000 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00176 | +0.00038 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00091 | +0.00004 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03685 | -0.00192 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01304 | +0.00115 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3697 | 10.1349 | – | – | – |
| 2 | – | – | 1.6069 | 14.3827 | – | – | – |
| 3 | – | – | 2.5085 | – | backward_elimination 15.2112, best_party 5.2825, cost_aware 6.1207, diversity_selection 19.2379, dynamic_selection 18.9401, equal_weights 17.2660, exhaustive_selection 16.8594, forward_selection 5.5860, learned_weights 14.3838, stacking 14.4114, threshold 9.8729, top_k 14.8173 | 23068672 | – |
| 4 | – | – | 1.6233 | 11.5350 | – | – | – |
| 5 | – | – | 0.2519 | 6.2458 | – | 4108288 | – |
| 6 | – | – | 0.2853 | 5.6340 | – | 4206592 | – |
| 7 | – | – | 2.8698 | – | backward_elimination 14.3411, best_party 6.3557, cost_aware 6.1326, diversity_selection 4.9084, dynamic_selection 16.9877, equal_weights 19.4478, exhaustive_selection 6.0742, forward_selection 5.5827, learned_weights 16.7904, stacking 17.5674, threshold 13.1710, top_k 6.0778 | 23928832 | – |
| 8 | – | – | 2.8915 | – | backward_elimination 18.1155, best_party 6.1693, cost_aware 6.0278, diversity_selection 17.7979, dynamic_selection 19.3552, equal_weights 18.3483, exhaustive_selection 19.5368, forward_selection 14.9499, learned_weights 16.8955, stacking 18.1002, threshold 17.7664, top_k 17.9730 | 23420928 | – |
| 9 | – | – | 0.2423 | 7.4700 | – | 4386816 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

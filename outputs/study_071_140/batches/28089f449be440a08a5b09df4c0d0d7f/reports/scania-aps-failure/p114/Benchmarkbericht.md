# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83213 | 0.98700 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83213 | 0.98700 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83213 | 0.98700 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83213 | 0.98700 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68299 | 0.98169 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74197 | 0.98388 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83213 | 0.98700 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83213 | 0.98700 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82730 | 0.98694 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83500 | 0.98750 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82894 | 0.98700 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 3 | scania-aps-failure | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78000 | 0.98431 |
| 4 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 5 | scania-aps-failure | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58087 | 0.97844 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82620 | 0.98681 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82620 | 0.98681 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82620 | 0.98681 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82620 | 0.98681 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61547 | 0.97956 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72244 | 0.98313 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82620 | 0.98681 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82620 | 0.98681 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81711 | 0.98656 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84096 | 0.98787 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81574 | 0.98675 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82620 | 0.98681 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80345 | 0.98594 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80345 | 0.98594 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80345 | 0.98594 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80345 | 0.98594 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58744 | 0.97862 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69205 | 0.98188 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80345 | 0.98594 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80345 | 0.98594 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80333 | 0.98600 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82620 | 0.98700 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80585 | 0.98606 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80345 | 0.98594 |
| 8 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 9 | scania-aps-failure | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68438 | 0.98150 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.01344 | -0.00138 |
| 1 | best_party | 4 | paired | -0.01344 | -0.00138 |
| 1 | cost_aware | 4 | paired | -0.01344 | -0.00138 |
| 1 | diversity_selection | 4 | paired | -0.01344 | -0.00138 |
| 1 | dynamic_selection | 4 | paired | -0.16258 | -0.00669 |
| 1 | equal_weights | 4 | paired | -0.10360 | -0.00450 |
| 1 | exhaustive_selection | 4 | paired | -0.01344 | -0.00138 |
| 1 | forward_selection | 4 | paired | -0.01344 | -0.00138 |
| 1 | learned_weights | 4 | paired | -0.01827 | -0.00144 |
| 1 | stacking | 4 | paired | -0.01057 | -0.00087 |
| 1 | threshold | 4 | paired | -0.01663 | -0.00138 |
| 1 | top_k | 4 | paired | -0.01344 | -0.00138 |
| 3 | – | 2 | paired | -0.06802 | -0.00438 |
| 5 | – | 8 | paired | -0.25992 | -0.00975 |
| 6 | backward_elimination | 8 | paired | -0.01459 | -0.00138 |
| 6 | best_party | 8 | paired | -0.01459 | -0.00138 |
| 6 | cost_aware | 8 | paired | -0.01459 | -0.00138 |
| 6 | diversity_selection | 8 | paired | -0.01459 | -0.00138 |
| 6 | dynamic_selection | 8 | paired | -0.22532 | -0.00862 |
| 6 | equal_weights | 8 | paired | -0.11836 | -0.00506 |
| 6 | exhaustive_selection | 8 | paired | -0.01459 | -0.00138 |
| 6 | forward_selection | 8 | paired | -0.01459 | -0.00138 |
| 6 | learned_weights | 8 | paired | -0.02368 | -0.00162 |
| 6 | stacking | 8 | paired | +0.00017 | -0.00031 |
| 6 | threshold | 8 | paired | -0.02505 | -0.00144 |
| 6 | top_k | 8 | paired | -0.01459 | -0.00138 |
| 7 | backward_elimination | 2 | paired | -0.04457 | -0.00275 |
| 7 | best_party | 2 | paired | -0.04457 | -0.00275 |
| 7 | cost_aware | 2 | paired | -0.04457 | -0.00275 |
| 7 | diversity_selection | 2 | paired | -0.04457 | -0.00275 |
| 7 | dynamic_selection | 2 | paired | -0.26058 | -0.01006 |
| 7 | equal_weights | 2 | paired | -0.15597 | -0.00681 |
| 7 | exhaustive_selection | 2 | paired | -0.04457 | -0.00275 |
| 7 | forward_selection | 2 | paired | -0.04457 | -0.00275 |
| 7 | learned_weights | 2 | paired | -0.04469 | -0.00269 |
| 7 | stacking | 2 | paired | -0.02183 | -0.00169 |
| 7 | threshold | 2 | paired | -0.04217 | -0.00263 |
| 7 | top_k | 2 | paired | -0.04457 | -0.00275 |
| 9 | – | 4 | paired | -0.16119 | -0.00687 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01074 | -0.00096 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02420 | -0.00183 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02420 | -0.00183 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02420 | -0.00183 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02420 | -0.00183 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02420 | -0.00183 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02888 | -0.00192 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16305 | -0.00700 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12598 | -0.00546 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02420 | -0.00183 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21616 | -0.00846 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02795 | -0.00181 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02420 | -0.00183 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 26.6970 | – | backward_elimination 0.0162, best_party 0.0154, cost_aware 0.0156, diversity_selection 0.0156, dynamic_selection 0.0919, equal_weights 0.0743, exhaustive_selection 0.0167, forward_selection 0.0157, learned_weights 0.0750, stacking 0.0740, threshold 0.0295, top_k 0.0157 | – | – |
| 2 | – | – | 39.0402 | 0.0596 | – | – | – |
| 3 | – | – | 0.0064 | 0.0269 | – | – | – |
| 4 | – | – | 44.5854 | 0.0662 | – | – | – |
| 5 | – | – | 0.0089 | 0.0355 | – | – | – |
| 6 | – | – | 3.7467 | – | backward_elimination 0.0159, best_party 0.0171, cost_aware 0.0158, diversity_selection 0.0153, dynamic_selection 0.0773, equal_weights 0.0900, exhaustive_selection 0.0155, forward_selection 0.0155, learned_weights 0.0757, stacking 0.0755, threshold 0.0301, top_k 0.0155 | – | – |
| 7 | – | – | 3.8277 | – | backward_elimination 0.0155, best_party 0.0174, cost_aware 0.0168, diversity_selection 0.0169, dynamic_selection 0.0812, equal_weights 0.0753, exhaustive_selection 0.0158, forward_selection 0.0175, learned_weights 0.0900, stacking 0.0748, threshold 0.0312, top_k 0.0159 | – | – |
| 8 | – | – | 46.0957 | 0.0814 | – | – | – |
| 9 | – | – | 0.0065 | 0.0274 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

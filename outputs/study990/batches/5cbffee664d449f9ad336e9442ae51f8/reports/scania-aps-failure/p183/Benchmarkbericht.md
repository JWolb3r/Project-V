# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.76654 | 0.98400 |
| 4 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 5 | scania-aps-failure | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77439 | 0.98438 |
| 6 | scania-aps-failure | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84046 | 0.98787 |
| 6 | scania-aps-failure | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84046 | 0.98787 |
| 6 | scania-aps-failure | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84046 | 0.98787 |
| 6 | scania-aps-failure | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84046 | 0.98787 |
| 6 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77314 | 0.98500 |
| 6 | scania-aps-failure | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.79500 | 0.98600 |
| 6 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84046 | 0.98787 |
| 6 | scania-aps-failure | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84046 | 0.98787 |
| 6 | scania-aps-failure | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.82789 | 0.98744 |
| 6 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84858 | 0.98844 |
| 6 | scania-aps-failure | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.79500 | 0.98600 |
| 6 | scania-aps-failure | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84046 | 0.98787 |
| 7 | scania-aps-failure | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84464 | 0.98806 |
| 8 | scania-aps-failure | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84464 | 0.98806 |
| 8 | scania-aps-failure | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84464 | 0.98806 |
| 8 | scania-aps-failure | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84464 | 0.98806 |
| 8 | scania-aps-failure | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84464 | 0.98806 |
| 8 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77253 | 0.98513 |
| 8 | scania-aps-failure | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.78682 | 0.98575 |
| 8 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84464 | 0.98806 |
| 8 | scania-aps-failure | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84464 | 0.98806 |
| 8 | scania-aps-failure | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83420 | 0.98794 |
| 8 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84375 | 0.98813 |
| 8 | scania-aps-failure | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.78682 | 0.98575 |
| 8 | scania-aps-failure | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84464 | 0.98806 |
| 9 | scania-aps-failure | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84399 | 0.98831 |
| 9 | scania-aps-failure | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84399 | 0.98831 |
| 9 | scania-aps-failure | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84399 | 0.98831 |
| 9 | scania-aps-failure | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84399 | 0.98831 |
| 9 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.78627 | 0.98569 |
| 9 | scania-aps-failure | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.80063 | 0.98631 |
| 9 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84399 | 0.98831 |
| 9 | scania-aps-failure | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84399 | 0.98831 |
| 9 | scania-aps-failure | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84365 | 0.98844 |
| 9 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84985 | 0.98862 |
| 9 | scania-aps-failure | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.80063 | 0.98631 |
| 9 | scania-aps-failure | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84399 | 0.98831 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.06916 | -0.00375 |
| 5 | – | 1 | paired | -0.05774 | -0.00262 |
| 6 | backward_elimination | 1 | paired | +0.00833 | +0.00087 |
| 6 | best_party | 1 | paired | +0.00833 | +0.00087 |
| 6 | cost_aware | 1 | paired | +0.00833 | +0.00087 |
| 6 | diversity_selection | 1 | paired | +0.00833 | +0.00087 |
| 6 | dynamic_selection | 1 | paired | -0.05899 | -0.00200 |
| 6 | equal_weights | 1 | paired | -0.03713 | -0.00100 |
| 6 | exhaustive_selection | 1 | paired | +0.00833 | +0.00087 |
| 6 | forward_selection | 1 | paired | +0.00833 | +0.00087 |
| 6 | learned_weights | 1 | paired | -0.00424 | +0.00044 |
| 6 | stacking | 1 | paired | +0.01645 | +0.00144 |
| 6 | threshold | 1 | paired | -0.03713 | -0.00100 |
| 6 | top_k | 1 | paired | +0.00833 | +0.00087 |
| 7 | – | 4 | paired | +0.01182 | +0.00069 |
| 8 | backward_elimination | 4 | paired | +0.01182 | +0.00069 |
| 8 | best_party | 4 | paired | +0.01182 | +0.00069 |
| 8 | cost_aware | 4 | paired | +0.01182 | +0.00069 |
| 8 | diversity_selection | 4 | paired | +0.01182 | +0.00069 |
| 8 | dynamic_selection | 4 | paired | -0.06029 | -0.00225 |
| 8 | equal_weights | 4 | paired | -0.04600 | -0.00162 |
| 8 | exhaustive_selection | 4 | paired | +0.01182 | +0.00069 |
| 8 | forward_selection | 4 | paired | +0.01182 | +0.00069 |
| 8 | learned_weights | 4 | paired | +0.00137 | +0.00056 |
| 8 | stacking | 4 | paired | +0.01093 | +0.00075 |
| 8 | threshold | 4 | paired | -0.04600 | -0.00162 |
| 8 | top_k | 4 | paired | +0.01182 | +0.00069 |
| 9 | backward_elimination | 2 | paired | +0.00830 | +0.00056 |
| 9 | best_party | 2 | paired | +0.00830 | +0.00056 |
| 9 | cost_aware | 2 | paired | +0.00830 | +0.00056 |
| 9 | diversity_selection | 2 | paired | +0.00830 | +0.00056 |
| 9 | dynamic_selection | 2 | paired | -0.04943 | -0.00206 |
| 9 | equal_weights | 2 | paired | -0.03506 | -0.00144 |
| 9 | exhaustive_selection | 2 | paired | +0.00830 | +0.00056 |
| 9 | forward_selection | 2 | paired | +0.00830 | +0.00056 |
| 9 | learned_weights | 2 | paired | +0.00796 | +0.00069 |
| 9 | stacking | 2 | paired | +0.01416 | +0.00087 |
| 9 | threshold | 2 | paired | -0.03506 | -0.00144 |
| 9 | top_k | 2 | paired | +0.00830 | +0.00056 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00948 | +0.00071 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03836 | -0.00190 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00170 | +0.00056 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00948 | +0.00071 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00948 | +0.00071 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01384 | +0.00102 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00948 | +0.00071 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00948 | +0.00071 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03940 | -0.00135 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00948 | +0.00071 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03940 | -0.00135 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00948 | +0.00071 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05623 | -0.00210 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8099 | 10.2190 | – | – | – |
| 2 | – | – | 0.8024 | 11.0343 | – | – | – |
| 3 | – | – | 0.2766 | 8.3513 | – | 3907584 | – |
| 4 | – | – | 1.0914 | 11.0743 | – | – | – |
| 5 | – | – | 0.1644 | 5.0232 | – | 4259840 | – |
| 6 | – | – | 1.7962 | – | backward_elimination 7.9041, best_party 9.0376, cost_aware 8.8275, diversity_selection 8.5204, dynamic_selection 14.5284, equal_weights 15.5424, exhaustive_selection 7.8286, forward_selection 7.8201, learned_weights 16.1212, stacking 16.5368, threshold 12.2237, top_k 5.5972 | 24162304 | – |
| 7 | – | – | 0.3439 | 6.2862 | – | 4206592 | – |
| 8 | – | – | 2.5262 | – | backward_elimination 7.6500, best_party 8.3488, cost_aware 7.1240, diversity_selection 8.1132, dynamic_selection 13.6720, equal_weights 16.1779, exhaustive_selection 7.1073, forward_selection 7.2865, learned_weights 14.7199, stacking 16.6253, threshold 17.1420, top_k 6.6741 | 23666688 | – |
| 9 | – | – | 2.2321 | – | backward_elimination 6.1975, best_party 6.8544, cost_aware 7.2840, diversity_selection 6.4505, dynamic_selection 15.2607, equal_weights 16.5768, exhaustive_selection 9.0856, forward_selection 7.5463, learned_weights 13.5849, stacking 14.8878, threshold 12.2234, top_k 5.9922 | 23298048 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

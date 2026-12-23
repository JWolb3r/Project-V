# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.08051 | 0.33633 |
| 3 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 4 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39256 | 0.71997 |
| 4 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39256 | 0.71997 |
| 4 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39256 | 0.71997 |
| 4 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39256 | 0.71997 |
| 4 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35897 | 0.69346 |
| 4 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34521 | 0.68572 |
| 4 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39256 | 0.71997 |
| 4 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39256 | 0.71997 |
| 4 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38993 | 0.72007 |
| 4 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37068 | 0.72569 |
| 4 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39256 | 0.71997 |
| 4 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39256 | 0.71997 |
| 5 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38762 | 0.72050 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38762 | 0.72050 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38762 | 0.72050 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38762 | 0.72050 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37421 | 0.71351 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34688 | 0.72410 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38762 | 0.72050 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38762 | 0.72050 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38369 | 0.72378 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36635 | 0.72739 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38762 | 0.72050 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38762 | 0.72050 |
| 7 | unsw-nb15-multiclass | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.07908 | 0.33783 |
| 8 | unsw-nb15-multiclass | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38494 | 0.72104 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38494 | 0.72104 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38494 | 0.72104 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38494 | 0.72104 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38494 | 0.72104 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37412 | 0.71336 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35061 | 0.71603 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38494 | 0.72104 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38494 | 0.72104 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38146 | 0.72366 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36546 | 0.72686 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38494 | 0.72104 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38494 | 0.72104 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.31078 | -0.38247 |
| 4 | backward_elimination | 1 | paired | +0.00127 | +0.00117 |
| 4 | best_party | 1 | paired | +0.00127 | +0.00117 |
| 4 | cost_aware | 1 | paired | +0.00127 | +0.00117 |
| 4 | diversity_selection | 1 | paired | +0.00127 | +0.00117 |
| 4 | dynamic_selection | 1 | paired | -0.03232 | -0.02534 |
| 4 | equal_weights | 1 | paired | -0.04608 | -0.03308 |
| 4 | exhaustive_selection | 1 | paired | +0.00127 | +0.00117 |
| 4 | forward_selection | 1 | paired | +0.00127 | +0.00117 |
| 4 | learned_weights | 1 | paired | -0.00137 | +0.00127 |
| 4 | stacking | 1 | paired | -0.02061 | +0.00690 |
| 4 | threshold | 1 | paired | +0.00127 | +0.00117 |
| 4 | top_k | 1 | paired | +0.00127 | +0.00117 |
| 6 | backward_elimination | 3 | paired | +0.00095 | +0.00167 |
| 6 | best_party | 3 | paired | +0.00095 | +0.00167 |
| 6 | cost_aware | 3 | paired | +0.00095 | +0.00167 |
| 6 | diversity_selection | 3 | paired | +0.00095 | +0.00167 |
| 6 | dynamic_selection | 3 | paired | -0.01246 | -0.00532 |
| 6 | equal_weights | 3 | paired | -0.03979 | +0.00527 |
| 6 | exhaustive_selection | 3 | paired | +0.00095 | +0.00167 |
| 6 | forward_selection | 3 | paired | +0.00095 | +0.00167 |
| 6 | learned_weights | 3 | paired | -0.00298 | +0.00494 |
| 6 | stacking | 3 | paired | -0.02033 | +0.00855 |
| 6 | threshold | 3 | paired | +0.00095 | +0.00167 |
| 6 | top_k | 3 | paired | +0.00095 | +0.00167 |
| 7 | – | 3 | paired | -0.30759 | -0.38100 |
| 8 | – | 5 | paired | +0.00039 | +0.00278 |
| 9 | backward_elimination | 5 | paired | +0.00039 | +0.00278 |
| 9 | best_party | 5 | paired | +0.00039 | +0.00278 |
| 9 | cost_aware | 5 | paired | +0.00039 | +0.00278 |
| 9 | diversity_selection | 5 | paired | +0.00039 | +0.00278 |
| 9 | dynamic_selection | 5 | paired | -0.01043 | -0.00490 |
| 9 | equal_weights | 5 | paired | -0.03394 | -0.00223 |
| 9 | exhaustive_selection | 5 | paired | +0.00039 | +0.00278 |
| 9 | forward_selection | 5 | paired | +0.00039 | +0.00278 |
| 9 | learned_weights | 5 | paired | -0.00309 | +0.00540 |
| 9 | stacking | 5 | paired | -0.01910 | +0.00859 |
| 9 | threshold | 5 | paired | +0.00039 | +0.00278 |
| 9 | top_k | 5 | paired | +0.00039 | +0.00278 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.20600 | -0.25356 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00248 | +0.00387 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00087 | +0.00187 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00087 | +0.00187 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01840 | -0.01185 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00087 | +0.00187 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03994 | -0.01001 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00087 | +0.00187 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00087 | +0.00187 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00087 | +0.00187 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02001 | +0.00801 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00087 | +0.00187 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00087 | +0.00187 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5806 | 203.0165 | – | – | – |
| 2 | – | – | 0.1946 | 128.4876 | – | 3780608 | – |
| 3 | – | – | 0.4766 | 192.6647 | – | – | – |
| 4 | – | – | 1.1645 | – | backward_elimination 115.5324, best_party 119.7641, cost_aware 115.3117, diversity_selection 116.2143, dynamic_selection 231.7345, equal_weights 230.7599, exhaustive_selection 107.8214, forward_selection 120.9736, learned_weights 245.0070, stacking 229.4235, threshold 122.4647, top_k 116.7336 | 23138304 | – |
| 5 | – | – | 0.6700 | 201.7743 | – | – | – |
| 6 | – | – | 1.0413 | – | backward_elimination 110.6356, best_party 97.8771, cost_aware 86.1840, diversity_selection 101.3274, dynamic_selection 213.4311, equal_weights 241.0657, exhaustive_selection 111.3157, forward_selection 116.9632, learned_weights 229.4951, stacking 231.9570, threshold 112.5884, top_k 112.3506 | 26767360 | – |
| 7 | – | – | 0.1800 | 112.5294 | – | 3784704 | – |
| 8 | – | – | 0.2513 | 120.8382 | – | 3088384 | – |
| 9 | – | – | 1.3739 | – | backward_elimination 117.7952, best_party 122.5464, cost_aware 120.1274, diversity_selection 111.5277, dynamic_selection 229.3442, equal_weights 244.9339, exhaustive_selection 112.9640, forward_selection 114.9760, learned_weights 229.5074, stacking 234.7593, threshold 122.8565, top_k 126.2023 | 24399872 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

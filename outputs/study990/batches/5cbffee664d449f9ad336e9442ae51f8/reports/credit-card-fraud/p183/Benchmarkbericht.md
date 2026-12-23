# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89683 | 0.99953 |
| 1 | credit-card-fraud | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89683 | 0.99953 |
| 1 | credit-card-fraud | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89683 | 0.99953 |
| 1 | credit-card-fraud | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89683 | 0.99953 |
| 1 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 1 | credit-card-fraud | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 1 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89683 | 0.99953 |
| 1 | credit-card-fraud | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89683 | 0.99953 |
| 1 | credit-card-fraud | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89683 | 0.99953 |
| 1 | credit-card-fraud | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89013 | 0.99953 |
| 1 | credit-card-fraud | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89683 | 0.99953 |
| 1 | credit-card-fraud | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89683 | 0.99953 |
| 2 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77164 | 0.99917 |
| 4 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89188 | 0.99953 |
| 5 | credit-card-fraud | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89188 | 0.99953 |
| 5 | credit-card-fraud | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89188 | 0.99953 |
| 5 | credit-card-fraud | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89188 | 0.99953 |
| 5 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 5 | credit-card-fraud | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 5 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89188 | 0.99953 |
| 5 | credit-card-fraud | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89188 | 0.99953 |
| 5 | credit-card-fraud | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 5 | credit-card-fraud | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 5 | credit-card-fraud | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89188 | 0.99953 |
| 6 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63608 | 0.99888 |
| 8 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 8 | credit-card-fraud | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 8 | credit-card-fraud | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 8 | credit-card-fraud | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 8 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.76450 | 0.99916 |
| 8 | credit-card-fraud | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.76450 | 0.99916 |
| 8 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 8 | credit-card-fraud | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 8 | credit-card-fraud | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 8 | credit-card-fraud | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89188 | 0.99953 |
| 8 | credit-card-fraud | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 8 | credit-card-fraud | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 9 | credit-card-fraud | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89188 | 0.99953 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.00150 | -0.00002 |
| 1 | best_party | 4 | paired | -0.00150 | -0.00002 |
| 1 | cost_aware | 4 | paired | -0.00150 | -0.00002 |
| 1 | diversity_selection | 4 | paired | -0.00150 | -0.00002 |
| 1 | dynamic_selection | 4 | paired | -0.03949 | -0.00012 |
| 1 | equal_weights | 4 | paired | -0.03949 | -0.00012 |
| 1 | exhaustive_selection | 4 | paired | -0.00150 | -0.00002 |
| 1 | forward_selection | 4 | paired | -0.00150 | -0.00002 |
| 1 | learned_weights | 4 | paired | -0.00150 | -0.00002 |
| 1 | stacking | 4 | paired | -0.00820 | -0.00002 |
| 1 | threshold | 4 | paired | -0.00150 | -0.00002 |
| 1 | top_k | 4 | paired | -0.00150 | -0.00002 |
| 3 | – | 4 | paired | -0.12669 | -0.00037 |
| 5 | backward_elimination | 6 | paired | -0.00644 | -0.00002 |
| 5 | best_party | 6 | paired | -0.00644 | -0.00002 |
| 5 | cost_aware | 6 | paired | -0.00644 | -0.00002 |
| 5 | diversity_selection | 6 | paired | -0.00644 | -0.00002 |
| 5 | dynamic_selection | 6 | paired | -0.01320 | -0.00004 |
| 5 | equal_weights | 6 | paired | -0.01320 | -0.00004 |
| 5 | exhaustive_selection | 6 | paired | -0.00644 | -0.00002 |
| 5 | forward_selection | 6 | paired | -0.00644 | -0.00002 |
| 5 | learned_weights | 6 | paired | -0.00161 | +0.00000 |
| 5 | stacking | 6 | paired | -0.03406 | -0.00011 |
| 5 | threshold | 6 | paired | -0.01320 | -0.00004 |
| 5 | top_k | 6 | paired | -0.00644 | -0.00002 |
| 7 | – | 2 | paired | -0.26224 | -0.00067 |
| 8 | backward_elimination | 2 | paired | +0.00156 | +0.00000 |
| 8 | best_party | 2 | paired | +0.00156 | +0.00000 |
| 8 | cost_aware | 2 | paired | +0.00156 | +0.00000 |
| 8 | diversity_selection | 2 | paired | +0.00156 | +0.00000 |
| 8 | dynamic_selection | 2 | paired | -0.13383 | -0.00039 |
| 8 | equal_weights | 2 | paired | -0.13383 | -0.00039 |
| 8 | exhaustive_selection | 2 | paired | +0.00156 | +0.00000 |
| 8 | forward_selection | 2 | paired | +0.00156 | +0.00000 |
| 8 | learned_weights | 2 | paired | +0.00156 | +0.00000 |
| 8 | stacking | 2 | paired | -0.00644 | -0.00002 |
| 8 | threshold | 2 | paired | +0.00156 | +0.00000 |
| 8 | top_k | 2 | paired | +0.00156 | +0.00000 |
| 9 | – | 6 | paired | -0.00644 | -0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00212 | -0.00001 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00212 | -0.00001 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00051 | -0.00001 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00212 | -0.00001 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00212 | -0.00001 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00212 | -0.00001 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06217 | -0.00018 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06217 | -0.00018 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00212 | -0.00001 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00212 | -0.00001 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.13179 | -0.00035 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00438 | -0.00002 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01623 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.7550 | – | backward_elimination 135.0166, best_party 131.6458, cost_aware 171.3225, diversity_selection 167.3874, dynamic_selection 286.0261, equal_weights 271.9375, exhaustive_selection 162.6891, forward_selection 166.7106, learned_weights 269.4602, stacking 274.1541, threshold 166.0667, top_k 160.8930 | 9994240 | – |
| 2 | – | – | 0.6243 | 46.7949 | – | – | – |
| 3 | – | – | 0.4274 | 86.7071 | – | 6529024 | – |
| 4 | – | – | 0.5396 | 50.9031 | – | – | – |
| 5 | – | – | 5.6363 | – | backward_elimination 144.3261, best_party 137.7079, cost_aware 149.9470, diversity_selection 145.5873, dynamic_selection 234.4025, equal_weights 224.1772, exhaustive_selection 133.0657, forward_selection 116.4177, learned_weights 176.5832, stacking 235.7466, threshold 224.8409, top_k 147.8992 | 10035200 | – |
| 6 | – | – | 0.5944 | 46.0863 | – | – | – |
| 7 | – | – | 0.4139 | 140.6461 | – | 6508544 | – |
| 8 | – | – | 6.6174 | – | backward_elimination 116.0621, best_party 111.3040, cost_aware 127.0547, diversity_selection 124.4947, dynamic_selection 291.8949, equal_weights 282.4442, exhaustive_selection 122.5880, forward_selection 108.4457, learned_weights 292.1548, stacking 287.2292, threshold 116.5983, top_k 112.1095 | 9703424 | – |
| 9 | – | – | 0.4859 | 119.2076 | – | 9633792 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

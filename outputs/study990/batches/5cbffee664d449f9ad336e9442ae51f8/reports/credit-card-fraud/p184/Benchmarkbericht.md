# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89188 | 0.99953 |
| 2 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.76450 | 0.99916 |
| 3 | credit-card-fraud | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.76450 | 0.99916 |
| 3 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89188 | 0.99953 |
| 3 | credit-card-fraud | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 4 | credit-card-fraud | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63608 | 0.99888 |
| 5 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.99953 |
| 5 | credit-card-fraud | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.99953 |
| 5 | credit-card-fraud | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.99953 |
| 5 | credit-card-fraud | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.99953 |
| 5 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 5 | credit-card-fraud | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 5 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.99953 |
| 5 | credit-card-fraud | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.99953 |
| 5 | credit-card-fraud | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.99953 |
| 5 | credit-card-fraud | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89013 | 0.99953 |
| 5 | credit-card-fraud | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.99953 |
| 5 | credit-card-fraud | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.99953 |
| 6 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89188 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89188 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89188 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89188 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 7 | credit-card-fraud | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 7 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89188 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89188 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 7 | credit-card-fraud | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 7 | credit-card-fraud | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89188 | 0.99953 |
| 8 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 9 | credit-card-fraud | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77164 | 0.99917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.00644 | -0.00002 |
| 3 | backward_elimination | 2 | paired | +0.00156 | +0.00000 |
| 3 | best_party | 2 | paired | +0.00156 | +0.00000 |
| 3 | cost_aware | 2 | paired | +0.00156 | +0.00000 |
| 3 | diversity_selection | 2 | paired | +0.00156 | +0.00000 |
| 3 | dynamic_selection | 2 | paired | -0.13383 | -0.00039 |
| 3 | equal_weights | 2 | paired | -0.13383 | -0.00039 |
| 3 | exhaustive_selection | 2 | paired | +0.00156 | +0.00000 |
| 3 | forward_selection | 2 | paired | +0.00156 | +0.00000 |
| 3 | learned_weights | 2 | paired | +0.00156 | +0.00000 |
| 3 | stacking | 2 | paired | -0.00644 | -0.00002 |
| 3 | threshold | 2 | paired | +0.00156 | +0.00000 |
| 3 | top_k | 2 | paired | +0.00156 | +0.00000 |
| 4 | – | 2 | paired | -0.26224 | -0.00067 |
| 5 | backward_elimination | 6 | paired | -0.00150 | -0.00002 |
| 5 | best_party | 6 | paired | -0.00150 | -0.00002 |
| 5 | cost_aware | 6 | paired | -0.00150 | -0.00002 |
| 5 | diversity_selection | 6 | paired | -0.00150 | -0.00002 |
| 5 | dynamic_selection | 6 | paired | -0.03949 | -0.00012 |
| 5 | equal_weights | 6 | paired | -0.03949 | -0.00012 |
| 5 | exhaustive_selection | 6 | paired | -0.00150 | -0.00002 |
| 5 | forward_selection | 6 | paired | -0.00150 | -0.00002 |
| 5 | learned_weights | 6 | paired | -0.00150 | -0.00002 |
| 5 | stacking | 6 | paired | -0.00820 | -0.00002 |
| 5 | threshold | 6 | paired | -0.00150 | -0.00002 |
| 5 | top_k | 6 | paired | -0.00150 | -0.00002 |
| 7 | backward_elimination | 8 | paired | -0.00644 | -0.00002 |
| 7 | best_party | 8 | paired | -0.00644 | -0.00002 |
| 7 | cost_aware | 8 | paired | -0.00644 | -0.00002 |
| 7 | diversity_selection | 8 | paired | -0.00644 | -0.00002 |
| 7 | dynamic_selection | 8 | paired | -0.01320 | -0.00004 |
| 7 | equal_weights | 8 | paired | -0.01320 | -0.00004 |
| 7 | exhaustive_selection | 8 | paired | -0.00644 | -0.00002 |
| 7 | forward_selection | 8 | paired | -0.00644 | -0.00002 |
| 7 | learned_weights | 8 | paired | -0.00161 | +0.00000 |
| 7 | stacking | 8 | paired | -0.03406 | -0.00011 |
| 7 | threshold | 8 | paired | -0.01320 | -0.00004 |
| 7 | top_k | 8 | paired | -0.00644 | -0.00002 |
| 9 | – | 6 | paired | -0.12669 | -0.00037 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00212 | -0.00001 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00212 | -0.00001 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00212 | -0.00001 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00051 | -0.00001 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06217 | -0.00018 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00438 | -0.00002 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00212 | -0.00001 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06217 | -0.00018 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00212 | -0.00001 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00212 | -0.00001 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01623 | -0.00005 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00212 | -0.00001 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13179 | -0.00035 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5006 | 119.9120 | – | 6688768 | – |
| 2 | – | – | 0.6042 | 46.5990 | – | – | – |
| 3 | – | – | 5.9243 | – | backward_elimination 94.3691, best_party 84.9603, cost_aware 87.2375, diversity_selection 127.0416, dynamic_selection 306.3687, equal_weights 298.8887, exhaustive_selection 113.5571, forward_selection 122.6130, learned_weights 306.8257, stacking 293.2371, threshold 123.9261, top_k 113.4149 | 9756672 | – |
| 4 | – | – | 0.4659 | 140.5107 | – | 7954432 | – |
| 5 | – | – | 5.8309 | – | backward_elimination 161.6887, best_party 158.5605, cost_aware 158.8178, diversity_selection 157.2068, dynamic_selection 274.7867, equal_weights 270.0262, exhaustive_selection 156.5444, forward_selection 145.4267, learned_weights 207.6887, stacking 263.1940, threshold 160.0903, top_k 162.1027 | 9691136 | – |
| 6 | – | – | 0.7306 | 52.1128 | – | – | – |
| 7 | – | – | 5.9707 | – | backward_elimination 145.5484, best_party 135.8030, cost_aware 147.0489, diversity_selection 141.3227, dynamic_selection 227.5219, equal_weights 227.1117, exhaustive_selection 132.4247, forward_selection 142.0878, learned_weights 222.6952, stacking 235.9512, threshold 234.8997, top_k 138.4507 | 9588736 | – |
| 8 | – | – | 0.7276 | 46.7872 | – | – | – |
| 9 | – | – | 0.4118 | 89.0034 | – | 9330688 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

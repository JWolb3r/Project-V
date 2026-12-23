# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 1 | credit-card-fraud | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 1 | credit-card-fraud | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 1 | credit-card-fraud | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 1 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83019 | 0.99933 |
| 1 | credit-card-fraud | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85522 | 0.99939 |
| 1 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 1 | credit-card-fraud | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 1 | credit-card-fraud | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 1 | credit-card-fraud | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87487 | 0.99947 |
| 1 | credit-card-fraud | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85522 | 0.99939 |
| 1 | credit-card-fraud | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88082 | 0.99947 |
| 3 | credit-card-fraud | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83040 | 0.99928 |
| 4 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |
| 6 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88082 | 0.99947 |
| 7 | credit-card-fraud | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88082 | 0.99947 |
| 7 | credit-card-fraud | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88082 | 0.99947 |
| 7 | credit-card-fraud | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88082 | 0.99947 |
| 7 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82415 | 0.99932 |
| 7 | credit-card-fraud | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 7 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88082 | 0.99947 |
| 7 | credit-card-fraud | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88082 | 0.99947 |
| 7 | credit-card-fraud | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 7 | credit-card-fraud | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88082 | 0.99947 |
| 7 | credit-card-fraud | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88082 | 0.99947 |
| 8 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 8 | credit-card-fraud | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83040 | 0.99928 |
| 8 | credit-card-fraud | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83040 | 0.99928 |
| 8 | credit-card-fraud | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83040 | 0.99928 |
| 8 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 8 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 8 | credit-card-fraud | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83040 | 0.99928 |
| 8 | credit-card-fraud | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 8 | credit-card-fraud | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 8 | credit-card-fraud | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 8 | credit-card-fraud | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.02051 | -0.00009 |
| 1 | best_party | 9 | paired | -0.02051 | -0.00009 |
| 1 | cost_aware | 9 | paired | -0.02051 | -0.00009 |
| 1 | diversity_selection | 9 | paired | -0.02051 | -0.00009 |
| 1 | dynamic_selection | 9 | paired | -0.06813 | -0.00021 |
| 1 | equal_weights | 9 | paired | -0.04311 | -0.00016 |
| 1 | exhaustive_selection | 9 | paired | -0.02051 | -0.00009 |
| 1 | forward_selection | 9 | paired | -0.02051 | -0.00009 |
| 1 | learned_weights | 9 | paired | -0.01942 | -0.00007 |
| 1 | stacking | 9 | paired | -0.02346 | -0.00007 |
| 1 | threshold | 9 | paired | -0.04311 | -0.00016 |
| 1 | top_k | 9 | paired | -0.02051 | -0.00009 |
| 2 | – | 4 | paired | -0.01750 | -0.00007 |
| 3 | – | 6 | paired | -0.06792 | -0.00026 |
| 5 | – | 9 | paired | -0.05138 | -0.00019 |
| 7 | backward_elimination | 4 | paired | -0.01750 | -0.00007 |
| 7 | best_party | 4 | paired | -0.01750 | -0.00007 |
| 7 | cost_aware | 4 | paired | -0.01750 | -0.00007 |
| 7 | diversity_selection | 4 | paired | -0.01750 | -0.00007 |
| 7 | dynamic_selection | 4 | paired | -0.07417 | -0.00023 |
| 7 | equal_weights | 4 | paired | -0.04254 | -0.00014 |
| 7 | exhaustive_selection | 4 | paired | -0.01750 | -0.00007 |
| 7 | forward_selection | 4 | paired | -0.01750 | -0.00007 |
| 7 | learned_weights | 4 | paired | -0.01634 | -0.00005 |
| 7 | stacking | 4 | paired | -0.01320 | -0.00004 |
| 7 | threshold | 4 | paired | -0.01750 | -0.00007 |
| 7 | top_k | 4 | paired | -0.01750 | -0.00007 |
| 8 | backward_elimination | 6 | paired | -0.00328 | +0.00000 |
| 8 | best_party | 6 | paired | -0.06792 | -0.00026 |
| 8 | cost_aware | 6 | paired | -0.06792 | -0.00026 |
| 8 | diversity_selection | 6 | paired | -0.06792 | -0.00026 |
| 8 | dynamic_selection | 6 | paired | -0.02871 | -0.00009 |
| 8 | equal_weights | 6 | paired | -0.00328 | +0.00000 |
| 8 | exhaustive_selection | 6 | paired | -0.00328 | +0.00000 |
| 8 | forward_selection | 6 | paired | -0.06792 | -0.00026 |
| 8 | learned_weights | 6 | paired | -0.03406 | -0.00011 |
| 8 | stacking | 6 | paired | -0.00328 | +0.00000 |
| 8 | threshold | 6 | paired | -0.00328 | +0.00000 |
| 8 | top_k | 6 | paired | -0.00328 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03531 | -0.00014 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02964 | -0.00010 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03531 | -0.00014 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04560 | -0.00018 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02129 | -0.00008 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05700 | -0.00018 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01331 | -0.00004 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02327 | -0.00008 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01376 | -0.00005 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01376 | -0.00005 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01376 | -0.00005 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03531 | -0.00014 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03531 | -0.00014 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.3095 | – | backward_elimination 34.3525, best_party 31.1107, cost_aware 37.2654, diversity_selection 31.3583, dynamic_selection 172.3375, equal_weights 127.9150, exhaustive_selection 23.5915, forward_selection 22.5448, learned_weights 150.3927, stacking 172.7171, threshold 173.6272, top_k 35.7384 | 10084352 | – |
| 2 | – | – | 0.2698 | 37.2706 | – | 9654272 | – |
| 3 | – | – | 0.3198 | 54.3293 | – | 9310208 | – |
| 4 | – | – | 0.6641 | 43.4179 | – | – | – |
| 5 | – | – | 0.2747 | 59.4831 | – | 5840896 | – |
| 6 | – | – | 0.5835 | 43.3282 | – | – | – |
| 7 | – | – | 5.7775 | – | backward_elimination 51.0761, best_party 63.6356, cost_aware 51.3428, diversity_selection 53.5412, dynamic_selection 184.0263, equal_weights 180.1494, exhaustive_selection 58.2023, forward_selection 56.5515, learned_weights 162.5286, stacking 175.2894, threshold 62.2336, top_k 57.1742 | 10043392 | – |
| 8 | – | – | 5.5058 | – | backward_elimination 188.2153, best_party 63.6023, cost_aware 55.7485, diversity_selection 53.5527, dynamic_selection 192.8526, equal_weights 192.1714, exhaustive_selection 199.1274, forward_selection 59.5318, learned_weights 193.3868, stacking 198.5743, threshold 191.8939, top_k 210.3051 | 9424896 | – |
| 9 | – | – | 0.5235 | 43.6649 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50202 | 0.91415 |
| 2 | home-credit-default-risk | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50202 | 0.91415 |
| 2 | home-credit-default-risk | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50202 | 0.91415 |
| 2 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50202 | 0.91415 |
| 2 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47952 | 0.91909 |
| 2 | home-credit-default-risk | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47971 | 0.91906 |
| 2 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50202 | 0.91415 |
| 2 | home-credit-default-risk | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50202 | 0.91415 |
| 2 | home-credit-default-risk | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48160 | 0.91874 |
| 2 | home-credit-default-risk | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47971 | 0.91906 |
| 2 | home-credit-default-risk | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50202 | 0.91415 |
| 3 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49524 | 0.91300 |
| 3 | home-credit-default-risk | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49524 | 0.91300 |
| 3 | home-credit-default-risk | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49524 | 0.91300 |
| 3 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49524 | 0.91300 |
| 3 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47915 | 0.91921 |
| 3 | home-credit-default-risk | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47994 | 0.91914 |
| 3 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49524 | 0.91300 |
| 3 | home-credit-default-risk | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49524 | 0.91300 |
| 3 | home-credit-default-risk | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48176 | 0.91859 |
| 3 | home-credit-default-risk | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47994 | 0.91914 |
| 3 | home-credit-default-risk | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49524 | 0.91300 |
| 4 | home-credit-default-risk | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49524 | 0.91300 |
| 5 | home-credit-default-risk | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50202 | 0.91415 |
| 6 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50201 | 0.91259 |
| 6 | home-credit-default-risk | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50201 | 0.91259 |
| 6 | home-credit-default-risk | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50201 | 0.91259 |
| 6 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50201 | 0.91259 |
| 6 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47916 | 0.91922 |
| 6 | home-credit-default-risk | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48033 | 0.91913 |
| 6 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50201 | 0.91259 |
| 6 | home-credit-default-risk | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50201 | 0.91259 |
| 6 | home-credit-default-risk | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48230 | 0.91844 |
| 6 | home-credit-default-risk | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48033 | 0.91913 |
| 6 | home-credit-default-risk | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50201 | 0.91259 |
| 7 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 8 | home-credit-default-risk | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50201 | 0.91259 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | +0.00112 | +0.00081 |
| 2 | best_party | 7 | paired | +0.00112 | +0.00081 |
| 2 | cost_aware | 7 | paired | +0.00112 | +0.00081 |
| 2 | diversity_selection | 7 | paired | +0.00112 | +0.00081 |
| 2 | dynamic_selection | 7 | paired | -0.02138 | +0.00576 |
| 2 | equal_weights | 7 | paired | -0.02119 | +0.00572 |
| 2 | exhaustive_selection | 7 | paired | +0.00112 | +0.00081 |
| 2 | forward_selection | 7 | paired | +0.00112 | +0.00081 |
| 2 | learned_weights | 7 | paired | -0.01929 | +0.00540 |
| 2 | stacking | 7 | paired | -0.02193 | +0.00593 |
| 2 | threshold | 7 | paired | -0.02119 | +0.00572 |
| 2 | top_k | 7 | paired | +0.00112 | +0.00081 |
| 3 | backward_elimination | 1 | paired | -0.00303 | -0.00021 |
| 3 | best_party | 1 | paired | -0.00303 | -0.00021 |
| 3 | cost_aware | 1 | paired | -0.00303 | -0.00021 |
| 3 | diversity_selection | 1 | paired | -0.00303 | -0.00021 |
| 3 | dynamic_selection | 1 | paired | -0.01912 | +0.00600 |
| 3 | equal_weights | 1 | paired | -0.01833 | +0.00593 |
| 3 | exhaustive_selection | 1 | paired | -0.00303 | -0.00021 |
| 3 | forward_selection | 1 | paired | -0.00303 | -0.00021 |
| 3 | learned_weights | 1 | paired | -0.01651 | +0.00538 |
| 3 | stacking | 1 | paired | -0.01930 | +0.00606 |
| 3 | threshold | 1 | paired | -0.01833 | +0.00593 |
| 3 | top_k | 1 | paired | -0.00303 | -0.00021 |
| 4 | – | 1 | paired | -0.00303 | -0.00021 |
| 5 | – | 7 | paired | +0.00112 | +0.00081 |
| 6 | backward_elimination | 9 | paired | +0.00259 | -0.00086 |
| 6 | best_party | 9 | paired | +0.00259 | -0.00086 |
| 6 | cost_aware | 9 | paired | +0.00259 | -0.00086 |
| 6 | diversity_selection | 9 | paired | +0.00259 | -0.00086 |
| 6 | dynamic_selection | 9 | paired | -0.02027 | +0.00577 |
| 6 | equal_weights | 9 | paired | -0.01909 | +0.00567 |
| 6 | exhaustive_selection | 9 | paired | +0.00259 | -0.00086 |
| 6 | forward_selection | 9 | paired | +0.00259 | -0.00086 |
| 6 | learned_weights | 9 | paired | -0.01712 | +0.00499 |
| 6 | stacking | 9 | paired | -0.02045 | +0.00582 |
| 6 | threshold | 9 | paired | -0.01909 | +0.00567 |
| 6 | top_k | 9 | paired | +0.00259 | -0.00086 |
| 8 | – | 9 | paired | +0.00259 | -0.00086 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00023 | -0.00009 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01764 | +0.00526 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02025 | +0.00584 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00023 | -0.00009 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00023 | -0.00009 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00023 | -0.00009 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01954 | +0.00578 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01954 | +0.00578 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00023 | -0.00009 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00023 | -0.00009 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00023 | -0.00009 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00023 | -0.00009 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.3733 | 251.3092 | – | – | – |
| 2 | – | – | 4.0956 | – | backward_elimination 195.3186, best_party 191.2614, cost_aware 205.7464, diversity_selection 188.0236, dynamic_selection 285.4389, equal_weights 292.9682, exhaustive_selection 183.3156, forward_selection 201.9032, learned_weights 302.5835, stacking 287.4396, threshold 292.0951, top_k 183.8826 | 33292288 | – |
| 3 | – | – | 3.8676 | – | backward_elimination 194.9922, best_party 186.2577, cost_aware 184.8071, diversity_selection 186.8782, dynamic_selection 284.3891, equal_weights 307.9216, exhaustive_selection 191.4256, forward_selection 194.6000, learned_weights 287.1550, stacking 303.1201, threshold 294.5998, top_k 188.9583 | 34766848 | – |
| 4 | – | – | 0.8384 | 187.6148 | – | 9048064 | – |
| 5 | – | – | 1.0351 | 192.1285 | – | 7372800 | – |
| 6 | – | – | 4.1307 | – | backward_elimination 180.0014, best_party 181.9174, cost_aware 206.6028, diversity_selection 188.0458, dynamic_selection 297.1915, equal_weights 277.3900, exhaustive_selection 180.2989, forward_selection 182.4127, learned_weights 279.9282, stacking 288.0607, threshold 292.6192, top_k 191.2970 | 20738048 | – |
| 7 | – | – | 6.2824 | 266.6047 | – | – | – |
| 8 | – | – | 0.9464 | 187.7852 | – | 6795264 | – |
| 9 | – | – | 5.5364 | 250.9257 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58160 | 0.88079 |
| 2 | bank-marketing | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58160 | 0.88079 |
| 2 | bank-marketing | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58160 | 0.88079 |
| 2 | bank-marketing | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58160 | 0.88079 |
| 2 | bank-marketing | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47833 | 0.88345 |
| 2 | bank-marketing | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58160 | 0.88079 |
| 2 | bank-marketing | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58160 | 0.88079 |
| 2 | bank-marketing | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49740 | 0.88477 |
| 2 | bank-marketing | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56354 | 0.88709 |
| 2 | bank-marketing | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.54829 | 0.88721 |
| 2 | bank-marketing | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58160 | 0.88079 |
| 3 | bank-marketing | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57406 | 0.87880 |
| 4 | bank-marketing | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56164 | 0.88920 |
| 4 | bank-marketing | knn | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58583 | 0.88223 |
| 4 | bank-marketing | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58583 | 0.88223 |
| 4 | bank-marketing | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58583 | 0.88223 |
| 4 | bank-marketing | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47470 | 0.88356 |
| 4 | bank-marketing | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50838 | 0.88643 |
| 4 | bank-marketing | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58583 | 0.88223 |
| 4 | bank-marketing | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58583 | 0.88223 |
| 4 | bank-marketing | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50838 | 0.88643 |
| 4 | bank-marketing | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56219 | 0.88909 |
| 4 | bank-marketing | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53147 | 0.88787 |
| 4 | bank-marketing | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58583 | 0.88223 |
| 5 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58629 | 0.88632 |
| 5 | bank-marketing | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58629 | 0.88632 |
| 5 | bank-marketing | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58629 | 0.88632 |
| 5 | bank-marketing | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58629 | 0.88632 |
| 5 | bank-marketing | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47278 | 0.88334 |
| 5 | bank-marketing | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48306 | 0.88400 |
| 5 | bank-marketing | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58629 | 0.88632 |
| 5 | bank-marketing | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58629 | 0.88632 |
| 5 | bank-marketing | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51671 | 0.88676 |
| 5 | bank-marketing | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.54404 | 0.88798 |
| 5 | bank-marketing | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.54400 | 0.88709 |
| 5 | bank-marketing | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58629 | 0.88632 |
| 6 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 7 | bank-marketing | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56433 | 0.87946 |
| 8 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 9 | bank-marketing | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48292 | 0.87515 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.03323 | -0.00409 |
| 2 | best_party | 1 | paired | -0.03323 | -0.00409 |
| 2 | cost_aware | 1 | paired | -0.03323 | -0.00409 |
| 2 | diversity_selection | 1 | paired | -0.03323 | -0.00409 |
| 2 | dynamic_selection | 1 | paired | -0.14590 | -0.00188 |
| 2 | equal_weights | 1 | paired | -0.13650 | -0.00144 |
| 2 | exhaustive_selection | 1 | paired | -0.03323 | -0.00409 |
| 2 | forward_selection | 1 | paired | -0.03323 | -0.00409 |
| 2 | learned_weights | 1 | paired | -0.11743 | -0.00011 |
| 2 | stacking | 1 | paired | -0.05129 | +0.00221 |
| 2 | threshold | 1 | paired | -0.06654 | +0.00232 |
| 2 | top_k | 1 | paired | -0.03323 | -0.00409 |
| 3 | – | 6 | paired | -0.05234 | -0.00829 |
| 4 | backward_elimination | 6 | paired | -0.06476 | +0.00210 |
| 4 | best_party | 6 | paired | -0.04056 | -0.00487 |
| 4 | cost_aware | 6 | paired | -0.04056 | -0.00487 |
| 4 | diversity_selection | 6 | paired | -0.04056 | -0.00487 |
| 4 | dynamic_selection | 6 | paired | -0.15169 | -0.00354 |
| 4 | equal_weights | 6 | paired | -0.11801 | -0.00066 |
| 4 | exhaustive_selection | 6 | paired | -0.04056 | -0.00487 |
| 4 | forward_selection | 6 | paired | -0.04056 | -0.00487 |
| 4 | learned_weights | 6 | paired | -0.11801 | -0.00066 |
| 4 | stacking | 6 | paired | -0.06420 | +0.00199 |
| 4 | threshold | 6 | paired | -0.09492 | +0.00077 |
| 4 | top_k | 6 | paired | -0.04056 | -0.00487 |
| 5 | backward_elimination | 8 | paired | -0.02762 | -0.00022 |
| 5 | best_party | 8 | paired | -0.02762 | -0.00022 |
| 5 | cost_aware | 8 | paired | -0.02762 | -0.00022 |
| 5 | diversity_selection | 8 | paired | -0.02762 | -0.00022 |
| 5 | dynamic_selection | 8 | paired | -0.14114 | -0.00321 |
| 5 | equal_weights | 8 | paired | -0.13085 | -0.00254 |
| 5 | exhaustive_selection | 8 | paired | -0.02762 | -0.00022 |
| 5 | forward_selection | 8 | paired | -0.02762 | -0.00022 |
| 5 | learned_weights | 8 | paired | -0.09720 | +0.00022 |
| 5 | stacking | 8 | paired | -0.06988 | +0.00144 |
| 5 | threshold | 8 | paired | -0.06991 | +0.00055 |
| 5 | top_k | 8 | paired | -0.02762 | -0.00022 |
| 7 | – | 1 | paired | -0.05051 | -0.00542 |
| 9 | – | 8 | paired | -0.13100 | -0.01139 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07795 | -0.00837 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12845 | -0.00155 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03380 | -0.00306 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03380 | -0.00306 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14624 | -0.00288 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03380 | -0.00306 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07713 | +0.00122 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06179 | +0.00188 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03380 | -0.00306 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04187 | -0.00074 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11088 | -0.00018 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03380 | -0.00306 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03380 | -0.00306 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2075 | 1.7841 | – | – | – |
| 2 | – | – | 0.6987 | – | backward_elimination 0.2880, best_party 0.2381, cost_aware 0.2865, diversity_selection 0.1608, dynamic_selection 1.7127, equal_weights 1.8203, exhaustive_selection 0.2157, forward_selection 0.2434, learned_weights 2.0365, stacking 1.6526, threshold 0.9770, top_k 0.2547 | 5402624 | – |
| 3 | – | – | 0.0251 | 0.5403 | – | 204800 | – |
| 4 | – | – | 0.6086 | – | backward_elimination 1.1329, best_party 0.2570, cost_aware 0.2158, diversity_selection 0.2632, dynamic_selection 2.2322, equal_weights 1.7089, exhaustive_selection 0.2594, forward_selection 0.1624, learned_weights 1.8079, stacking 2.3282, threshold 1.3710, top_k 0.1477 | 5120000 | – |
| 5 | – | – | 0.6865 | – | backward_elimination 0.1606, best_party 0.1576, cost_aware 0.1658, diversity_selection 0.1625, dynamic_selection 1.9324, equal_weights 2.6600, exhaustive_selection 0.2166, forward_selection 0.2698, learned_weights 2.6778, stacking 2.5262, threshold 2.8674, top_k 0.2533 | 5738496 | – |
| 6 | – | – | 0.1740 | 1.7301 | – | – | – |
| 7 | – | – | 0.0455 | 0.5781 | – | 786432 | – |
| 8 | – | – | 0.1253 | 1.2569 | – | – | – |
| 9 | – | – | 0.0328 | 0.2411 | – | 491520 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

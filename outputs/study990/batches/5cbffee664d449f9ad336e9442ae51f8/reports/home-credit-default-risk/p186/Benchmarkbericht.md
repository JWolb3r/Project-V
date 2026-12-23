# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49694 | 0.91191 |
| 3 | home-credit-default-risk | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50878 | 0.91311 |
| 4 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 5 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50878 | 0.91311 |
| 5 | home-credit-default-risk | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50878 | 0.91311 |
| 5 | home-credit-default-risk | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50878 | 0.91311 |
| 5 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50878 | 0.91311 |
| 5 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47993 | 0.91911 |
| 5 | home-credit-default-risk | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48067 | 0.91893 |
| 5 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50878 | 0.91311 |
| 5 | home-credit-default-risk | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50878 | 0.91311 |
| 5 | home-credit-default-risk | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48616 | 0.91835 |
| 5 | home-credit-default-risk | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |
| 5 | home-credit-default-risk | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48067 | 0.91893 |
| 5 | home-credit-default-risk | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50878 | 0.91311 |
| 6 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49694 | 0.91191 |
| 6 | home-credit-default-risk | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49694 | 0.91191 |
| 6 | home-credit-default-risk | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49694 | 0.91191 |
| 6 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49694 | 0.91191 |
| 6 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48054 | 0.91917 |
| 6 | home-credit-default-risk | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48190 | 0.91904 |
| 6 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49694 | 0.91191 |
| 6 | home-credit-default-risk | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49694 | 0.91191 |
| 6 | home-credit-default-risk | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48690 | 0.91828 |
| 6 | home-credit-default-risk | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48190 | 0.91904 |
| 6 | home-credit-default-risk | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49694 | 0.91191 |
| 7 | home-credit-default-risk | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50394 | 0.91246 |
| 8 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |
| 9 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50394 | 0.91246 |
| 9 | home-credit-default-risk | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50394 | 0.91246 |
| 9 | home-credit-default-risk | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50394 | 0.91246 |
| 9 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50394 | 0.91246 |
| 9 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47972 | 0.91909 |
| 9 | home-credit-default-risk | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48091 | 0.91908 |
| 9 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50394 | 0.91246 |
| 9 | home-credit-default-risk | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50394 | 0.91246 |
| 9 | home-credit-default-risk | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48449 | 0.91800 |
| 9 | home-credit-default-risk | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48091 | 0.91908 |
| 9 | home-credit-default-risk | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50394 | 0.91246 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.00396 | -0.00143 |
| 3 | – | 1 | paired | +0.01051 | -0.00010 |
| 5 | backward_elimination | 1 | paired | +0.01051 | -0.00010 |
| 5 | best_party | 1 | paired | +0.01051 | -0.00010 |
| 5 | cost_aware | 1 | paired | +0.01051 | -0.00010 |
| 5 | diversity_selection | 1 | paired | +0.01051 | -0.00010 |
| 5 | dynamic_selection | 1 | paired | -0.01834 | +0.00590 |
| 5 | equal_weights | 1 | paired | -0.01760 | +0.00572 |
| 5 | exhaustive_selection | 1 | paired | +0.01051 | -0.00010 |
| 5 | forward_selection | 1 | paired | +0.01051 | -0.00010 |
| 5 | learned_weights | 1 | paired | -0.01211 | +0.00514 |
| 5 | stacking | 1 | paired | -0.01910 | +0.00606 |
| 5 | threshold | 1 | paired | -0.01760 | +0.00572 |
| 5 | top_k | 1 | paired | +0.01051 | -0.00010 |
| 6 | backward_elimination | 4 | paired | -0.00396 | -0.00143 |
| 6 | best_party | 4 | paired | -0.00396 | -0.00143 |
| 6 | cost_aware | 4 | paired | -0.00396 | -0.00143 |
| 6 | diversity_selection | 4 | paired | -0.00396 | -0.00143 |
| 6 | dynamic_selection | 4 | paired | -0.02035 | +0.00584 |
| 6 | equal_weights | 4 | paired | -0.01900 | +0.00571 |
| 6 | exhaustive_selection | 4 | paired | -0.00396 | -0.00143 |
| 6 | forward_selection | 4 | paired | -0.00396 | -0.00143 |
| 6 | learned_weights | 4 | paired | -0.01400 | +0.00494 |
| 6 | stacking | 4 | paired | -0.02193 | +0.00593 |
| 6 | threshold | 4 | paired | -0.01900 | +0.00571 |
| 6 | top_k | 4 | paired | -0.00396 | -0.00143 |
| 7 | – | 8 | paired | +0.00452 | -0.00099 |
| 9 | backward_elimination | 8 | paired | +0.00452 | -0.00099 |
| 9 | best_party | 8 | paired | +0.00452 | -0.00099 |
| 9 | cost_aware | 8 | paired | +0.00452 | -0.00099 |
| 9 | diversity_selection | 8 | paired | +0.00452 | -0.00099 |
| 9 | dynamic_selection | 8 | paired | -0.01970 | +0.00564 |
| 9 | equal_weights | 8 | paired | -0.01851 | +0.00563 |
| 9 | exhaustive_selection | 8 | paired | +0.00452 | -0.00099 |
| 9 | forward_selection | 8 | paired | +0.00452 | -0.00099 |
| 9 | learned_weights | 8 | paired | -0.01493 | +0.00455 |
| 9 | stacking | 8 | paired | -0.02045 | +0.00582 |
| 9 | threshold | 8 | paired | -0.01851 | +0.00563 |
| 9 | top_k | 8 | paired | +0.00452 | -0.00099 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00369 | -0.00084 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00369 | -0.00084 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00369 | -0.00084 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00369 | -0.00084 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01837 | +0.00569 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00369 | -0.00084 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01947 | +0.00579 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01368 | +0.00488 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00369 | -0.00084 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00369 | -0.00084 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02049 | +0.00594 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01837 | +0.00569 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00369 | -0.00084 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.8568 | 272.5727 | – | – | – |
| 2 | – | – | 0.8124 | 134.6761 | – | 7372800 | – |
| 3 | – | – | 0.8182 | 159.5096 | – | 7417856 | – |
| 4 | – | – | 5.9389 | 266.4800 | – | – | – |
| 5 | – | – | 4.7220 | – | backward_elimination 151.5655, best_party 163.9345, cost_aware 162.3826, diversity_selection 160.8014, dynamic_selection 288.8550, equal_weights 281.9590, exhaustive_selection 145.6058, forward_selection 159.6021, learned_weights 295.1154, stacking 285.9465, threshold 291.9732, top_k 152.6249 | 34938880 | – |
| 6 | – | – | 4.5409 | – | backward_elimination 123.4286, best_party 131.5842, cost_aware 132.6212, diversity_selection 137.0718, dynamic_selection 292.5123, equal_weights 296.5209, exhaustive_selection 131.4040, forward_selection 128.4324, learned_weights 298.4368, stacking 291.2038, threshold 276.7439, top_k 131.1402 | 16793600 | – |
| 7 | – | – | 1.1291 | 154.3180 | – | 7385088 | – |
| 8 | – | – | 4.6997 | 266.1411 | – | – | – |
| 9 | – | – | 4.7322 | – | backward_elimination 154.5466, best_party 152.7787, cost_aware 144.6731, diversity_selection 151.6351, dynamic_selection 293.2302, equal_weights 281.6544, exhaustive_selection 152.5998, forward_selection 147.4752, learned_weights 286.4700, stacking 282.0287, threshold 284.7593, top_k 152.5823 | 25772032 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49976 | 0.91378 |
| 3 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49791 | 0.91215 |
| 3 | home-credit-default-risk | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49791 | 0.91215 |
| 3 | home-credit-default-risk | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49791 | 0.91215 |
| 3 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49791 | 0.91215 |
| 3 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48055 | 0.91919 |
| 3 | home-credit-default-risk | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48192 | 0.91911 |
| 3 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49791 | 0.91215 |
| 3 | home-credit-default-risk | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49791 | 0.91215 |
| 3 | home-credit-default-risk | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48671 | 0.91828 |
| 3 | home-credit-default-risk | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48192 | 0.91911 |
| 3 | home-credit-default-risk | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49791 | 0.91215 |
| 4 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49669 | 0.91244 |
| 4 | home-credit-default-risk | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49669 | 0.91244 |
| 4 | home-credit-default-risk | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49669 | 0.91244 |
| 4 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49669 | 0.91244 |
| 4 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47994 | 0.91914 |
| 4 | home-credit-default-risk | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48049 | 0.91900 |
| 4 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49669 | 0.91244 |
| 4 | home-credit-default-risk | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49669 | 0.91244 |
| 4 | home-credit-default-risk | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48451 | 0.91805 |
| 4 | home-credit-default-risk | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48049 | 0.91900 |
| 4 | home-credit-default-risk | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49669 | 0.91244 |
| 5 | home-credit-default-risk | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49830 | 0.91360 |
| 6 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 7 | home-credit-default-risk | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49876 | 0.91283 |
| 8 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49876 | 0.91283 |
| 8 | home-credit-default-risk | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49876 | 0.91283 |
| 8 | home-credit-default-risk | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49876 | 0.91283 |
| 8 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49876 | 0.91283 |
| 8 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47973 | 0.91913 |
| 8 | home-credit-default-risk | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48029 | 0.91900 |
| 8 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49876 | 0.91283 |
| 8 | home-credit-default-risk | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49876 | 0.91283 |
| 8 | home-credit-default-risk | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48362 | 0.91830 |
| 8 | home-credit-default-risk | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48029 | 0.91900 |
| 8 | home-credit-default-risk | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49876 | 0.91283 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00149 | +0.00057 |
| 3 | backward_elimination | 1 | paired | -0.00036 | -0.00106 |
| 3 | best_party | 1 | paired | -0.00036 | -0.00106 |
| 3 | cost_aware | 1 | paired | -0.00036 | -0.00106 |
| 3 | diversity_selection | 1 | paired | -0.00036 | -0.00106 |
| 3 | dynamic_selection | 1 | paired | -0.01772 | +0.00598 |
| 3 | equal_weights | 1 | paired | -0.01635 | +0.00590 |
| 3 | exhaustive_selection | 1 | paired | -0.00036 | -0.00106 |
| 3 | forward_selection | 1 | paired | -0.00036 | -0.00106 |
| 3 | learned_weights | 1 | paired | -0.01156 | +0.00507 |
| 3 | stacking | 1 | paired | -0.01930 | +0.00606 |
| 3 | threshold | 1 | paired | -0.01635 | +0.00590 |
| 3 | top_k | 1 | paired | -0.00036 | -0.00106 |
| 4 | backward_elimination | 9 | paired | -0.00273 | -0.00101 |
| 4 | best_party | 9 | paired | -0.00273 | -0.00101 |
| 4 | cost_aware | 9 | paired | -0.00273 | -0.00101 |
| 4 | diversity_selection | 9 | paired | -0.00273 | -0.00101 |
| 4 | dynamic_selection | 9 | paired | -0.01949 | +0.00569 |
| 4 | equal_weights | 9 | paired | -0.01893 | +0.00554 |
| 4 | exhaustive_selection | 9 | paired | -0.00273 | -0.00101 |
| 4 | forward_selection | 9 | paired | -0.00273 | -0.00101 |
| 4 | learned_weights | 9 | paired | -0.01491 | +0.00460 |
| 4 | stacking | 9 | paired | -0.02045 | +0.00582 |
| 4 | threshold | 9 | paired | -0.01893 | +0.00554 |
| 4 | top_k | 9 | paired | -0.00273 | -0.00101 |
| 5 | – | 9 | paired | -0.00113 | +0.00015 |
| 7 | – | 6 | paired | -0.00213 | -0.00050 |
| 8 | backward_elimination | 6 | paired | -0.00213 | -0.00050 |
| 8 | best_party | 6 | paired | -0.00213 | -0.00050 |
| 8 | cost_aware | 6 | paired | -0.00213 | -0.00050 |
| 8 | diversity_selection | 6 | paired | -0.00213 | -0.00050 |
| 8 | dynamic_selection | 6 | paired | -0.02117 | +0.00579 |
| 8 | equal_weights | 6 | paired | -0.02061 | +0.00566 |
| 8 | exhaustive_selection | 6 | paired | -0.00213 | -0.00050 |
| 8 | forward_selection | 6 | paired | -0.00213 | -0.00050 |
| 8 | learned_weights | 6 | paired | -0.01728 | +0.00496 |
| 8 | stacking | 6 | paired | -0.02172 | +0.00595 |
| 8 | threshold | 6 | paired | -0.02061 | +0.00566 |
| 8 | top_k | 6 | paired | -0.00213 | -0.00050 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01458 | +0.00488 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00174 | -0.00086 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01863 | +0.00570 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00174 | -0.00086 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02049 | +0.00595 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01863 | +0.00570 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00174 | -0.00086 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00174 | -0.00086 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00174 | -0.00086 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01946 | +0.00582 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00174 | -0.00086 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00174 | -0.00086 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00059 | +0.00007 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.4045 | 264.6446 | – | – | – |
| 2 | – | – | 0.8184 | 152.0746 | – | 7380992 | – |
| 3 | – | – | 4.2755 | – | backward_elimination 143.0196, best_party 157.6710, cost_aware 155.6364, diversity_selection 156.5779, dynamic_selection 302.1482, equal_weights 301.7772, exhaustive_selection 149.3062, forward_selection 144.6759, learned_weights 298.5056, stacking 300.4508, threshold 294.3406, top_k 151.1294 | 35450880 | – |
| 4 | – | – | 4.3082 | – | backward_elimination 145.2242, best_party 145.4358, cost_aware 144.9713, diversity_selection 162.6833, dynamic_selection 299.2637, equal_weights 294.8301, exhaustive_selection 152.1014, forward_selection 151.6902, learned_weights 303.2502, stacking 306.3480, threshold 294.5179, top_k 152.4593 | 23101440 | – |
| 5 | – | – | 0.8472 | 143.3800 | – | 8556544 | – |
| 6 | – | – | 4.9808 | 253.0278 | – | – | – |
| 7 | – | – | 0.7143 | 130.4007 | – | 7839744 | – |
| 8 | – | – | 4.0373 | – | backward_elimination 145.9772, best_party 157.9638, cost_aware 143.2867, diversity_selection 148.0091, dynamic_selection 284.3695, equal_weights 291.2774, exhaustive_selection 147.3324, forward_selection 141.0073, learned_weights 288.5172, stacking 278.0560, threshold 293.7322, top_k 145.5846 | 34390016 | – |
| 9 | – | – | 5.6713 | 247.0201 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)

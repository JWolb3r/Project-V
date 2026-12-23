# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49713 | 0.91300 |
| 3 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49946 | 0.91254 |
| 3 | home-credit-default-risk | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49946 | 0.91254 |
| 3 | home-credit-default-risk | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49946 | 0.91254 |
| 3 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49946 | 0.91254 |
| 3 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47959 | 0.91932 |
| 3 | home-credit-default-risk | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47976 | 0.91922 |
| 3 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49946 | 0.91254 |
| 3 | home-credit-default-risk | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49946 | 0.91254 |
| 3 | home-credit-default-risk | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47975 | 0.91921 |
| 3 | home-credit-default-risk | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47959 | 0.91932 |
| 3 | home-credit-default-risk | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47976 | 0.91922 |
| 3 | home-credit-default-risk | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49946 | 0.91254 |
| 4 | home-credit-default-risk | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49949 | 0.91291 |
| 4 | home-credit-default-risk | knn | 42 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49713 | 0.91300 |
| 4 | home-credit-default-risk | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49713 | 0.91300 |
| 4 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49713 | 0.91300 |
| 4 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47974 | 0.91917 |
| 4 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49713 | 0.91300 |
| 4 | home-credit-default-risk | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49713 | 0.91300 |
| 4 | home-credit-default-risk | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47974 | 0.91917 |
| 4 | home-credit-default-risk | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47974 | 0.91917 |
| 4 | home-credit-default-risk | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49713 | 0.91300 |
| 5 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 6 | home-credit-default-risk | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49981 | 0.91321 |
| 7 | home-credit-default-risk | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48950 | 0.91399 |
| 8 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |
| 9 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50038 | 0.91269 |
| 9 | home-credit-default-risk | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50038 | 0.91269 |
| 9 | home-credit-default-risk | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50038 | 0.91269 |
| 9 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50038 | 0.91269 |
| 9 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 9 | home-credit-default-risk | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48014 | 0.91917 |
| 9 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50038 | 0.91269 |
| 9 | home-credit-default-risk | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50038 | 0.91269 |
| 9 | home-credit-default-risk | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48014 | 0.91917 |
| 9 | home-credit-default-risk | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48014 | 0.91917 |
| 9 | home-credit-default-risk | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50038 | 0.91269 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.00229 | -0.00046 |
| 3 | backward_elimination | 1 | paired | +0.00119 | -0.00067 |
| 3 | best_party | 1 | paired | +0.00119 | -0.00067 |
| 3 | cost_aware | 1 | paired | +0.00119 | -0.00067 |
| 3 | diversity_selection | 1 | paired | +0.00119 | -0.00067 |
| 3 | dynamic_selection | 1 | paired | -0.01868 | +0.00611 |
| 3 | equal_weights | 1 | paired | -0.01851 | +0.00602 |
| 3 | exhaustive_selection | 1 | paired | +0.00119 | -0.00067 |
| 3 | forward_selection | 1 | paired | +0.00119 | -0.00067 |
| 3 | learned_weights | 1 | paired | -0.01852 | +0.00600 |
| 3 | stacking | 1 | paired | -0.01868 | +0.00611 |
| 3 | threshold | 1 | paired | -0.01851 | +0.00602 |
| 3 | top_k | 1 | paired | +0.00119 | -0.00067 |
| 4 | backward_elimination | 8 | paired | +0.00006 | -0.00054 |
| 4 | best_party | 8 | paired | -0.00229 | -0.00046 |
| 4 | cost_aware | 8 | paired | -0.00229 | -0.00046 |
| 4 | diversity_selection | 8 | paired | -0.00229 | -0.00046 |
| 4 | dynamic_selection | 8 | paired | -0.02045 | +0.00582 |
| 4 | equal_weights | 8 | paired | -0.01968 | +0.00572 |
| 4 | exhaustive_selection | 8 | paired | -0.00229 | -0.00046 |
| 4 | forward_selection | 8 | paired | -0.00229 | -0.00046 |
| 4 | learned_weights | 8 | paired | -0.01968 | +0.00572 |
| 4 | stacking | 8 | paired | -0.02045 | +0.00582 |
| 4 | threshold | 8 | paired | -0.01968 | +0.00572 |
| 4 | top_k | 8 | paired | -0.00229 | -0.00046 |
| 6 | – | 5 | paired | -0.00109 | -0.00013 |
| 7 | – | 1 | paired | -0.00877 | +0.00078 |
| 9 | backward_elimination | 5 | paired | -0.00051 | -0.00065 |
| 9 | best_party | 5 | paired | -0.00051 | -0.00065 |
| 9 | cost_aware | 5 | paired | -0.00051 | -0.00065 |
| 9 | diversity_selection | 5 | paired | -0.00051 | -0.00065 |
| 9 | dynamic_selection | 5 | paired | -0.02193 | +0.00592 |
| 9 | equal_weights | 5 | paired | -0.02075 | +0.00584 |
| 9 | exhaustive_selection | 5 | paired | -0.00051 | -0.00065 |
| 9 | forward_selection | 5 | paired | -0.00051 | -0.00065 |
| 9 | learned_weights | 5 | paired | -0.02075 | +0.00584 |
| 9 | stacking | 5 | paired | -0.02193 | +0.00593 |
| 9 | threshold | 5 | paired | -0.02075 | +0.00584 |
| 9 | top_k | 5 | paired | -0.00051 | -0.00065 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01965 | +0.00586 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00054 | -0.00059 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01965 | +0.00585 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00025 | -0.00062 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00054 | -0.00059 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02036 | +0.00596 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00054 | -0.00059 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01965 | +0.00586 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00405 | +0.00007 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02036 | +0.00595 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00054 | -0.00059 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00054 | -0.00059 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00054 | -0.00059 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.7293 | 262.8428 | – | – | – |
| 2 | – | – | 0.5869 | 104.0161 | – | 8347648 | – |
| 3 | – | – | 4.8524 | – | backward_elimination 110.4984, best_party 101.0847, cost_aware 115.5365, diversity_selection 110.9631, dynamic_selection 335.6993, equal_weights 315.4437, exhaustive_selection 103.6339, forward_selection 115.0629, learned_weights 314.1508, stacking 328.1106, threshold 317.7735, top_k 103.9368 | 37564416 | – |
| 4 | – | – | 5.4636 | – | backward_elimination 110.6484, best_party 111.5443, cost_aware 110.4704, diversity_selection 101.7914, dynamic_selection 294.9123, equal_weights 308.8808, exhaustive_selection 109.7104, forward_selection 112.1879, learned_weights 311.6882, stacking 309.9736, threshold 313.9541, top_k 112.6456 | 27996160 | – |
| 5 | – | – | 5.6018 | 264.6328 | – | – | – |
| 6 | – | – | 0.6657 | 113.0097 | – | 7372800 | – |
| 7 | – | – | 0.6249 | 102.9723 | – | 7389184 | – |
| 8 | – | – | 6.1540 | 270.4512 | – | – | – |
| 9 | – | – | 4.9799 | – | backward_elimination 106.2028, best_party 108.9385, cost_aware 102.7560, diversity_selection 105.2428, dynamic_selection 322.3822, equal_weights 323.4243, exhaustive_selection 105.1063, forward_selection 105.1467, learned_weights 322.1597, stacking 314.0191, threshold 316.3828, top_k 106.8976 | 13500416 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
